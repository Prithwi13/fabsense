# 8D draft, D2-D5: wafer W000000 / run R1437

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:4b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W000000 shows a defect class of 'none' with 99.97% confidence. Run R1437 has no SPC alerts and is ranked in the top 99.2% of runs by risk (among the least risky).

## D3. Containment ideas (interim, for human decision)
- No containment actions are required as the defect class is 'none' and the run is not flagged for review.
- Continue standard process monitoring.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Isolated failures represent expected background yield loss. | none | high | Wafer defect class is 'none' with 0.9997 probability (assess: confidence 0.9997).; Defect guide states: 'Isolated failures are expected background yield loss' for class 'none'. |

## D5. Suggested checks
- Review the wafer map visually to confirm defects are truly isolated and not part of a subtle pattern missed by the classifier.
- Check if any specific process steps in the wafer's recipe have known historical yield drops associated with 'none' class events.

## Limitations
- The defect guide provides no root-cause hypotheses for class 'none'.
- Run R1437 has no SPC alerts, so sensor analysis cannot identify a specific process deviation linked to the wafer's isolated defects.
- The run is in the top 99.2% of risk (least risky), meaning it is outside the review budget.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W000000 defect class is 'none' with 0.9997 confidence. | `get_defect_class` |
| 2 | Run R1437 has no SPC alerts. | `get_spc_alerts` |
| 3 | Run R1437 is in the top 99.2% of runs by risk (among the least risky) and is not flagged for review. | `get_failure_risk` |
| 4 | Defect guide states 'Isolated failures are expected background yield loss' for class 'none'. | `lookup_defect_guide` |

## Self-check (grounding, separation)
- 13/13 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W000000)`: ok
- `get_similar_wafers(wafer_id=W000000)`: ok
- `get_failure_risk(run_id=R1437)`: ok
- `get_top_sensors(run_id=R1437)`: ok
- `get_spc_alerts(run_id=R1437)`: ok
- `lookup_defect_guide(defect_class=none)`: ok