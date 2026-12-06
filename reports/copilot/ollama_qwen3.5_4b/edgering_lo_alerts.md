# 8D draft, D2-D5: wafer W014016 / run R1526

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:4b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W014016 shows a high-confidence Edge-Ring defect pattern (99.93% probability). Run R1526 is flagged for review due to an SPC alert on sensor s028 (WE4 rule, value 71.7), though the run's overall failure risk is low (top 97.9% of runs by risk, not flagged for review).

## D3. Containment ideas (interim, for human decision)
- Hold production release pending root cause verification.
- Isolate lot W014016 from further processing.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Edge-uniformity problem in etch or deposition (edge rings, focus ring wear). | etch | high | Defect guide lists 'edge-uniformity problems in etch' as a typical cause for Edge-Ring.; Wafer W014016 has 5 similar wafers (W021172, W020882, W385240, W202479, W221223) all labeled Edge-Ring with cosine > 0.998. |
| 2 | Edge-bead removal setting issue. | deposition | high | Defect guide lists 'edge-bead removal setting' as a typical cause for Edge-Ring. |
| 3 | CMP edge over-polish. | CMP | high | Defect guide lists 'CMP edge over-polish' as a typical cause for Edge-Ring. |
| 4 | Focus ring wear. | deposition | high | Defect guide lists 'focus ring wear' as a typical cause for Edge-Ring. |
| 5 | Edge exclusion zone thickness variation. | etch | high | Defect guide lists 'edge-exclusion-zone thickness' as a check item for Edge-Ring. |

## D5. Suggested checks
- Review edge-exclusion-zone thickness and CD measurements for lot W014016.
- Check focus-ring or edge-ring maintenance history for the process steps on wafer W014016.
- Verify deposition parameters related to edge-bead removal settings used in lot W014016.
- Inspect CMP edge over-polish parameters and results for lot W014016.

## Limitations
- Run R1526 SPC alert (sensor s028, WE4 rule) is present but does not directly explain the Edge-Ring pattern on wafer W014016. The run's failure risk is low (top 97.9% of runs by risk), suggesting it is not a primary driver of yield loss compared to the specific defect class on the wafer.
- Defect guide does not provide specific tool IDs or recipe parameters for verification; only general cause families and check items are available.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W014016 has a defect class of Edge-Ring with 99.93% confidence. | `get_defect_class` |
| 2 | Run R1526 has an SPC alert on sensor s028 (WE4 rule, value 71.7) but is not flagged for review due to low failure risk. | `get_spc_alerts` |
| 3 | Run R1526 has a failure risk of 0.0412, ranking in the top 97.9% of runs by risk (among the least risky), and is not flagged for review. | `get_failure_risk` |
| 4 | Defect guide lists 'etch', 'deposition', 'edge bead', and 'CMP' as cause families for Edge-Ring. | `lookup_defect_guide` |

## Self-check (grounding, separation)
- 34/34 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W014016)`: ok
- `get_similar_wafers(wafer_id=W014016)`: ok
- `get_failure_risk(run_id=R1526)`: ok
- `get_top_sensors(run_id=R1526)`: ok
- `get_spc_alerts(run_id=R1526)`: ok
- `lookup_defect_guide(defect_class=Edge-Ring)`: ok