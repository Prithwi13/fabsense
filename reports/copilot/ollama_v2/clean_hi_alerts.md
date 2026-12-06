# 8D draft, D2-D5: wafer W000001 / run R1513

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W000001 shows no failure pattern (defect_class: none) with high confidence (0.9995). Run R1513 is flagged for review due to a risk score of 0.1105, placing it in the top 3.8% of runs by risk during the period, though it exceeds the static model's cutoff (0.0988) without demonstrating significant predictive skill on this specific test set.

## D3. Containment ideas (interim, for human decision)
- No immediate containment required for Wafer W000001 as no failure pattern was detected.
- Verify if Run R1513 requires hold or rework based on the flagged status and risk score of 0.1105.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | No root-cause hypothesis is needed for Wafer W000001. | none | high | Wafer defect class is 'none' with 99.95% confidence (tool: get_defect_class).; Defect guide for class 'none' states no failure pattern exists and isolated failures are expected background yield loss (tool: lookup_defect_guide). |

## D5. Suggested checks
- Verify Wafer W000001 process steps to confirm alignment with the 'none' defect class expectation.
- Inspect Run R1513 sensors s059 (value: 4.7573) and s477 (value: 6.981), which raised risk, for potential drift or anomalies despite no wafer-level failure pattern.
- Review SPC alert on sensor s028 (rule WE4, value 71.1444, z=0.2707) to determine if it represents a trending issue unrelated to the specific wafer defect class.

## Limitations
- Wafer W000001 and Run R1513 are from unlinked public datasets; no causal link can be established between them.
- The risk model shows no significant skill on the Oct test period (9 failures), so the high risk score for R1513 may reflect random variation rather than a predictive signal.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W000001 defect class is 'none' with confidence 0.9995. | `get_defect_class` |
| 2 | Run R1513 risk score is 0.1105, rank_pct_in_period is 0.0383, and it is flagged for review. | `get_failure_risk` |
| 3 | Top sensors for Run R1513 are s102 (0.0348), s090 (null), s059 (4.7573), s477 (6.981), and s247 (null). | `get_top_sensors` |
| 4 | Run R1513 has one SPC alert: sensor s028, rule WE4, value 71.1444, z=0.2707. | `get_spc_alerts` |
| 5 | Defect guide for class 'none' lists family 'none' and states no root-cause hypothesis is needed. | `lookup_defect_guide` |

## Self-check (grounding)
- 44/44 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W000001)`: ok
- `get_similar_wafers(wafer_id=W000001)`: ok
- `get_failure_risk(run_id=R1513)`: ok
- `get_top_sensors(run_id=R1513)`: ok
- `get_spc_alerts(run_id=R1513)`: ok
- `lookup_defect_guide(defect_class=none)`: ok