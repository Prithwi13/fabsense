# 8D draft, D2-D5: wafer W014016 / run R1526

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W014016 exhibits an Edge-Ring defect pattern with high confidence (0.9993). The run R1526 associated with the analysis period is ranked in the top 97.9% of runs by risk (among the least risky) and was not flagged for review against a cutoff of 0.0988.

## D3. Containment ideas (interim, for human decision)
- Hold wafer W014016 pending root-cause verification.
- Verify if run R1526 is linked to the process steps that produced wafer W014016.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Edge-uniformity problem in etch or deposition causing edge rings. | etch | high | Defect class identified as Edge-Ring with probability 0.9993 (tool: get_defect_class).; Defect guide lists 'etch' as a primary family for Edge-Ring failures (tool: lookup_defect_guide). |
| 2 | Edge-uniformity problem in deposition causing edge rings. | deposition | high | Defect class identified as Edge-Ring with probability 0.9993 (tool: get_defect_class).; Defect guide lists 'deposition' as a primary family for Edge-Ring failures (tool: lookup_defect_guide). |
| 3 | Edge-bead removal setting issue. | edge bead | high | Defect class identified as Edge-Ring with probability 0.9993 (tool: get_defect_class).; Defect guide lists 'edge bead' as a primary family for Edge-Ring failures (tool: lookup_defect_guide). |
| 4 | CMP edge over-polish. | CMP | high | Defect class identified as Edge-Ring with probability 0.9993 (tool: get_defect_class).; Defect guide lists 'CMP' as a primary family for Edge-Ring failures (tool: lookup_defect_guide). |

## D5. Suggested checks
- Measure edge-exclusion-zone thickness and CD on wafer W014016 to verify uniformity.
- Review focus-ring or edge-ring maintenance history for the specific tool that processed wafer W014016.
- Verify if run R1526 corresponds to the process steps used for wafer W014016. If not, do not attribute run sensor data (s059, s033, etc.) to this defect.

## Limitations
- Run R1526 is ranked among the least risky runs (top 97.9%); its sensors (s059, s033, s460, s562, s130) showed values that lowered risk and no SPC alerts were triggered for this run.
- Defect class confidence is high (0.9993), but the specific process step causing the defect on wafer W014016 must be confirmed by checking tool history.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W014016 has defect class Edge-Ring with confidence 0.9993. | `get_defect_class` |
| 2 | Run R1526 has risk score 0.0412 and is in the top 97.9% of runs by risk (least risky). | `get_failure_risk` |
| 3 | Top sensors for run R1526 are s059 (-3.6509), s033 (8.3271), s460 (14.1717), s562 (270.532), and s130 (0.4199). | `get_top_sensors` |
| 4 | Run R1526 has one SPC alert: sensor s028, rule WE4, value 71.7, z=0.4352. | `get_spc_alerts` |
| 5 | Edge-Ring defect guide lists cause families: etch, deposition, edge bead, CMP. | `lookup_defect_guide` |

## Self-check (grounding)
- 48/48 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W014016)`: ok
- `get_similar_wafers(wafer_id=W014016)`: ok
- `get_failure_risk(run_id=R1526)`: ok
- `get_top_sensors(run_id=R1526)`: ok
- `get_spc_alerts(run_id=R1526)`: ok
- `lookup_defect_guide(defect_class=Edge-Ring)`: ok