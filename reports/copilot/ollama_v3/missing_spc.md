# 8D draft, D2-D5: wafer W001463 / run R1401

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W001463 exhibits an Edge-Loc defect pattern with high confidence (0.9913). The run R1401 is flagged for review due to a failure-risk score of 0.1033, placing it in the top 6.0% of runs by risk during the period. SPC alerts are unavailable for this run.

## D3. Containment ideas (interim, for human decision)
- Hold wafer W001463 pending root-cause verification.
- Review run R1401 status; note that it is flagged for review but no specific containment action is defined by the current evidence.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Localized edge contact during handling or clamping. | handling | high | Defect class is Edge-Loc with probability 0.9913 (tool: get_defect_class).; Defect guide lists 'handling' as a cause family for Edge-Loc (tool: lookup_defect_guide). |
| 2 | Localized edge bead removal issue on one side. | edge bead | high | Defect class is Edge-Loc with probability 0.9913 (tool: get_defect_class).; Defect guide lists 'edge bead' as a cause family for Edge-Loc (tool: lookup_defect_guide). |
| 3 | Localized clamp or chuck contact point issue. | clamp | high | Defect class is Edge-Loc with probability 0.9913 (tool: get_defect_class).; Defect guide lists 'clamp' as a cause family for Edge-Loc (tool: lookup_defect_guide). |
| 4 | Local edge etch or deposition non-uniformity. | etch | high | Defect class is Edge-Loc with probability 0.9913 (tool: get_defect_class).; Defect guide lists 'etch' as a cause family for Edge-Loc (tool: lookup_defect_guide). |

## D5. Suggested checks
- Inspect wafer W001463 to verify if the failing region sits at the same angle (notch-relative) on other wafers.
- Verify handling and clamp contact points for the process steps involved in wafer W001463.
- Check sensor s033 (value: 9.9095) and s333 (value: 8.0089) for run R1401, as these sensors raised risk according to SHAP analysis.

## Limitations
- SPC alerts are unavailable for run R1401 due to a tool outage; no alert data can be reviewed.
- The defect class is derived from wafer W001463 only; no direct link exists between run R1401 and wafer W001463 in the provided data.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W001463 defect class is Edge-Loc with confidence 0.9913. | `get_defect_class` |
| 2 | Run R1401 has a failure-risk score of 0.1033 and is in the top 6.0% of runs by risk. | `get_failure_risk` |
| 3 | Run R1401 sensors s033 (9.9095) and s333 (8.0089) raised risk; sensors s059, s562, and s090 lowered risk. | `get_top_sensors` |
| 4 | Defect guide for Edge-Loc lists cause families: handling, edge bead, clamp, etch. | `lookup_defect_guide` |
| 5 | SPC alerts tool is unavailable for run R1401. | `get_spc_alerts` |

## Self-check (grounding)
- 36/36 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W001463)`: ok
- `get_similar_wafers(wafer_id=W001463)`: ok
- `get_failure_risk(run_id=R1401)`: ok
- `get_top_sensors(run_id=R1401)`: ok
- `get_spc_alerts(run_id=R1401)`: FAILED: RuntimeError: tool unavailable (simulated outage)
- `lookup_defect_guide(defect_class=Edge-Loc)`: ok