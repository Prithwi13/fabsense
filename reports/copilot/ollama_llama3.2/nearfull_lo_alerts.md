# 8D draft, D2-D5: wafer W247675 / run R1439

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: llama3.2 via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W247675 and Run R1439

## D3. Containment ideas (interim, for human decision)
- Wafer W247675
- Run R1439

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|

## D5. Suggested checks
- Check process history of the wafer for skipped or repeated steps
- Re-test the wafer to rule out a probe-card or tester issue
- Check the recipe and process steps for any errors or inconsistencies
- Verify that the tool excursion was properly reported and addressed
- Check the sensor values and shap for any unusual or inconsistent readings

## Limitations

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | The wafer W247675 has a defect class of Near-full with a confidence of 0.9838. | `get_defect_class` |
| 2 | The run R1439 has a risk of 0.0414 and is in the top 97.5% of runs by risk. | `get_failure_risk` |
| 3 | The top sensors for the run R1439 are s059, s033, s130, s445, and s488. | `get_top_sensors` |
| 4 | There is one SPC alert for the run R1439 with sensor s477 and rule WE4. | `get_spc_alerts` |
| 5 | The defect guide indicates that the defect class Near-full is associated with gross failure, excursion, and misprocessing. | `lookup_defect_guide` |

## Self-check (grounding, separation)
- 18/18 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W247675)`: ok
- `get_similar_wafers(wafer_id=W247675)`: ok
- `get_failure_risk(run_id=R1439)`: ok
- `get_top_sensors(run_id=R1439)`: ok
- `get_spc_alerts(run_id=R1439)`: ok
- `lookup_defect_guide(defect_class=Near-full)`: ok