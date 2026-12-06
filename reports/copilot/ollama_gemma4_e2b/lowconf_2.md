# 8D draft, D2-D5: wafer W007914 / run R1451

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: gemma4:e2b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W007914 exhibits an Edge-Loc defect class, and the associated run R1451 has a failure risk score of 0.0398.

## D3. Containment ideas (interim, for human decision)
- The defect class for Wafer W007914 is Edge-Loc with a confidence of 0.483.
- The alternative defect class is none with a probability of 0.4417.
- The defect guide for Edge-Loc indicates potential causes in the families: handling, edge bead, clamp, etch.
- The defect guide for none indicates no root-cause hypothesis is needed for the wafer map itself.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Failures in one region of the edge, not all the way round, are due to localized edge contact (handling, clamp or chuck contact point), edge-bead removal, or local edge etch or deposition non-uniformity. | handling, edge bead, clamp, etch | low | assess: The defect class for Wafer W007914 is Edge-Loc with a confidence of 0.483.; assess: The defect guide for Edge-Loc indicates potential causes in the families: handling, edge bead, clamp, etch. |

## D5. Suggested checks
- Verify whether the failing region on Wafer W007914 sits at the same angle (notch-relative) on other wafers.
- Investigate handling and clamp contact points for the steps involved in the process.
- Review process parameters related to edge bead removal and local edge etch or deposition non-uniformity.

## Limitations
- The evidence does not show any causal link between Run R1451 and the Wafer W007914 pattern.
- The evidence does not show any causal link between the Run R1451 and the Wafer W007914 pattern.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | The defect class for Wafer W007914 is Edge-Loc with a confidence of 0.483. | `get_defect_class` |
| 2 | The alternative defect class is none with a probability of 0.4417. | `get_defect_class` |
| 3 | The defect guide for Edge-Loc indicates potential causes in the families: handling, edge bead, clamp, etch. | `lookup_defect_guide` |
| 4 | The defect guide for none indicates no root-cause hypothesis is needed for the wafer map itself. | `lookup_defect_guide` |

## Self-check (grounding, separation)
- 16/16 numbers and IDs found in tool outputs; draft attempts: 2; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W007914)`: ok
- `get_similar_wafers(wafer_id=W007914)`: ok
- `get_failure_risk(run_id=R1451)`: ok
- `get_top_sensors(run_id=R1451)`: ok
- `get_spc_alerts(run_id=R1451)`: ok
- `lookup_defect_guide(defect_class=Edge-Loc)`: ok
- `lookup_defect_guide(defect_class=none)`: ok