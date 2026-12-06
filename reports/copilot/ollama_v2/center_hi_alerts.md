# 8D draft, D2-D5: wafer W084160 / run R1333

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W084160 exhibits a 'Center' defect class with 99.92% confidence, characterized by failing dies clustered in the wafer middle. Run R1333 is flagged for review due to a high failure-risk score (0.1315), ranking in the top 0.9% of runs during the period. The run contains one SPC alert on sensor s033 (Rule WE4, z=1.7547).

## D3. Containment ideas (interim, for human decision)
- Hold wafer W084160 pending root-cause verification.
- Review run R1333 status; it is flagged for review and within the review budget.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | CMP process caused radial non-uniformity peaking at the center. | CMP | high | Defect class 'Center' identified with 99.92% confidence (tool: get_defect_class).; Similar wafers (W628064, W394150, W195756, W574382, W574400) all labeled 'Center' with cosine similarity > 0.9947 (tool: get_similar_wafers).; Defect guide lists 'CMP removal-rate profile' as a typical cause for Center defects (tool: lookup_defect_guide). |
| 2 | Spin coat process caused center-peaking thickness non-uniformity. | spin coat | high | Defect class 'Center' identified with 99.92% confidence (tool: get_defect_class).; Defect guide lists 'spin-coat thickness at the centre' as a typical cause for Center defects (tool: lookup_defect_guide). |
| 3 | Deposition process caused radial non-uniformity peaking at the center. | deposition | high | Defect class 'Center' identified with 99.92% confidence (tool: get_defect_class).; Defect guide lists 'deposition or gas-flow profile centred on the wafer' as a typical cause for Center defects (tool: lookup_defect_guide). |
| 4 | Thermal process caused a center-hot thermal profile. | thermal | high | Defect class 'Center' identified with 99.92% confidence (tool: get_defect_class).; Defect guide lists 'centre-hot thermal profile' as a typical cause for Center defects (tool: lookup_defect_guide). |

## D5. Suggested checks
- Verify CMP removal-rate profile comparing center vs. edge on wafer W084160.
- Verify spin-coat thickness profile comparing center vs. edge on wafer W084160.
- Verify deposition film thickness or gas-flow profile comparing center vs. edge on wafer W084160.
- Verify thermal map for a center-hot profile on wafer W084160.
- Compare wafer W084160 against similar wafers (W628064, W394150, W195756, W574382, W574400) to confirm consistent Center behavior across lots.

## Limitations
- Run R1333 sensor data (s059, s417, etc.) and SPC alert (s033) are associated with the run, not the specific wafer W084160. These cannot be used to explain the Center defect pattern on W084160.
- The failure-risk score for R1333 ranks it in the top 0.9% of runs but does not identify a specific physical cause for the wafer defect.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W084160 defect class is 'Center' with confidence 0.9992. | `get_defect_class` |
| 2 | Five similar wafers (W628064, W394150, W195756, W574382, W574400) are all labeled 'Center' with cosine similarity > 0.9947. | `get_similar_wafers` |
| 3 | Run R1333 has a failure risk of 0.1315 and is flagged for review (top 0.9% rank). | `get_failure_risk` |
| 4 | Run R1333 contains one SPC alert: sensor s033, Rule WE4, z=1.7547. | `get_spc_alerts` |
| 5 | Defect guide for 'Center' lists cause families: CMP, spin coat, deposition, thermal. | `lookup_defect_guide` |

## Self-check (grounding)
- 53/53 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W084160)`: ok
- `get_similar_wafers(wafer_id=W084160)`: ok
- `get_failure_risk(run_id=R1333)`: ok
- `get_top_sensors(run_id=R1333)`: ok
- `get_spc_alerts(run_id=R1333)`: ok
- `lookup_defect_guide(defect_class=Center)`: ok