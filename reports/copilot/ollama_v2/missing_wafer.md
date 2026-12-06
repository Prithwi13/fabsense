# 8D draft, D2-D5: wafer W084160 / run R1456

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W084160 is flagged as non-conforming (wafer_ok: false). The associated run R1456 shows no SPC violations (spc_ok: true) and has a failure risk of 0.1005, placing it in the top 7.2% of runs by risk for the period. However, critical tools required to determine the defect class and identify similar wafers are unavailable.

## D3. Containment ideas (interim, for human decision)
- Hold wafer W084160 pending root-cause verification.
- Verify if run R1456 is within the current review budget (flagged_for_review: true).

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Defect class cannot be determined due to tool outage; pattern may not match standard cause families. | Unknown / Data Gap | low | get_defect_class returned RuntimeError: tool unavailable (simulated outage).; get_similar_wafers returned RuntimeError: tool unavailable (simulated outage). |

## D5. Suggested checks
- Manually inspect wafer W084160 to identify the defect pattern and map it to the defect guide cause families.
- Verify sensor s361 status for run R1456; while SPC rule WE4 shows no violation (z=0.1217), confirm if any out-of-control conditions exist outside the current alert list.
- Check system logs for why get_defect_class and get_similar_wafers are unavailable.

## Limitations
- Defect class is unknown; hypotheses cannot be ranked by confidence without pattern data.
- Run R1456 sensors show no significant alerts, but the absence of alerts does not guarantee process normality if the model has low skill on this period (note: static model has no significant skill on Oct test period).

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W084160 is non-conforming. | `assess` |
| 2 | Run R1456 has a failure risk of 0.1005 and is in the top 7.2% of runs by risk. | `get_failure_risk` |
| 3 | Run R1456 has one SPC alert on sensor s361 (rule WE4, z=0.1217). | `get_spc_alerts` |
| 4 | Tools get_defect_class and get_similar_wafers are unavailable. | `assess` |

## Self-check (grounding)
- 20/20 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W084160)`: FAILED: RuntimeError: tool unavailable (simulated outage)
- `get_similar_wafers(wafer_id=W084160)`: FAILED: RuntimeError: tool unavailable (simulated outage)
- `get_failure_risk(run_id=R1456)`: ok
- `get_top_sensors(run_id=R1456)`: ok
- `get_spc_alerts(run_id=R1456)`: ok