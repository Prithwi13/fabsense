# 8D draft, D2-D5: wafer W005206 / run R1374

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W005206 exhibits a defect pattern classified as 'Scratch' with high confidence (0.9904). The associated run R1374 is flagged for review due to a failure-risk score of 0.1199, which exceeds the cutoff of 0.0988 and ranks in the top 1.28% of runs for the period.

## D3. Containment ideas (interim, for human decision)
- Hold wafer W005206 pending root-cause verification.
- Review run R1374 status; it is flagged for review but no SPC alerts were generated.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Mechanical scratching during wafer handling or transfer. | handling | high | Defect class 'Scratch' identified with 99.04% confidence (tool: get_defect_class).; All five similar wafers (W552135, W649726, W791599, W730241, W793528) are labeled 'Scratch' with cosine similarity > 0.983 (tool: get_similar_wafers).; Defect guide lists 'handling' as a primary cause family for scratches (tool: lookup_defect_guide). |
| 2 | CMP-induced scratches from debris or pad conditioning. | CMP | high | Defect class 'Scratch' identified with 99.04% confidence (tool: get_defect_class).; Defect guide lists 'CMP' as a primary cause family for scratches (tool: lookup_defect_guide). |
| 3 | Direct mechanical scratching event. | scratch | high | Defect class 'Scratch' identified with 99.04% confidence (tool: get_defect_class).; Defect guide lists 'scratch' as a primary cause family (tool: lookup_defect_guide). |

## D5. Suggested checks
- Inspect wafer W005206 using high-resolution imaging to locate the scratch pattern and correlate with handling paths.
- Verify the status of the handling path and CMP pad/conditioner during run R1374 (time: 2008-10-06 18:55:00).
- Review sensor logs for s059 (value: 4.7282) and s333 (value: 7.8942), which contributed positively to the failure risk score.

## Limitations
- Run R1374 shows no SPC alerts despite being flagged for high failure risk; sensor values do not indicate an out-of-control condition.
- The defect class is derived from a model with 99.04% confidence, but the specific physical origin (handling vs. CMP) requires visual confirmation.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W005206 defect class is Scratch with confidence 0.9904. | `get_defect_class` |
| 2 | Run R1374 failure risk is 0.1199, ranking in the top 1.28% of runs. | `get_failure_risk` |
| 3 | Top contributing sensors to run risk are s059 (4.7282) and s333 (7.8942). | `get_top_sensors` |
| 4 | No SPC alerts were generated for run R1374. | `get_spc_alerts` |
| 5 | Defect guide identifies 'handling', 'CMP', and 'scratch' as cause families. | `lookup_defect_guide` |
| 6 | Five similar wafers (W552135, W649726, W791599, W730241, W793528) are all labeled 'Scratch'. | `get_similar_wafers` |

## Self-check (grounding)
- 46/46 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W005206)`: ok
- `get_similar_wafers(wafer_id=W005206)`: ok
- `get_failure_risk(run_id=R1374)`: ok
- `get_top_sensors(run_id=R1374)`: ok
- `get_spc_alerts(run_id=R1374)`: ok
- `lookup_defect_guide(defect_class=Scratch)`: ok