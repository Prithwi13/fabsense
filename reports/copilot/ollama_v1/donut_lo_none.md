# 8D draft, D2-D5: wafer W007934 / run R1483

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W007934 exhibits a 'Donut' defect pattern with high confidence (0.9955). The associated run R1483 shows no SPC alerts and is not flagged for review based on current risk ranking, though the defect class itself triggers a send-to-review recommendation.

## D3. Containment ideas (interim, for human decision)
- Hold wafer W007934 pending root-cause verification.
- Review run R1483 sensor logs despite lack of SPC alerts.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | CMP process non-uniformity (e.g., pad or retaining-ring wear) causing ring-shaped defects. | CMP | high | Defect class identified as 'Donut' with 99.55% probability from get_defect_class.; Defect guide lists 'CMP' as a primary family for ring-shaped non-uniformity. |
| 2 | Deposition process anomaly (e.g., gas-distribution or showerhead pattern) causing ring-shaped defects. | deposition | high | Defect class identified as 'Donut' with 99.55% probability from get_defect_class.; Defect guide lists 'deposition' as a primary family for ring-shaped non-uniformity. |
| 3 | Thermal process anomaly (e.g., ring-shaped thermal profile) causing ring-shaped defects. | thermal | high | Defect class identified as 'Donut' with 99.55% probability from get_defect_class.; Defect guide lists 'thermal' as a primary family for ring-shaped non-uniformity. |
| 4 | Etch process anomaly (e.g., gas-distribution or showerhead pattern) causing ring-shaped defects. | etch | high | Defect class identified as 'Donut' with 99.55% probability from get_defect_class.; Defect guide lists 'etch' as a primary family for ring-shaped non-uniformity. |

## D5. Suggested checks
- Perform radial profile measurements at the specific ring radius to verify process non-uniformity.
- Inspect CMP pads and retaining rings for wear patterns consistent with the defect radius.
- Review deposition gas-distribution maps and showerhead condition logs for run R1483.
- Analyze thermal uniformity data across the wafer map for run R1483.
- Compare the ring radius stability across similar wafers (W007906, W007905, W007907, W278977, W278981) to determine if the defect is systematic or isolated.

## Limitations
- Run R1483 has no SPC alerts; sensor values (s059: 0.2327, s460: 14.7246, etc.) are provided but do not indicate an out-of-control condition.
- Failure risk for run R1483 is ranked at the top of the period (1.0%) but was not flagged for review based on the static model's cutoff (0.0988).
- The defect class 'Donut' is highly confident, but the specific physical cause among CMP, deposition, thermal, or etch requires manual verification.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W007934 defect class is 'Donut' with confidence 0.9955. | `get_defect_class` |
| 2 | Run R1483 has zero SPC alerts. | `get_spc_alerts` |
| 3 | Run R1483 failure risk is 0.0314, ranked at 1.0% of the period, and not flagged for review. | `get_failure_risk` |
| 4 | Top sensors for run R1483 include s059 (0.2327), s460 (14.7246), s562 (271.466), s130 (0.6543), and s417 (11.3917). | `get_top_sensors` |
| 5 | Defect guide for 'Donut' lists cause families: CMP, deposition, thermal, etch. | `lookup_defect_guide` |
| 6 | Five similar wafers (W007906, W007905, W007907, W278977, W278981) are all labeled 'Donut' with cosine similarity > 0.98. | `get_similar_wafers` |

## Self-check (grounding)
- 47/47 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W007934)`: ok
- `get_similar_wafers(wafer_id=W007934)`: ok
- `get_failure_risk(run_id=R1483)`: ok
- `get_top_sensors(run_id=R1483)`: ok
- `get_spc_alerts(run_id=R1483)`: ok
- `lookup_defect_guide(defect_class=Donut)`: ok