# 8D draft, D2-D5: wafer W005206 / run R1465

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: openai/gpt-oss-120b via Groq (open-weight, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W005206 exhibits a Scratch defect pattern.

## D3. Containment ideas (interim, for human decision)
- Quarantine wafer W005206 from shipment.
- Hold further processing of the lot containing W005206 until root cause is verified.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Mechanical scratching during wafer handling or transfer caused the defect. | handling | high | Defect class Scratch with 99.04% confidence (get_defect_class).; Defect guide lists handling as a cause family for Scratch (lookup_defect_guide).; All 5 similar wafers are labeled Scratch (get_similar_wafers). |
| 2 | CMP process generated scratches from debris or pad conditioning issues. | CMP | high | Defect class Scratch with 99.04% confidence (get_defect_class).; Defect guide lists CMP as a cause family for Scratch (lookup_defect_guide).; All 5 similar wafers are labeled Scratch (get_similar_wafers). |
| 3 | A localized mechanical event (e.g., tool tip contact) produced a line/arc scratch. | scratch | high | Defect class Scratch with 99.04% confidence (get_defect_class).; Defect guide includes scratch as a cause family (lookup_defect_guide).; All 5 similar wafers are labeled Scratch (get_similar_wafers). |

## D5. Suggested checks
- Review handling equipment logs and operator actions for wafer W005206.
- Inspect CMP pad condition, slurry quality, and debris levels for the lot containing W005206.
- Examine high‑resolution inspection images for line or arc patterns characteristic of scratches.
- Validate the SPC alert on sensor s477 (rule WE3) for run R1465.
- Review top sensor values (s059, s460, s445, s341, s417) for any out‑of‑range readings in run R1465.

## Limitations
- Data does not link run R1465 to wafer W005206; causality cannot be inferred.
- Defect classification relies on a statistical model; although confidence is high, it remains a prediction.
- SPC information is limited to one alert (sensor s477).

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W005206 classified as Scratch with confidence 0.9904. | `get_defect_class` |
| 2 | Five similar wafers (W552135, W649726, W791599, W730241, W793528) all labeled Scratch with cosine similarity ≥0.9831. | `get_similar_wafers` |
| 3 | Defect guide lists cause families handling, CMP, scratch for Scratch defects. | `lookup_defect_guide` |
| 4 | Run R1465 ranked in the top 94.0% of runs by risk (among the least risky). | `get_failure_risk` |
| 5 | Top sensors for run R1465: s059 (-0.5591), s460 (13.5312), s445 (0.3833), s341 (1.5355), s417 (11.4283) – all lower risk direction. | `get_top_sensors` |
| 6 | SPC alert on run R1465: sensor s477, rule WE3, value 3.1062, z -1.5113, phase II, role top. | `get_spc_alerts` |
| 7 | Assess indicates wafer_ok true, run_ok true, low_confidence false, similar_n 5, risk_top_pct 94.0, flagged_for_review false, n_spc_alerts 1. | `assess` |

## Self-check (grounding, separation)
- 52/52 numbers and IDs found in tool outputs; draft attempts: 2; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W005206)`: ok
- `get_similar_wafers(wafer_id=W005206)`: ok
- `get_failure_risk(run_id=R1465)`: ok
- `get_top_sensors(run_id=R1465)`: ok
- `get_spc_alerts(run_id=R1465)`: ok
- `lookup_defect_guide(defect_class=Scratch)`: ok