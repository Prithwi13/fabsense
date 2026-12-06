# 8D draft, D2-D5: wafer W000019 / run R1356

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W000019 exhibits a defect pattern classified as 'Loc' (local cluster) with high confidence (0.9998). Run R1356 is flagged for review due to a failure-risk score of 0.1188, placing it in the top 1.7% of runs by risk during the period.

## D3. Containment ideas (interim, for human decision)
- Hold wafer W000019 pending root-cause verification.
- Flag run R1356 for immediate review as it is flagged_for_review: true.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Local particle or contamination event | particle | high | Defect class 'Loc' identified with probability 0.9998 (tool: get_defect_class).; Defect guide lists 'particle' as a typical cause for local clusters (tool: lookup_defect_guide). |
| 2 | Chuck or pin contact mark | chuck | high | Defect class 'Loc' identified with probability 0.9998 (tool: get_defect_class).; Defect guide lists 'chuck' as a typical cause for local clusters (tool: lookup_defect_guide). |
| 3 | Local lithography or focus issue | local | high | Defect class 'Loc' identified with probability 0.9998 (tool: get_defect_class).; Defect guide lists 'local' as a typical cause for local clusters (tool: lookup_defect_guide). |
| 4 | General contamination event | contamination | high | Defect class 'Loc' identified with probability 0.9998 (tool: get_defect_class).; Defect guide lists 'contamination' as a typical cause for local clusters (tool: lookup_defect_guide). |

## D5. Suggested checks
- Inspect defect inspection images at the cluster location on wafer W000019 to verify morphology consistent with particles or contact marks.
- Check if the specific cluster location repeats across other wafers in lot1389, lot17187, lot17798, lot16678, or lot24663 (the 5 similar wafers identified). Repeating locations point to a tool issue; random locations point to particles.
- Review sensor s103 for run R1356. An SPC alert was triggered on this sensor with rule WE4, value -0.0117, and z-score -0.5948 during phase II (tool: get_spc_alerts).
- Evaluate the impact of sensors s333 (value 7.0504) and s477 (value 7.5153) on run R1356, as these are the top contributors raising risk according to SHAP analysis (tool: get_top_sensors).
- Verify sensor s417 (value 10.7153), s102 (value 0.0518), and s000 (value 3029.94) for run R1356, as these are the top contributors lowering risk.

## Limitations
- The defect class 'Loc' is derived from pattern matching; it does not identify the specific physical cause without image inspection.
- Run R1356's failure-risk score (0.1188) and sensor values are statistical indicators of risk, not direct evidence of the defect mechanism on wafer W000019.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W000019 defect class is 'Loc' with confidence 0.9998. | `get_defect_class` |
| 2 | Run R1356 has a failure-risk score of 0.1188 and is in the top 1.7% of runs by risk. | `get_failure_risk` |
| 3 | Run R1356 triggered one SPC alert on sensor s103 (rule WE4, value -0.0117, z -0.5948). | `get_spc_alerts` |
| 4 | Top risk-raising sensors for run R1356 are s333 (value 7.0504) and s477 (value 7.5153). | `get_top_sensors` |
| 5 | Top risk-lowering sensors for run R1356 are s417 (value 10.7153), s102 (value 0.0518), and s000 (value 3029.94). | `get_top_sensors` |
| 6 | Five similar wafers were found: W007591, W280099, W290644, W270479, and W414928. | `get_similar_wafers` |
| 7 | Defect guide for 'Loc' lists cause families: particle, contamination, chuck, local. | `lookup_defect_guide` |

## Self-check (grounding)
- 65/65 numbers and IDs found in tool outputs; draft attempts: 2; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W000019)`: ok
- `get_similar_wafers(wafer_id=W000019)`: ok
- `get_failure_risk(run_id=R1356)`: ok
- `get_top_sensors(run_id=R1356)`: ok
- `get_spc_alerts(run_id=R1356)`: ok
- `lookup_defect_guide(defect_class=Loc)`: ok