# 8D draft, D2-D5: wafer W001463 / run R1344

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: openai/gpt-oss-120b via Groq (open-weight, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W001463 exhibits an Edge‑Loc defect pattern. Run R1344 is ranked among the top 0.4% of runs by failure‑risk and is flagged for review.

## D3. Containment ideas (interim, for human decision)
- Hold wafer W001463 pending verification of handling and edge‑process steps.
- Flag run R1344 for immediate review according to the risk ranking.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | A localized handling contact point on the wafer edge introduced the Edge‑Loc defect. | handling | high | Defect class Edge‑Loc identified for wafer W001463 (get_defect_class).; Defect guide lists handling as a cause family for Edge‑Loc (lookup_defect_guide). |
| 2 | Non‑uniform edge‑bead removal on one side of the wafer caused the localized edge defect. | edge bead | high | Defect class Edge‑Loc identified for wafer W001463 (get_defect_class).; Defect guide lists edge bead as a cause family for Edge‑Loc (lookup_defect_guide). |
| 3 | Improper clamp or chuck contact at a specific edge angle produced the defect region. | clamp | high | Defect class Edge‑Loc identified for wafer W001463 (get_defect_class).; Defect guide lists clamp as a cause family for Edge‑Loc (lookup_defect_guide). |
| 4 | Localized edge etch non‑uniformity resulted in the Edge‑Loc pattern. | etch | high | Defect class Edge‑Loc identified for wafer W001463 (get_defect_class).; Defect guide lists etch as a cause family for Edge‑Loc (lookup_defect_guide). |

## D5. Suggested checks
- Inspect handling equipment for edge‑contact anomalies on the steps used for wafer W001463.
- Measure edge‑bead thickness uniformity across the wafer edge; repeat bead removal if needed.
- Verify clamp/chuck alignment and contact points for the relevant lithography/etch tools.
- Review edge‑etch process parameters and uniformity logs for the lot containing W001463.
- Examine sensor s000 (value 2964.69) and sensor s460 (value 37.3638) for abnormal readings that raised risk in run R1344 (get_top_sensors).
- Check recent maintenance or calibration records for sensors s000 and s460.
- Confirm that no SPC alerts were generated for run R1344 (get_spc_alerts).

## Limitations
- No SPC alerts were present for run R1344, limiting statistical process insight.
- Sensor values are provided without historical baselines; interpretation requires human context.
- Similarity analysis includes only five wafers, all from the same defect class, which may not capture broader pattern variability.
- Root‑cause hypotheses are based solely on the defect guide families; detailed process logs are unavailable.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W001463 classified as Edge‑Loc with confidence 0.9913. | `get_defect_class` |
| 2 | Five similar wafers (W711846, W738997, W073992, W313680, W691046) all labeled Edge‑Loc with cosine similarity ≥0.9855. | `get_similar_wafers` |
| 3 | Defect guide for Edge‑Loc lists cause families: handling, edge bead, clamp, etch. | `lookup_defect_guide` |
| 4 | Run R1344 risk score 0.1392, ranked in the top 0.4% of runs, flagged for review. | `get_failure_risk` |
| 5 | Top sensors for run R1344: s000 (value 2964.69, raises risk), s460 (value 37.3638, raises risk); other sensors lower risk. | `get_top_sensors` |
| 6 | No SPC alerts were generated for run R1344. | `get_spc_alerts` |
| 7 | Assessment indicates high confidence in defect class, send_to_review true, low_confidence false. | `assess` |

## Self-check (grounding, separation)
- 37/37 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W001463)`: ok
- `get_similar_wafers(wafer_id=W001463)`: ok
- `get_failure_risk(run_id=R1344)`: ok
- `get_top_sensors(run_id=R1344)`: ok
- `get_spc_alerts(run_id=R1344)`: ok
- `lookup_defect_guide(defect_class=Edge-Loc)`: ok