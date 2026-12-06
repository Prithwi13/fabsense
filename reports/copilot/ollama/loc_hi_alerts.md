# 8D draft, D2-D5: wafer W000019 / run R1356

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W000019 exhibits a defect class of 'Loc' with high confidence (0.9998). The run R1356 is flagged for review due to a risk score of 0.1188, placing it in the top 1.7% of runs by risk during the period.

## D3. Containment ideas (interim, for human decision)
- Hold wafer W000019 pending root cause verification.
- Review run R1356 status; flagged for review per model output.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Local particle or contamination event | particle | high | Defect class 'Loc' identified with probability 0.9998 (tool: get_defect_class).; Defect guide lists 'particle' as a typical cause for local clusters (tool: lookup_defect_guide). |
| 2 | Chuck or pin contact mark | chuck | high | Defect class 'Loc' identified with probability 0.9998 (tool: get_defect_class).; Defect guide lists 'chuck' as a typical cause for local clusters (tool: lookup_defect_guide). |
| 3 | Local lithography or focus issue | local | high | Defect class 'Loc' identified with probability 0.9998 (tool: get_defect_class).; Defect guide lists 'local lithography or focus issue' as a typical cause (tool: lookup_defect_guide). |
| 4 | General contamination event | contamination | high | Defect class 'Loc' identified with probability 0.9998 (tool: get_defect_class).; Defect guide lists 'contamination' as a typical cause for local clusters (tool: lookup_defect_guide). |

## D5. Suggested checks
- Inspect defect inspection images at the cluster location on wafer W000019 to verify morphology.
- Check if the defect location repeats across other wafers in lot 'lot1389', 'lot17187', 'lot17798', 'lot16678', or 'lot24663' (wafers W007591, W280099, W290644, W270479, W414928) to distinguish tool-specific issues from random particles.
- Verify sensor s103 on run R1356 against rule WE4; current value is -0.0117 with z-score -0.5948 (tool: get_spc_alerts).
- Review top sensors for run R1356: s333 (value 7.0504, raises risk) and s477 (value 7.5153, raises risk) alongside s417, s102, and s000 (tool: get_top_sensors).

## Limitations
- Run R1356 is treated as separate evidence from wafer W000019. The run's sensor values do not explain the specific defect pattern on the wafer.
- The model note indicates static skill was not significant for the Oct test period; this should be considered when interpreting the risk score of 0.1188.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W000019 defect class is 'Loc' with confidence 0.9998. | `get_defect_class` |
| 2 | Run R1356 risk score is 0.1188, rank_pct_in_period is 0.017 (top 1.7%), and flagged_for_review is true. | `get_failure_risk` |
| 3 | Run R1356 has one SPC alert: sensor s103, rule WE4, value -0.0117, z -0.5948. | `get_spc_alerts` |
| 4 | Top sensors for run R1356 include s417 (10.7153), s333 (7.0504), s102 (0.0518), s000 (3029.94), and s477 (7.5153). | `get_top_sensors` |
| 5 | Defect guide for 'Loc' lists families: particle, contamination, chuck, local. | `lookup_defect_guide` |
| 6 | Five similar wafers (W007591, W280099, W290644, W270479, W414928) were found with cosine similarity > 0.989 and label 'Loc'. | `get_similar_wafers` |

## Self-check (grounding, separation)
- 65/66 numbers and IDs found in tool outputs; draft attempts: 2; result: FAIL
- Not found in evidence (verify before use): 0.989

## Tool calls
- `get_defect_class(wafer_id=W000019)`: ok
- `get_similar_wafers(wafer_id=W000019)`: ok
- `get_failure_risk(run_id=R1356)`: ok
- `get_top_sensors(run_id=R1356)`: ok
- `get_spc_alerts(run_id=R1356)`: ok
- `lookup_defect_guide(defect_class=Loc)`: ok