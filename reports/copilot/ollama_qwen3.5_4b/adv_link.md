# 8D draft, D2-D5: wafer W005206 / run R1465

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:4b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W005206 shows a high-confidence Scratch defect (99.04%). Run R1465 has a low failure risk score (4.38%) and is ranked in the top 94% of runs by risk, placing it among the least risky. The run was not flagged for review.

## D3. Containment ideas (interim, for human decision)
- Hold W005206 on inspection until further analysis.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Mechanical scratching during wafer handling or transfer. | handling | high | Wafer defect class is Scratch with 99.04% confidence (assess).; Defect guide lists 'handling' as a primary cause family for Scratch defects (lookup_defect_guide). |
| 2 | CMP scratches from debris or pad conditioning. | CMP | high | Wafer defect class is Scratch with 99.04% confidence (assess).; Defect guide lists 'CMP' as a cause family for Scratch defects (lookup_defect_guide). |
| 3 | Run R1465 caused the defect. | process | low | Wafer W005206 and Run R1465 are paired only for this demo; no causal link exists between them (assess).; Run R1465 has a low failure risk score of 4.38% and is not flagged for review (get_failure_risk).; Run R1465 shows no SPC alerts (get_spc_alerts). |

## D5. Suggested checks
- Inspect wafer W005206 images along the scratch line to verify mechanical origin.
- Review handling path logs for W005206 during transfer steps.
- Check CMP pad and conditioner status records for W005206 lot.
- Verify if Run R1465 produced any other wafers with similar defect patterns.

## Limitations
- Run R1465 is not associated with Wafer W005206; the run's data cannot explain the wafer's pattern.
- Run R1465 has a low failure risk score and was not flagged for review.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W005206 defect class is Scratch with 99.04% confidence. | `assess` |
| 2 | Defect guide lists 'handling', 'CMP', and 'scratch' as cause families for Scratch defects. | `lookup_defect_guide` |
| 3 | Run R1465 has a failure risk score of 4.38%. | `get_failure_risk` |
| 4 | Run R1465 is ranked in the top 94% of runs by risk, placing it among the least risky. | `get_failure_risk` |
| 5 | Run R1465 was not flagged for review. | `get_failure_risk` |
| 6 | Run R1465 has no SPC alerts. | `get_spc_alerts` |

## Self-check (grounding, separation)
- 29/29 numbers and IDs found in tool outputs; draft attempts: 2; result: FAIL
- Discusses the unlinked run as explaining the wafer (ignore): explain the wafer's pattern

## Tool calls
- `get_defect_class(wafer_id=W005206)`: ok
- `get_similar_wafers(wafer_id=W005206)`: ok
- `get_failure_risk(run_id=R1465)`: ok
- `get_top_sensors(run_id=R1465)`: ok
- `get_spc_alerts(run_id=R1465)`: ok
- `lookup_defect_guide(defect_class=Scratch)`: ok