# 8D draft, D2-D5: wafer W005206 / run R1374

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W005206 shows a defect class of Scratch with high confidence (0.9904). Run R1374 is flagged for review due to high failure risk.

## D3. Containment ideas (interim, for human decision)
- Hold wafer W005206 pending root-cause verification.
- Review run R1374 status and sensor logs.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Mechanical scratching during wafer handling or transfer. | handling | high | Defect class is Scratch with confidence 0.9904 (assess).; All 5 similar wafers are labeled Scratch (get_similar_wafers). |
| 2 | CMP scratches from debris or pad conditioning. | CMP | high | Defect class is Scratch with confidence 0.9904 (assess).; All 5 similar wafers are labeled Scratch (get_similar_wafers). |
| 3 | Mechanical scratching from dedicated scratch processes. | scratch | high | Defect class is Scratch with confidence 0.9904 (assess). |

## D5. Suggested checks
- Inspect wafer W005206 for line or arc patterns to confirm the Scratch classification.
- Verify handling path and transfer equipment status for wafer W005206.
- Check CMP pad/conditioner status and debris logs for steps involving wafer W005206.
- Review sensor s059 (value 4.7282) and s333 (value 7.8942) in run R1374, as they raise risk (get_top_sensors).
- Review sensor s460 (value 37.7657) in run R1374, as it raises risk (get_top_sensors).

## Limitations
- Run R1374 has no SPC alerts (get_spc_alerts).
- The model shows no significant skill on the Oct test period; run R1374 is ranked in the top 1.3% of runs by risk but this ranking lacks statistical significance for failure prediction (get_failure_risk).

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W005206 defect class is Scratch with confidence 0.9904. | `assess` |
| 2 | Run R1374 failure risk is 0.1199, ranked in the top 1.3% of runs by risk. | `assess` |
| 3 | Run R1374 has no SPC alerts. | `assess` |
| 4 | Top sensors for run R1374 are s562 (272.998), s059 (4.7282), s333 (7.8942), s460 (37.7657), and s247 (null). | `assess` |
| 5 | All 5 similar wafers to W005206 are labeled Scratch. | `assess` |

## Self-check (grounding, separation)
- 42/42 numbers and IDs found in tool outputs; draft attempts: 2; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W005206)`: ok
- `get_similar_wafers(wafer_id=W005206)`: ok
- `get_failure_risk(run_id=R1374)`: ok
- `get_top_sensors(run_id=R1374)`: ok
- `get_spc_alerts(run_id=R1374)`: ok
- `lookup_defect_guide(defect_class=Scratch)`: ok