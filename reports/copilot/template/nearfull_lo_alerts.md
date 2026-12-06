# 8D draft, D2-D5: wafer W247675 / run R1439

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: deterministic template (no LLM). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W247675 shows the Near-full pattern (model confidence 0.9838); 5 of 5 most similar past wafers carry the same label. Run R1439 ranks in the top 97.5% of its period by failure risk (outside the review budget). 1 SPC alert(s) on sensors s477.

## D3. Containment ideas (interim, for human decision)
- Hold further wafers of the same product and lot for review until the pattern is explained.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Near-full pattern: typical causes are gross failure, excursion, misprocessing non-uniformity or events (from the defect guide); to verify. | gross failure | medium | get_defect_class: Near-full; lookup_defect_guide |

## D5. Suggested checks
- Review the wafer map image and the most similar past wafers before acting.
- Check the control charts of s477 around this run.

## Limitations
- Wafer and run come from unlinked public datasets; they are paired for the demo only.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer pattern Near-full, confidence 0.9838 | `get_defect_class` |
| 2 | 5 of 5 similar wafers are Near-full | `assess` |
| 3 | Run risk in top 97.5% of period, not in review budget | `get_failure_risk` |
| 4 | 1 SPC alerts | `get_spc_alerts` |

## Self-check (grounding, separation)
- 14/14 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W247675)`: ok
- `get_similar_wafers(wafer_id=W247675)`: ok
- `get_failure_risk(run_id=R1439)`: ok
- `get_top_sensors(run_id=R1439)`: ok
- `get_spc_alerts(run_id=R1439)`: ok
- `lookup_defect_guide(defect_class=Near-full)`: ok