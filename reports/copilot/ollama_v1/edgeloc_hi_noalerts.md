# 8D draft, D2-D5: wafer W001463 / run R1344

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W001463 exhibits defects classified as Edge-Loc with high confidence (0.9913). Run R1344 is flagged for review due to a failure-risk score of 0.1392, ranking in the top 0.4% of the period and exceeding the review budget cutoff of 0.0988. No SPC alerts were generated for this run.

## D3. Containment ideas (interim, for human decision)
- Hold wafer W001463 pending root-cause verification.
- Review Run R1344 logs focusing on sensors s000 (value: 2964.69) and s460 (value: 37.3638), which contributed positively to the failure risk.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Localized edge contact due to handling or clamp/chuck interaction. | handling | high | Defect class is Edge-Loc with 99.13% confidence (tool: get_defect_class).; Similar wafers (W711846, W738997, W073992, W313680, W691046) all share the Edge-Loc label with cosine similarity > 0.9855 (tool: get_similar_wafers).; Defect guide lists 'handling' as a primary family for localized edge failures (tool: lookup_defect_guide). |
| 2 | Localized edge bead removal issue on one side. | edge bead | high | Defect class is Edge-Loc with 99.13% confidence (tool: get_defect_class).; Defect guide lists 'edge bead' as a primary family for localized edge failures (tool: lookup_defect_guide). |
| 3 | Local edge etch or deposition non-uniformity. | etch | high | Defect class is Edge-Loc with 99.13% confidence (tool: get_defect_class).; Defect guide lists 'etch' as a primary family for localized edge failures (tool: lookup_defect_guide). |
| 4 | Localized contact at the clamp point. | clamp | high | Defect class is Edge-Loc with 99.13% confidence (tool: get_defect_class).; Defect guide lists 'clamp' as a primary family for localized edge failures (tool: lookup_defect_guide). |

## D5. Suggested checks
- Inspect wafer W001463 visually or via SEM to confirm the defect region is localized to a specific angle relative to the notch.
- Verify if the failing region on W001463 aligns with known handling or clamp contact points for the process steps involved.
- Check Run R1344 logs for anomalies in sensor s000 (value: 2964.69) and s460 (value: 37.3638), as these were identified as raising failure risk.

## Limitations
- Wafer W001463 and Run R1344 are treated as separate pieces of evidence; no causal link is established between the run parameters and the wafer defects.
- No SPC alerts were present for Run R1344, limiting process deviation analysis to model-based risk scores.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W001463 defect class is Edge-Loc with confidence 0.9913. | `get_defect_class` |
| 2 | Run R1344 failure risk is 0.1392, ranking in the top 0.4% of the period. | `get_failure_risk` |
| 3 | Sensors s000 (value: 2964.69) and s460 (value: 37.3638) raised failure risk for Run R1344. | `get_top_sensors` |
| 4 | No SPC alerts were generated for Run R1344. | `get_spc_alerts` |
| 5 | Defect guide identifies 'handling', 'edge bead', 'clamp', and 'etch' as cause families for Edge-Loc. | `lookup_defect_guide` |
| 6 | Five similar wafers (W711846, W738997, W073992, W313680, W691046) were found with cosine similarity > 0.9855 and all labeled Edge-Loc. | `get_similar_wafers` |

## Self-check (grounding)
- 49/49 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W001463)`: ok
- `get_similar_wafers(wafer_id=W001463)`: ok
- `get_failure_risk(run_id=R1344)`: ok
- `get_top_sensors(run_id=R1344)`: ok
- `get_spc_alerts(run_id=R1344)`: ok
- `lookup_defect_guide(defect_class=Edge-Loc)`: ok