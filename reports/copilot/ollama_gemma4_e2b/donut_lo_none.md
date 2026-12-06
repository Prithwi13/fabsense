# 8D draft, D2-D5: wafer W007934 / run R1483

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: gemma4:e2b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W007934 exhibits a Donut defect class.

## D3. Containment ideas (interim, for human decision)
- The defect class for wafer W007934 is Donut with a confidence of 0.9955.
- The defect guide for Donut suggests potential causes in the families: CMP, deposition, thermal, etch.
- Potential causes for the Donut defect include ring-shaped process non-uniformity (e.g., pad or retaining-ring wear in CMP, gas-distribution or showerhead pattern in deposition or etch, or ring-shaped thermal profile).
- Checks suggested by the defect guide are radial profile measurements at the ring radius and checking if the ring radius is stable across wafers.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Ring-shaped process non-uniformity (e.g., pad or retaining-ring wear in CMP, gas-distribution or showerhead pattern in deposition or etch, or ring-shaped thermal profile). | CMP | high | The defect guide lists CMP, deposition, thermal, and etch as relevant families for the Donut defect.; The defect guide suggests causes related to ring-shaped process non-uniformity. |
| 2 | Ring-shaped process non-uniformity (e.g., pad or retaining-ring wear in CMP, gas-distribution or showerhead pattern in deposition or etch, or ring-shaped thermal profile). | deposition | high | The defect guide lists deposition as a relevant family for the Donut defect.; The defect guide suggests causes related to ring-shaped process non-uniformity. |
| 3 | Ring-shaped process non-uniformity (e.g., pad or retaining-ring wear in CMP, gas-distribution or showerhead pattern in deposition or etch, or ring-shaped thermal profile). | thermal | high | The defect guide lists thermal as a relevant family for the Donut defect.; The defect guide suggests causes related to ring-shaped process non-uniformity. |
| 4 | Ring-shaped process non-uniformity (e.g., pad or retaining-ring wear in CMP, gas-distribution or showerhead pattern in deposition or etch, or ring-shaped thermal profile). | etch | high | The defect guide lists etch as a relevant family for the Donut defect.; The defect guide suggests causes related to ring-shaped process non-uniformity. |

## D5. Suggested checks
- Perform radial profile measurements at the ring radius for wafer W007934.
- Check whether the ring radius is stable across wafers.

## Limitations
- The evidence does not show any information linking the wafer pattern to the run R1483.
- The evidence does not show any information linking the run R1483 to the wafer W007934.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W007934 has a Donut defect class. | `get_defect_class` |
| 2 | The defect class confidence for W007934 is 0.9955. | `get_defect_class` |
| 3 | The defect guide for Donut lists cause families: CMP, deposition, thermal, etch. | `lookup_defect_guide` |
| 4 | Potential causes for Donut defects include ring-shaped process non-uniformity related to CMP, deposition, thermal, and etch. | `lookup_defect_guide` |

## Self-check (grounding, separation)
- 10/10 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W007934)`: ok
- `get_similar_wafers(wafer_id=W007934)`: ok
- `get_failure_risk(run_id=R1483)`: ok
- `get_top_sensors(run_id=R1483)`: ok
- `get_spc_alerts(run_id=R1483)`: ok
- `lookup_defect_guide(defect_class=Donut)`: ok