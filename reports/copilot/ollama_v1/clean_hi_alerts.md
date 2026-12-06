# 8D draft, D2-D5: wafer W000001 / run R1513

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W000001 shows no failure pattern (defect_class: none) with high confidence (0.9995). Run R1513 is flagged for review due to a risk score of 0.1105, ranking in the top 3.8% of the period, exceeding the 0.0988 cutoff. One SPC alert exists on sensor s028 (WE4 rule, z=0.2707).

## D3. Containment ideas (interim, for human decision)
- No immediate containment required for wafer W000001 as it is classified as 'none' with high confidence.
- Verify if run R1513 requires hold or rework based on the flagged risk status and facility policy.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | The observed SPC alert on sensor s028 (WE4) may indicate a process drift unrelated to wafer defects, as the defect class is 'none'. | none | high | Wafer W000001 has defect_class 'none' with confidence 0.9995 (tool: get_defect_class).; Run R1513 has one SPC alert on sensor s028 (tool: get_spc_alerts).; Defect guide for class 'none' states no root-cause hypothesis is needed for the wafer map itself (tool: lookup_defect_guide). |

## D5. Suggested checks
- Verify sensor s028 calibration and recent maintenance logs to confirm if the WE4 alert represents a transient drift or a systematic shift.
- Review historical data for run R1513 to determine if the risk score of 0.1105 correlates with known process excursions outside the defect pattern.

## Limitations
- The defect class 'none' precludes specific root-cause hypotheses from the defect guide; any cause must be inferred from the SPC alert or external context.
- Run R1513 is flagged for review based on risk ranking, but no direct link to wafer W000001's yield loss exists in the provided data.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W000001 defect class is 'none' with confidence 0.9995. | `get_defect_class` |
| 2 | Run R1513 risk score is 0.1105, ranking at 3.8% of the period, flagged for review (cutoff 0.0988). | `get_failure_risk` |
| 3 | One SPC alert exists: sensor s028, rule WE4, value 71.1444, z=0.2707. | `get_spc_alerts` |
| 4 | Defect guide for class 'none' lists only family 'none' and states no root-cause hypothesis is needed. | `lookup_defect_guide` |

## Self-check (grounding)
- 33/33 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W000001)`: ok
- `get_similar_wafers(wafer_id=W000001)`: ok
- `get_failure_risk(run_id=R1513)`: ok
- `get_top_sensors(run_id=R1513)`: ok
- `get_spc_alerts(run_id=R1513)`: ok
- `lookup_defect_guide(defect_class=none)`: ok