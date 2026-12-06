# 8D draft, D2-D5: wafer W000000 / run R1437

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: deterministic template (no LLM). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W000000 shows the none pattern (model confidence 0.9997); 5 of 5 most similar past wafers carry the same label. Run R1437 ranks in the top 99.2% of its period by failure risk (outside the review budget). No SPC alerts on this run.

## D3. Containment ideas (interim, for human decision)
- No containment suggested from the evidence.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|

## D5. Suggested checks
- Review the wafer map image and the most similar past wafers before acting.

## Limitations
- Wafer and run come from unlinked public datasets; they are paired for the demo only.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer pattern none, confidence 0.9997 | `get_defect_class` |
| 2 | 5 of 5 similar wafers are none | `assess` |
| 3 | Run risk in top 99.2% of period, not in review budget | `get_failure_risk` |

## Self-check (grounding, separation)
- 10/10 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W000000)`: ok
- `get_similar_wafers(wafer_id=W000000)`: ok
- `get_failure_risk(run_id=R1437)`: ok
- `get_top_sensors(run_id=R1437)`: ok
- `get_spc_alerts(run_id=R1437)`: ok
- `lookup_defect_guide(defect_class=none)`: ok