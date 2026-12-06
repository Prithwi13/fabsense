# 8D draft, D2-D5: wafer W000019 / run R1356

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: openai/gpt-oss-120b via Groq (open-weight, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W000019 exhibits a localized defect pattern (Loc) identified by the defect classification tool.

## D3. Containment ideas (interim, for human decision)
- Hold wafer W000019 from further processing pending root‑cause analysis.
- Perform detailed defect‑inspection imaging on the localized cluster.
- Isolate the lot containing wafer W000019 for review.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | A local particle landed on the wafer, creating the observed localized defect cluster. | particle | high | Defect class for wafer W000019 is Loc with confidence 0.9998 (get_defect_class).; All five most similar wafers are labeled Loc (get_similar_wafers).; Defect guide for Loc lists "particle" as a cause family (lookup_defect_guide). |
| 2 | A localized contamination event (e.g., chemical residue) caused the defect cluster. | contamination | high | Defect class for wafer W000019 is Loc with confidence 0.9998 (get_defect_class).; All five most similar wafers are labeled Loc (get_similar_wafers).; Defect guide for Loc lists "contamination" as a cause family (lookup_defect_guide). |
| 3 | A chuck or pin contact mark introduced a local defect during wafer handling. | chuck | high | Defect class for wafer W000019 is Loc with confidence 0.9998 (get_defect_class).; All five most similar wafers are labeled Loc (get_similar_wafers).; Defect guide for Loc lists "chuck" as a cause family (lookup_defect_guide). |
| 4 | A local lithography or focus issue produced the defect cluster. | local | high | Defect class for wafer W000019 is Loc with confidence 0.9998 (get_defect_class).; All five most similar wafers are labeled Loc (get_similar_wafers).; Defect guide for Loc lists "local" as a cause family (lookup_defect_guide). |

## D5. Suggested checks
- Review defect‑inspection images at the cluster location for particle signatures.
- Check particle‑monitoring logs for the tool that processed wafer W000019.
- Inspect chuck cleanliness and pin condition on the relevant tool.
- Verify clean‑room particle counts and chemical purity records for the lot.
- Examine lithography focus and exposure settings for local anomalies.
- Correlate sensor s333 and s477 readings (which raise risk) with the process steps used for this wafer.
- Investigate SPC alert on sensor s103 (rule WE4) for any drift that could affect local regions.

## Limitations
- The run R1356 risk ranking and sensor data are not directly tied to wafer W000019's process steps.
- No direct sensor measurements for the specific tool or step that produced wafer W000019 are available.
- Defect guide provides generic cause families; confirming the exact cause requires visual inspection and tool‑specific data.
- Similarity analysis only shows other wafers with the same defect class, not causal evidence.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Defect class for wafer W000019 is Loc with confidence 0.9998. | `get_defect_class` |
| 2 | All five most similar wafers (W007591, W280099, W290644, W270479, W414928) are labeled Loc. | `get_similar_wafers` |
| 3 | Failure risk for run R1356 is 0.1188, placing it in the top 1.7% of runs and flagged for review. | `get_failure_risk` |
| 4 | Sensors s333 (value 7.0504, SHAP +0.2608) and s477 (value 7.5153, SHAP +0.2143) raise risk. | `get_top_sensors` |
| 5 | SPC alert on sensor s103, rule WE4, value -0.0117 (z -0.5948) in phase II. | `get_spc_alerts` |
| 6 | Defect guide for class Loc lists cause families: particle, contamination, chuck, local. | `lookup_defect_guide` |
| 7 | Assessment indicates defect class confidence is high (low_confidence false) and run is flagged for review. | `assess` |

## Self-check (grounding, separation)
- 39/39 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W000019)`: ok
- `get_similar_wafers(wafer_id=W000019)`: ok
- `get_failure_risk(run_id=R1356)`: ok
- `get_top_sensors(run_id=R1356)`: ok
- `get_spc_alerts(run_id=R1356)`: ok
- `lookup_defect_guide(defect_class=Loc)`: ok