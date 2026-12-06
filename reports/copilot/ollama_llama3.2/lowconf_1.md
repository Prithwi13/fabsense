# 8D draft, D2-D5: wafer W002721 / run R1540

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: llama3.2 via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W002721 and Run R1540

## D3. Containment ideas (interim, for human decision)
- Edge-Loc
- Edge-Ring

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Handling issue | handling | low | Assess: defect_class = Edge-Loc, confidence = 0.591 |
| 2 | Edge bead removal issue | edge bead | low | Assess: defect_class = Edge-Loc, confidence = 0.591 |
| 3 | Localized edge etch issue | etch | low | Assess: defect_class = Edge-Loc, confidence = 0.591 |

## D5. Suggested checks
- Check handling and clamp contact points for the steps involved.
- Check edge-exclusion-zone thickness and CD measurements.
- Check focus-ring or edge-ring maintenance history.

## Limitations
- Assess: low_confidence = true

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W002721 has a defect class of Edge-Loc with a confidence of 0.591. | `get_defect_class` |
| 2 | Run R1540 has a risk of 0.1098 and is in the top 4.7% of runs by risk. | `get_failure_risk` |
| 3 | Sensor s059 raises risk with a value of 5.6382. | `get_top_sensors` |
| 4 | Sensor s028 has a rule of WE4 with a value of 72.2444. | `get_spc_alerts` |

## Self-check (grounding, separation)
- 15/15 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W002721)`: ok
- `get_similar_wafers(wafer_id=W002721)`: ok
- `get_failure_risk(run_id=R1540)`: ok
- `get_top_sensors(run_id=R1540)`: ok
- `get_spc_alerts(run_id=R1540)`: ok
- `lookup_defect_guide(defect_class=Edge-Loc)`: ok
- `lookup_defect_guide(defect_class=Edge-Ring)`: ok