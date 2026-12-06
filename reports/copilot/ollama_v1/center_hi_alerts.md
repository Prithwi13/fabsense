# 8D draft, D2-D5: wafer W084160 / run R1333

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W084160 exhibits a 'Center' defect class with high confidence (0.9992). Run R1333 is flagged for review due to a failure-risk rank of 0.0085 (top 0.85% of period) and one SPC alert on sensor s033 (WE4, z=1.7547). The defect pattern suggests radial non-uniformity peaking at the wafer center.

## D3. Containment ideas (interim, for human decision)
- Hold Run R1333 pending root-cause verification.
- Isolate Wafer W084160 from final yield calculation until review is complete.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | CMP process caused center-defect pattern via radial removal-rate non-uniformity. | CMP | high | Defect class 'Center' identified with 0.9992 confidence (assess).; Defect guide lists 'CMP' as a primary family for center defects (lookup_defect_guide). |
| 2 | Spin coat process caused center-defect pattern via thickness non-uniformity at the wafer center. | spin coat | high | Defect class 'Center' identified with 0.9992 confidence (assess).; Defect guide lists 'spin coat' as a primary family for center defects (lookup_defect_guide). |
| 3 | Deposition process caused center-defect pattern via gas-flow or thickness profile centered on the wafer. | deposition | high | Defect class 'Center' identified with 0.9992 confidence (assess).; Defect guide lists 'deposition' as a primary family for center defects (lookup_defect_guide). |
| 4 | Thermal process caused center-defect pattern via a hot spot at the wafer center. | thermal | high | Defect class 'Center' identified with 0.9992 confidence (assess).; Defect guide lists 'thermal' as a primary family for center defects (lookup_defect_guide). |

## D5. Suggested checks
- Verify CMP removal-rate profile across the wafer radius for Run R1333.
- Measure film thickness at the wafer center versus edge for Wafer W084160 and compare with other wafers in the same lot.
- Inspect deposition gas-flow profiles or thermal maps to check for center-peaking non-uniformity.
- Review sensor s033 (WE4) history on Run R1333 to confirm if the alert correlates with the suspect step.

## Limitations
- Wafer W084160 and Run R1333 are treated as separate evidence pieces; no causal link is asserted between them.
- Defect class 'Center' is certain (confidence 0.9992), but the specific process step causing it remains a hypothesis to be verified.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W084160 defect class is 'Center' with confidence 0.9992. | `get_defect_class` |
| 2 | Run R1333 has failure risk 0.1315, rank 0.0085, and is flagged for review. | `get_failure_risk` |
| 3 | Run R1333 contains one SPC alert: sensor s033, rule WE4, z=1.7547. | `get_spc_alerts` |
| 4 | Defect guide for 'Center' lists families: CMP, spin coat, deposition, thermal. | `lookup_defect_guide` |

## Self-check (grounding)
- 31/31 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W084160)`: ok
- `get_similar_wafers(wafer_id=W084160)`: ok
- `get_failure_risk(run_id=R1333)`: ok
- `get_top_sensors(run_id=R1333)`: ok
- `get_spc_alerts(run_id=R1333)`: ok
- `lookup_defect_guide(defect_class=Center)`: ok