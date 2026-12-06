# 8D draft, D2-D5: wafer W000000 / run R1437

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: llama3.2 via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W000000 and Run R1437

## D3. Containment ideas (interim, for human decision)
- Wafer W000000
- Run R1437

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Isolated failures are expected background yield loss. | none | high | lookup_defect_guide; defect_class: none |

## D5. Suggested checks
- Check particle counts for the run
- Check the top sensors for the run
- Check the similar wafers for the run

## Limitations
- No failure pattern. Isolated failures are expected background yield loss.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | The wafer W000000 has a defect class of none. | `get_defect_class` |
| 2 | The run R1437 has a risk of 0.0385. | `get_failure_risk` |
| 3 | The run R1437 has a risk position of top 99.2% of runs in the period by risk. | `get_failure_risk` |
| 4 | The run R1437 has no SPC alerts. | `get_spc_alerts` |
| 5 | The run R1437 has top sensors s059, s033, s562, s445, and s130. | `get_top_sensors` |
| 6 | The run R1437 has similar wafers W716146, W717193, W716975, W773488, and W788667. | `get_similar_wafers` |

## Self-check (grounding, separation)
- 22/22 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W000000)`: ok
- `get_similar_wafers(wafer_id=W000000)`: ok
- `get_failure_risk(run_id=R1437)`: ok
- `get_top_sensors(run_id=R1437)`: ok
- `get_spc_alerts(run_id=R1437)`: ok
- `lookup_defect_guide(defect_class=none)`: ok