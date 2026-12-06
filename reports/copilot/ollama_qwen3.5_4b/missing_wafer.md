# 8D draft, D2-D5: wafer W084160 / run R1456

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:4b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W084160 is flagged as failed (wafer_ok: false) while Run R1456 shows no SPC alerts and has a low failure risk score. The defect class for the wafer pattern could not be determined due to tool outage.

## D3. Containment ideas (interim, for human decision)
- No immediate containment actions can be taken without knowing the specific defect class on Wafer W084160.
- Run R1456 is currently in a 'test' split and flagged for review due to high risk ranking, but no specific process changes are indicated by the run data.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | The defect class on Wafer W084160 is unknown because the get_defect_class tool was unavailable. | Tool Availability | low | get_defect_class returned 'RuntimeError: tool unavailable (simulated outage)' for wafer W084160. |
| 2 | The defect class on Wafer W084160 is unknown because the get_similar_wafers tool was unavailable. | Tool Availability | low | get_similar_wafers returned 'RuntimeError: tool unavailable (simulated outage)' for wafer W084160. |
| 3 | The defect class on Wafer W084160 is unknown due to missing data from the defect guide. | Data Availability | low | Missing tools list includes 'get_defect_class' and 'get_similar_wafers'. |

## D5. Suggested checks
- Re-run get_defect_class for wafer W084160 to determine the specific defect pattern.
- Re-run get_similar_wafers for wafer W084160 to identify process steps common with other failed wafers.
- Review the defect guide using the newly obtained defect class to find potential root causes.
- Analyze Run R1456 sensors s477 (raises risk) and s333, s000, s010 (lowers risk) to understand process drift during the test split.

## Limitations
- Run R1456 has no SPC alerts; therefore, no specific run-based root cause can be identified for Wafer W084160.
- The failure-risk score for Run R1456 is based on historical ranking (top 7.2% of runs in the period) and does not indicate a specific process issue.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W084160 is flagged as failed. | `assess` |
| 2 | Run R1456 has a failure risk of 0.1005, ranking it in the top 7.2% of runs by risk during the period. | `get_failure_risk` |
| 3 | Run R1456 is flagged for review because its risk (0.1005) exceeds the cutoff (0.0988). | `get_failure_risk` |
| 4 | Run R1456 has no SPC alerts. | `get_spc_alerts` |
| 5 | The get_defect_class tool was unavailable for wafer W084160. | `get_defect_class` |
| 6 | The get_similar_wafers tool was unavailable for wafer W084160. | `get_similar_wafers` |

## Self-check (grounding, separation)
- 30/30 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W084160)`: FAILED: RuntimeError: tool unavailable (simulated outage)
- `get_similar_wafers(wafer_id=W084160)`: FAILED: RuntimeError: tool unavailable (simulated outage)
- `get_failure_risk(run_id=R1456)`: ok
- `get_top_sensors(run_id=R1456)`: ok
- `get_spc_alerts(run_id=R1456)`: ok