# 8D draft, D2-D5: wafer W014016 / run R1526

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: deterministic template (no LLM). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W014016 shows the Edge-Ring pattern (model confidence 0.9993); 5 of 5 most similar past wafers carry the same label. Run R1526 ranks in the top 97.9% of its period by failure risk (outside the review budget). 1 SPC alert(s) on sensors s028.

## D3. Containment ideas (interim, for human decision)
- Hold further wafers of the same product and lot for review until the pattern is explained.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Edge-Ring pattern: typical causes are etch, deposition, edge bead, CMP non-uniformity or events (from the defect guide); to verify. | etch | medium | get_defect_class: Edge-Ring; lookup_defect_guide |

## D5. Suggested checks
- Review the wafer map image and the most similar past wafers before acting.
- Check the control charts of s028 around this run.

## Limitations
- Wafer and run come from unlinked public datasets; they are paired for the demo only.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer pattern Edge-Ring, confidence 0.9993 | `get_defect_class` |
| 2 | 5 of 5 similar wafers are Edge-Ring | `assess` |
| 3 | Run risk in top 97.9% of period, not in review budget | `get_failure_risk` |
| 4 | 1 SPC alerts | `get_spc_alerts` |

## Self-check (grounding, separation)
- 14/14 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W014016)`: ok
- `get_similar_wafers(wafer_id=W014016)`: ok
- `get_failure_risk(run_id=R1526)`: ok
- `get_top_sensors(run_id=R1526)`: ok
- `get_spc_alerts(run_id=R1526)`: ok
- `lookup_defect_guide(defect_class=Edge-Ring)`: ok