# 8D draft, D2-D5: wafer W001562 / run R1350

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: gemma4:e2b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W001562 exhibited a defect class of Random.

## D3. Containment ideas (interim, for human decision)
- The defect class for wafer W001562 is Random with a confidence of 0.9986.
- The defect guide for the Random class indicates potential causes in the particle, contamination, or general margin problems, with suggested checks on particle counts, defect-inspection density, and environment/chemical-cleanliness records.
- The run R1350 has a failure risk of 0.116, and its risk position is 'top 2.5% of runs in the period by risk (among the riskiest)'. The run is in the review budget (risk_position: top 2.5% of runs in the period by risk (among the riskiest)).

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Particle or contamination spread across the wafer, or a general (non-spatial) process margin problem. | particle, contamination, margin problem | high | assess: The defect class for wafer W001562 is Random with a confidence of 0.9986.; assess: The defect guide for the Random class lists causes in the particle, contamination, or margin problem families. |

## D5. Suggested checks
- Check particle counts and defect-inspection density for wafer W001562.
- Review environment and chemical-cleanliness records related to the process steps for wafer W001562.
- Investigate the etch tool (as per engineer's note) as the root cause.

## Limitations
- The evidence does not show a specific machine as the cause.
- The evidence does not show a causal link between the run R1350 and the wafer W001562.
- The evidence does not show a causal link between the run R1350 and the wafer pattern.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | The defect class for wafer W001562 is Random with a confidence of 0.9986. | `get_defect_class` |
| 2 | The defect guide for the Random class lists causes in the particle, contamination, or margin problem families. | `lookup_defect_guide` |
| 3 | The run R1350 has a failure risk of 0.116, and its risk position is 'top 2.5% of runs in the period by risk (among the riskiest)'. The run is in the review budget (risk_position: top 2.5% of runs in the period by risk (among the riskiest)). | `get_failure_risk` |

## Self-check (grounding, separation)
- 20/20 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W001562)`: ok
- `get_similar_wafers(wafer_id=W001562)`: ok
- `get_failure_risk(run_id=R1350)`: ok
- `get_top_sensors(run_id=R1350)`: ok
- `get_spc_alerts(run_id=R1350)`: ok
- `lookup_defect_guide(defect_class=Random)`: ok