# 8D draft, D2-D5: wafer W002721 / run R1540

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: deterministic template (no LLM). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W002721 shows the Edge-Loc pattern (model confidence 0.591); 3 of 5 most similar past wafers carry the same label. Run R1540 ranks in the top 4.7% of its period by failure risk (inside the review budget). 1 SPC alert(s) on sensors s028.

## D3. Containment ideas (interim, for human decision)
- Hold further wafers of the same product and lot for review until the pattern is explained.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Edge-Loc pattern: typical causes are handling, edge bead, clamp, etch non-uniformity or events (from the defect guide); to verify. | handling | low | get_defect_class: Edge-Loc; lookup_defect_guide |
| 2 | Edge-Ring pattern: typical causes are etch, deposition, edge bead, CMP non-uniformity or events (from the defect guide); to verify. | etch | low | get_defect_class: Edge-Loc; lookup_defect_guide |

## D5. Suggested checks
- Review the wafer map image and the most similar past wafers before acting.
- Check the control charts of s028 around this run.

## Limitations
- Wafer and run come from unlinked public datasets; they are paired for the demo only.
- Defect class is uncertain; the alternative is Edge-Ring. Human review of the map is needed.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer pattern Edge-Loc, confidence 0.591 | `get_defect_class` |
| 2 | 3 of 5 similar wafers are Edge-Loc | `assess` |
| 3 | Run risk in top 4.7% of period, in review budget | `get_failure_risk` |
| 4 | 1 SPC alerts | `get_spc_alerts` |

## Self-check (grounding, separation)
- 14/14 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W002721)`: ok
- `get_similar_wafers(wafer_id=W002721)`: ok
- `get_failure_risk(run_id=R1540)`: ok
- `get_top_sensors(run_id=R1540)`: ok
- `get_spc_alerts(run_id=R1540)`: ok
- `lookup_defect_guide(defect_class=Edge-Loc)`: ok
- `lookup_defect_guide(defect_class=Edge-Ring)`: ok