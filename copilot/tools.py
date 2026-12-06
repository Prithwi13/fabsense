"""Read-only tools for the copilot (PRD C-1, C-2).

Every tool only READS the project's tables and models (through api.service). None can write data,
change a model or touch any equipment: read-only by design, as fab change control requires.

Each call returns a record {"tool", "args", "ok", "output" | "error"}. A failed tool does not stop the
copilot: the failure is recorded and the report must say that evidence is missing.
"""
import re
from pathlib import Path
from api import service

GUIDE_PATH = Path(__file__).resolve().parent / "defect_guide.md"


def _guide_sections() -> dict:
    out, cur = {}, None
    for line in GUIDE_PATH.read_text().splitlines():
        if line.startswith("## "):
            cur = line[3:].strip(); out[cur] = []
        elif cur:
            out[cur].append(line)
    return {k: "\n".join(v).strip() for k, v in out.items()}


def cause_families(defect_class: str) -> list:
    sec = _guide_sections().get(defect_class, "")
    m = re.search(r"^families:\s*(.+)$", sec, re.M)
    return [f.strip() for f in m.group(1).split(",")] if m else []


# ---------- the six tools ----------
def get_failure_risk(run_id: str) -> dict:
    r = service.get_failure_risk(run_id)
    r.pop("actual_fail", None)          # the outcome is not known when an engineer asks: never show it
    # "rank_pct_in_period" was misread by a model as a percentile (0.992 -> "99th percentile of risk").
    # Give the direction in words, computed in code, so no model has to interpret it.
    top = round(100 * r["rank_pct_in_period"], 1)
    r["risk_position"] = (f"top {top}% of runs in the period by risk"
                          + (" (among the riskiest)" if top <= 20 else " (among the least risky)" if top >= 80 else ""))
    return r


def get_top_sensors(run_id: str, k: int = 5) -> list:
    return [{**s, "shap": round(float(s["shap"]), 4)} for s in service.get_top_sensors(run_id, k)]


def get_spc_alerts(run_id: str) -> list:
    return service.get_spc_alerts(run_id)


def get_defect_class(wafer_id: str) -> dict:
    o = service.classify_wafer_id(wafer_id, k_similar=5)
    # the true label is hidden: the copilot must work from the model's prediction, as it would in production
    return {k: o[k] for k in ("wafer_id", "defect_class", "confidence", "probabilities",
                              "escape_averse_class", "send_to_review", "review_rule")}


def get_similar_wafers(wafer_id: str, k: int = 5) -> list:
    return service.classify_wafer_id(wafer_id, k_similar=k + 1)["similar_wafers"][:k]


def lookup_defect_guide(defect_class: str) -> dict:
    sec = _guide_sections()
    if defect_class not in sec:
        raise KeyError(f"no guide entry for {defect_class!r}")
    return {"defect_class": defect_class, "families": cause_families(defect_class), "text": sec[defect_class]}


TOOLS = {f.__name__: f for f in (get_failure_risk, get_top_sensors, get_spc_alerts, get_defect_class,
                                 get_similar_wafers, lookup_defect_guide)}


def call(name: str, fail: frozenset = frozenset(), **kwargs) -> dict:
    """Run one tool. `fail` lets the evaluation simulate an unavailable tool (case: missing tool output)."""
    rec = {"tool": name, "args": kwargs}
    try:
        if name in fail:
            raise RuntimeError("tool unavailable (simulated outage)")
        rec.update(ok=True, output=TOOLS[name](**kwargs))
    except Exception as e:                                    # recorded, never raised: the report must say what is missing
        rec.update(ok=False, error=f"{type(e).__name__}: {e}")
    return rec
