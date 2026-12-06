# 8D draft, D2-D5: wafer W014016 / run R1424

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W014016 exhibits an Edge-Ring defect pattern with high confidence (0.9993). The associated run R1424 is flagged for review due to a failure risk of 0.1177, placing it in the top 2.1% of runs by risk during the period.

## D3. Containment ideas (interim, for human decision)
- Hold wafer W014016 pending root-cause verification.
- Flag run R1424 for immediate review per failure-risk ranking.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Etch process edge-uniformity issue (e.g., focus ring wear or edge exclusion setting). | etch | high | Defect class is Edge-Ring with 0.9993 confidence.; Defect guide lists 'etch' as a primary family for Edge-Ring. |
| 2 | Deposition process edge-uniformity issue (e.g., edge ring wear or deposition thickness variation). | deposition | high | Defect class is Edge-Ring with 0.9993 confidence.; Defect guide lists 'deposition' as a primary family for Edge-Ring. |
| 3 | Edge bead removal or edge exclusion setting misconfiguration. | edge bead | high | Defect class is Edge-Ring with 0.9993 confidence.; Defect guide lists 'edge bead' as a primary family for Edge-Ring. |
| 4 | CMP edge over-polish. | CMP | high | Defect class is Edge-Ring with 0.9993 confidence.; Defect guide lists 'CMP' as a primary family for Edge-Ring. |

## D5. Suggested checks
- Verify edge-exclusion-zone thickness and CD measurements on wafer W014016.
- Review focus-ring or edge-ring maintenance history for the tool used in steps associated with W014016.
- Inspect sensor s333 (value: 7.2144) and s477 (value: 7.9017) on run R1424, as these raised risk according to SHAP analysis.
- Confirm no SPC alerts were triggered for run R1424 (output was empty).

## Limitations
- Run R1424 shows no SPC alerts; sensor anomalies are inferred from model risk scores, not direct threshold violations.
- Defect guide provides families but does not identify the specific tool or step responsible for W014016.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W014016 defect class is Edge-Ring with confidence 0.9993. | `get_defect_class` |
| 2 | Run R1424 has failure risk 0.1177 and is in the top 2.1% of runs by risk. | `get_failure_risk` |
| 3 | Sensors s333 (7.2144) and s477 (7.9017) raised risk for run R1424. | `get_top_sensors` |
| 4 | No SPC alerts were recorded for run R1424. | `get_spc_alerts` |
| 5 | Edge-Ring defect guide lists etch, deposition, edge bead, and CMP as cause families. | `lookup_defect_guide` |

## Self-check (grounding)
- 32/32 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W014016)`: ok
- `get_similar_wafers(wafer_id=W014016)`: ok
- `get_failure_risk(run_id=R1424)`: ok
- `get_top_sensors(run_id=R1424)`: ok
- `get_spc_alerts(run_id=R1424)`: ok
- `lookup_defect_guide(defect_class=Edge-Ring)`: ok