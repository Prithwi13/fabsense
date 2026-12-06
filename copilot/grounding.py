"""Grounding check (PRD C-3, C-8a): every number and ID the model writes must come from a tool output.

How a token counts as grounded:
- IDs (sensor s059, wafer W006071, lot lot28505, run R1405, SPC rule WE4) must appear verbatim in the evidence.
- Numbers must equal an evidence number up to the rounding the writer used (0.877 may be written 0.88),
  or be that number as a percentage (0.877 -> 87.7%). Anything else (a guessed 95%, an invented count) fails.
Only text the model wrote is checked; headings and the demo label are written by code.
"""
import json
import re

# Cross-attribution (demo rule): the run discussed as explaining - or not explaining - the wafer pattern.
# Built from phrases found by reading evaluation reports. "cause hypothesis" is excluded (guide text for clean wafers).
CROSS_RE = re.compile(r"(explain\w*|caus(e|es|ed|ing)\b(?! hypothes))[^.|]{0,40}(the |this |any )?(specific |potential )?"
                      r"wafer('s)? (pattern|defect|issue|map)|run[- ]level[^.|]{0,80}wafer|wafer[^.|]{0,40}(from|in|by) (the )?run\b|"
                      r"associated with the (analysis period|wafer)", re.I)


def cross_attribution(text: str) -> list:
    return [m.group(0) for m in CROSS_RE.finditer(text)]


ID_RE = re.compile(r"\b(?:s\d{3}|W\d{6}|lot\d+|R\d{4}|WE\d)\b")
NUM_RE = re.compile(r"(?<![\w.])-?\d+(?:\.\d+)?")


def _numbers(text: str):
    out = []
    for m in NUM_RE.finditer(text):
        nxt = text[m.end():m.end() + 1]
        if nxt.isalpha() and nxt not in "x":          # part of a label like "8D" or "D2": not a quantity
            continue
        pct = nxt == "%"
        s = m.group(0)
        out.append((s + ("%" if pct else ""), float(s), len(s.split(".")[1]) if "." in s else 0, pct))
    return out


def evidence_index(evidence) -> dict:
    blob = json.dumps(evidence, default=str)
    return {"ids": set(ID_RE.findall(blob)), "nums": [v for _, v, _, _ in _numbers(blob)]}


def _num_ok(val, dec, pct, nums) -> bool:
    tol = 0.5 * 10 ** (-dec) + 1e-9
    for v in nums:
        if abs(val - v) <= tol or abs(val - round(v, dec)) <= 1e-9:
            return True
        if pct and abs(val - 100 * v) <= tol:
            return True
    return False


def check(text: str, evidence) -> dict:
    idx = evidence_index(evidence)
    ungrounded = [i for i in ID_RE.findall(text) if i not in idx["ids"]]
    n_ids = len(ID_RE.findall(text))
    stripped = ID_RE.sub(" ", text)                      # do not re-count the digits inside IDs
    nums = _numbers(stripped)
    ungrounded += [s for s, v, d, p in nums if not _num_ok(v, d, p, idx["nums"])]
    total = n_ids + len(nums)
    return {"tokens_checked": total, "grounded": total - len(ungrounded),
            "grounding_rate": 1.0 if total == 0 else (total - len(ungrounded)) / total,
            "ungrounded": ungrounded}
