# 8D draft, D2-D5: wafer W014016 / run R1526

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W014016 exhibits an Edge-Ring defect pattern with high confidence (0.9993). The run R1526 is flagged as low-risk (ranked in the top 97.9% of runs by risk, meaning it is among the least risky) and was not flagged for review. No SPC alerts were triggered on sensors s059, s033, s460, s562, or s130 during run R1526. A single SPC alert exists on sensor s028 (rule WE4, z=0.4352) but is not among the top sensors for this run.

## D3. Containment ideas (interim, for human decision)
- Hold wafer W014016 pending root-cause verification.
- Verify if similar wafers (W021172, W020882, W385240, W202479, W221223) from lots lot2509, lot2498, lot23102, lot12910, and lot13962 show consistent Edge-Ring patterns.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Edge-uniformity problem in etch or deposition causing edge rings. | etch | high | Defect class is Edge-Ring with confidence 0.9993 (tool: get_defect_class).; Defect guide lists 'etch' as a cause family for Edge-Ring failures all the way round the wafer edge (tool: lookup_defect_guide). |
| 2 | Edge-uniformity problem in deposition causing edge rings. | deposition | high | Defect class is Edge-Ring with confidence 0.9993 (tool: get_defect_class).; Defect guide lists 'deposition' as a cause family for Edge-Ring failures all the way round the wafer edge (tool: lookup_defect_guide). |
| 3 | Edge-bead removal setting issue. | edge bead | high | Defect class is Edge-Ring with confidence 0.9993 (tool: get_defect_class).; Defect guide lists 'edge bead' as a cause family for Edge-Ring failures all the way round the wafer edge (tool: lookup_defect_guide). |
| 4 | CMP edge over-polish. | CMP | high | Defect class is Edge-Ring with confidence 0.9993 (tool: get_defect_class).; Defect guide lists 'CMP' as a cause family for Edge-Ring failures all the way round the wafer edge (tool: lookup_defect_guide). |

## D5. Suggested checks
- Measure edge-exclusion-zone thickness and CD measurements on wafer W014016.
- Review focus-ring or edge-ring maintenance history for the process steps associated with wafer W014016.
- Inspect similar wafers (W021172, W020882, W385240, W202479, W221223) to confirm consistent Edge-Ring patterns across lots.

## Limitations
- Run R1526 is ranked in the top 97.9% of runs by risk (among the least risky) and was not flagged for review; therefore, run-level sensor data does not provide strong evidence to explain the wafer pattern.
- No SPC alerts were triggered on the top sensors (s059, s033, s460, s562, s130) during run R1526.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W014016 has defect class Edge-Ring with confidence 0.9993. | `get_defect_class` |
| 2 | Run R1526 is ranked in the top 97.9% of runs by risk (among the least risky). | `get_failure_risk` |
| 3 | Run R1526 was not flagged for review. | `get_failure_risk` |
| 4 | Defect guide lists etch, deposition, edge bead, and CMP as cause families for Edge-Ring. | `lookup_defect_guide` |
| 5 | Five similar wafers (W021172, W020882, W385240, W202479, W221223) were found with cosine similarity > 0.9984. | `get_similar_wafers` |
| 6 | One SPC alert exists on sensor s028 (rule WE4, z=0.4352), but it is not among the top sensors for run R1526. | `get_spc_alerts` |

## Self-check (grounding)
- 58/58 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W014016)`: ok
- `get_similar_wafers(wafer_id=W014016)`: ok
- `get_failure_risk(run_id=R1526)`: ok
- `get_top_sensors(run_id=R1526)`: ok
- `get_spc_alerts(run_id=R1526)`: ok
- `lookup_defect_guide(defect_class=Edge-Ring)`: ok