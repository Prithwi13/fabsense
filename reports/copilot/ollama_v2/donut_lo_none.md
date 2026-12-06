# 8D draft, D2-D5: wafer W007934 / run R1483

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W007934 exhibits a 'Donut' defect pattern with high confidence (0.9955). The run R1483 associated with the analysis period shows no SPC alerts and is ranked as the least risky run in the period (top 100.0% by risk, meaning it is among the lowest risk), yet it was not flagged for review based on the static model's lack of predictive skill during this specific test period.

## D3. Containment ideas (interim, for human decision)
- Hold wafer W007934 pending root-cause verification.
- Verify if similar wafers (W007906, W007905, W007907, W278977, W278981) from lots lot1417 and lot17127 show the same pattern.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | CMP process non-uniformity (e.g., pad or retaining-ring wear). | CMP | high | Defect class identified as 'Donut' with probability 0.9955.; Defect guide lists 'CMP' as a primary family for ring-shaped non-uniformity. |
| 2 | Deposition process anomaly (e.g., gas-distribution or showerhead pattern issues). | deposition | high | Defect class identified as 'Donut' with probability 0.9955.; Defect guide lists 'deposition' as a primary family for ring-shaped non-uniformity. |
| 3 | Thermal process anomaly (e.g., ring-shaped thermal profile). | thermal | high | Defect class identified as 'Donut' with probability 0.9955.; Defect guide lists 'thermal' as a primary family for ring-shaped non-uniformity. |
| 4 | Etch process anomaly (e.g., gas-distribution or showerhead pattern issues). | etch | high | Defect class identified as 'Donut' with probability 0.9955.; Defect guide lists 'etch' as a primary family for ring-shaped non-uniformity. |

## D5. Suggested checks
- Perform radial profile measurements on wafer W007934 specifically at the radius where the defect ring is located to confirm the spatial distribution.
- Check historical data for stability of the ring radius across multiple wafers from the same lot or similar lots (e.g., lot1417, lot17127).
- Inspect equipment logs for CMP pads, deposition showerheads, or thermal zones used during the steps corresponding to the defect layer.
- Verify if any of the top sensors for run R1483 (s059: 0.2327, s460: 14.7246, s562: 271.466, s130: 0.6543, s417: 11.3917) show trends or excursions outside control limits in the specific time window of the defect generation step.

## Limitations
- Run R1483 is ranked as the least risky run (top 100.0% by risk) and was not flagged for review; therefore, no sensor anomalies were detected in this run's data to directly explain the wafer defect.
- The defect class 'Donut' is highly confident (0.9955), but the specific process step causing it is not identified without further radial profiling or equipment log correlation.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W007934 defect class is 'Donut' with confidence 0.9955. | `get_defect_class` |
| 2 | Run R1483 has zero SPC alerts (n_spc_alerts: 0). | `get_spc_alerts` |
| 3 | Run R1483 risk rank is top 100.0% (least risky) and was not flagged for review. | `get_failure_risk` |
| 4 | Defect guide lists CMP, deposition, thermal, and etch as cause families for 'Donut'. | `lookup_defect_guide` |
| 5 | Top sensors for run R1483 are s059 (0.2327), s460 (14.7246), s562 (271.466), s130 (0.6543), and s417 (11.3917). | `get_top_sensors` |
| 6 | Five similar wafers (W007906, W007905, W007907, W278977, W278981) were found with cosine similarity > 0.98 and labeled 'Donut'. | `get_similar_wafers` |

## Self-check (grounding)
- 56/56 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W007934)`: ok
- `get_similar_wafers(wafer_id=W007934)`: ok
- `get_failure_risk(run_id=R1483)`: ok
- `get_top_sensors(run_id=R1483)`: ok
- `get_spc_alerts(run_id=R1483)`: ok
- `lookup_defect_guide(defect_class=Donut)`: ok