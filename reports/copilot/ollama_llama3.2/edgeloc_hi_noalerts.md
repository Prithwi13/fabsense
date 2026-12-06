# 8D draft, D2-D5: wafer W001463 / run R1344

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: llama3.2 via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W001463 shows Edge-Loc defect class with confidence 0.9913. Run R1344 is flagged for review with risk 0.1392. The run's top sensors are s000, s460, and s163, which raise and raise risk, respectively. The defect guide indicates the defect class is associated with the following cause families: handling, edge bead, clamp, and etch. The run has no SPC alerts. The similar wafers show 5 wafers with the same Edge-Loc defect class. The run is in the top 0.4% of runs in the period by risk. The run's position is top 0.4% of runs in the period by risk (among the riskiest).

## D3. Containment ideas (interim, for human decision)
- run R1344 is flagged for review with risk 0.1392

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Handling issue: localized edge contact (handling, clamp or chuck contact point) | handling | low | defect guide: handling |
| 2 | Edge bead issue: edge-bead removal issue on one side | edge bead | low | defect guide: edge bead |
| 3 | Clamp issue: clamp contact point issue | clamp | low | defect guide: clamp |
| 4 | Etch issue: local edge etch or deposition non-uniformity | etch | low | defect guide: etch |

## D5. Suggested checks
- Check whether the failing region sits at the same angle (notch-relative) on other wafers

## Limitations
- No SPC alerts

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W001463 shows Edge-Loc defect class with confidence 0.9913 | `get_defect_class` |
| 2 | Run R1344 is flagged for review with risk 0.1392 | `get_failure_risk` |
| 3 | The run's top sensors are s000, s460, and s163, which raise and raise risk, respectively | `get_top_sensors` |
| 4 | The defect guide indicates the defect class is associated with the following cause families: handling, edge bead, clamp, and etch | `lookup_defect_guide` |
| 5 | The run has no SPC alerts | `get_spc_alerts` |
| 6 | The similar wafers show 5 wafers with the same Edge-Loc defect class | `get_similar_wafers` |
| 7 | The run is in the top 0.4% of runs in the period by risk | `get_failure_risk` |
| 8 | The run's position is top 0.4% of runs in the period by risk (among the riskiest) | `get_failure_risk` |

## Self-check (grounding, separation)
- 22/22 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W001463)`: ok
- `get_similar_wafers(wafer_id=W001463)`: ok
- `get_failure_risk(run_id=R1344)`: ok
- `get_top_sensors(run_id=R1344)`: ok
- `get_spc_alerts(run_id=R1344)`: ok
- `lookup_defect_guide(defect_class=Edge-Loc)`: ok