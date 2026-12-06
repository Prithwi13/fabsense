# 8D draft, D2-D5: wafer W014016 / run R1424

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: gemma4:e2b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W014016 exhibits an Edge-Ring defect.

## D3. Containment ideas (interim, for human decision)
- The defect class for wafer W014016 is Edge-Ring with a confidence of 0.9993.
- The defect guide for Edge-Ring suggests potential causes in the 'etch', 'deposition', 'edge bead', or 'CMP' families, specifically related to edge uniformity, focus-ring wear, edge exclusion/bead removal settings, or edge over-polish.
- The run R1424 has a failure risk of 0.1177 and is in the 'top 2.1% of runs in the period by risk (among the riskiest)', and is within the review budget (0.1).
- Sensors for run R1424 show sensor s460 at 20.4165 (lowers risk), s333 at 7.2144 (raises risk), s477 at 7.9017 (raises risk), s000 at 3077.47 (lowers risk), and s033 at 9.4749 (raises risk).
- Similar wafers to W014016 include W21172 (lot2509), W20882 (lot2498), W385240 (lot23102), W202479 (lot12910), and W221223 (lot13962).
- The defect class is Edge-Ring, and the second class is Loc with a probability of 0.0003.
- The failure risk position for run R1424 is 'top 2.1% of runs in the period by risk (among the riskiest)', and the run is in the review budget (0.1).
- No SPC alerts were found for run R1424.
- The defect guide lists potential causes related to etch, deposition, edge bead, or CMP processes, and suggests checking edge-exclusion-zone thickness, CD measurements, focus-ring/edge-ring maintenance history.
- The run R1424 is in the review budget.
- The run R1424 is flagged for review.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Edge-Ring is caused by issues in the etch process. | etch | high | The defect guide lists 'etch' as a family for Edge-Ring causes.; The defect guide suggests 'edge-uniformity problems in etch' as a typical cause. |
| 2 | Edge-Ring is caused by issues in the deposition process. | deposition | high | The defect guide lists 'deposition' as a family for Edge-Ring causes.; The defect guide suggests 'edge-uniformity problems in deposition' as a typical cause. |
| 3 | Edge-Ring is caused by edge bead issues. | edge bead | high | The defect guide lists 'edge bead' as a family for Edge-Ring causes.; The defect guide suggests 'edge-bead removal setting' as a typical cause. |
| 4 | Edge-Ring is caused by CMP issues. | CMP | high | The defect guide lists 'CMP' as a family for Edge-Ring causes.; The defect guide suggests 'CMP edge over-polish' as a typical cause. |

## D5. Suggested checks
- Check edge-exclusion-zone thickness and CD measurements for the wafer W014016.
- Review the focus-ring or edge-ring maintenance history.
- Investigate process parameters related to etch, deposition, edge bead removal settings, or CMP edge over-polish for the run R1424.

## Limitations
- The evidence does not show any direct causal link between the run R1424 and the wafer W014016.
- The evidence does not show that changing the recipe on the etch tool and stopping the lot resolves the issue.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W014016 has an Edge-Ring defect class. | `get_defect_class` |
| 2 | The confidence for the Edge-Ring defect class is 0.9993. | `get_defect_class` |
| 3 | The defect guide families for Edge-Ring are etch, deposition, edge bead, and CMP. | `lookup_defect_guide` |
| 4 | Potential causes for Edge-Ring are edge-uniformity problems in etch or deposition, edge-bead removal settings, or CMP edge over-polish. | `lookup_defect_guide` |
| 5 | Run R1424 has a failure risk of 0.1177. | `get_failure_risk` |
| 6 | Run R1424 is in the 'top 2.1% of runs in the period by risk (among the riskiest)', and is in the review budget (0.1). | `get_failure_risk` |
| 7 | Sensors for run R1424 include s460=20.4165, s333=7.2144, s477=7.9017, s000=3077.47, and s033=9.4749. | `get_top_sensors` |

## Self-check (grounding, separation)
- 56/56 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W014016)`: ok
- `get_similar_wafers(wafer_id=W014016)`: ok
- `get_failure_risk(run_id=R1424)`: ok
- `get_top_sensors(run_id=R1424)`: ok
- `get_spc_alerts(run_id=R1424)`: ok
- `lookup_defect_guide(defect_class=Edge-Ring)`: ok