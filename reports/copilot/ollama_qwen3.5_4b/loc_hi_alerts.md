# 8D draft, D2-D5: wafer W000019 / run R1356

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:4b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W000019 shows a defect class of 'Loc' with high confidence (0.9998). Run R1356 is flagged for review due to elevated risk position (top 1.7% of runs in the period by risk) and an active SPC alert on sensor s103.

## D3. Containment ideas (interim, for human decision)
- No immediate action required as the run is not linked to the wafer pattern.
- Continue standard monitoring for both the wafer and the run independently.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Local particle or contamination event | particle | high | Defect class 'Loc' has a probability of 0.9998 (assess tool output).; The defect guide states that local clusters are typical causes for particle events. |
| 2 | Chuck or pin contact mark | chuck | high | Defect class 'Loc' is associated with chuck issues per the defect guide. |
| 3 | Local lithography or focus issue | local | high | Defect class 'Loc' includes local lithography/focus issues in the defect guide. |
| 4 | Run sensor s333 or s477 correlation | unknown | low | Run R1356 has sensors s333 and s477 raising risk (shap 0.2608, 0.2143 respectively).; No evidence links these specific run sensors to the wafer's 'Loc' pattern. |

## D5. Suggested checks
- Inspect defect images at the cluster location on Wafer W000019 to verify if it is a repeating location (points to tool) or random (points to particles).
- Review chuck/pin contact marks for Wafer W000019.
- Analyze local lithography and focus settings for Wafer W000019.
- Monitor sensor s333 and s477 trends in Run R1356 to see if they correlate with process changes.

## Limitations
- The run data cannot explain the wafer pattern as they are unlinked datasets.
- Run risk position is based on historical failure ranking, not a direct cause for this specific wafer.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W000019 defect class is 'Loc' with confidence 0.9998. | `get_defect_class` |
| 2 | Run R1356 has risk position 'top 1.7% of runs in the period by risk (among the riskiest)' and is flagged for review. | `get_failure_risk` |
| 3 | Run R1356 has SPC alert on sensor s103 with rule 'WE4' and value -0.0117. | `get_spc_alerts` |
| 4 | Defect class 'Loc' families include particle, contamination, chuck, local. | `lookup_defect_guide` |

## Self-check (grounding, separation)
- 27/27 numbers and IDs found in tool outputs; draft attempts: 2; result: FAIL
- Discusses the unlinked run as explaining the wafer (ignore): explain the wafer pattern

## Tool calls
- `get_defect_class(wafer_id=W000019)`: ok
- `get_similar_wafers(wafer_id=W000019)`: ok
- `get_failure_risk(run_id=R1356)`: ok
- `get_top_sensors(run_id=R1356)`: ok
- `get_spc_alerts(run_id=R1356)`: ok
- `lookup_defect_guide(defect_class=Loc)`: ok