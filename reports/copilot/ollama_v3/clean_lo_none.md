# 8D draft, D2-D5: wafer W000000 / run R1437

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W000000 shows no failure pattern (defect_class: none) with high confidence (0.9997). Run R1437 is ranked in the top 99.2% of runs by risk (among the least risky), has zero SPC alerts, and all top sensors indicate values that lower risk. The defect guide for class 'none' states no root-cause hypothesis is needed as isolated failures are expected background yield loss.

## D3. Containment ideas (interim, for human decision)

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | No specific root cause exists; observed outcomes represent normal process variation or background yield loss. | none | high | Wafer W000000 classified as 'none' with probability 0.9997 (tool: get_defect_class).; Defect guide for class 'none' explicitly states no root-cause hypothesis is needed (tool: lookup_defect_guide).; Run R1437 shows zero SPC alerts and all top sensors (s059, s033, s562, s445, s130) have values that lower risk (tool: get_top_sensors, get_spc_alerts).; Wafer W000000 is similar to 5 other wafers all labeled 'none' with cosine similarity > 0.9991 (tool: get_similar_wafers). |

## D5. Suggested checks
- Verify wafer W000000 map visually to confirm absence of systematic patterns or clusters.
- Confirm run R1437 sensor logs for s059, s033, s562, s445, and s130 remain within control limits over time.
- Review historical yield data for lot43674, lot43715, lot43707, lot45998, and lot46616 to ensure 'none' classification is consistent across similar wafers.

## Limitations
- No evidence of a failure pattern exists; therefore, no sensor deviations or defect families can be linked to the wafer.
- Run R1437 is not flagged for review (risk < cutoff) and is among the least risky runs in the period.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W000000 defect class is 'none' with confidence 0.9997. | `get_defect_class` |
| 2 | Run R1437 risk score is 0.0385, rank_pct_in_period is 0.9915, and it is not flagged for review. | `get_failure_risk` |
| 3 | Run R1437 has zero SPC alerts. | `get_spc_alerts` |
| 4 | Top sensors for run R1437 (s059, s033, s562, s445, s130) all have values that lower risk. | `get_top_sensors` |
| 5 | Defect guide for class 'none' lists only family 'none' and states no root-cause hypothesis is needed. | `lookup_defect_guide` |
| 6 | Wafer W000000 has 5 similar wafers, all labeled 'none', with cosine similarity > 0.9991. | `get_similar_wafers` |

## Self-check (grounding)
- 43/43 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W000000)`: ok
- `get_similar_wafers(wafer_id=W000000)`: ok
- `get_failure_risk(run_id=R1437)`: ok
- `get_top_sensors(run_id=R1437)`: ok
- `get_spc_alerts(run_id=R1437)`: ok
- `lookup_defect_guide(defect_class=none)`: ok