# 8D draft, D2-D5: wafer W000019 / run R1356

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W000019 exhibits a defect pattern classified as 'Loc' with high confidence (0.9998). Run R1356 shows an elevated failure risk score of 0.1188, ranking in the top 1.7% of runs for the period and flagged for review. One SPC alert exists on sensor s103 (Rule WE4, z=-0.5948).

## D3. Containment ideas (interim, for human decision)
- Hold wafer W000019 pending defect inspection images at the cluster location.
- Verify if the defect location repeats across other wafers in lot associated with W000019 to distinguish tool-induced marks from random particles.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Local particle or contamination event | particle | high | Defect class 'Loc' identified with confidence 0.9998 (tool: get_defect_class).; Defect guide lists 'particle' as a typical cause for local clusters (tool: lookup_defect_guide). |
| 2 | Chuck or pin contact mark | chuck | high | Defect class 'Loc' identified with confidence 0.9998 (tool: get_defect_class).; Defect guide lists 'chuck' as a typical cause for local clusters (tool: lookup_defect_guide). |
| 3 | Local lithography or focus issue | local | high | Defect class 'Loc' identified with confidence 0.9998 (tool: get_defect_class).; Defect guide lists 'local lithography or focus issue' as a typical cause (tool: lookup_defect_guide). |
| 4 | Contamination event | contamination | high | Defect class 'Loc' identified with confidence 0.9998 (tool: get_defect_class).; Defect guide lists 'contamination' as a typical cause for local clusters (tool: lookup_defect_guide). |

## D5. Suggested checks
- Inspect defect images at the cluster location on wafer W000019 to confirm morphology matches particle, chuck mark, or focus failure.
- Check if the specific defect location repeats across multiple wafers in the same lot; repeating locations point to a tool issue (e.g., chuck), while random locations suggest particles.
- Review sensor s333 and s477 values (7.0504 and 7.5153 respectively) which raised risk, though no SPC alerts were triggered for them.

## Limitations
- Wafer W000019 and Run R1356 are treated as separate pieces of evidence; no causal link is established between the run's sensor behavior and the wafer's defect pattern.
- The failure-risk score (0.1188) is a ranking metric for review capacity, not a probability of failure.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Defect class is 'Loc' with confidence 0.9998 | `get_defect_class` |
| 2 | Run R1356 has risk score 0.1188 and rank_pct_in_period 0.017 | `get_failure_risk` |
| 3 | Sensor s333 value is 7.0504 with shap 0.2608 (raises risk) | `get_top_sensors` |
| 4 | Sensor s477 value is 7.5153 with shap 0.2143 (raises risk) | `get_top_sensors` |
| 5 | Sensor s103 triggered SPC alert Rule WE4 with z=-0.5948 | `get_spc_alerts` |
| 6 | Defect guide for 'Loc' lists families: particle, contamination, chuck, local | `lookup_defect_guide` |

## Self-check (grounding)
- 35/35 numbers and IDs found in tool outputs; draft attempts: 2; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W000019)`: ok
- `get_similar_wafers(wafer_id=W000019)`: ok
- `get_failure_risk(run_id=R1356)`: ok
- `get_top_sensors(run_id=R1356)`: ok
- `get_spc_alerts(run_id=R1356)`: ok
- `lookup_defect_guide(defect_class=Loc)`: ok