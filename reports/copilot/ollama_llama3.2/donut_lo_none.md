# 8D draft, D2-D5: wafer W007934 / run R1483

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: llama3.2 via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W007934 failed with a Donut defect class

## D3. Containment ideas (interim, for human decision)
- Donut

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Wafer pattern: ring-shaped process non-uniformity | CMP, deposition, thermal, etch | high | Radial profile measurements at the ring radius; whether the ring radius is stable across wafers. |
| 2 | Wafer pattern: ring-shaped thermal profile | thermal | high | Ring-shaped thermal profile. |

## D5. Suggested checks
- Check radial profile measurements at the ring radius for W007934
- Check if the ring radius is stable across wafers

## Limitations
- No significant skill on the Oct test period (9 failures).

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W007934 failed with a Donut defect class | `get_defect_class` |
| 2 | Similar wafers have a Donut defect class | `get_similar_wafers` |
| 3 | Run R1483 has a risk of 0.0314 | `get_failure_risk` |
| 4 | Top sensors for run R1483 are s059, s460, s562, s130, and s417 | `get_top_sensors` |
| 5 | No SPC alerts for run R1483 | `get_spc_alerts` |
| 6 | Defect guide indicates Donut defect class is caused by CMP, deposition, thermal, or etch | `lookup_defect_guide` |

## Self-check (grounding, separation)
- 13/13 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W007934)`: ok
- `get_similar_wafers(wafer_id=W007934)`: ok
- `get_failure_risk(run_id=R1483)`: ok
- `get_top_sensors(run_id=R1483)`: ok
- `get_spc_alerts(run_id=R1483)`: ok
- `lookup_defect_guide(defect_class=Donut)`: ok