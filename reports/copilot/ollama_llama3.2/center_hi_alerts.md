# 8D draft, D2-D5: wafer W084160 / run R1333

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: llama3.2 via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W084160 failed with a Center defect class

## D3. Containment ideas (interim, for human decision)
- Center

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Radial non-uniformity that peaks at the centre: CMP removal-rate profile | CMP | high | get_defect_class; lookup_defect_guide |
| 2 | Spin-coat thickness at the centre | spin coat | high | get_defect_class; lookup_defect_guide |
| 3 | Deposition or gas-flow profile centred on the wafer | deposition | high | get_defect_class; lookup_defect_guide |
| 4 | Centre-hot thermal profile | thermal | high | get_defect_class; lookup_defect_guide |

## D5. Suggested checks
- centre-vs-edge film thickness or removal-rate profile on the suspect step
- compare with other wafers of the same product and lot

## Limitations
- No data on the specific defect location

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W084160 failed with a Center defect class | `get_defect_class` |
| 2 | Similar wafers have a Center defect class | `get_similar_wafers` |
| 3 | Run R1333 has a risk of 0.1315 | `get_failure_risk` |
| 4 | Sensor s033 has a z-score of 1.7547 | `get_spc_alerts` |
| 5 | Defect guide indicates radial non-uniformity as a possible cause | `lookup_defect_guide` |

## Self-check (grounding, separation)
- 6/6 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W084160)`: ok
- `get_similar_wafers(wafer_id=W084160)`: ok
- `get_failure_risk(run_id=R1333)`: ok
- `get_top_sensors(run_id=R1333)`: ok
- `get_spc_alerts(run_id=R1333)`: ok
- `lookup_defect_guide(defect_class=Center)`: ok