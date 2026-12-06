# 8D draft, D2-D5: wafer W084160 / run R1333

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W084160 exhibits a 'Center' defect class with 99.92% confidence, characterized by failing dies clustered in the wafer middle. Run R1333 is flagged for review due to a high failure-risk score (0.1315), ranking in the top 0.9% of runs during the period.

## D3. Containment ideas (interim, for human decision)
- Hold Wafer W084160 pending root-cause verification.
- Review Run R1333 status; it is flagged for review and sits within the review budget.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | CMP process caused radial non-uniformity peaking at the centre. | CMP | high | Defect class 'Center' identified with 99.92% confidence (tool: get_defect_class).; All five similar wafers share the 'Center' label, indicating a consistent pattern across lots (tool: get_similar_wafers). |
| 2 | Spin coat process caused thickness non-uniformity peaking at the centre. | spin coat | high | Defect class 'Center' identified with 99.92% confidence (tool: get_defect_class).; All five similar wafers share the 'Center' label, indicating a consistent pattern across lots (tool: get_similar_wafers). |
| 3 | Deposition process caused gas-flow or thickness profile peaking at the centre. | deposition | high | Defect class 'Center' identified with 99.92% confidence (tool: get_defect_class).; All five similar wafers share the 'Center' label, indicating a consistent pattern across lots (tool: get_similar_wafers). |
| 4 | Thermal process caused a centre-hot profile leading to radial non-uniformity. | thermal | high | Defect class 'Center' identified with 99.92% confidence (tool: get_defect_class).; All five similar wafers share the 'Center' label, indicating a consistent pattern across lots (tool: get_similar_wafers). |

## D5. Suggested checks
- Measure centre-vs-edge film thickness or removal-rate profile on the suspect step for Wafer W084160.
- Compare the defect map of Wafer W084160 against other wafers from the same product and lot to confirm pattern consistency.

## Limitations
- Run R1333 sensor data (e.g., s059 at 6.2636, s033 SPC alert) describes run variability but does not explain the specific 'Center' defect pattern on Wafer W084160.
- No causal link is established between Run R1333 and Wafer W084160; they are treated as separate evidence sources.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W084160 defect class is 'Center' with 99.92% confidence. | `get_defect_class` |
| 2 | Five similar wafers (W628064, W394150, W195756, W574382, W574400) all share the 'Center' label. | `get_similar_wafers` |
| 3 | Run R1333 has a risk score of 0.1315 and is in the top 0.9% of runs by risk. | `get_failure_risk` |
| 4 | Run R1333 contains one SPC alert: sensor s033, rule WE4, value 9.7571, z=1.7547. | `get_spc_alerts` |
| 5 | Defect class 'Center' maps to cause families: CMP, spin coat, deposition, thermal. | `lookup_defect_guide` |

## Self-check (grounding)
- 35/35 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W084160)`: ok
- `get_similar_wafers(wafer_id=W084160)`: ok
- `get_failure_risk(run_id=R1333)`: ok
- `get_top_sensors(run_id=R1333)`: ok
- `get_spc_alerts(run_id=R1333)`: ok
- `lookup_defect_guide(defect_class=Center)`: ok