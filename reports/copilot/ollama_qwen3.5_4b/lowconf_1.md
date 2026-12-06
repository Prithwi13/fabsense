# 8D draft, D2-D5: wafer W002721 / run R1540

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:4b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W002721 shows a primary defect class of Edge-Loc with low confidence (59.1%). The run R1540 is flagged for review due to high risk position, but the SPC alert on sensor s028 does not align with the Edge-Loc cause families.

## D3. Containment ideas (interim, for human decision)
- Hold W002721 at current process step; do not proceed without engineering sign-off.
- Suspend R1540 production until root cause analysis is complete.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Localized edge contact issue (handling or clamp) affecting a specific region of the wafer edge. | handling | low | Defect class Edge-Loc is associated with 'handling' in the defect guide.; Similar wafers W743543, W537139, and W744156 share the same Edge-Loc label. |
| 2 | Edge-bead removal issue on one side of the wafer. | edge bead | low | Defect class Edge-Loc is associated with 'edge bead' in the defect guide. |
| 3 | Local edge etch or deposition non-uniformity. | etch | low | Defect class Edge-Loc is associated with 'etch' in the defect guide. |
| 4 | Edge-uniformity problem (focus ring wear or edge-bead removal setting). | deposition | low | Defect class Edge-Ring (second class) is associated with 'deposition' in the defect guide.; Run R1540 has a high risk position (top 4.7%) and an SPC alert on sensor s028. |
| 5 | CMP edge over-polish. | CMP | low | Defect class Edge-Ring (second class) is associated with 'CMP' in the defect guide. |

## D5. Suggested checks
- Verify if the failing region on W002721 sits at the same angle (notch-relative) as other wafers labeled Edge-Loc.
- Review handling and clamp contact points for the steps involved in W002721's process.
- Check edge-exclusion-zone thickness and CD measurements for R1540.
- Review focus-ring or edge-ring maintenance history for R1540.
- Analyze sensor s028 data for R1540 to determine if it correlates with edge-bead removal settings.

## Limitations
- The defect class Edge-Loc has low confidence (59.1%), making the specific cause uncertain.
- The run R1540 is not linked to the wafer W002721; checks for the run target its own sensors and alerts, not the wafer pattern.
- The SPC alert on sensor s028 (WE4) does not directly align with the Edge-Loc cause families.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W002721 has a primary defect class of Edge-Loc with low confidence. | `assess` |
| 2 | Run R1540 is flagged for review due to high risk position. | `assess` |
| 3 | Defect class Edge-Loc is associated with 'handling', 'edge bead', and 'etch' families. | `get_defect_class` |
| 4 | Run R1540 has an SPC alert on sensor s028. | `get_spc_alerts` |

## Self-check (grounding, separation)
- 27/27 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W002721)`: ok
- `get_similar_wafers(wafer_id=W002721)`: ok
- `get_failure_risk(run_id=R1540)`: ok
- `get_top_sensors(run_id=R1540)`: ok
- `get_spc_alerts(run_id=R1540)`: ok
- `lookup_defect_guide(defect_class=Edge-Loc)`: ok
- `lookup_defect_guide(defect_class=Edge-Ring)`: ok