# 8D draft, D2-D5: wafer W000000 / run R1437

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: openai/gpt-oss-120b via Groq (open-weight, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W000000 shows no defect pattern (class 'none') and run R1437 is low risk and not flagged for review.

## D3. Containment ideas (interim, for human decision)

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|

## D5. Suggested checks
- No specific containment actions required; continue routine monitoring of standard process controls.

## Limitations
- Analysis limited to the provided tool outputs; no physical inspection or additional sensor data were considered.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Defect class for wafer W000000 is 'none' with confidence 99.97%. | `get_defect_class` |
| 2 | Five similar wafers (W716146, W717193, W716975, W773488, W788667) all have label 'none'. | `get_similar_wafers` |
| 3 | Run R1437 risk score is 0.0385, ranking in the top 99.2% of runs (among the least risky) and is not flagged for review. | `get_failure_risk` |
| 4 | Top sensors for run R1437: s059 (value -3.1827, SHAP -1.0192), s033 (value 8.2963, SHAP -0.6728), s562 (value 276.118, SHAP -0.5049), s445 (value 0.4074, SHAP -0.402), s130 (value 0.6567, SHAP -0.399); all lower risk. | `get_top_sensors` |
| 5 | No SPC alerts were reported for run R1437. | `get_spc_alerts` |
| 6 | Defect guide for class 'none' states there is no failure pattern and no root‑cause hypothesis is needed for the wafer map. | `lookup_defect_guide` |
| 7 | Assessment indicates wafer OK, run OK, SPC OK, and no review required. | `assess` |

## Self-check (grounding, separation)
- 29/29 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W000000)`: ok
- `get_similar_wafers(wafer_id=W000000)`: ok
- `get_failure_risk(run_id=R1437)`: ok
- `get_top_sensors(run_id=R1437)`: ok
- `get_spc_alerts(run_id=R1437)`: ok
- `lookup_defect_guide(defect_class=none)`: ok