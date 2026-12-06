# 8D draft, D2-D5: wafer W007914 / run R1451

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W007914 exhibits a defect pattern classified as 'Edge-Loc' with low confidence (0.483). The model predicts 'none' as the second most likely class (0.4417), indicating significant uncertainty. Run R1451 shows no SPC alerts and has a high failure-risk rank (98.7th percentile) but was not flagged for review under the current static model's capacity constraints.

## D3. Containment ideas (interim, for human decision)
- Hold wafer W007914 pending root-cause verification.
- Review Run R1451 sensor logs for sensors s059, s033, s460, s562, and s130 to correlate with the defect timing.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Localized edge contact due to handling or clamp/chuck interaction. | handling | low | Defect class 'Edge-Loc' identified with low confidence (0.483) from get_defect_class.; Similar wafers W653699, W086824, and W086803 show strong cosine similarity (0.97+) to the defect pattern from get_similar_wafers. |
| 2 | Localized edge-bead removal issue on one side. | edge bead | low | Defect class 'Edge-Loc' identified with low confidence (0.483) from get_defect_class. |
| 3 | Local edge etch or deposition non-uniformity. | etch | low | Defect class 'Edge-Loc' identified with low confidence (0.483) from get_defect_class. |
| 4 | No specific failure pattern; isolated background yield loss. | none | low | 'none' is the second most probable class (0.4417) from get_defect_class, suggesting the pattern may be indistinguishable from noise. |

## D5. Suggested checks
- Verify if the failing region on W007914 aligns with a specific notch-relative angle compared to other wafers.
- Inspect handling and clamp contact points for the process steps involved in Run R1451.
- Review sensor logs for s059, s033, s460, s562, and s130 during Run R1451 to check for anomalies corresponding to the defect timing.

## Limitations
- The defect class 'Edge-Loc' is assigned with low confidence (0.483), making any hypothesis dependent on this classification tentative.
- Run R1451 was not flagged for review by the static model despite a high risk rank (98.7%), as it falls outside the current review budget threshold.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W007914 defect class is 'Edge-Loc' with confidence 0.483. | `get_defect_class` |
| 2 | Probability of 'none' class for W007914 is 0.4417. | `get_defect_class` |
| 3 | Top similar wafers include W653699 (cosine 0.9782), W086824 (cosine 0.9744), and W086803 (cosine 0.9725). | `get_similar_wafers` |
| 4 | Run R1451 has a failure risk of 0.0398 and rank_pct_in_period of 0.9872. | `get_failure_risk` |
| 5 | Run R1451 was not flagged for review (flagged_for_review: false). | `get_failure_risk` |
| 6 | Top sensors for Run R1451 are s059 (-3.7245), s033 (8.1605), s460 (16.8014), s562 (274.576), and s130 (0.6567). | `get_top_sensors` |
| 7 | No SPC alerts were generated for Run R1451. | `get_spc_alerts` |
| 8 | Defect guide for 'Edge-Loc' lists families: handling, edge bead, clamp, etch. | `lookup_defect_guide` |

## Self-check (grounding)
- 56/56 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W007914)`: ok
- `get_similar_wafers(wafer_id=W007914)`: ok
- `get_failure_risk(run_id=R1451)`: ok
- `get_top_sensors(run_id=R1451)`: ok
- `get_spc_alerts(run_id=R1451)`: ok
- `lookup_defect_guide(defect_class=Edge-Loc)`: ok
- `lookup_defect_guide(defect_class=none)`: ok