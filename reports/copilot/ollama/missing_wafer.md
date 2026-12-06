# 8D draft, D2-D5: wafer W084160 / run R1456

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W084160 is flagged as non-conforming (wafer_ok: false). The associated run R1456 shows no SPC violations (spc_ok: true) and has a failure risk of 0.1005, ranking in the top 7.2% of runs for the period. However, critical tools required to classify the defect pattern on the wafer (get_defect_class, get_similar_wafers) are unavailable due to simulated outage.

## D3. Containment ideas (interim, for human decision)
- Hold Wafer W084160 pending defect classification.
- Verify sensor s361 status for Run R1456 despite the single WE4 alert showing a low Z-score (0.1217).

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Defect pattern on Wafer W084160 matches a known cause family from the defect guide. | Unknown (requires get_defect_class output) | low | Wafer status is non-conforming (assess: wafer_ok=false).; Defect class tool is unavailable; no specific pattern or cause family can be identified. |

## D5. Suggested checks
- Run get_defect_class for Wafer W084160 once the outage is resolved to identify the defect class and map it to a cause family.
- Run get_similar_wafers for Wafer W084160 to find historical precedents or similar patterns.
- Inspect sensor s361 logs for Run R1456 to confirm if the WE4 alert (value 39.0008, z=0.1217) represents a true anomaly or expected variation.

## Limitations
- Cannot determine specific defect class or root cause families due to tool unavailability.
- Cannot correlate Run R1456 sensor data with Wafer W084160 defects as the wafer's pattern is undefined.
- Risk score (0.1005) indicates this run is in the top 7.2% of riskiest runs and is flagged for review, but without a defect class, no specific process step can be targeted.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W084160 is non-conforming. | `assess` |
| 2 | Tools get_defect_class and get_similar_wafers are unavailable. | `assess` |
| 3 | Run R1456 has a failure risk of 0.1005 and is in the top 7.2% of runs. | `get_failure_risk` |
| 4 | Run R1456 has one SPC alert on sensor s361 (rule WE4, z=0.1217). | `get_spc_alerts` |

## Self-check (grounding, separation)
- 29/29 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W084160)`: FAILED: RuntimeError: tool unavailable (simulated outage)
- `get_similar_wafers(wafer_id=W084160)`: FAILED: RuntimeError: tool unavailable (simulated outage)
- `get_failure_risk(run_id=R1456)`: ok
- `get_top_sensors(run_id=R1456)`: ok
- `get_spc_alerts(run_id=R1456)`: ok