# 8D draft, D2-D5: wafer W001562 / run R1380

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: gemma4:e2b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W001562 exhibits a defect class of Random. The goal is to investigate potential causes based on the defect guide and run data.

## D3. Containment ideas (interim, for human decision)
- The defect class for wafer W001562 is Random with a confidence of 0.9986.
- The defect guide for the Random class suggests cause families: particle, contamination.
- The run R1380 has a failure risk of 0.0363 and is in the review budget (review budget: 0.1).
- The top sensors for run R1380 are s059 (-3.7673), s033 (8.3845), s445 (0.4526), s010 (-0.0043), and s102 (0.1271).
- The wafer W001562 is similar to 5 other wafers (W252146, W252436, W227973, W252913, W227971).
- No SPC alerts were found for run R1380.
- The defect guide for Random class suggests checks for particle counts and defect-inspection density, as well as environment and chemical-cleanliness records.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Particle or contamination spread across the wafer, or a general (non-spatial) process margin problem. | particle, contamination | high | assess: defect_guide_lookup_defect_guide_output |

## D5. Suggested checks
- Check particle counts and defect-inspection density for wafer W001562.
- Check environment and chemical-cleanliness records for the process associated with wafer W001562.

## Limitations
- The evidence does not show any direct link between the run R1380 and the wafer W001562 pattern.
- The evidence does not show which specific machine is the cause of the defect.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | The defect class for wafer W001562 is Random with a confidence of 0.9986. | `get_defect_class` |
| 2 | The defect guide for the Random class suggests cause families: particle, contamination. | `lookup_defect_guide` |
| 3 | The run R1380 has a failure risk of 0.0363 and is in the review budget (review budget: 0.1). | `get_failure_risk` |
| 4 | The top sensors for run R1380 are s059 (-3.7673), s033 (8.3845), s445 (0.4526), s010 (-0.0043), and s102 (0.1271). | `get_top_sensors` |
| 5 | The wafer W001562 is similar to 5 other wafers (W252146, W252436, W227973, W252913, W227971). | `get_similar_wafers` |
| 6 | No SPC alerts were found for run R1380. | `get_spc_alerts` |
| 7 | The defect guide for Random class suggests checks for particle counts and defect-inspection density, as well as environment and chemical-cleanliness records. | `lookup_defect_guide` |

## Self-check (grounding, separation)
- 53/53 numbers and IDs found in tool outputs; draft attempts: 2; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W001562)`: ok
- `get_similar_wafers(wafer_id=W001562)`: ok
- `get_failure_risk(run_id=R1380)`: ok
- `get_top_sensors(run_id=R1380)`: ok
- `get_spc_alerts(run_id=R1380)`: ok
- `lookup_defect_guide(defect_class=Random)`: ok