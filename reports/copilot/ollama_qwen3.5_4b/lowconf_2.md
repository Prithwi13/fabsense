# 8D draft, D2-D5: wafer W007914 / run R1451

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:4b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W007914 shows a defect class of Edge-Loc with low confidence (0.483). Run R1451 has no SPC alerts and is ranked as one of the least risky runs in the period (top 98.7% by risk, among the least risky).

## D3. Containment ideas (interim, for human decision)
- Do not discuss whether the run explains or causes the wafer pattern.
- Do not propose checks on the run to explain the wafer pattern.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Localized edge contact (handling, clamp, or chuck contact point) caused defects in one region of the edge. | handling | low | Wafer W007914 defect class is Edge-Loc (assess: 0.483).; Defect guide lists 'handling' as a cause for localized edge failures. |
| 2 | Edge-bead removal issue on one side caused defects. | edge bead | low | Wafer W007914 defect class is Edge-Loc (assess: 0.483).; Defect guide lists 'edge bead' as a cause for localized edge failures. |
| 3 | Local edge etch or deposition non-uniformity caused defects. | etch | low | Wafer W007914 defect class is Edge-Loc (assess: 0.483).; Defect guide lists 'etch' as a cause for localized edge failures. |

## D5. Suggested checks
- Check if the failing region on Wafer W007914 sits at the same angle (notch-relative) on other wafers with Edge-Loc defects.
- Review handling and clamp contact points for the steps involved in the process of Wafer W007914.

## Limitations
- Confidence is low (0.483); alternative class 'none' has probability 0.4417.
- Run R1451 has no SPC alerts and is not flagged for review.
- No evidence links the run to the wafer pattern.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W007914 defect class is Edge-Loc with confidence 0.483. | `assess` |
| 2 | Run R1451 has no SPC alerts. | `get_spc_alerts` |
| 3 | Run R1451 is ranked as one of the least risky runs in the period (top 98.7% by risk, among the least risky). | `assess` |
| 4 | Defect guide lists 'handling', 'edge bead', 'clamp', and 'etch' as cause families for Edge-Loc. | `lookup_defect_guide` |

## Self-check (grounding, separation)
- 20/20 numbers and IDs found in tool outputs; draft attempts: 2; result: FAIL
- Discusses the unlinked run as explaining the wafer (ignore): explains or causes the wafer pattern; explain the wafer pattern

## Tool calls
- `get_defect_class(wafer_id=W007914)`: ok
- `get_similar_wafers(wafer_id=W007914)`: ok
- `get_failure_risk(run_id=R1451)`: ok
- `get_top_sensors(run_id=R1451)`: ok
- `get_spc_alerts(run_id=R1451)`: ok
- `lookup_defect_guide(defect_class=Edge-Loc)`: ok
- `lookup_defect_guide(defect_class=none)`: ok