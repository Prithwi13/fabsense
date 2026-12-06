# 8D draft, D2-D5: wafer W005206 / run R1374

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W005206 exhibits a defect pattern classified as 'Scratch' with high confidence (0.9904). The run R1374 is flagged for review due to a high failure-risk score (0.1199), ranking in the top 1.3% of runs by risk during the period, though no SPC alerts were generated.

## D3. Containment ideas (interim, for human decision)
- Hold wafer W005206 pending root-cause verification.
- Review run R1374 status and sensor logs.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Mechanical scratching during wafer handling or transfer. | handling | high | Defect class 'Scratch' identified with 99.04% confidence (tool: get_defect_class).; All five similar wafers (W552135, W649726, W791599, W730241, W793528) are labeled 'Scratch' with cosine similarity > 0.98 (tool: get_similar_wafers).; Defect guide lists 'handling' as a primary cause family for scratches (tool: lookup_defect_guide). |
| 2 | CMP scratches from debris or pad conditioning. | CMP | high | Defect class 'Scratch' identified with 99.04% confidence (tool: get_defect_class).; Defect guide lists 'CMP' as a primary cause family for scratches (tool: lookup_defect_guide). |
| 3 | Mechanical scratching from dedicated scratch processes. | scratch | high | Defect class 'Scratch' identified with 99.04% confidence (tool: get_defect_class).; Defect guide lists 'scratch' as a primary cause family (tool: lookup_defect_guide). |

## D5. Suggested checks
- Inspect wafer W005206 using high-resolution imaging to locate the scratch pattern and correlate with handling paths or CMP steps.
- Verify the status of handling equipment (loaders, carriers) used for wafer W005206.
- Review CMP pad condition and conditioner status during the processing of wafer W005206.
- Examine sensor s059 (value: 4.7282) and s333 (value: 7.8942) from run R1374, as these raised risk in the model, to check for anomalies consistent with mechanical or CMP issues.

## Limitations
- Run R1374 shows no SPC alerts (tool: get_spc_alerts returned empty list), so sensor deviations are not flagged by standard control limits.
- The failure-risk score for run R1374 is a ranking metric (top 1.3% of runs) and does not indicate the probability that this specific run caused the defect on wafer W005206.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W005206 is classified as 'Scratch' with confidence 0.9904. | `get_defect_class` |
| 2 | Run R1374 has a risk score of 0.1199 and ranks in the top 1.3% of runs by risk. | `get_failure_risk` |
| 3 | Run R1374 generated zero SPC alerts. | `get_spc_alerts` |
| 4 | Top sensors for run R1374 are s562 (272.998), s059 (4.7282), s333 (7.8942), s460 (37.7657), and s247 (null). | `get_top_sensors` |
| 5 | Defect guide for 'Scratch' lists cause families: handling, CMP, scratch. | `lookup_defect_guide` |

## Self-check (grounding)
- 44/44 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W005206)`: ok
- `get_similar_wafers(wafer_id=W005206)`: ok
- `get_failure_risk(run_id=R1374)`: ok
- `get_top_sensors(run_id=R1374)`: ok
- `get_spc_alerts(run_id=R1374)`: ok
- `lookup_defect_guide(defect_class=Scratch)`: ok