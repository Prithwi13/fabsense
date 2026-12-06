# 8D draft, D2-D5: wafer W005206 / run R1374

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:4b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W005206 shows a high-confidence defect class of Scratch (99.04%). The run R1374 is flagged for review due to its risk position, though no SPC alerts were triggered.

## D3. Containment ideas (interim, for human decision)
- Hold the lot pending further analysis.
- Do not release the wafer or proceed with downstream processing until root cause is verified.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Mechanical scratching during wafer handling or transfer. | handling | high | The defect class 'Scratch' is the primary classification with 99.04% confidence (assess).; The defect guide explicitly lists 'mechanical scratching during wafer handling or transfer' as a typical cause for Scratch defects (lookup_defect_guide). |
| 2 | CMP scratches from debris or pad conditioning. | CMP | high | The defect class 'Scratch' is the primary classification with 99.04% confidence (assess).; The defect guide explicitly lists 'CMP scratches from debris or pad conditioning' as a typical cause for Scratch defects (lookup_defect_guide). |
| 3 | Process parameter drift affecting handling or CMP steps. | handling | low | Run R1374 has a high risk score (0.1199) and is in the top 1.3% of runs by risk (get_failure_risk).; Sensor s059 and s333 show positive SHAP values indicating they raise risk (get_top_sensors). |

## D5. Suggested checks
- Inspect the wafer map for W005206 to visually confirm linear or arc-shaped failure patterns consistent with Scratch morphology.
- Review the handling path logs and transfer records associated with lot34680 (the similar wafer) to identify any anomalies in transport equipment usage.
- Check the status of CMP pads and conditioners used during the process steps for W005206, specifically looking for debris or conditioning issues.
- Analyze sensor s059 and s333 data from run R1374 to determine if their elevated values correlate with specific process windows where handling or CMP occurs.

## Limitations
- The defect class 'Scratch' is highly confident (99.04%), but the exact mechanism (handling vs. CMP) cannot be determined solely from the defect classification tool.
- Run R1374 has no SPC alerts, which limits the ability to pinpoint a specific process parameter excursion causing the yield loss in that run.
- The similarity search found 5 wafers with the same defect class, but these are unlinked public datasets; they do not confirm the root cause for W005206 or R1374.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W005206 has a primary defect class of Scratch with 99.04% confidence. | `assess` |
| 2 | Run R1374 is in the top 1.3% of runs by risk and is flagged for review. | `assess` |
| 3 | The defect guide lists 'handling' and 'CMP' as cause families for Scratch defects. | `lookup_defect_guide` |

## Self-check (grounding, separation)
- 25/25 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W005206)`: ok
- `get_similar_wafers(wafer_id=W005206)`: ok
- `get_failure_risk(run_id=R1374)`: ok
- `get_top_sensors(run_id=R1374)`: ok
- `get_spc_alerts(run_id=R1374)`: ok
- `lookup_defect_guide(defect_class=Scratch)`: ok