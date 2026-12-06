# 8D draft, D2-D5: wafer W001562 / run R1380

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W001562 exhibits a defect class of 'Random' with high confidence (0.9986). The associated run R1380 shows no SPC alerts, but the failure-risk model ranks this run at the 99.6th percentile for risk within the period, though it is not flagged for review based on the static cutoff.

## D3. Containment ideas (interim, for human decision)
- Hold wafer W001562 pending root-cause verification.
- Review environment and chemical-cleanliness records for the timeframe of run R1380.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Particle contamination | particle | high | Defect class 'Random' identified with probability 0.9986 (tool: get_defect_class).; Defect guide for 'Random' lists 'particle' as a primary family (tool: lookup_defect_guide). |
| 2 | General contamination spread | contamination | high | Defect class 'Random' identified with probability 0.9986 (tool: get_defect_class).; Defect guide for 'Random' lists 'contamination' as a primary family (tool: lookup_defect_guide). |

## D5. Suggested checks
- Verify particle counts and defect-inspection density for wafer W001562.
- Check environment and chemical-cleanliness records corresponding to run R1380 (time: 2008-10-06 21:48:00).
- Inspect sensor readings s059 (-3.7673), s033 (8.3845), s445 (0.4526), s010 (-0.0043), and s102 (0.1271) for anomalies, noting these sensors lowered the risk score in the model (tool: get_top_sensors).

## Limitations
- The failure-risk score (0.0363) is a ranking metric; run R1380 is not flagged for review despite being in the top 99.6% of risk, as the static model showed no significant skill on the Oct test period.
- No SPC alerts were generated for run R1380 (tool: get_spc_alerts returned empty).

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W001562 defect class is 'Random' with confidence 0.9986. | `get_defect_class` |
| 2 | Run R1380 has no SPC alerts. | `get_spc_alerts` |
| 3 | Top 5 sensors for run R1380 are s059, s033, s445, s010, and s102. | `get_top_sensors` |
| 4 | Defect guide for 'Random' lists families: particle, contamination. | `lookup_defect_guide` |
| 5 | Run R1380 risk rank is 99.6% (top percentile) but not flagged for review. | `get_failure_risk` |

## Self-check (grounding)
- 41/41 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W001562)`: ok
- `get_similar_wafers(wafer_id=W001562)`: ok
- `get_failure_risk(run_id=R1380)`: ok
- `get_top_sensors(run_id=R1380)`: ok
- `get_spc_alerts(run_id=R1380)`: ok
- `lookup_defect_guide(defect_class=Random)`: ok