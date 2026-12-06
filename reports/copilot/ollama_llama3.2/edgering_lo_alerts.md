# 8D draft, D2-D5: wafer W014016 / run R1526

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: llama3.2 via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W014016 failed with a defect class of Edge-Ring

## D3. Containment ideas (interim, for human decision)
- Edge-Ring

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | etch etch process issues | etch | low | edge-exclusion-zone thickness and CD measurements |
| 2 | deposition deposition process issues | deposition | low | edge-exclusion-zone thickness and CD measurements |
| 3 | edge bead edge bead removal setting issues | edge bead | low | edge-exclusion-zone thickness and CD measurements |
| 4 | CMP edge over-polish issues | CMP | low | edge-exclusion-zone thickness and CD measurements |

## D5. Suggested checks
- edge-exclusion-zone thickness and CD measurements
- focus-ring or edge-ring maintenance history

## Limitations
- no significant skill on the Oct test period

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W014016 failed with a defect class of Edge-Ring | `get_defect_class` |
| 2 | Similar wafers with the same defect class | `get_similar_wafers` |
| 3 | Run R1526 has a risk of 0.0412 | `get_failure_risk` |
| 4 | Top sensors for run R1526 | `get_top_sensors` |
| 5 | SPC alerts for run R1526 | `get_spc_alerts` |
| 6 | Defect guide for Edge-Ring | `lookup_defect_guide` |

## Self-check (grounding, separation)
- 6/6 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W014016)`: ok
- `get_similar_wafers(wafer_id=W014016)`: ok
- `get_failure_risk(run_id=R1526)`: ok
- `get_top_sensors(run_id=R1526)`: ok
- `get_spc_alerts(run_id=R1526)`: ok
- `lookup_defect_guide(defect_class=Edge-Ring)`: ok