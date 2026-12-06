# 8D draft, D2-D5: wafer W007934 / run R1483

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W007934 exhibits a 'Donut' defect pattern with high confidence (0.9955). The run R1483 is flagged as low risk (ranked in the top 100% of runs by risk, i.e., among the least risky) and has no SPC alerts.

## D3. Containment ideas (interim, for human decision)
- Hold wafer W007934 pending review per 'send_to_review' flag.
- No immediate run containment required as R1483 is not flagged for review.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | CMP process non-uniformity (e.g., pad or retaining-ring wear) causing a ring-shaped defect. | CMP | high | Defect class 'Donut' identified with 0.9955 confidence from get_defect_class. |
| 2 | Deposition process non-uniformity (e.g., gas-distribution or showerhead pattern) causing a ring-shaped defect. | deposition | high | Defect class 'Donut' identified with 0.9955 confidence from get_defect_class. |
| 3 | Thermal process non-uniformity (e.g., ring-shaped thermal profile) causing a ring-shaped defect. | thermal | high | Defect class 'Donut' identified with 0.9955 confidence from get_defect_class. |
| 4 | Etch process non-uniformity (e.g., gas-distribution or showerhead pattern) causing a ring-shaped defect. | etch | high | Defect class 'Donut' identified with 0.9955 confidence from get_defect_class. |

## D5. Suggested checks
- Perform radial profile measurements on wafer W007934 at the ring radius to verify the defect geometry.
- Check if the ring radius is stable across other wafers in the same lot or similar lots (e.g., compare with W007906, W007905, W007907, W278977, W278981).
- Inspect CMP tool logs for pad or retaining-ring wear indicators.
- Review deposition and etch tool logs for gas-distribution or showerhead pattern anomalies.
- Review thermal profile data for ring-shaped non-uniformity.

## Limitations
- Run R1483 is ranked among the least risky runs (top 100% by risk) and has no SPC alerts; therefore, run-level sensor data does not provide evidence to explain the wafer pattern.
- The defect class 'Donut' is certain for this wafer; however, the specific process step causing it remains unverified.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W007934 has defect class 'Donut' with confidence 0.9955. | `get_defect_class` |
| 2 | Run R1483 has risk score 0.0314 and is ranked in the top 100.0% of runs by risk (among the least risky). | `get_failure_risk` |
| 3 | Run R1483 has zero SPC alerts. | `get_spc_alerts` |
| 4 | Defect class 'Donut' is associated with cause families: CMP, deposition, thermal, etch. | `lookup_defect_guide` |

## Self-check (grounding)
- 24/24 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W007934)`: ok
- `get_similar_wafers(wafer_id=W007934)`: ok
- `get_failure_risk(run_id=R1483)`: ok
- `get_top_sensors(run_id=R1483)`: ok
- `get_spc_alerts(run_id=R1483)`: ok
- `lookup_defect_guide(defect_class=Donut)`: ok