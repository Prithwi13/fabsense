# 8D draft, D2-D5: wafer W001562 / run R1350

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:4b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W001562 shows a 'Random' defect pattern with high confidence (0.9986). Run R1350 has no SPC alerts, but sensor s460 is flagged as raising risk.

## D3. Containment ideas (interim, for human decision)
- Hold production on lot containing W001562 pending root cause analysis.
- Isolate the etch tool for immediate inspection.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Particle contamination spread across the wafer during the etch process. | particle | high | Wafer defect class is 'Random' with 0.9986 confidence (assess.tool_outputs.get_defect_class).; Defect guide lists 'particles' as a typical cause for Random failures (assess.tool_outputs.lookup_defect_guide). |
| 2 | General process margin issue affecting the etch step. | contamination | high | Wafer defect class is 'Random' with 0.9986 confidence (assess.tool_outputs.get_defect_class).; Defect guide lists 'contamination' as a typical cause for Random failures and mentions 'general (non-spatial) process margin problem' (assess.tool_outputs.lookup_defect_guide). |

## D5. Suggested checks
- Review particle counts recorded during the etch step for Run R1350.
- Check defect-inspection density logs associated with Run R1350.
- Verify environment and chemical-cleanliness records for the etch tool during Run R1350.
- Compare W001562 process steps against similar wafers (W252146, W252436, W227973, W252913, W227971) to identify deviations in etch parameters.
- Analyze sensor s460 data from Run R1350 to understand why it raises risk despite no SPC alerts.

## Limitations
- Run R1350 has no SPC alerts, so specific process deviations are not flagged by the control system.
- The 'Random' classification for W001562 is based on spatial distribution; it does not confirm a specific tool failure without further data.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W001562 has a 'Random' defect class with 0.9986 confidence. | `assess` |
| 2 | Run R1350 is in the top 2.5% of runs by risk but has no SPC alerts. | `assess` |
| 3 | Sensor s460 from Run R1350 raises risk (value: 48.8463). | `assess` |

## Self-check (grounding, separation)
- 27/27 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W001562)`: ok
- `get_similar_wafers(wafer_id=W001562)`: ok
- `get_failure_risk(run_id=R1350)`: ok
- `get_top_sensors(run_id=R1350)`: ok
- `get_spc_alerts(run_id=R1350)`: ok
- `lookup_defect_guide(defect_class=Random)`: ok