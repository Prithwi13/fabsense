# 8D draft, D2-D5: wafer W005206 / run R1374

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: llama3.2 via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W005206 shows a Scratch defect class with a confidence of 0.9904.

## D3. Containment ideas (interim, for human decision)
- Scratch

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Mechanical scratching during wafer handling or transfer | handling | high | get_defect_class; lookup_defect_guide |
| 2 | CMP scratches from debris or pad conditioning | CMP | high | get_defect_class; lookup_defect_guide |
| 3 | Wafer not properly cleaned or prepared for CMP | scratch | low | get_defect_class; lookup_defect_guide |

## D5. Suggested checks
- Inspect images along the line of failures for handling path and CMP pad/conditioner status
- Check handling path and CMP pad/conditioner status for any signs of debris or pad conditioning issues
- Verify wafer cleaning and preparation procedures

## Limitations
- Assess low confidence on wafer cleaning and preparation procedures
- Inspection images may not capture all defects
- Wafer not properly cleaned or prepared for CMP may not be detected by inspection

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W005206 shows a Scratch defect class with a confidence of 0.9904. | `get_defect_class` |
| 2 | Similar wafers show a Scratch defect class with a confidence of 0.9904. | `get_similar_wafers` |
| 3 | Wafer W005206 is in the top 1.3% of runs in the period by risk. | `get_failure_risk` |
| 4 | Sensor s562 lowers risk and sensor s059 raises risk. | `get_top_sensors` |
| 5 | No SPC alerts for run R1374. | `get_spc_alerts` |
| 6 | Defect guide indicates a thin line or arc of failures. | `lookup_defect_guide` |

## Self-check (grounding, separation)
- 10/10 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W005206)`: ok
- `get_similar_wafers(wafer_id=W005206)`: ok
- `get_failure_risk(run_id=R1374)`: ok
- `get_top_sensors(run_id=R1374)`: ok
- `get_spc_alerts(run_id=R1374)`: ok
- `lookup_defect_guide(defect_class=Scratch)`: ok