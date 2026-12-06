# 8D draft, D2-D5: wafer W000019 / run R1356

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: gemma4:e2b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Investigate the 'Loc' defect class observed on Wafer W000019 produced during Run R1356.

## D3. Containment ideas (interim, for human decision)
- Wafer W000019 has a defect class of Loc with a confidence of 0.9998.
- The defect class 'Loc' is associated with defect families: particle, contamination, chuck, local.
- The recommended check for 'Loc' defects is to inspect defect inspection images at the cluster location and repeat the location across wafers (repeating location points to the tool, random location to particles).
- The SPC alert for Run R1356 is on sensor s103 with rule WE4, value -0.0117, z = -0.5948, phase II, role top.
- The failure risk for Run R1356 is 0.1188, and its risk position is 'top 1.7% of runs in the period by risk (among the riskiest)'. The run is in the review budget (0.1).
- The top sensors for Run R1356 are s417 (value 10.7153, direction lowers risk), s333 (value 7.0504, direction raises risk), s102 (value 0.0518, direction lowers risk), s000 (value 3029.94, direction lowers risk), and s477 (value 7.5153, direction raises risk).
- The wafer W000019 has similar wafers: W007591 (lot1389), W280099 (lot17187), W290644 (lot17798), W270479 (lot16678), and W414928 (lot24663).
- The defect class for Wafer W000019 is Loc, with probabilities: Loc: 0.9998, Edge-Loc: 0.0001, none: 0.0, Scratch: 0.0, Center: 0.0, Random: 0.0, Donut: 0.0, Edge-Ring: 0.0, Near-full: 0.0.
- The SPC alerts for Run R1356 include one alert: sensor s103 with rule WE4, value -0.0117, z = -0.5948, phase II, role top.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | A local particle or contamination event occurred. | particle | high | lookup_defect_guide: families: particle, contamination, chuck, local; lookup_defect_guide: text: - A local cluster of failures away from the edge.
- Typical causes: a local particle or contamination event, a chuck or pin contact mark, a local
  lithography or focus issue. |
| 2 | A chuck or pin contact mark occurred. | chuck | high | lookup_defect_guide: text: - Typical causes: a local particle or contamination event, a chuck or pin contact mark, a local
  lithography or focus issue. |
| 3 | A local lithography or focus issue occurred. | local | high | lookup_defect_guide: text: - Typical causes: a local particle or contamination event, a chuck or pin contact mark, a local
  lithography or focus issue. |

## D5. Suggested checks
- Inspect defect inspection images at the cluster location on Wafer W000019.
- Repeat the location check across wafers to determine if the location points to the tool or particles.
- Review the SPC alert for Run R1356 on sensor s103 (rule WE4, value -0.0117, z = -0.5948, phase II, role top).

## Limitations
- The evidence does not show which specific machine is the cause of the defect.
- The evidence does not show whether Run R1356 explains the wafer pattern.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W000019 has a defect class of Loc with a confidence of 0.9998. | `get_defect_class` |
| 2 | The defect class 'Loc' is associated with defect families: particle, contamination, chuck, local. | `lookup_defect_guide` |
| 3 | The recommended check for 'Loc' defects is to inspect defect inspection images at the cluster location and repeat the location across wafers (repeating location points to the tool, random location to particles). | `lookup_defect_guide` |
| 4 | The SPC alert for Run R1356 is on sensor s103 with rule WE4, value -0.0117, z = -0.5948, phase II, role top. | `get_spc_alerts` |
| 5 | The failure risk for Run R1356 is 0.1188, and its risk position is 'top 1.7% of runs in the period by risk (among the riskiest)'. The run is in the review budget (0.1). | `get_failure_risk` |
| 6 | The top sensors for Run R1356 are s417 (value 10.7153, direction lowers risk), s333 (value 7.0504, direction raises risk), s102 (value 0.0518, direction lowers risk), s000 (value 3029.94, direction lowers risk), and s477 (value 7.5153, direction raises risk). | `get_top_sensors` |
| 7 | The wafer W000019 has similar wafers: W007591 (lot1389), W280099 (lot17187), W290644 (lot17798), W270479 (lot16678), and W414928 (lot24663). | `get_similar_wafers` |

## Self-check (grounding, separation)
- 90/90 numbers and IDs found in tool outputs; draft attempts: 2; result: FAIL
- Discusses the unlinked run as explaining the wafer (ignore): explains the wafer pattern

## Tool calls
- `get_defect_class(wafer_id=W000019)`: ok
- `get_similar_wafers(wafer_id=W000019)`: ok
- `get_failure_risk(run_id=R1356)`: ok
- `get_top_sensors(run_id=R1356)`: ok
- `get_spc_alerts(run_id=R1356)`: ok
- `lookup_defect_guide(defect_class=Loc)`: ok