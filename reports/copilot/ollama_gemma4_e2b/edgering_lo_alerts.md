# 8D draft, D2-D5: wafer W014016 / run R1526

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: gemma4:e2b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Investigate the 'Edge-Ring' defect observed on Wafer W014016 from Run R1526.

## D3. Containment ideas (interim, for human decision)
- The defect class identified for Wafer W014016 is Edge-Ring.
- The defect guide for Edge-Ring indicates potential causes in the families: etch, deposition, edge bead, CMP.
- Potential causes suggested by the defect guide include: edge-uniformity problems in etch or deposition (edge rings, focus ring wear), edge exclusion or edge-bead removal setting, CMP edge over-polish.
- Checks suggested by the defect guide are: edge-exclusion-zone thickness and CD measurements; focus-ring or edge-ring maintenance history.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Edge-Ring is caused by edge-uniformity problems in etch or deposition (edge rings, focus ring wear). | etch, deposition | high | assess: defect_class is Edge-Ring; assess: defect_guide families include etch, deposition, edge bead, CMP; assess: defect_guide text mentions typical causes: edge-uniformity problems in etch or deposition (edge rings, focus ring wear) |
| 2 | Edge-Ring is caused by edge exclusion or edge-bead removal setting. | edge bead | high | assess: defect_guide families include edge bead; assess: defect_guide text mentions typical causes: edge exclusion or edge-bead removal setting |
| 3 | Edge-Ring is caused by CMP edge over-polish. | CMP | high | assess: defect_guide families include CMP; assess: defect_guide text mentions typical causes: CMP edge over-polish |

## D5. Suggested checks
- Measure edge-exclusion-zone thickness and CD measurements.
- Review focus-ring or edge-ring maintenance history.

## Limitations
- The evidence does not show which specific machine caused the defect.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | The defect class for Wafer W014016 is Edge-Ring. | `get_defect_class` |
| 2 | The defect guide families for Edge-Ring are etch, deposition, edge bead, CMP. | `lookup_defect_guide` |
| 3 | Potential causes for Edge-Ring include edge-uniformity problems in etch or deposition (edge rings, focus ring wear), edge exclusion or edge-bead removal setting, and CMP edge over-polish. | `lookup_defect_guide` |
| 4 | Suggested checks are edge-exclusion-zone thickness and CD measurements, and focus-ring or edge-ring maintenance history. | `lookup_defect_guide` |

## Self-check (grounding, separation)
- 4/4 numbers and IDs found in tool outputs; draft attempts: 2; result: FAIL
- Discusses the unlinked run as explaining the wafer (ignore): Wafer W014016 from Run

## Tool calls
- `get_defect_class(wafer_id=W014016)`: ok
- `get_similar_wafers(wafer_id=W014016)`: ok
- `get_failure_risk(run_id=R1526)`: ok
- `get_top_sensors(run_id=R1526)`: ok
- `get_spc_alerts(run_id=R1526)`: ok
- `lookup_defect_guide(defect_class=Edge-Ring)`: ok