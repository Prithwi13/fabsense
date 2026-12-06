# 8D draft, D2-D5: wafer W084160 / run R1456

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W084160 is flagged as non-conforming (wafer_ok: false). Run R1456 is flagged for review due to a failure-risk score of 0.1005, which exceeds the cutoff of 0.0988 and ranks in the top 7.2% of runs for the period.

## D3. Containment ideas (interim, for human decision)
- Hold wafer W084160 pending defect classification.
- Review run R1456 logs focusing on sensor s477 (value: 8.7071) and s361 (SPC alert).

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Defect class cannot be determined due to tool outage. | Data/Model Availability | low | get_defect_class returned RuntimeError: tool unavailable (simulated outage).; get_similar_wafers returned RuntimeError: tool unavailable (simulated outage). |
| 2 | Sensor s477 deviation contributed to elevated failure risk. | Process Parameter Drift | low | get_top_sensors shows s477 value 8.7071 with positive SHAP (raises risk).; Note: Defect class is unknown; this hypothesis depends on the missing defect classification. |
| 3 | Sensor s361 exhibited an SPC alert during run R1456. | Equipment/Control System | low | get_spc_alerts shows sensor s361 triggered rule WE4 with value 39.0008 (z=0.1217). |

## D5. Suggested checks
- Verify the operational status of the defect classification tool and re-run get_defect_class for W084160.
- Inspect sensor s477 logs for run R1456 to confirm if the value 8.7071 correlates with known process drifts.
- Review control chart data for sensor s361 (rule WE4) during phase II of run R1456.
- Cross-check wafer W084160 defect map against historical patterns once classification is restored.

## Limitations
- Defect class for wafer W084160 is currently unavailable; root-cause hypotheses regarding specific defect types are speculative until the tool is restored.
- No similar wafers were retrieved to establish pattern matching due to tool outage.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W084160 is non-conforming. | `assess` |
| 2 | Run R1456 failure risk is 0.1005, exceeding the cutoff of 0.0988. | `get_failure_risk` |
| 3 | Tools get_defect_class and get_similar_wafers are unavailable for W084160. | `get_defect_class` |
| 4 | Sensor s477 has a value of 8.7071 and raises risk. | `get_top_sensors` |
| 5 | Sensor s361 triggered SPC rule WE4 with value 39.0008. | `get_spc_alerts` |

## Self-check (grounding)
- 38/38 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W084160)`: FAILED: RuntimeError: tool unavailable (simulated outage)
- `get_similar_wafers(wafer_id=W084160)`: FAILED: RuntimeError: tool unavailable (simulated outage)
- `get_failure_risk(run_id=R1456)`: ok
- `get_top_sensors(run_id=R1456)`: ok
- `get_spc_alerts(run_id=R1456)`: ok