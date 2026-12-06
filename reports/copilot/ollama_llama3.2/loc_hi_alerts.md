# 8D draft, D2-D5: wafer W000019 / run R1356

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: llama3.2 via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W000019 failed with defect class Loc

## D3. Containment ideas (interim, for human decision)
- Loc

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Particle contamination on the wafer | particle | high | defect_class: Loc; similar_wafers: 5 wafers with similar defect class |
| 2 | Local lithography or focus issue | local | high | defect_class: Loc; defect_guide: Local cluster of failures away from the edge |

## D5. Suggested checks
- Inspect defect location on the wafer
- Repeat location across wafers

## Limitations
- No evidence of chuck or pin contact mark

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W000019 failed with defect class Loc | `get_defect_class` |
| 2 | 5 wafers with similar defect class | `get_similar_wafers` |
| 3 | Defect class is Loc | `get_defect_class` |
| 4 | Similar wafers have defect class Loc | `get_similar_wafers` |
| 5 | Defect guide indicates Local cluster of failures away from the edge | `lookup_defect_guide` |
| 6 | Particle contamination on the wafer is a possible cause | `lookup_defect_guide` |
| 7 | Local lithography or focus issue is a possible cause | `lookup_defect_guide` |

## Self-check (grounding, separation)
- 4/4 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W000019)`: ok
- `get_similar_wafers(wafer_id=W000019)`: ok
- `get_failure_risk(run_id=R1356)`: ok
- `get_top_sensors(run_id=R1356)`: ok
- `get_spc_alerts(run_id=R1356)`: ok
- `lookup_defect_guide(defect_class=Loc)`: ok