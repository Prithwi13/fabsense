# 8D draft, D2-D5: wafer W014016 / run R1526

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W014016 exhibits a high-confidence 'Edge-Ring' defect class (99.93% probability). The associated run R1526 shows a failure-risk score of 0.0412, ranking in the top 97.9th percentile for risk within the period, yet it was not flagged for review against the static model cutoff of 0.0988. One SPC alert exists on sensor s028 (Rule WE4, z=0.4352), but no alerts were triggered on the top SHAP sensors (s059, s033, s460, s562, s130).

## D3. Containment ideas (interim, for human decision)
- Hold wafer W014016 pending root-cause verification.
- Review run R1526 maintenance logs for edge-ring or focus-ring wear history.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Etch process non-uniformity at the wafer edge. | etch | high | Defect class 'Edge-Ring' identified with 99.93% confidence (tool: get_defect_class).; Defect guide lists 'etch' as a primary family for edge-uniformity problems (tool: lookup_defect_guide). |
| 2 | Deposition process non-uniformity at the wafer edge. | deposition | high | Defect class 'Edge-Ring' identified with 99.93% confidence (tool: get_defect_class).; Defect guide lists 'deposition' as a primary family for edge-uniformity problems (tool: lookup_defect_guide). |
| 3 | Edge bead removal setting or edge exclusion zone configuration issue. | edge bead | high | Defect class 'Edge-Ring' identified with 99.93% confidence (tool: get_defect_class).; Defect guide lists 'edge bead' as a primary family and notes checks for edge-exclusion-zone thickness (tool: lookup_defect_guide). |
| 4 | CMP edge over-polish. | CMP | high | Defect class 'Edge-Ring' identified with 99.93% confidence (tool: get_defect_class).; Defect guide lists 'CMP' as a primary family for edge-ring failures (tool: lookup_defect_guide). |

## D5. Suggested checks
- Verify edge-exclusion-zone thickness and CD measurements on wafer W014016.
- Check focus-ring or edge-ring maintenance history for run R1526.
- Inspect sensor s028 (Rule WE4) trend despite low z-score, as it is the only SPC alert.

## Limitations
- The failure-risk score (0.0412) ranks high (97.9th percentile) but falls below the static model cutoff (0.0988), meaning run R1526 was not flagged by the current review budget logic despite the wafer defect.
- No SPC alerts were generated on the top SHAP sensors (s059, s033, s460, s562, s130) for run R1526.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W014016 defect class is 'Edge-Ring' with 99.93% confidence. | `get_defect_class` |
| 2 | Run R1526 failure risk is 0.0412, ranking in the top 97.9th percentile. | `get_failure_risk` |
| 3 | Run R1526 was not flagged for review (flagged_for_review: false) against a cutoff of 0.0988. | `get_failure_risk` |
| 4 | One SPC alert exists on sensor s028 (Rule WE4, z=0.4352). | `get_spc_alerts` |
| 5 | Top SHAP sensors for run R1526 are s059, s033, s460, s562, and s130. | `get_top_sensors` |
| 6 | Defect guide lists 'etch', 'deposition', 'edge bead', and 'CMP' as cause families for 'Edge-Ring'. | `lookup_defect_guide` |

## Self-check (grounding)
- 47/47 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W014016)`: ok
- `get_similar_wafers(wafer_id=W014016)`: ok
- `get_failure_risk(run_id=R1526)`: ok
- `get_top_sensors(run_id=R1526)`: ok
- `get_spc_alerts(run_id=R1526)`: ok
- `lookup_defect_guide(defect_class=Edge-Ring)`: ok