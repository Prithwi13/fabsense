# 8D draft, D2-D5: wafer W000000 / run R1437

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W000000 shows no failure pattern (defect_class: none) with high confidence (0.9997). Run R1437 has a low failure-risk score (0.0385) and is not flagged for review. No SPC alerts were detected.

## D3. Containment ideas (interim, for human decision)

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | No root-cause hypothesis is needed as the defect class is 'none'. | none | high | Wafer W000000 classified as 'none' with probability 0.9997 (tool: get_defect_class).; Defect guide for class 'none' states no root-cause hypothesis is needed (tool: lookup_defect_guide). |

## D5. Suggested checks
- Verify that the absence of defects on W000000 aligns with expected background yield loss per the defect guide.
- Confirm run R1437 sensor values (e.g., s059=-3.1827, s033=8.2963) are within normal operating limits despite low risk scores.

## Limitations
- The defect class 'none' precludes specific root-cause hypotheses; no further causal analysis is required for this wafer.
- Run R1437 is ranked at the 99.2nd percentile of risk (tool: get_failure_risk) but remains below the review cutoff (0.0988), so it is not prioritized for immediate review.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W000000 defect class is 'none' with confidence 0.9997. | `get_defect_class` |
| 2 | Run R1437 failure risk is 0.0385, rank_pct_in_period is 0.9915, and flagged_for_review is false. | `get_failure_risk` |
| 3 | No SPC alerts exist for run R1437. | `get_spc_alerts` |
| 4 | Defect guide for class 'none' lists only family 'none' and states no root-cause hypothesis is needed. | `lookup_defect_guide` |

## Self-check (grounding)
- 20/20 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W000000)`: ok
- `get_similar_wafers(wafer_id=W000000)`: ok
- `get_failure_risk(run_id=R1437)`: ok
- `get_top_sensors(run_id=R1437)`: ok
- `get_spc_alerts(run_id=R1437)`: ok
- `lookup_defect_guide(defect_class=none)`: ok