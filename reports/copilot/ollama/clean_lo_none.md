# 8D draft, D2-D5: wafer W000000 / run R1437

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W000000 shows no failure pattern (defect_class: none) with high confidence (0.9997). Run R1437 is ranked in the top 99.2% of runs by risk (among the least risky), has zero SPC alerts, and all top sensors indicate values that lower risk. The defect guide for class 'none' states no root-cause hypothesis is needed as isolated failures are expected background yield loss.

## D3. Containment ideas (interim, for human decision)
- No containment actions required. The wafer pattern indicates no failure, and the run shows no SPC alerts or high-risk indicators.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|

## D5. Suggested checks
- Verify that the 'none' classification aligns with process expectations for this step (e.g., confirm no hidden pattern was missed by visual inspection if manual review is standard).
- Confirm that Run R1437's sensor values (s059, s033, s562, s445, s130) remain within control limits and do not drift toward thresholds in subsequent runs.

## Limitations
- The defect class 'none' precludes specific root-cause hypotheses from the defect guide; no family-based checks (e.g., particle, etch, deposition) are applicable.
- Run R1437 is not flagged for review and sits in the lowest-risk segment of the period; no sensor anomalies or SPC violations were detected.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W000000 defect class is 'none' with confidence 0.9997. | `get_defect_class` |
| 2 | Run R1437 risk score is 0.0385, ranked in the top 99.2% of runs by risk (least risky). | `get_failure_risk` |
| 3 | Run R1437 has zero SPC alerts. | `get_spc_alerts` |
| 4 | Top sensors for Run R1437 (s059, s033, s562, s445, s130) all show values that lower risk. | `get_top_sensors` |
| 5 | Defect guide for class 'none' lists only the family 'none' and states no root-cause hypothesis is needed. | `lookup_defect_guide` |

## Self-check (grounding, separation)
- 23/23 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W000000)`: ok
- `get_similar_wafers(wafer_id=W000000)`: ok
- `get_failure_risk(run_id=R1437)`: ok
- `get_top_sensors(run_id=R1437)`: ok
- `get_spc_alerts(run_id=R1437)`: ok
- `lookup_defect_guide(defect_class=none)`: ok