# 8D draft, D2-D5: wafer W000019 / run R1356

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W000019 exhibits a defect pattern classified as 'Loc' with high confidence (0.9998). The run R1356 is flagged for review due to a failure-risk score of 0.1188, placing it in the top 1.7% of runs by risk during the period.

## D3. Containment ideas (interim, for human decision)
- Hold wafer W000019 pending defect inspection images at the cluster location.
- Review run R1356 status; it is flagged for review.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Local particle or contamination event | particle | high | Defect class 'Loc' identified with probability 0.9998 (tool: get_defect_class).; Defect guide lists 'particle' as a typical cause for local clusters (tool: lookup_defect_guide). |
| 2 | Chuck or pin contact mark | chuck | high | Defect class 'Loc' identified with probability 0.9998 (tool: get_defect_class).; Defect guide lists 'chuck' as a typical cause for local clusters (tool: lookup_defect_guide). |
| 3 | Local lithography or focus issue | local | high | Defect class 'Loc' identified with probability 0.9998 (tool: get_defect_class).; Defect guide lists 'local lithography or focus issue' as a typical cause (tool: lookup_defect_guide). |
| 4 | General contamination event | contamination | high | Defect class 'Loc' identified with probability 0.9998 (tool: get_defect_class).; Defect guide lists 'contamination' as a typical cause for local clusters (tool: lookup_defect_guide). |

## D5. Suggested checks
- Inspect defect images at the cluster location on wafer W000019 to distinguish between particle, chuck mark, or lithography focus issues.
- Verify if the specific cluster location repeats across other wafers in lot1389 (cosine 0.993), lot17187 (cosine 0.9918), lot17798 (cosine 0.991), lot16678 (cosine 0.9909), or lot24663 (cosine 0.9899) to determine if the issue is tool-specific or random.

## Limitations
- Run R1356 sensor data and SPC alerts are separate from wafer W000019 defect pattern; run checks cannot explain the wafer's 'Loc' pattern.
- Defect class confidence is high (0.9998); no low-confidence hedging required.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W000019 defect class is 'Loc' with probability 0.9998. | `get_defect_class` |
| 2 | Run R1356 has a failure-risk score of 0.1188 and is in the top 1.7% of runs by risk. | `get_failure_risk` |
| 3 | Run R1356 has one SPC alert on sensor s103 (rule WE4, z=-0.5948). | `get_spc_alerts` |
| 4 | Top sensors for run R1356 include s417 (value 10.7153), s333 (value 7.0504), s102 (value 0.0518), s000 (value 3029.94), and s477 (value 7.5153). | `get_top_sensors` |
| 5 | Defect guide for 'Loc' lists families: particle, contamination, chuck, local. | `lookup_defect_guide` |
| 6 | Five similar wafers were found with cosine similarities 0.993, 0.9918, 0.991, 0.9909, and 0.9899. | `get_similar_wafers` |

## Self-check (grounding)
- 50/50 numbers and IDs found in tool outputs; draft attempts: 2; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W000019)`: ok
- `get_similar_wafers(wafer_id=W000019)`: ok
- `get_failure_risk(run_id=R1356)`: ok
- `get_top_sensors(run_id=R1356)`: ok
- `get_spc_alerts(run_id=R1356)`: ok
- `lookup_defect_guide(defect_class=Loc)`: ok