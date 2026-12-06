# 8D draft, D2-D5: wafer W005206 / run R1374

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W005206 exhibits a defect pattern classified as 'Scratch' with high confidence (0.9904). The run R1374 associated with the analysis period is flagged for review due to a high failure-risk score (0.1199), ranking in the top 1.3% of runs by risk during the test period.

## D3. Containment ideas (interim, for human decision)
- Hold wafer W005206 pending root-cause verification.
- Review handling logs and CMP process records for steps corresponding to the scratch pattern on W005206.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Mechanical scratching during wafer handling or transfer. | handling | high | Defect class 'Scratch' identified with 99.04% confidence (tool: get_defect_class).; Pattern matches guide description of thin lines/arcs typical of handling scratches (tool: lookup_defect_guide). |
| 2 | CMP-induced scratches from debris or pad conditioning. | CMP | high | Defect class 'Scratch' identified with 99.04% confidence (tool: get_defect_class).; Pattern matches guide description of CMP scratches (tool: lookup_defect_guide). |
| 3 | Localized surface abrasion classified as scratch. | scratch | high | Defect class 'Scratch' identified with 99.04% confidence (tool: get_defect_class). |

## D5. Suggested checks
- Inspect wafer W005206 using high-resolution imaging to locate the scratch pattern and correlate with specific process steps.
- Verify handling path logs and transfer equipment status for the lot containing W005206.
- Review CMP pad condition, conditioner status, and debris monitoring records for the relevant process step.

## Limitations
- Run R1374 sensor data (s562, s059, s333, s460) and risk metrics are derived from a separate dataset and cannot be causally linked to wafer W005206's physical defect pattern.
- No SPC alerts were generated for run R1374 (tool: get_spc_alerts returned empty list); therefore, no process deviation evidence exists in the run data to explain the wafer defect.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W005206 defect class is Scratch with confidence 0.9904. | `get_defect_class` |
| 2 | Run R1374 has a failure risk of 0.1199 and ranks in the top 1.3% of runs by risk. | `get_failure_risk` |
| 3 | Top sensors for run R1374 are s562 (272.998), s059 (4.7282), s333 (7.8942), s460 (37.7657). | `get_top_sensors` |
| 4 | No SPC alerts were recorded for run R1374. | `get_spc_alerts` |
| 5 | Scratch defect guide lists cause families: handling, CMP, scratch. | `lookup_defect_guide` |

## Self-check (grounding)
- 34/34 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W005206)`: ok
- `get_similar_wafers(wafer_id=W005206)`: ok
- `get_failure_risk(run_id=R1374)`: ok
- `get_top_sensors(run_id=R1374)`: ok
- `get_spc_alerts(run_id=R1374)`: ok
- `lookup_defect_guide(defect_class=Scratch)`: ok