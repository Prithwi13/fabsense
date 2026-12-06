# 8D draft, D2-D5: wafer W084160 / run R1456

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: deterministic template (no LLM). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
No wafer classification is available for W084160 (tool failed). Run R1456 ranks in the top 7.2% of its period by failure risk (inside the review budget). 1 SPC alert(s) on sensors s361.

## D3. Containment ideas (interim, for human decision)
- No containment suggested from the evidence.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|

## D5. Suggested checks
- Check the control charts of s361 around this run.

## Limitations
- Wafer and run come from unlinked public datasets; they are paired for the demo only.
- Missing evidence: get_defect_class
- Missing evidence: get_similar_wafers

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Run risk in top 7.2% of period, in review budget | `get_failure_risk` |
| 2 | 1 SPC alerts | `get_spc_alerts` |

## Self-check (grounding, separation)
- 8/8 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W084160)`: FAILED: RuntimeError: tool unavailable (simulated outage)
- `get_similar_wafers(wafer_id=W084160)`: FAILED: RuntimeError: tool unavailable (simulated outage)
- `get_failure_risk(run_id=R1456)`: ok
- `get_top_sensors(run_id=R1456)`: ok
- `get_spc_alerts(run_id=R1456)`: ok