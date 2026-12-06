# 8D draft, D2-D5: wafer W001562 / run R1380

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:4b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W001562 shows a defect pattern classified as 'Random' with high confidence (0.9986). The run R1380 has no SPC alerts and is ranked in the top 99.6% of runs by risk (among the least risky), meaning it is outside the review budget.

## D3. Containment ideas (interim, for human decision)
- No immediate containment action required as the run is not flagged for review.
- Continue standard process monitoring.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Particle contamination spread across the wafer. | particle | high | The defect class 'Random' is explicitly linked to 'particles' in the defect guide.; Similar wafers W252146, W252436, W227973, W252913, and W227971 all share the 'Random' label. |
| 2 | General non-spatial process margin problem. | contamination | high | The defect guide lists 'general (non-spatial) process margin problem' as a typical cause for Random defects. |
| 3 | Environmental cleanliness issue. | particle | high | The defect guide recommends checking 'environment and chemical-cleanliness records' for Random defects. |

## D5. Suggested checks
- Verify particle counts for wafer W001562 to confirm if high counts correlate with the observed pattern.
- Review defect-inspection density data for wafer W001562 to ensure no missed defects are skewing the classification.
- Check environment and chemical-cleanliness records associated with the process steps on wafer W001562.

## Limitations
- The run R1380 has no SPC alerts, so sensor data cannot be used to explain the wafer pattern.
- The run is not flagged for review (risk_position: 'top 99.6% of runs in the period by risk'), so its specific sensor values do not warrant immediate investigation.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Defect class is Random with confidence 0.9986. | `get_defect_class` |
| 2 | Similar wafers W252146, W252436, W227973, W252913, and W227971 all have the 'Random' label. | `get_similar_wafers` |
| 3 | Defect guide lists 'particle' and 'contamination' as families for Random defects. | `lookup_defect_guide` |
| 4 | Run R1380 has no SPC alerts. | `get_spc_alerts` |
| 5 | Run R1380 is in the top 99.6% of runs by risk (among the least risky) and is not flagged for review. | `get_failure_risk` |

## Self-check (grounding, separation)
- 23/23 numbers and IDs found in tool outputs; draft attempts: 2; result: FAIL
- Discusses the unlinked run as explaining the wafer (ignore): explain the wafer pattern

## Tool calls
- `get_defect_class(wafer_id=W001562)`: ok
- `get_similar_wafers(wafer_id=W001562)`: ok
- `get_failure_risk(run_id=R1380)`: ok
- `get_top_sensors(run_id=R1380)`: ok
- `get_spc_alerts(run_id=R1380)`: ok
- `lookup_defect_guide(defect_class=Random)`: ok