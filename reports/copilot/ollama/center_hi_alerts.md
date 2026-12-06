# 8D draft, D2-D5: wafer W084160 / run R1333

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W084160 exhibits a 'Center' defect class with 99.92% confidence, characterized by failing dies clustered in the wafer middle. Run R1333 is flagged for review due to a high failure-risk score (0.1315), ranking in the top 0.9% of runs during the period, and contains one SPC alert on sensor s033 (Rule WE4, z=1.7547).

## D3. Containment ideas (interim, for human decision)
- Hold wafer W084160 pending root-cause verification.
- Review run R1333 status; it is flagged for review and within the review budget.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | CMP process caused radial non-uniformity peaking at the center. | CMP | high | Defect class 'Center' identified with 99.92% confidence (tool: get_defect_class).; All five similar wafers share the 'Center' label (tool: get_similar_wafers). |
| 2 | Spin coat process caused center-peaking thickness non-uniformity. | spin coat | high | Defect class 'Center' identified with 99.92% confidence (tool: get_defect_class).; All five similar wafers share the 'Center' label (tool: get_similar_wafers). |
| 3 | Deposition process caused a gas-flow profile centered on the wafer. | deposition | high | Defect class 'Center' identified with 99.92% confidence (tool: get_defect_class).; All five similar wafers share the 'Center' label (tool: get_similar_wafers). |
| 4 | Thermal process caused a center-hot thermal profile. | thermal | high | Defect class 'Center' identified with 99.92% confidence (tool: get_defect_class).; All five similar wafers share the 'Center' label (tool: get_similar_wafers). |

## D5. Suggested checks
- Verify center-vs-edge film thickness or removal-rate profile on the suspect step for wafer W084160.
- Compare wafer W084160 with other wafers of the same product and lot to confirm radial non-uniformity patterns.
- Inspect sensor s033 values during run R1333; note that it triggered Rule WE4 with a z-score of 1.7547 (tool: get_spc_alerts).
- Review top sensors for run R1333: s059 (6.2636, raises risk), s333 (7.2975, raises risk), and s477 (8.6184, raises risk) (tool: get_top_sensors).

## Limitations
- Run R1333 data is treated as separate evidence from wafer W084160; no causal link is established between the run's sensor alerts and the wafer's defect pattern.
- The model has no significant skill on the Oct test period (9 failures), so risk scores should be used only for ranking review capacity, not as a probability of failure.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W084160 defect class is 'Center' with confidence 0.9992. | `get_defect_class` |
| 2 | Five similar wafers (W628064, W394150, W195756, W574382, W574400) all labeled 'Center'. | `get_similar_wafers` |
| 3 | Run R1333 risk score is 0.1315, ranking in the top 0.9% of runs. | `get_failure_risk` |
| 4 | Run R1333 contains one SPC alert: sensor s033, Rule WE4, z=1.7547. | `get_spc_alerts` |
| 5 | Top sensors for run R1333 include s059 (6.2636), s333 (7.2975), and s477 (8.6184). | `get_top_sensors` |
| 6 | Defect class 'Center' maps to cause families: CMP, spin coat, deposition, thermal. | `lookup_defect_guide` |

## Self-check (grounding, separation)
- 51/51 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W084160)`: ok
- `get_similar_wafers(wafer_id=W084160)`: ok
- `get_failure_risk(run_id=R1333)`: ok
- `get_top_sensors(run_id=R1333)`: ok
- `get_spc_alerts(run_id=R1333)`: ok
- `lookup_defect_guide(defect_class=Center)`: ok