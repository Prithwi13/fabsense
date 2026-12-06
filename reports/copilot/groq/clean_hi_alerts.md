# 8D draft, D2-D5: wafer W000001 / run R1513

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: openai/gpt-oss-120b via Groq (open-weight, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W000001 shows no defect pattern (defect class ''none'') with high confidence. Run R1513 is flagged for review with a risk score placing it in the top 3.8% of runs for the period.

## D3. Containment ideas (interim, for human decision)
- No wafer‑level containment required; monitor background yield loss.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|

## D5. Suggested checks
- Review run R1513 as it is flagged for review (top 3.8% risk).
- Investigate sensors s059 and s477 which have positive SHAP values and raise risk for this run.
- Validate the SPC alert on sensor s028 (rule WE4, value 71.1444, z 0.2707).
- Confirm calibration and recent maintenance of sensors with high SHAP impact (s059, s477, s102, s090).
- Continue monitoring wafer background yield; no specific defect pattern identified.

## Limitations
- Analysis limited to the provided tool outputs; no direct defect pattern exists for wafer W000001.
- Root‑cause hypotheses cannot be generated for defect class ''none'' per the defect guide.
- Risk assessment relies on a static model for the Oct 2008 test period.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W000001 classified as ''none'' with confidence 99.95% | `get_defect_class` |
| 2 | Similar wafers (W775215, W775584, W774733, W715073, W765323) all labeled ''none'' | `get_similar_wafers` |
| 3 | Run R1513 risk score 0.1105, ranked top 3.8% of runs, flagged for review | `get_failure_risk` |
| 4 | Top risk‑increasing sensors for run R1513 are s059 (value 4.7573, SHAP +0.214) and s477 (value 6.981, SHAP +0.1972) | `get_top_sensors` |
| 5 | Top risk‑decreasing sensors are s102 (value 0.0348, SHAP -0.2582) and s090 (value null, SHAP -0.2392) | `get_top_sensors` |
| 6 | SPC alert on sensor s028, rule WE4, value 71.1444, z 0.2707, phase II | `get_spc_alerts` |
| 7 | Defect guide for class ''none'' states no failure pattern and no root‑cause hypothesis needed | `lookup_defect_guide` |
| 8 | Assess indicates wafer_ok true, run_ok true, spc_ok true, low_confidence false | `assess` |

## Self-check (grounding, separation)
- 43/43 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W000001)`: ok
- `get_similar_wafers(wafer_id=W000001)`: ok
- `get_failure_risk(run_id=R1513)`: ok
- `get_top_sensors(run_id=R1513)`: ok
- `get_spc_alerts(run_id=R1513)`: ok
- `lookup_defect_guide(defect_class=none)`: ok