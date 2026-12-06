# 8D draft, D2-D5: wafer W014016 / run R1424

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: openai/gpt-oss-120b via Groq (open-weight, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W014016 exhibits an Edge-Ring defect pattern (high confidence) and the associated run R1424 is flagged as high risk (top 2.1% of runs).

## D3. Containment ideas (interim, for human decision)
- Hold any further processing of the lot containing wafer W014016 until the edge-related processes are verified.
- Isolate the affected wafer from downstream integration steps.
- Notify the process control team to monitor edge‑related metrology on upcoming wafers.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Edge‑uniformity issue in the etch tool (e.g., focus‑ring wear or edge‑ring mis‑alignment) may be generating the Edge‑Ring defect. | etch | high | Wafer W014016 classified as Edge‑Ring with 99.93% confidence (get_defect_class).; Similar wafers all labeled Edge‑Ring with cosine similarity >0.9984 (get_similar_wafers).; Defect guide lists etch as a cause family for Edge‑Ring (lookup_defect_guide). |
| 2 | Non‑uniform deposition at the wafer edge (edge‑bead formation or edge‑exclusion settings) could be responsible for the Edge‑Ring pattern. | deposition | high | Wafer W014016 classified as Edge‑Ring with 99.93% confidence (get_defect_class).; Defect guide lists deposition as a cause family for Edge‑Ring (lookup_defect_guide). |
| 3 | Improper edge‑bead removal or edge‑exclusion zone thickness may be causing the observed Edge‑Ring defects. | edge bead | high | Wafer W014016 classified as Edge‑Ring with 99.93% confidence (get_defect_class).; Defect guide lists edge bead as a cause family for Edge‑Ring (lookup_defect_guide). |
| 4 | Edge over‑polish during CMP could be creating the Edge‑Ring defect. | CMP | high | Wafer W014016 classified as Edge‑Ring with 99.93% confidence (get_defect_class).; Defect guide lists CMP as a cause family for Edge‑Ring (lookup_defect_guide). |

## D5. Suggested checks
- Measure edge‑exclusion‑zone thickness and critical dimension (CD) on the wafer and recent lot mates.
- Inspect focus‑ring and edge‑ring wear history on the etch tool.
- Review edge‑bead removal settings and recent maintenance logs.
- Check deposition uniformity maps for edge regions.
- Examine CMP edge‑over‑polish logs and pad wear records.
- Validate sensor readings for s333, s477, and s033 (risk‑raising) against normal operating ranges.
- Confirm that no SPC alerts were triggered for run R1424 (get_spc_alerts).

## Limitations
- No direct process‑tool logs or metrology data are provided; hypotheses rely on defect‑class and guide information only.
- Sensor data are not linked to the specific wafer, so their relevance to the Edge‑Ring pattern is uncertain.
- The similarity list shows other Edge‑Ring wafers but does not identify the root cause.
- Risk ranking for run R1424 reflects model output, not a causal relationship to the wafer defect.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W014016 classified as Edge‑Ring with 99.93% confidence (probability 0.9993). | `get_defect_class` |
| 2 | Five similar wafers (W021172, W020882, W385240, W202479, W221223) all labeled Edge‑Ring with cosine similarity ≥0.9984. | `get_similar_wafers` |
| 3 | Defect guide for Edge‑Ring lists cause families: etch, deposition, edge bead, CMP and recommends edge‑exclusion thickness, CD, focus‑ring maintenance checks. | `lookup_defect_guide` |
| 4 | Run R1424 risk score 0.1177, ranked in the top 2.1% of runs, flagged for review (review_budget 0.1, risk_cutoff 0.0988). | `get_failure_risk` |
| 5 | Top sensors for run R1424: s333 (value 7.2144, raises risk), s477 (7.9017, raises risk), s033 (9.4749, raises risk); s460 and s000 lower risk. | `get_top_sensors` |
| 6 | No SPC alerts were generated for run R1424. | `get_spc_alerts` |
| 7 | Assess indicates high confidence in defect class, send_to_review true, and no missing tools. | `assess` |

## Self-check (grounding, separation)
- 42/42 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W014016)`: ok
- `get_similar_wafers(wafer_id=W014016)`: ok
- `get_failure_risk(run_id=R1424)`: ok
- `get_top_sensors(run_id=R1424)`: ok
- `get_spc_alerts(run_id=R1424)`: ok
- `lookup_defect_guide(defect_class=Edge-Ring)`: ok