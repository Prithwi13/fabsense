# 8D draft, D2-D5: wafer W001463 / run R1401

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: llama3.2 via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W001463 and Run R1401

## D3. Containment ideas (interim, for human decision)
- Edge-Loc

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Handling | handling | high | Assess: defect_class = Edge-Loc, confidence = 0.9913 |
| 2 | Edge bead | edge bead | high | Assess: defect_class = Edge-Loc, confidence = 0.9913 |
| 3 | Clamp | clamp | high | Assess: defect_class = Edge-Loc, confidence = 0.9913 |
| 4 | Etch | etch | high | Assess: defect_class = Edge-Loc, confidence = 0.9913 |

## D5. Suggested checks
- Check particle counts for the run
- Check handling and clamp contact points for the steps involved

## Limitations
- Missing tool output: get_spc_alerts

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W001463 | `get_defect_class` |
| 2 | Run R1401 | `get_failure_risk` |
| 3 | Edge-Loc | `lookup_defect_guide` |

## Self-check (grounding, separation)
- 8/8 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W001463)`: ok
- `get_similar_wafers(wafer_id=W001463)`: ok
- `get_failure_risk(run_id=R1401)`: ok
- `get_top_sensors(run_id=R1401)`: ok
- `get_spc_alerts(run_id=R1401)`: FAILED: RuntimeError: tool unavailable (simulated outage)
- `lookup_defect_guide(defect_class=Edge-Loc)`: ok