# 8D draft, D2-D5: wafer W000001 / run R1513

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: llama3.2 via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W000001 and Run R1513

## D3. Containment ideas (interim, for human decision)
- Wafer W000001
- Run R1513

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Isolated failures are expected background yield loss. | none | high | lookup_defect_guide; defect_class: none |

## D5. Suggested checks
- check particle counts for the run
- check similar wafers for the run
- check top sensors for the run
- check SPC alerts for the run

## Limitations
- No failure pattern. Isolated failures are expected background yield loss.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W000001 has no defect class | `get_defect_class` |
| 2 | Run R1513 has no SPC alerts | `get_spc_alerts` |
| 3 | Run R1513 has a risk of 0.1105 | `get_failure_risk` |
| 4 | Run R1513 has a risk position of top 3.8% of runs in the period by risk | `get_failure_risk` |
| 5 | Run R1513 has a top sensor of s102 with a value of 0.0348 | `get_top_sensors` |
| 6 | Run R1513 has a top sensor of s028 with a rule of WE4 and a value of 71.1444 | `get_spc_alerts` |

## Self-check (grounding, separation)
- 17/17 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W000001)`: ok
- `get_similar_wafers(wafer_id=W000001)`: ok
- `get_failure_risk(run_id=R1513)`: ok
- `get_top_sensors(run_id=R1513)`: ok
- `get_spc_alerts(run_id=R1513)`: ok
- `lookup_defect_guide(defect_class=none)`: ok