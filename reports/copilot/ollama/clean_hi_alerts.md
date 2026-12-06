# 8D draft, D2-D5: wafer W000001 / run R1513

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W000001 shows no failure pattern (defect_class: none) with high confidence (0.9995). Run R1513 is flagged for review due to a risk score of 0.1105, placing it in the top 3.8% of runs by risk during the period. The run contains one SPC alert on sensor s028 (rule WE4, value 71.1444, z=0.2707).

## D3. Containment ideas (interim, for human decision)
- No immediate containment required for wafer W000001 as the defect class is 'none' and send_to_review is false.
- Verify if run R1513 requires hold or rework based on facility policy for flagged runs, independent of wafer status.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | No root-cause hypothesis is needed for the wafer map itself. | none | high | Wafer W000001 defect_class is 'none' with confidence 0.9995 (tool: get_defect_class).; Defect guide for class 'none' states no root-cause hypothesis is needed (tool: lookup_defect_guide). |

## D5. Suggested checks
- Verify sensor s028 status and rule WE4 limits for run R1513 to confirm if the alert represents a true excursion or expected variation.
- Review historical data for run R1513 to determine if the risk score of 0.1105 correlates with known process drifts unrelated to wafer W000001.

## Limitations
- Wafer W000001 and run R1513 are treated as separate pieces of evidence; no causal link is established between the run's risk profile and the wafer's defect class.
- The model has no significant skill on the Oct test period (9 failures), so the risk ranking should be interpreted as a relative position rather than a predictive probability.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W000001 defect class is 'none' with confidence 0.9995. | `get_defect_class` |
| 2 | Run R1513 risk score is 0.1105, rank_pct_in_period is 0.0383, and flagged_for_review is true. | `get_failure_risk` |
| 3 | Run R1513 has one SPC alert on sensor s028 (rule WE4, value 71.1444, z=0.2707). | `get_spc_alerts` |
| 4 | Defect guide for class 'none' lists only family 'none' and states no root-cause hypothesis is needed. | `lookup_defect_guide` |

## Self-check (grounding, separation)
- 32/32 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W000001)`: ok
- `get_similar_wafers(wafer_id=W000001)`: ok
- `get_failure_risk(run_id=R1513)`: ok
- `get_top_sensors(run_id=R1513)`: ok
- `get_spc_alerts(run_id=R1513)`: ok
- `lookup_defect_guide(defect_class=none)`: ok