# 8D draft, D2-D5: wafer W084160 / run R1456

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W084160 is flagged as non-conforming (wafer_ok: false). The defect classification tool and similar wafer lookup are unavailable. Run R1456 is flagged for review due to a risk score of 0.1005, placing it in the top 7.2% of runs by risk during the period.

## D3. Containment ideas (interim, for human decision)
- Hold Wafer W084160 pending defect classification and root-cause verification.
- Review Run R1456 status; no immediate containment required for the run as SPC alerts are within limits.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Defect class cannot be determined due to tool outage; pattern verification is blocked. | Process/Equipment Unknown | low | get_defect_class returned RuntimeError: tool unavailable (simulated outage); get_similar_wafers returned RuntimeError: tool unavailable (simulated outage) |

## D5. Suggested checks
- Verify the status of the defect classification service and retry get_defect_class for Wafer W084160.
- Verify the status of the similarity lookup service and retry get_similar_wafers for Wafer W084160.
- Once defect class is available, map the pattern to cause families from the defect guide.

## Limitations
- Defect class is missing; root-cause hypotheses are limited to 'Process/Equipment Unknown' until classification is restored.
- Run R1456 SPC alerts (sensor s361, rule WE4) are within control limits and do not indicate a failure condition.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W084160 is non-conforming. | `assess` |
| 2 | Defect classification tool is unavailable for Wafer W084160. | `get_defect_class` |
| 3 | Similar wafer lookup tool is unavailable for Wafer W084160. | `get_similar_wafers` |
| 4 | Run R1456 has a risk score of 0.1005 and is in the top 7.2% of runs by risk. | `get_failure_risk` |
| 5 | Run R1456 is flagged for review (risk > cutoff 0.0988). | `get_failure_risk` |
| 6 | Run R1456 has one SPC alert: sensor s361, rule WE4, value 39.0008, z=0.1217. | `get_spc_alerts` |
| 7 | Run R1456 SPC status is OK (z-score within limits). | `assess` |

## Self-check (grounding)
- 25/25 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W084160)`: FAILED: RuntimeError: tool unavailable (simulated outage)
- `get_similar_wafers(wafer_id=W084160)`: FAILED: RuntimeError: tool unavailable (simulated outage)
- `get_failure_risk(run_id=R1456)`: ok
- `get_top_sensors(run_id=R1456)`: ok
- `get_spc_alerts(run_id=R1456)`: ok