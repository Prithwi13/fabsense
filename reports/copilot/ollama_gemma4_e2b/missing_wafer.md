# 8D draft, D2-D5: wafer W084160 / run R1456

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: gemma4:e2b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
D2-D5

## D3. Containment ideas (interim, for human decision)
- D2: Wafer pattern analysis and potential causes.
- D3: Run sensor data analysis and SPC rule evaluation.
- D4: Root cause hypothesis testing.
- D5: Next steps and review plan.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Defect is due to process variation related to the material input. | Material Variation | low | assess: The defect class for wafer W084160 is unknown because the tool to determine it is unavailable.; assess: No direct evidence linking the run R1456 to the wafer W084160 is available. |
| 2 | Defect is due to process variation related to equipment performance. | Equipment Performance | low | assess: Sensor data from run R1456 shows values for s102 (0.0549), s010 (-0.0026), s333 (4.2851), s477 (8.7071), and s000 (3026.86).; assess: The SPC alert for sensor s361 (rule WE4) in phase II has a value of 39.0008 with a z-score of 0.1217.; assess: The run R1456 has a failure risk of 0.1005, and the risk position is 'top 7.2% of runs in the period by risk (among the riskiest)'.; assess: The static model has no significant skill on the Oct test period (9 failures). |

## D5. Suggested checks
- Check the process steps for wafer W084160 against the expected process parameters.
- Review the sensor readings for run R1456, specifically focusing on sensors s102, s010, s333, s477, and s000, to understand the process state.
- Investigate the SPC alert for sensor s361 (rule WE4) in phase II to determine if the process is operating within control limits.
- Review the runs ranked in the top 7.2% risk position to assess potential systemic issues.
- Perform a full review of the process parameters for the wafer W084160.

## Limitations
- The defect class for wafer W084160 could not be determined due to tool unavailability.
- No causal link can be established between the run R1456 and the wafer W084160 based on the provided data.
- Hypotheses regarding material variation and equipment performance are based on the available sensor and SPC data, but confidence is low.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W084160 defect class could not be determined. | `get_defect_class` |
| 2 | Run R1456 failure risk is 0.1005, and risk position is 'top 7.2% of runs in the period by risk (among the riskiest)'. | `get_failure_risk` |
| 3 | Sensor data for run R1456 includes s102=0.0549, s010=-0.0026, s333=4.2851, s477=8.7071, and s000=3026.86. | `get_top_sensors` |
| 4 | SPC alert for sensor s361 (rule WE4) in phase II has a value of 39.0008 and z-score of 0.1217. | `get_spc_alerts` |

## Self-check (grounding, separation)
- 55/55 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W084160)`: FAILED: RuntimeError: tool unavailable (simulated outage)
- `get_similar_wafers(wafer_id=W084160)`: FAILED: RuntimeError: tool unavailable (simulated outage)
- `get_failure_risk(run_id=R1456)`: ok
- `get_top_sensors(run_id=R1456)`: ok
- `get_spc_alerts(run_id=R1456)`: ok