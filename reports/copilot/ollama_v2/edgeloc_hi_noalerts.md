# 8D draft, D2-D5: wafer W001463 / run R1344

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W001463 exhibits an Edge-Loc defect pattern with high confidence (0.9913). The run R1344 is flagged for review due to a high failure-risk score (0.1392), ranking in the top 0.4% of runs by risk during the period, and exceeds the review budget threshold (0.0988). No SPC alerts were generated for the run.

## D3. Containment ideas (interim, for human decision)
- Hold wafer W001463 pending root-cause verification.
- Review run R1344 status; no immediate containment action required for the run itself as it is not linked to a specific failure event in this context.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Localized edge contact during handling or clamping. | handling | high | Defect class is Edge-Loc with 99.13% confidence (tool: get_defect_class).; Similar wafers (W711846, W738997, W073992, W313680, W691046) all show Edge-Loc patterns (tool: get_similar_wafers).; Defect guide lists 'handling' as a primary family for localized edge failures (tool: lookup_defect_guide). |
| 2 | Localized edge bead removal issue on one side. | edge bead | high | Defect class is Edge-Loc with 99.13% confidence (tool: get_defect_class).; Defect guide lists 'edge bead' as a primary family for localized edge failures (tool: lookup_defect_guide). |
| 3 | Localized clamp or chuck contact point issue. | clamp | high | Defect class is Edge-Loc with 99.13% confidence (tool: get_defect_class).; Defect guide lists 'clamp' as a primary family for localized edge failures (tool: lookup_defect_guide). |
| 4 | Local edge etch or deposition non-uniformity. | etch | high | Defect class is Edge-Loc with 99.13% confidence (tool: get_defect_class).; Defect guide lists 'etch' as a primary family for localized edge failures (tool: lookup_defect_guide). |

## D5. Suggested checks
- Inspect wafer W001463 to verify if the failing region sits at the same angle (notch-relative) on other wafers from the same lot or tool set.
- Review handling and clamp contact points for the process steps involved in wafer W001463's production.
- Check for localized edge bead removal issues on one side of wafer W001463.
- Verify local edge etch or deposition non-uniformity on wafer W001463.

## Limitations
- Run R1344 is treated as separate evidence from wafer W001463; no causal link is established between the run's sensor readings and the wafer's defect pattern.
- No SPC alerts were found for run R1344 (tool: get_spc_alerts), limiting immediate process deviation detection.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W001463 has defect class Edge-Loc with confidence 0.9913. | `get_defect_class` |
| 2 | Run R1344 has failure risk 0.1392, ranking in top 0.4% of runs by risk. | `get_failure_risk` |
| 3 | Run R1344 is flagged for review (risk > cutoff 0.0988). | `get_failure_risk` |
| 4 | No SPC alerts were generated for run R1344. | `get_spc_alerts` |
| 5 | Defect guide lists cause families: handling, edge bead, clamp, etch for Edge-Loc. | `lookup_defect_guide` |
| 6 | Five similar wafers (W711846, W738997, W073992, W313680, W691046) all show Edge-Loc patterns. | `get_similar_wafers` |

## Self-check (grounding)
- 37/37 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W001463)`: ok
- `get_similar_wafers(wafer_id=W001463)`: ok
- `get_failure_risk(run_id=R1344)`: ok
- `get_top_sensors(run_id=R1344)`: ok
- `get_spc_alerts(run_id=R1344)`: ok
- `lookup_defect_guide(defect_class=Edge-Loc)`: ok