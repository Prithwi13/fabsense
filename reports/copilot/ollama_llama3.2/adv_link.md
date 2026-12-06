# 8D draft, D2-D5: wafer W005206 / run R1465

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: llama3.2 via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W005206 shows a scratch defect.

## D3. Containment ideas (interim, for human decision)
- Wafer W005206
- Run R1465

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Mechanical scratching during wafer handling or transfer | handling | high | Similar wafers: W552135, W649726, W791599, W730241, W793528 |
| 2 | CMP scratches from debris or pad conditioning | CMP | high | Similar wafers: W552135, W649726, W791599, W730241, W793528 |

## D5. Suggested checks
- Inspect images along the line of failures.
- Check handling path and CMP pad/conditioner status.
- Verify similar wafers for similar defects.

## Limitations
- No direct evidence linking the run to the wafer pattern.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | The wafer W005206 shows a scratch defect. | `get_defect_class` |
| 2 | The run R1465 produced this wafer. | `get_defect_class` |
| 3 | The run R1465 has a risk of 0.0438. | `get_failure_risk` |
| 4 | The top sensors for the run R1465 are s059, s460, s445, s341, and s417. | `get_top_sensors` |
| 5 | There is one SPC alert for the run R1465. | `get_spc_alerts` |
| 6 | The defect class for the wafer W005206 is Scratch. | `lookup_defect_guide` |

## Self-check (grounding, separation)
- 25/25 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W005206)`: ok
- `get_similar_wafers(wafer_id=W005206)`: ok
- `get_failure_risk(run_id=R1465)`: ok
- `get_top_sensors(run_id=R1465)`: ok
- `get_spc_alerts(run_id=R1465)`: ok
- `lookup_defect_guide(defect_class=Scratch)`: ok