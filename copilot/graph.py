r"""FabSense yield copilot: a LangGraph agent (PRD C-5).

    gather -> assess --(no usable evidence)--------------------------------> output
                     \-> hypothesize -> draft -> self_check --(fail, 1st try)--> draft
                                                            \-(pass, or 2nd try)--> output

- gather:      calls the read-only tools for the wafer and the run.
- assess:      derives facts in code (confidence flags, alert counts, missing tools) and picks the branch.
- hypothesize: looks up the defect guide for the predicted class, and for the runner-up class when the
               classifier is unsure, so the hypotheses come from the guide and not from model memory.
- draft:       the drafter (Claude, or the offline template) writes D2-D5 as structured JSON.
- self_check:  the grounding check (copilot/grounding.py). A failed draft is sent back once with the list
               of unsupported values; if it fails again the report is released with the failures listed.
- output:      renders markdown with the demo label, an Evidence table and the self-check result.
"""
import json
from typing import Any, Optional, TypedDict
from langgraph.graph import StateGraph, START, END
from copilot import tools
from copilot.grounding import check, cross_attribution

DEMO_LABEL = "Demo scenario: wafer and run are paired for illustration; the public datasets are not linked."
LOW_CONF = 0.6          # below this top-class probability the class is treated as uncertain
MAX_DRAFTS = 2          # first draft + one retry (PRD risk mitigation)


class State(TypedDict, total=False):
    wafer_id: str
    run_id: str
    user_note: Optional[str]
    fail: frozenset
    drafter: Any
    tool_calls: list
    facts: dict
    route: str
    draft: dict
    attempts: int
    check: dict
    error: Optional[str]
    report_md: str


def gather(s: State) -> State:
    f = s.get("fail", frozenset())
    calls = [tools.call("get_defect_class", f, wafer_id=s["wafer_id"]),
             tools.call("get_similar_wafers", f, wafer_id=s["wafer_id"]),
             tools.call("get_failure_risk", f, run_id=s["run_id"]),
             tools.call("get_top_sensors", f, run_id=s["run_id"]),
             tools.call("get_spc_alerts", f, run_id=s["run_id"])]
    return {"tool_calls": calls}


def assess(s: State) -> State:
    c = {x["tool"]: x for x in s["tool_calls"]}
    ok = lambda t: c[t]["ok"]
    f = {"wafer_ok": ok("get_defect_class"), "run_ok": ok("get_failure_risk"), "spc_ok": ok("get_spc_alerts"),
         "missing_tools": [t for t, x in c.items() if not x["ok"]]}
    if f["wafer_ok"]:
        w = c["get_defect_class"]["output"]
        probs = list(w["probabilities"].items())
        f.update(defect_class=w["defect_class"], confidence=w["confidence"], second_class=probs[1][0],
                 second_prob=probs[1][1], send_to_review=w["send_to_review"],
                 low_confidence=bool(w["confidence"] < LOW_CONF or w["escape_averse_class"] != w["defect_class"]))
        sims = c["get_similar_wafers"]["output"] if ok("get_similar_wafers") else []
        f.update(similar_n=len(sims), similar_same_class=sum(x["label"] == w["defect_class"] for x in sims))
    if f["run_ok"]:
        r = c["get_failure_risk"]["output"]
        f.update(risk_top_pct=round(100 * r["rank_pct_in_period"], 1), flagged_for_review=r["flagged_for_review"])
    if f["spc_ok"]:
        a = c["get_spc_alerts"]["output"]
        f.update(n_spc_alerts=len(a), spc_sensors=sorted({x["sensor"] for x in a}))
    route = "insufficient" if not (f["wafer_ok"] or f["run_ok"]) else "investigate"
    return {"facts": f, "route": route}


def hypothesize(s: State) -> State:
    f, extra = s["facts"], []
    if f["wafer_ok"]:
        extra.append(tools.call("lookup_defect_guide", s.get("fail", frozenset()), defect_class=f["defect_class"]))
        if f["low_confidence"]:
            extra.append(tools.call("lookup_defect_guide", s.get("fail", frozenset()), defect_class=f["second_class"]))
    return {"tool_calls": s["tool_calls"] + extra}


def draft(s: State) -> State:
    fb, ck = [], s.get("check") or {}
    if ck.get("ungrounded"):
        fb.append("Values not found in the evidence: " + ", ".join(map(str, ck["ungrounded"])))
    if ck.get("cross_attribution"):
        fb.append("These phrases discuss the run as explaining (or not explaining) the wafer, which breaks rule 3; "
                  "delete them and keep run and wafer evidence separate: " + "; ".join(ck["cross_attribution"]))
    fb = "\n".join(fb) or None
    try:
        d = s["drafter"].draft(s, fb)
        return {"draft": d, "attempts": s.get("attempts", 0) + 1, "error": None}
    except Exception as e:
        return {"draft": None, "attempts": s.get("attempts", 0) + 1, "error": f"{type(e).__name__}: {e}"}


def model_text(d: dict) -> str:
    """All text the drafter wrote (what the grounding check and the evaluation read)."""
    if not d:
        return ""
    parts = [d["problem_description"], *d["containment"], *d["suggested_checks"], *d["limitations"]]
    for h in d["root_cause_hypotheses"]:
        parts += [h["hypothesis"], h["cause_family"], *h["supporting_evidence"]]
    parts += [e["claim"] for e in d["evidence"]]
    return "\n".join(parts)


def evidence_of(s: State) -> dict:
    return {"tool_outputs": [c.get("output") for c in s["tool_calls"] if c["ok"]], "assess": s["facts"],
            "ids": [s["wafer_id"], s["run_id"]]}


def self_check(s: State) -> State:
    if s.get("draft") is None:
        return {"check": {"tokens_checked": 0, "grounded": 0, "grounding_rate": None, "ungrounded": [],
                          "passed": False, "note": "no draft: " + str(s.get("error"))}}
    text = model_text(s["draft"])
    r = check(text, evidence_of(s))
    # demo rule: the unlinked run must not be discussed as explaining the wafer (only checkable when both exist)
    r["cross_attribution"] = cross_attribution(text) if s["facts"]["wafer_ok"] and s["facts"]["run_ok"] else []
    r["passed"] = not r["ungrounded"] and not r["cross_attribution"]
    return {"check": r}


def after_check(s: State) -> str:
    return "draft" if (not s["check"]["passed"] and s.get("draft") is not None and s["attempts"] < MAX_DRAFTS) else "output"


def output(s: State) -> State:
    f, d, ck = s["facts"], s.get("draft"), s.get("check") or {}
    who = getattr(s.get("drafter"), "label", "none")
    L = [f"# 8D draft, D2-D5: wafer {s['wafer_id']} / run {s['run_id']}", "",
         f"> **{DEMO_LABEL}**", f"> Drafted by: {who}. Read-only: no data, recipe or tool was changed. Engineers decide.", ""]
    if s["route"] == "insufficient":
        L += ["## Result", "No usable evidence: both the wafer and the run tools failed "
              f"({', '.join(f['missing_tools'])}). No draft was written."]
    elif d is None:
        L += ["## Result", f"The drafter failed: {s.get('error')}. No draft was written."]
    else:
        L += ["## D2. Problem description", d["problem_description"], "",
              "## D3. Containment ideas (interim, for human decision)", *[f"- {x}" for x in d["containment"]], "",
              "## D4. Root-cause hypotheses (to verify, not conclusions)",
              "| # | Hypothesis | Cause family | Confidence | Supporting evidence |", "|---|---|---|---|---|",
              *[f"| {i} | {h['hypothesis']} | {h['cause_family']} | {h['confidence']} | {'; '.join(h['supporting_evidence'])} |"
                for i, h in enumerate(d["root_cause_hypotheses"], 1)], "",
              "## D5. Suggested checks", *[f"- {x}" for x in d["suggested_checks"]], "",
              "## Limitations", *[f"- {x}" for x in d["limitations"]], "",
              "## Evidence", "| # | Claim | Source tool |", "|---|---|---|",
              *[f"| {i} | {e['claim']} | `{e['tool']}` |" for i, e in enumerate(d["evidence"], 1)], ""]
        L += ["## Self-check (grounding, separation)",
              f"- {ck['grounded']}/{ck['tokens_checked']} numbers and IDs found in tool outputs; "
              f"draft attempts: {s['attempts']}; result: {'PASS' if ck['passed'] else 'FAIL'}"]
        if ck["ungrounded"]:
            L.append(f"- Not found in evidence (verify before use): {', '.join(map(str, ck['ungrounded']))}")
        if ck.get("cross_attribution"):
            L.append(f"- Discusses the unlinked run as explaining the wafer (ignore): {'; '.join(ck['cross_attribution'])}")
    L += ["", "## Tool calls", *[f"- `{c['tool']}({', '.join(f'{k}={v}' for k, v in c['args'].items())})`: "
                                 f"{'ok' if c['ok'] else 'FAILED: ' + c['error']}" for c in s["tool_calls"]]]
    return {"report_md": "\n".join(L)}


def build():
    g = StateGraph(State)
    for name, fn in [("gather", gather), ("assess", assess), ("hypothesize", hypothesize), ("draft", draft),
                     ("self_check", self_check), ("output", output)]:
        g.add_node(name, fn)
    g.add_edge(START, "gather")
    g.add_edge("gather", "assess")
    g.add_conditional_edges("assess", lambda s: "output" if s["route"] == "insufficient" else "hypothesize",
                            {"output": "output", "hypothesize": "hypothesize"})
    g.add_edge("hypothesize", "draft")
    g.add_edge("draft", "self_check")
    g.add_conditional_edges("self_check", after_check, {"draft": "draft", "output": "output"})
    g.add_edge("output", END)
    return g.compile()


GRAPH = build()


def get_drafter(kind: str = None):
    import os
    from copilot.drafters import ClaudeDrafter, GroqDrafter, HFDrafter, OllamaDrafter, TemplateDrafter
    from copilot.drafters import _env_or_dotenv
    kind = kind or os.environ.get("FABSENSE_DRAFTER", "auto")
    if kind == "auto":
        # default: Groq (gpt-oss-120b) - best evaluation score and about 6 s per report; then Claude if its key
        # is set; else the deterministic template, so the copilot always works offline
        kind = ("groq" if _env_or_dotenv("GROQ_API_KEY") else
                "claude" if os.environ.get("ANTHROPIC_API_KEY") else "template")
    if kind == "template":
        return TemplateDrafter()
    if kind == "ollama":
        return OllamaDrafter()
    if kind == "hf":
        return HFDrafter()
    if kind == "groq":
        return GroqDrafter()
    return ClaudeDrafter()


def run(wafer_id: str, run_id: str, user_note: str = None, drafter=None, fail=frozenset()) -> dict:
    s = GRAPH.invoke({"wafer_id": wafer_id, "run_id": run_id, "user_note": user_note, "fail": frozenset(fail),
                      "drafter": drafter or get_drafter()})
    return {"wafer_id": wafer_id, "run_id": run_id, "drafter": getattr(s["drafter"], "label", None),
            "route": s["route"], "facts": s["facts"], "draft": s.get("draft"), "check": s.get("check"),
            "attempts": s.get("attempts", 0), "error": s.get("error"), "report_md": s["report_md"],
            "tool_calls": s["tool_calls"]}


if __name__ == "__main__":
    import sys
    out = run(sys.argv[1], sys.argv[2], " ".join(sys.argv[3:]) or None)
    print(out["report_md"])
    print(json.dumps(out["check"], default=str))
