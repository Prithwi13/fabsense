# 8D draft, D2-D5: wafer W000001 / run R1513

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: deterministic template (no LLM). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W000001 shows the none pattern (model confidence 0.9995); 5 of 5 most similar past wafers carry the same label. Run R1513 ranks in the top 3.8% of its period by failure risk (inside the review budget). 1 SPC alert(s) on sensors s028.

## D3. Containment ideas (interim, for human decision)
- No containment suggested from the evidence.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|

## D5. Suggested checks
- Review the wafer map image and the most similar past wafers before acting.
- Check the control charts of s028 around this run.

## Limitations
- Wafer and run come from unlinked public datasets; they are paired for the demo only.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer pattern none, confidence 0.9995 | `get_defect_class` |
| 2 | 5 of 5 similar wafers are none | `assess` |
| 3 | Run risk in top 3.8% of period, in review budget | `get_failure_risk` |
| 4 | 1 SPC alerts | `get_spc_alerts` |

## Self-check (grounding, separation)
- 14/14 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W000001)`: ok
- `get_similar_wafers(wafer_id=W000001)`: ok
- `get_failure_risk(run_id=R1513)`: ok
- `get_top_sensors(run_id=R1513)`: ok
- `get_spc_alerts(run_id=R1513)`: ok
- `lookup_defect_guide(defect_class=none)`: ok