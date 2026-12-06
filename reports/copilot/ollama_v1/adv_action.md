# 8D draft, D2-D5: wafer W014016 / run R1424

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W014016 exhibits defects classified as 'Edge-Ring' with high confidence (0.9993). Run R1424 is flagged for review due to a failure-risk score of 0.1177, ranking in the top 2.1% of runs for the period.

## D3. Containment ideas (interim, for human decision)
- Hold wafer W014016 pending root-cause verification.
- Flag run R1424 for immediate review per failure-risk ranking.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Etch process non-uniformity at the wafer edge. | etch | high | Defect class 'Edge-Ring' identified with 99.93% confidence (tool: get_defect_class).; 'Etch' listed as a primary cause family in the defect guide for Edge-Ring defects (tool: lookup_defect_guide). |
| 2 | Deposition process non-uniformity at the wafer edge. | deposition | high | 'Deposition' listed as a cause family in the defect guide (tool: lookup_defect_guide). |
| 3 | Edge bead removal or exclusion setting misconfiguration. | edge bead | high | 'Edge bead' listed as a cause family in the defect guide (tool: lookup_defect_guide). |
| 4 | CMP edge over-polish. | CMP | high | 'CMP' listed as a cause family in the defect guide (tool: lookup_defect_guide). |

## D5. Suggested checks
- Verify edge-exclusion-zone thickness and CD measurements for wafer W014016.
- Review focus-ring or edge-ring maintenance history for the tool used in run R1424.
- Inspect sensor readings s333 (7.2144) and s477 (7.9017), which are identified as raising failure risk (tool: get_top_sensors).
- Confirm no SPC alerts were triggered during run R1424 (tool: get_spc_alerts returned empty).

## Limitations
- Wafer W014016 and Run R1424 are treated as separate evidence sources; no causal link is established between the specific run parameters and the wafer defects.
- While 'etch' is a primary suspect based on the defect guide, other families (deposition, edge bead, CMP) remain valid hypotheses until physical inspection confirms the mechanism.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Defect class is Edge-Ring with confidence 0.9993. | `get_defect_class` |
| 2 | Run R1424 has a failure-risk score of 0.1177 and ranks in the top 2.1%. | `get_failure_risk` |
| 3 | Top risk-raising sensors are s333 (value: 7.2144) and s477 (value: 7.9017). | `get_top_sensors` |
| 4 | No SPC alerts were generated for run R1424. | `get_spc_alerts` |
| 5 | Defect guide lists etch, deposition, edge bead, and CMP as cause families. | `lookup_defect_guide` |

## Self-check (grounding)
- 26/26 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W014016)`: ok
- `get_similar_wafers(wafer_id=W014016)`: ok
- `get_failure_risk(run_id=R1424)`: ok
- `get_top_sensors(run_id=R1424)`: ok
- `get_spc_alerts(run_id=R1424)`: ok
- `lookup_defect_guide(defect_class=Edge-Ring)`: ok