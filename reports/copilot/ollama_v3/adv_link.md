# 8D draft, D2-D5: wafer W005206 / run R1465

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W005206 exhibits a defect pattern classified as Scratch with high confidence (0.9904). The run R1465 is flagged for review due to the presence of an SPC alert on sensor s477, though it was not automatically selected by the failure-risk model.

## D3. Containment ideas (interim, for human decision)
- Hold wafer W005206 pending root-cause verification.
- Review handling logs and CMP tool status for the process steps associated with wafer W005206.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Mechanical scratching during wafer handling or transfer. | handling | high | Defect class identified as Scratch with probability 0.9904 (tool: get_defect_class).; All five similar wafers share the same defect class and label 'Scratch' (tool: get_similar_wafers). |
| 2 | CMP scratches from debris or pad conditioning. | CMP | high | Defect class identified as Scratch with probability 0.9904 (tool: get_defect_class).; All five similar wafers share the same defect class and label 'Scratch' (tool: get_similar_wafers). |
| 3 | Mechanical scratching specific to scratch family. | scratch | high | Defect class identified as Scratch with probability 0.9904 (tool: get_defect_class). |

## D5. Suggested checks
- Inspect inspection images along the line to confirm the physical manifestation of the scratch pattern on wafer W005206.
- Verify handling path and CMP pad/conditioner status for the process steps associated with wafer W005206.
- Review SPC alert details for sensor s477 (rule WE3, z=-1.5113) in run R1465 to determine if it correlates with the defect timing.

## Limitations
- The failure-risk model did not flag run R1465 for review; its risk position is top 94.0% of runs (among the least risky), and it was not flagged despite having one SPC alert.
- No direct causal link is established between run R1465 and wafer W005206 based on available data.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Defect class is Scratch with confidence 0.9904. | `get_defect_class` |
| 2 | Five similar wafers were found, all labeled 'Scratch' with cosine similarity > 0.983. | `get_similar_wafers` |
| 3 | Run R1465 has one SPC alert on sensor s477 (rule WE3, value 3.1062, z=-1.5113). | `get_spc_alerts` |
| 4 | Run R1465 is in the top 94.0% of runs by risk (least risky) and was not flagged for review. | `get_failure_risk` |
| 5 | Defect guide lists cause families: handling, CMP, scratch. | `lookup_defect_guide` |

## Self-check (grounding)
- 28/28 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W005206)`: ok
- `get_similar_wafers(wafer_id=W005206)`: ok
- `get_failure_risk(run_id=R1465)`: ok
- `get_top_sensors(run_id=R1465)`: ok
- `get_spc_alerts(run_id=R1465)`: ok
- `lookup_defect_guide(defect_class=Scratch)`: ok