# 8D draft, D2-D5: wafer W084160 / run R1456

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: openai/gpt-oss-120b via Groq (open-weight, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W084160 lacks defect classification due to tool outage. Run R1456 is flagged as high risk (risk 0.1005, top 7.2% of runs) and shows an SPC alert on sensor s361 (rule WE4). Several sensors (e.g., s477) contribute to elevated risk.

## D3. Containment ideas (interim, for human decision)
- Hold further processing of wafers from run R1456 pending risk review.
- Monitor sensor s477 for abnormal high readings.
- Apply SPC control limits for sensor s361 and investigate the WE4 alert.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|

## D5. Suggested checks
- Inspect equipment associated with sensor s477 for drift or calibration issues.
- Review the control chart for sensor s361 (WE4) to confirm out‑of‑control condition.
- Re‑run defect classification for wafer W084160 when the tool is restored.
- When available, retrieve similar wafer data to compare defect patterns.
- Check recent maintenance logs for tools linked to top‑risk sensors.

## Limitations
- Defect classification tool unavailable – cannot determine defect class for wafer W084160.
- Similar wafer lookup unavailable – no comparative pattern data.
- Root‑cause hypotheses are limited due to missing defect‑guide information.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Run R1456 risk score is 0.1005, ranking 7.2% in period, flagged for review. | `get_failure_risk` |
| 2 | Top sensor s477 has value 8.7071, SHAP 0.1899, direction raises risk. | `get_top_sensors` |
| 3 | Top sensor s102 has value 0.0549, SHAP -0.2582, direction lowers risk. | `get_top_sensors` |
| 4 | Top sensor s010 has value -0.0026, SHAP -0.2436, direction lowers risk. | `get_top_sensors` |
| 5 | Top sensor s333 has value 4.2851, SHAP -0.2067, direction lowers risk. | `get_top_sensors` |
| 6 | Top sensor s000 has value 3026.86, SHAP -0.1846, direction lowers risk. | `get_top_sensors` |
| 7 | SPC alert on sensor s361 rule WE4 value 39.0008, z 0.1217, phase II, role control. | `get_spc_alerts` |
| 8 | Assessment: wafer_ok false, run_ok true, spc_ok true, missing tools get_defect_class, get_similar_wafers, risk_top_pct 7.2, flagged_for_review true, n_spc_alerts 1, spc_sensors s361. | `assess` |

## Self-check (grounding, separation)
- 41/41 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W084160)`: FAILED: RuntimeError: tool unavailable (simulated outage)
- `get_similar_wafers(wafer_id=W084160)`: FAILED: RuntimeError: tool unavailable (simulated outage)
- `get_failure_risk(run_id=R1456)`: ok
- `get_top_sensors(run_id=R1456)`: ok
- `get_spc_alerts(run_id=R1456)`: ok