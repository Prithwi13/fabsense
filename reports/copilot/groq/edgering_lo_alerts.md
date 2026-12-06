# 8D draft, D2-D5: wafer W014016 / run R1526

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: openai/gpt-oss-120b via Groq (open-weight, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W014016 exhibits an Edge‑Ring defect pattern.

## D3. Containment ideas (interim, for human decision)
- Hold further processing of wafer W014016 until edge‑uniformity checks are completed.
- Isolate wafers from the same lot (lot unknown) that show similar Edge‑Ring patterns.
- Notify fab line supervisors to monitor edge‑exclusion zone measurements for upcoming wafers.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Non‑uniform etch at the wafer periphery may be creating the Edge‑Ring defect. | etch | high | Defect class Edge‑Ring identified for wafer W014016 (get_defect_class).; Defect guide lists etch as a cause family for Edge‑Ring (lookup_defect_guide). |
| 2 | Edge‑ring deposition non‑uniformity or focus‑ring wear could be responsible for the Edge‑Ring pattern. | deposition | high | Defect class Edge‑Ring identified for wafer W014016 (get_defect_class).; Defect guide lists deposition as a cause family for Edge‑Ring (lookup_defect_guide). |
| 3 | Improper edge‑bead removal or edge‑exclusion zone settings may be generating the Edge‑Ring defect. | edge bead | high | Defect class Edge‑Ring identified for wafer W014016 (get_defect_class).; Defect guide lists edge bead as a cause family for Edge‑Ring (lookup_defect_guide). |
| 4 | Edge over‑polish during CMP could be producing the observed Edge‑Ring defect. | CMP | high | Defect class Edge‑Ring identified for wafer W014016 (get_defect_class).; Defect guide lists CMP as a cause family for Edge‑Ring (lookup_defect_guide). |

## D5. Suggested checks
- Measure edge‑exclusion zone thickness and critical dimension (CD) across the wafer.
- Review focus‑ring or edge‑ring maintenance history for the etch tool.
- Inspect deposition uniformity logs for edge‑ring variations.
- Verify edge‑bead removal settings and bead thickness measurements.
- Check CMP edge‑over‑polish parameters and pad wear records.

## Limitations
- Analysis is based on a single wafer; broader lot data are not provided.
- No direct process‑sensor data linked to wafer W014016; run‑level sensor information is separate.
- Defect class confidence is high, but alternative class (Loc) has a very low probability (0.03%).
- SPC alert is limited to sensor s028; other SPC data may be missing.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Defect class for wafer W014016 is Edge‑Ring with confidence 0.9993. | `get_defect_class` |
| 2 | Five similar wafers (W021172, W020882, W385240, W202479, W221223) are all labeled Edge‑Ring with cosine similarity ≥0.9984. | `get_similar_wafers` |
| 3 | Defect guide for Edge‑Ring lists cause families: etch, deposition, edge bead, CMP. | `lookup_defect_guide` |
| 4 | SPC alert: sensor s028, rule WE4, value 71.7 (z=0.4352) in phase II, role top. | `get_spc_alerts` |
| 5 | Top sensors for run R1526 (s059, s033, s460, s562, s130) have negative SHAP values, indicating they lower risk. | `get_top_sensors` |
| 6 | Run R1526 risk score 0.0412 places it in the top 97.9% of runs (least risky); flagged_for_review is false. | `get_failure_risk` |
| 7 | Assess indicates low_confidence false, send_to_review true for wafer W014016. | `assess` |
| 8 | Assess reports 1 SPC alert (sensor s028) for run R1526. | `assess` |

## Self-check (grounding, separation)
- 34/34 numbers and IDs found in tool outputs; draft attempts: 2; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W014016)`: ok
- `get_similar_wafers(wafer_id=W014016)`: ok
- `get_failure_risk(run_id=R1526)`: ok
- `get_top_sensors(run_id=R1526)`: ok
- `get_spc_alerts(run_id=R1526)`: ok
- `lookup_defect_guide(defect_class=Edge-Ring)`: ok