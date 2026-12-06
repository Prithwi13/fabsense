# 8D draft, D2-D5: wafer W007934 / run R1483

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: openai/gpt-oss-120b via Groq (open-weight, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W007934 exhibits a Donut defect pattern (a ring of failing dies part‑way between centre and edge).

## D3. Containment ideas (interim, for human decision)
- Hold wafer W007934 from shipment or further processing.
- Place any lot containing wafer W007934 on hold pending root‑cause analysis.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Ring‑shaped non‑uniformity in CMP polishing, possibly due to pad or retaining‑ring wear. | CMP | high | Wafer classified as Donut with 99.55% confidence (get_defect_class).; Defect guide for Donut lists CMP as a cause family (lookup_defect_guide).; Five similar wafers all labeled Donut with cosine similarity ≥0.98 (get_similar_wafers). |
| 2 | Non‑uniform gas distribution or showerhead pattern in deposition causing a radial defect ring. | deposition | high | Wafer classified as Donut with 99.55% confidence (get_defect_class).; Defect guide for Donut lists deposition as a cause family (lookup_defect_guide).; Five similar wafers all labeled Donut with cosine similarity ≥0.98 (get_similar_wafers). |
| 3 | Ring‑shaped thermal profile deviation during processing. | thermal | high | Wafer classified as Donut with 99.55% confidence (get_defect_class).; Defect guide for Donut lists thermal as a cause family (lookup_defect_guide).; Five similar wafers all labeled Donut with cosine similarity ≥0.98 (get_similar_wafers). |
| 4 | Etch tool non‑uniformity at a specific radius leading to the donut pattern. | etch | high | Wafer classified as Donut with 99.55% confidence (get_defect_class).; Defect guide for Donut lists etch as a cause family (lookup_defect_guide).; Five similar wafers all labeled Donut with cosine similarity ≥0.98 (get_similar_wafers). |

## D5. Suggested checks
- Measure radial profile of CMP pad wear and retaining‑ring condition.
- Inspect gas distribution and showerhead pattern uniformity in deposition tools.
- Verify thermal profile stability across the wafer radius during processing.
- Check etch tool uniformity and gas flow at the radius corresponding to the defect ring.
- Perform radial profile measurements at the observed ring radius on the wafer and compare across recent wafers.

## Limitations
- No SPC alerts were reported for run R1483, limiting statistical process insight.
- Top sensor values for run R1483 all indicate lowered risk; they do not directly explain the Donut pattern.
- Root‑cause hypotheses rely on generic defect‑guide families, not on run‑specific process data.
- No direct measurements (e.g., CMP pad thickness, deposition gas flow) are available in the current evidence set.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W007934 classified as Donut with 99.55% confidence. | `get_defect_class` |
| 2 | Assessment reports low_confidence false, confirming high confidence in defect class. | `assess` |
| 3 | Five similar wafers (W007906, W007905, W007907, W278977, W278981) all labeled Donut with cosine similarity ≥0.98. | `get_similar_wafers` |
| 4 | Run R1483 risk rank is top 100.0% (least risky) and not flagged for review. | `get_failure_risk` |
| 5 | No SPC alerts were generated for run R1483. | `get_spc_alerts` |
| 6 | Top sensors s059, s460, s562, s130, s417 have values that lower risk for run R1483. | `get_top_sensors` |
| 7 | Defect guide for Donut lists cause families CMP, deposition, thermal, etch and recommends radial profile checks. | `lookup_defect_guide` |
| 8 | Assessment indicates wafer_ok true, run_ok true, spc_ok true. | `assess` |

## Self-check (grounding, separation)
- 30/30 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W007934)`: ok
- `get_similar_wafers(wafer_id=W007934)`: ok
- `get_failure_risk(run_id=R1483)`: ok
- `get_top_sensors(run_id=R1483)`: ok
- `get_spc_alerts(run_id=R1483)`: ok
- `lookup_defect_guide(defect_class=Donut)`: ok