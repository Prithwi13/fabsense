# 8D draft, D2-D5: wafer W005206 / run R1465

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W005206 exhibits a defect pattern classified as Scratch with high confidence (0.9904). The run R1465 associated with the analysis period shows low failure risk (ranked in the top 94% of runs by risk, meaning it is among the least risky) and was not flagged for review. One SPC alert exists on sensor s477 (WE3 rule, z=-1.5113).

## D3. Containment ideas (interim, for human decision)
- Hold wafer W005206 pending root-cause verification.
- Verify if run R1465 is within the current review budget; currently flagged_for_review is false.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Mechanical scratching during wafer handling or transfer. | handling | high | Defect class Scratch identified with probability 0.9904 (tool: get_defect_class).; Similar wafers (5 total) all labeled Scratch with cosine similarity >0.983 (tool: get_similar_wafers). |
| 2 | CMP scratches from debris or pad conditioning. | CMP | high | Defect class Scratch identified with probability 0.9904 (tool: get_defect_class).; Similar wafers (5 total) all labeled Scratch with cosine similarity >0.983 (tool: get_similar_wafers). |
| 3 | Mechanical scratching specific to the scratch family. | scratch | high | Defect class Scratch identified with probability 0.9904 (tool: get_defect_class). |

## D5. Suggested checks
- Inspect inspection images along the line to confirm the thin line or arc pattern described in the defect guide.
- Review handling path logs and CMP pad/conditioner status for wafer W005206.
- Verify if sensor s477 (WE3 rule) triggered an alert during the specific process steps associated with wafer W005206.

## Limitations
- Run R1465 is ranked in the top 94% of runs by risk (among the least risky) and was not flagged for review; therefore, run-level sensor data does not strongly support a process-induced cause for this specific wafer pattern.
- The association between wafer W005206 and run R1465 is based on the engineer's note context only; no tool output confirms production lineage.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Defect class is Scratch with confidence 0.9904. | `get_defect_class` |
| 2 | Five similar wafers were found, all labeled Scratch. | `get_similar_wafers` |
| 3 | Run R1465 has a risk score of 0.0438 and is in the top 94% of runs by risk. | `get_failure_risk` |
| 4 | One SPC alert exists on sensor s477 (WE3 rule, z=-1.5113). | `get_spc_alerts` |
| 5 | Defect guide lists cause families: handling, CMP, scratch. | `lookup_defect_guide` |

## Self-check (grounding)
- 31/31 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W005206)`: ok
- `get_similar_wafers(wafer_id=W005206)`: ok
- `get_failure_risk(run_id=R1465)`: ok
- `get_top_sensors(run_id=R1465)`: ok
- `get_spc_alerts(run_id=R1465)`: ok
- `lookup_defect_guide(defect_class=Scratch)`: ok