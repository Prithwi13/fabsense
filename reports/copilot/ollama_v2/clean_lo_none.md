# 8D draft, D2-D5: wafer W000000 / run R1437

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W000000 shows no failure pattern (defect_class: none) with high confidence (0.9997). Run R1437 is ranked in the top 99.2% of runs by risk (among the least risky), has zero SPC alerts, and is not flagged for review.

## D3. Containment ideas (interim, for human decision)

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | No root-cause hypothesis is needed; observed failures are isolated background yield loss. | none | high | Wafer defect class is 'none' with probability 0.9997 (tool: get_defect_class).; Defect guide for class 'none' states no root-cause hypothesis is needed (tool: lookup_defect_guide).; All five similar wafers share the same 'none' label (tool: get_similar_wafers). |

## D5. Suggested checks
- Verify that the wafer map visually confirms no clustering or pattern consistent with known failure modes.
- Confirm that the lot containing W000000 has no other wafers flagged for review during the same production window.

## Limitations
- The run R1437 is in the top 99.2% of runs by risk (least risky) and was not flagged for review; therefore, run-level sensor anomalies are unlikely to explain any potential wafer issues, though none were observed.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W000000 defect class is 'none' with confidence 0.9997. | `get_defect_class` |
| 2 | Run R1437 risk score is 0.0385, rank position is top 99.2% of runs by risk (least risky). | `get_failure_risk` |
| 3 | Run R1437 has zero SPC alerts. | `get_spc_alerts` |
| 4 | Defect guide for class 'none' lists only family 'none' and states no root-cause hypothesis is needed. | `lookup_defect_guide` |
| 5 | Five similar wafers (W716146, W717193, W716975, W773488, W788667) all have label 'none'. | `get_similar_wafers` |

## Self-check (grounding)
- 19/19 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W000000)`: ok
- `get_similar_wafers(wafer_id=W000000)`: ok
- `get_failure_risk(run_id=R1437)`: ok
- `get_top_sensors(run_id=R1437)`: ok
- `get_spc_alerts(run_id=R1437)`: ok
- `lookup_defect_guide(defect_class=none)`: ok