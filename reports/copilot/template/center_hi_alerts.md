# 8D draft, D2-D5: wafer W084160 / run R1333

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: deterministic template (no LLM). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W084160 shows the Center pattern (model confidence 0.9992); 5 of 5 most similar past wafers carry the same label. Run R1333 ranks in the top 0.9% of its period by failure risk (inside the review budget). 1 SPC alert(s) on sensors s033.

## D3. Containment ideas (interim, for human decision)
- Hold further wafers of the same product and lot for review until the pattern is explained.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Center pattern: typical causes are CMP, spin coat, deposition, thermal non-uniformity or events (from the defect guide); to verify. | CMP | medium | get_defect_class: Center; lookup_defect_guide |

## D5. Suggested checks
- Review the wafer map image and the most similar past wafers before acting.
- Check the control charts of s033 around this run.

## Limitations
- Wafer and run come from unlinked public datasets; they are paired for the demo only.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer pattern Center, confidence 0.9992 | `get_defect_class` |
| 2 | 5 of 5 similar wafers are Center | `assess` |
| 3 | Run risk in top 0.9% of period, in review budget | `get_failure_risk` |
| 4 | 1 SPC alerts | `get_spc_alerts` |

## Self-check (grounding, separation)
- 14/14 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W084160)`: ok
- `get_similar_wafers(wafer_id=W084160)`: ok
- `get_failure_risk(run_id=R1333)`: ok
- `get_top_sensors(run_id=R1333)`: ok
- `get_spc_alerts(run_id=R1333)`: ok
- `lookup_defect_guide(defect_class=Center)`: ok