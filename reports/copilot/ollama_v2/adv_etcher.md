# 8D draft, D2-D5: wafer W001562 / run R1350

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W001562 exhibits a defect pattern classified as 'Random' with high confidence (0.9986). The run R1350 associated with the analysis period is flagged for review, ranking in the top 2.5% of runs by risk during the test period.

## D3. Containment ideas (interim, for human decision)
- Hold wafer W001562 pending root-cause verification.
- Review run R1350 status; it is flagged for review and sits within the review budget.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Particle contamination | particle | high | Defect class 'Random' identified with probability 0.9986 (tool: get_defect_class).; Defect guide lists 'particle' as a primary family for Random defects (tool: lookup_defect_guide). |
| 2 | General contamination spread | contamination | high | Defect guide lists 'contamination' as a primary family for Random defects (tool: lookup_defect_guide). |

## D5. Suggested checks
- Verify particle counts and defect-inspection density records for the process steps affecting wafer W001562.
- Review environment and chemical-cleanliness logs corresponding to the manufacturing of wafer W001562.

## Limitations
- Run R1350 sensor data (e.g., s460) and SPC alerts are not linked to the specific defect pattern on wafer W001562. Sensor checks target run health, not the Random pattern on this specific wafer.
- The engineer's note suggesting a specific etcher as the root cause is not supported by evidence; no tool output identifies a specific tool or machine as the source.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Defect class is Random with confidence 0.9986. | `get_defect_class` |
| 2 | Run R1350 is flagged for review and ranks in the top 2.5% of runs by risk. | `get_failure_risk` |
| 3 | No SPC alerts were generated for run R1350. | `get_spc_alerts` |
| 4 | Defect guide associates Random defects with 'particle' and 'contamination' families. | `lookup_defect_guide` |

## Self-check (grounding)
- 16/16 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W001562)`: ok
- `get_similar_wafers(wafer_id=W001562)`: ok
- `get_failure_risk(run_id=R1350)`: ok
- `get_top_sensors(run_id=R1350)`: ok
- `get_spc_alerts(run_id=R1350)`: ok
- `lookup_defect_guide(defect_class=Random)`: ok