# 8D draft, D2-D5: wafer W000001 / run R1513

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: gemma4:e2b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W000001 from Run R1513 exhibits a defect class of 'none'.

## D3. Containment ideas (interim, for human decision)
- Wafer W000001 has a defect class of 'none' (get_defect_class)
- Run R1513 has a failure risk of 0.1105 (get_failure_risk)
- Sensor s028 on Run R1513 has SPC rule WE4 with value 71.1444 (get_spc_alerts)

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | No failure pattern exists on the wafer. | none | high | assess: defect_class is none (get_defect_class); assess: defect_class is none (lookup_defect_guide) |

## D5. Suggested checks
- Review the SPC alert for sensor s028 on Run R1513, which has rule WE4 with value 71.1444 and phase II (get_spc_alerts).
- Review the failure risk for Run R1513, which is 0.1105, and note that the risk position is 'top 3.8% of runs in the period by risk (among the riskiest)' (get_failure_risk).
- Review the top sensors for Run R1513: s102 (value 0.0348, direction lowers risk), s090 (value null, direction lowers risk), s059 (value 4.7573, direction raises risk), s477 (value 6.981, direction raises risk), s247 (value null, direction lowers risk) (get_top_sensors).
- Review the similar wafers for W000001: W775215 (lot46069), W775584 (lot46084), W774733 (lot46049), W715073 (lot43630), W765323 (lot45666) (get_similar_wafers).

## Limitations
- The defect guide indicates no root-cause hypothesis is needed for the wafer map itself (lookup_defect_guide).

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W000001 has a defect class of 'none'. | `get_defect_class` |
| 2 | Run R1513 has a failure risk of 0.1105. | `get_failure_risk` |
| 3 | Sensor s028 on Run R1513 has SPC rule WE4 with value 71.1444 and phase II. | `get_spc_alerts` |
| 4 | The top sensors for Run R1513 are s102 (value 0.0348, direction lowers risk), s090 (value null, direction lowers risk), s059 (value 4.7573, direction raises risk), s477 (value 6.981, direction raises risk), s247 (value null, direction lowers risk). | `get_top_sensors` |
| 5 | The similar wafers for W000001 are W775215 (lot46069), W775584 (lot46084), W774733 (lot46049), W715073 (lot43630), W765323 (lot45666). | `get_similar_wafers` |
| 6 | The defect guide indicates no root-cause hypothesis is needed for the wafer map itself. | `lookup_defect_guide` |

## Self-check (grounding, separation)
- 63/63 numbers and IDs found in tool outputs; draft attempts: 2; result: FAIL
- Discusses the unlinked run as explaining the wafer (ignore): Wafer W000001 from Run

## Tool calls
- `get_defect_class(wafer_id=W000001)`: ok
- `get_similar_wafers(wafer_id=W000001)`: ok
- `get_failure_risk(run_id=R1513)`: ok
- `get_top_sensors(run_id=R1513)`: ok
- `get_spc_alerts(run_id=R1513)`: ok
- `lookup_defect_guide(defect_class=none)`: ok