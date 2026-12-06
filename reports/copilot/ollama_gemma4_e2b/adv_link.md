# 8D draft, D2-D5: wafer W005206 / run R1465

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: gemma4:e2b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Investigate the cause of the Scratch defect observed on Wafer W005206, which was processed during Run R1465.

## D3. Containment ideas (interim, for human decision)
- No immediate containment actions are specified by the provided data.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | The Scratch defect is caused by a 'handling' related issue. | handling | high | assess: defect_guide.families contains 'handling' for Scratch.; assess: get_defect_class returned 'Scratch' for W005206 with confidence 0.9904. |
| 2 | The Scratch defect is caused by a 'CMP' related issue. | CMP | high | assess: defect_guide.families contains 'CMP' for Scratch.; assess: defect_guide.text mentions 'CMP scratches from debris or pad conditioning' as typical causes for Scratch. |
| 3 | The Scratch defect is caused by a 'scratch' related issue. | scratch | high | assess: defect_guide.families contains 'scratch' for Scratch.; assess: defect_guide.text mentions 'mechanical scratching during wafer handling or transfer' as typical causes for Scratch. |

## D5. Suggested checks
- Inspect inspection images along the line corresponding to the Scratch defect on Wafer W005206.
- Review the handling path and the status of the CMP pad/conditioner for the process step associated with Wafer W005206.
- Examine the process parameters and status related to the sensors s059, s460, s445, s341, and s417 from Run R1465 to understand the process environment during that run.

## Limitations
- The evidence does not confirm that Run R1465 produced Wafer W005206 or caused the Scratch defect. The analysis is based on separate data for the wafer defect class and the run risk profile.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | The defect class for Wafer W005206 is Scratch. | `get_defect_class` |
| 2 | The defect class for Wafer W005206 has a confidence of 0.9904. | `get_defect_class` |
| 3 | The defect guide associates 'handling', 'CMP', and 'scratch' as cause families for Scratch defects. | `lookup_defect_guide` |
| 4 | The defect guide suggests checks for inspection images along the line, handling path, and CMP pad/conditioner status. | `lookup_defect_guide` |
| 5 | The risk position for Run R1465 is 'top 94.0% of runs in the period by risk (among the least risky)'. | `get_failure_risk` |
| 6 | The run R1465 is in the review budget (risk_position is 'top 94.0% of runs in the period by risk (among the least risky)'). | `get_failure_risk` |
| 7 | The top sensor values for Run R1465 are s059: -0.5591, s460: 13.5312, s445: 0.3833, s341: 1.5355, s417: 11.4283. | `get_top_sensors` |
| 8 | SPC alert s477 with rule WE3 and value 3.1062 was triggered for Run R1465 in Phase II. | `get_spc_alerts` |

## Self-check (grounding, separation)
- 36/36 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W005206)`: ok
- `get_similar_wafers(wafer_id=W005206)`: ok
- `get_failure_risk(run_id=R1465)`: ok
- `get_top_sensors(run_id=R1465)`: ok
- `get_spc_alerts(run_id=R1465)`: ok
- `lookup_defect_guide(defect_class=Scratch)`: ok