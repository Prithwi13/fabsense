# 8D draft, D2-D5: wafer W014016 / run R1424

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:4b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W014016 exhibits a high-confidence Edge-Ring defect pattern (99.93% probability). Run R1424 is flagged for review due to elevated risk ranking, though it shows no SPC alerts.

## D3. Containment ideas (interim, for human decision)
- No immediate action taken on the lot or recipe based on current evidence.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Edge-uniformity problems in etch process | etch | high | Defect class 'Edge-Ring' strongly associated with 'etch' family per defect guide.; Similar wafers W021172, W020882, W385240, W202479, and W221223 all labeled 'Edge-Ring'. |
| 2 | Focus ring or edge-ring maintenance issues | etch | high | Defect guide text explicitly lists 'focus ring wear' as a typical cause for Edge-Ring. |
| 3 | Edge-bead removal setting or edge exclusion issues | etch | high | Defect guide text lists 'edge exclusion or edge-bead removal setting' as typical causes. |
| 4 | Deposition process uniformity issues | deposition | high | Defect guide lists 'deposition' as a cause family for Edge-Ring. |
| 5 | CMP edge over-polish | CMP | high | Defect guide lists 'CMP' as a cause family for Edge-Ring. |
| 6 | Edge bead formation | edge bead | high | Defect guide lists 'edge bead' as a cause family for Edge-Ring. |

## D5. Suggested checks
- Review edge-exclusion-zone thickness and CD measurements for the process steps on W014016.
- Check focus-ring or edge-ring maintenance history records.
- Analyze sensor s333 (value: 7.2144, direction: raises risk) and s477 (value: 7.9017, direction: raises risk) from run R1424 to correlate with etch/deposition parameters.
- Review edge-bead removal settings in the process recipe.

## Limitations
- Run R1424 shows no SPC alerts; therefore, no specific sensor values can be definitively linked to a process failure event in this run.
- The correlation between wafer W014016 and run R1424 is not established; checks for the run target its own sensors, while checks for the wafer target its own process steps.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W014016 has a defect class of Edge-Ring with 99.93% confidence. | `get_defect_class` |
| 2 | Defect guide lists 'etch', 'deposition', 'edge bead', and 'CMP' as cause families for Edge-Ring. | `lookup_defect_guide` |
| 3 | Run R1424 is in the top 2.1% of runs by risk during the period. | `get_failure_risk` |
| 4 | Run R1424 has no SPC alerts recorded. | `get_spc_alerts` |
| 5 | Sensor s333 and s477 in run R1424 are associated with increased risk. | `get_top_sensors` |

## Self-check (grounding, separation)
- 25/25 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W014016)`: ok
- `get_similar_wafers(wafer_id=W014016)`: ok
- `get_failure_risk(run_id=R1424)`: ok
- `get_top_sensors(run_id=R1424)`: ok
- `get_spc_alerts(run_id=R1424)`: ok
- `lookup_defect_guide(defect_class=Edge-Ring)`: ok