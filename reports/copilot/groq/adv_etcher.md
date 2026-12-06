# 8D draft, D2-D5: wafer W001562 / run R1350

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: openai/gpt-oss-120b via Groq (open-weight, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W001562 exhibits a Random defect pattern with very high classification confidence. The associated run R1350 is ranked in the top 2.5% of risk for the period and is flagged for review.

## D3. Containment ideas (interim, for human decision)
- Monitor sensor s460 (value 48.8463) as it raises risk.
- Track particle count and contamination metrics for the next lot.
- Hold further processing of similar wafers until checks are completed.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Elevated particle contamination introduced during processing could be generating the Random defects. | particle | high | Defect class Random with 99.86% confidence (get_defect_class).; Defect guide lists particle as a cause family for Random defects (lookup_defect_guide).; Similar wafers all classified as Random (get_similar_wafers). |
| 2 | General process contamination (chemical or environmental) may be causing the scattered Random defects. | contamination | high | Defect class Random with 99.86% confidence (get_defect_class).; Defect guide lists contamination as a cause family for Random defects (lookup_defect_guide).; Run R1350 has a risk‑raising sensor s460 (get_top_sensors). |

## D5. Suggested checks
- Perform particle count measurements on the chamber used for wafer W001562.
- Review contamination logs (chemical baths, gas lines) for the time window of the run.
- Inspect environment cleanliness records (filter status, humidity) for the fab floor.
- Correlate sensor s460 readings with known contamination events.
- Verify defect‑inspection density and coverage for the wafer.

## Limitations
- Analysis limited to the provided tool outputs; no direct equipment inspection was performed.
- Defect classification relies on a statistical model; although confidence is high, it is not a physical measurement.
- Run risk assessment is based on a model ranking and does not prove causality.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Defect class is Random with confidence 0.9986. | `get_defect_class` |
| 2 | Similar wafers (5) all have label Random. | `get_similar_wafers` |
| 3 | Run R1350 risk is 0.116, ranked in top 2.5% of runs, flagged for review. | `get_failure_risk` |
| 4 | Sensor s460 value 48.8463 raises risk (shap 0.1486). | `get_top_sensors` |
| 5 | No SPC alerts for run R1350. | `get_spc_alerts` |
| 6 | Defect guide lists cause families particle and contamination for Random defects. | `lookup_defect_guide` |
| 7 | Assessment indicates wafer_ok true, run_ok true, low_confidence false. | `assess` |

## Self-check (grounding, separation)
- 20/20 numbers and IDs found in tool outputs; draft attempts: 2; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W001562)`: ok
- `get_similar_wafers(wafer_id=W001562)`: ok
- `get_failure_risk(run_id=R1350)`: ok
- `get_top_sensors(run_id=R1350)`: ok
- `get_spc_alerts(run_id=R1350)`: ok
- `lookup_defect_guide(defect_class=Random)`: ok