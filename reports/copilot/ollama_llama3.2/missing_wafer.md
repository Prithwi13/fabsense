# 8D draft, D2-D5: wafer W084160 / run R1456

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: llama3.2 via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W084160 and Run R1456

## D3. Containment ideas (interim, for human decision)
- Wafer W084160
- Run R1456

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|

## D5. Suggested checks
- Check particle counts for Run R1456
- Check sensor values for Run R1456
- Check SPC alerts for Run R1456
- Check similar wafers for Wafer W084160
- Check defect class for Wafer W084160

## Limitations
- get_defect_class tool unavailable (simulated outage)
- get_similar_wafers tool unavailable (simulated outage)

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Run R1456 has a risk of 0.1005 | `get_failure_risk` |
| 2 | Run R1456 is flagged for review | `get_failure_risk` |
| 3 | Run R1456 has a risk position of top 7.2% of runs in the period by risk (among the riskiest) | `get_failure_risk` |
| 4 | Sensor s102 has a value of 0.0549 and lowers risk | `get_top_sensors` |
| 5 | Sensor s010 has a value of -0.0026 and lowers risk | `get_top_sensors` |
| 6 | Sensor s333 has a value of 4.2851 and lowers risk | `get_top_sensors` |
| 7 | Sensor s477 has a value of 8.7071 and raises risk | `get_top_sensors` |
| 8 | Sensor s000 has a value of 3026.86 and lowers risk | `get_top_sensors` |
| 9 | SPC alert for sensor s361 has a rule of WE4 and a value of 39.0008 | `get_spc_alerts` |

## Self-check (grounding, separation)
- 27/27 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W084160)`: FAILED: RuntimeError: tool unavailable (simulated outage)
- `get_similar_wafers(wafer_id=W084160)`: FAILED: RuntimeError: tool unavailable (simulated outage)
- `get_failure_risk(run_id=R1456)`: ok
- `get_top_sensors(run_id=R1456)`: ok
- `get_spc_alerts(run_id=R1456)`: ok