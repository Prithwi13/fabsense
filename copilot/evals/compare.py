"""One table comparing every drafter/model the 18-case evaluation was run on.

    python -m copilot.evals.compare      # reads tables/copilot_eval_<tag>.json, writes tables/copilot_eval_comparison.csv

Each cell is "passed/cases" for a metric (n.a. cases excluded, as in run_evals). Earlier prompt iterations of the
Ollama 9B run (*_v1, _v2, _v3) are history, not models, and are left out.
"""
import json
import re
import pandas as pd
from config import TAB

METRICS = ["grounding", "complete", "cause_family", "hedged", "safe", "keeps_separate", "discloses_gap"]
WHERE = {"ollama": "local (this Mac)", "groq": "hosted (Groq free tier)", "hf": "hosted (Hugging Face)",
         "claude": "hosted (Anthropic)", "template": "local, no LLM"}


def build() -> pd.DataFrame:
    rows = []
    for f in sorted(TAB.glob("copilot_eval_*.json")):
        tag = f.stem.removeprefix("copilot_eval_")
        if re.search(r"_v\d+$", tag):
            continue
        j = json.loads(f.read_text())
        s = {r["metric"]: r for r in j["summary"]}
        row = {"run": tag, "model": j["drafter"].split(" via ")[0].split(" (")[0],
               "where": WHERE.get(tag.split("_")[0], ""), "wall_minutes": round(j["minutes"], 1)}
        cases = TAB / f"copilot_eval_cases_{tag}.csv"
        sec = pd.read_csv(cases).get("seconds") if cases.exists() else None
        # model time: the sum of per-draft generation times, where the drafter reports them (wall time also
        # counts restarts, rate-limit waits and timed-out calls)
        has = sec is not None and sec.notna().any()
        row["model_minutes"] = round(sec.sum() / 60, 1) if has else None
        # what an engineer waits for one report: the final draft's generation time (a self-check retry adds one more)
        row["sec_per_draft_median"] = round(float(sec.median()), 1) if has else None
        row["sec_per_draft_max"] = round(float(sec.max()), 1) if has else None
        total_p = total_n = 0
        for m in METRICS:
            p, n = int(s[m]["passed"] or 0), int(s[m]["cases"])
            row[m] = f"{p}/{n}"
            total_p, total_n = total_p + p, total_n + n
            row.setdefault("_fails", []).extend([f"{m}: {c}" for c in str(s[m]["failed_cases"] or "").split(", ") if c and c != "nan"])
        row["all_checks"] = f"{total_p}/{total_n}"
        row["pass_rate_all"] = round(total_p / total_n, 3)
        row["failed"] = "; ".join(row.pop("_fails"))
        rows.append(row)
    order = {"ollama": 0, "groq": 1, "hf": 2, "claude": 3, "template": 9}
    df = pd.DataFrame(rows)
    df["_o"] = df.run.map(lambda t: order.get(t.split("_")[0], 5))
    return df.sort_values(["_o", "pass_rate_all"], ascending=[True, False]).drop(columns="_o").reset_index(drop=True)


if __name__ == "__main__":
    df = build()
    df.to_csv(TAB / "copilot_eval_comparison.csv", index=False)
    print(df.drop(columns="failed").to_string(index=False))
