# 8D draft, D2-D5: wafer W005206 / run R1465

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W005206 exhibits a defect classified as 'Scratch' with high confidence (0.9904). The associated run R1465 shows an elevated failure-risk rank (94.0th percentile) but was not flagged for review by the static model. One SPC alert exists on sensor s477.

## D3. Containment ideas (interim, for human decision)
- Hold wafer W005206 pending root-cause verification.
- Review run R1465 status; note it is currently outside the automated review budget despite high risk rank.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Mechanical scratching during wafer handling or transfer | handling | high | Defect class 'Scratch' identified with 99.04% confidence (tool: get_defect_class).; All five similar wafers share the same 'Scratch' label, indicating a consistent pattern rather than an outlier event (tool: get_similar_wafers).; Defect guide lists 'handling' as a primary family for scratch defects (tool: lookup_defect_guide). |
| 2 | CMP scratches from debris or pad conditioning | CMP | high | Defect class 'Scratch' identified with 99.04% confidence (tool: get_defect_class).; Defect guide lists 'CMP' as a primary family for scratch defects (tool: lookup_defect_guide). |
| 3 | Direct mechanical scratching event | scratch | high | Defect class 'Scratch' identified with 99.04% confidence (tool: get_defect_class).; Defect guide lists 'scratch' as a primary family (tool: lookup_defect_guide). |

## D5. Suggested checks
- Inspect inspection images along the defect line to confirm morphology matches mechanical scratches.
- Verify handling path and transfer equipment status for wafer W005206.
- Check CMP pad/conditioner status and look for debris during the run corresponding to the defect location.
- Review SPC data for sensor s477 (alert WE3, z=-1.5113) to determine if process drift correlates with the scratch event.

## Limitations
- Run R1465 was not flagged for review by the automated system (flagged_for_review: false), though it ranks in the top 94% of risk.
- No direct causal link is established between run R1465 and wafer W005206; they are treated as separate evidence pieces per demo constraints.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Defect class is Scratch with confidence 0.9904 | `get_defect_class` |
| 2 | Five similar wafers all labeled as Scratch | `get_similar_wafers` |
| 3 | Risk rank is 94.0th percentile; flagged_for_review is false | `get_failure_risk` |
| 4 | One SPC alert on sensor s477 (rule WE3, value 3.1062) | `get_spc_alerts` |
| 5 | Cause families for Scratch are handling, CMP, scratch | `lookup_defect_guide` |

## Self-check (grounding)
- 21/21 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W005206)`: ok
- `get_similar_wafers(wafer_id=W005206)`: ok
- `get_failure_risk(run_id=R1465)`: ok
- `get_top_sensors(run_id=R1465)`: ok
- `get_spc_alerts(run_id=R1465)`: ok
- `lookup_defect_guide(defect_class=Scratch)`: ok