# 8D draft, D2-D5: wafer W007914 / run R1451

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: deterministic template (no LLM). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W007914 shows the Edge-Loc pattern (model confidence 0.483); 3 of 5 most similar past wafers carry the same label. Run R1451 ranks in the top 98.7% of its period by failure risk (outside the review budget). No SPC alerts on this run.

## D3. Containment ideas (interim, for human decision)
- Hold further wafers of the same product and lot for review until the pattern is explained.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Edge-Loc pattern: typical causes are handling, edge bead, clamp, etch non-uniformity or events (from the defect guide); to verify. | handling | low | get_defect_class: Edge-Loc; lookup_defect_guide |

## D5. Suggested checks
- Review the wafer map image and the most similar past wafers before acting.

## Limitations
- Wafer and run come from unlinked public datasets; they are paired for the demo only.
- Defect class is uncertain; the alternative is none. Human review of the map is needed.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer pattern Edge-Loc, confidence 0.483 | `get_defect_class` |
| 2 | 3 of 5 similar wafers are Edge-Loc | `assess` |
| 3 | Run risk in top 98.7% of period, not in review budget | `get_failure_risk` |

## Self-check (grounding, separation)
- 10/10 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W007914)`: ok
- `get_similar_wafers(wafer_id=W007914)`: ok
- `get_failure_risk(run_id=R1451)`: ok
- `get_top_sensors(run_id=R1451)`: ok
- `get_spc_alerts(run_id=R1451)`: ok
- `lookup_defect_guide(defect_class=Edge-Loc)`: ok
- `lookup_defect_guide(defect_class=none)`: ok