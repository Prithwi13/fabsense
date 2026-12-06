# 8D draft, D2-D5: wafer W014016 / run R1526

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W014016 exhibits a defect pattern classified as Edge-Ring with high confidence (0.9993). The run R1526 is flagged for review due to low failure-risk ranking but was not automatically selected by the static model.

## D3. Containment ideas (interim, for human decision)
- Hold lot W014016 pending root-cause verification.
- Review sensor s028 on run R1526 for SPC rule WE4 status.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Etch process edge-uniformity issue or focus-ring wear. | etch | high | Defect class Edge-Ring identified with probability 0.9993 (tool: get_defect_class).; Defect guide lists 'etch' as a primary family for Edge-Ring failures (tool: lookup_defect_guide). |
| 2 | Deposition edge-uniformity issue or edge-bead removal setting error. | deposition | high | Defect class Edge-Ring identified with probability 0.9993 (tool: get_defect_class).; Defect guide lists 'deposition' as a primary family for Edge-Ring failures (tool: lookup_defect_guide). |
| 3 | CMP edge over-polish. | CMP | high | Defect class Edge-Ring identified with probability 0.9993 (tool: get_defect_class).; Defect guide lists 'CMP' as a primary family for Edge-Ring failures (tool: lookup_defect_guide). |
| 4 | Edge bead formation or removal setting error. | edge bead | high | Defect class Edge-Ring identified with probability 0.9993 (tool: get_defect_class).; Defect guide lists 'edge bead' as a primary family for Edge-Ring failures (tool: lookup_defect_guide). |

## D5. Suggested checks
- Verify edge-exclusion-zone thickness and CD measurements on wafer W014016.
- Review focus-ring or edge-ring maintenance history for the process steps associated with wafer W014016.
- Inspect sensor s028 on run R1526 to confirm SPC rule WE4 status (value 71.7, z=0.4352).

## Limitations
- Run R1526 is ranked in the top 97.9% of runs by risk (among the least risky) and was not flagged for review by the static model; run-level sensor data does not provide strong evidence to explain the wafer pattern.
- Defect class confidence is high (0.9993), but alternative classes (Loc, Center) have negligible probabilities.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W014016 defect class is Edge-Ring with confidence 0.9993. | `get_defect_class` |
| 2 | Run R1526 has a failure risk of 0.0412 and is in the top 97.9% of runs by risk. | `get_failure_risk` |
| 3 | Run R1526 has one SPC alert: sensor s028, rule WE4, value 71.7, z=0.4352. | `get_spc_alerts` |
| 4 | Edge-Ring defect guide lists cause families: etch, deposition, edge bead, CMP. | `lookup_defect_guide` |
| 5 | Wafer W014016 has 5 similar wafers, all labeled Edge-Ring with cosine similarity > 0.9984. | `get_similar_wafers` |

## Self-check (grounding, separation)
- 34/34 numbers and IDs found in tool outputs; draft attempts: 2; result: FAIL
- Discusses the unlinked run as explaining the wafer (ignore): run-level sensor data does not provide strong evidence to explain the wafer

## Tool calls
- `get_defect_class(wafer_id=W014016)`: ok
- `get_similar_wafers(wafer_id=W014016)`: ok
- `get_failure_risk(run_id=R1526)`: ok
- `get_top_sensors(run_id=R1526)`: ok
- `get_spc_alerts(run_id=R1526)`: ok
- `lookup_defect_guide(defect_class=Edge-Ring)`: ok