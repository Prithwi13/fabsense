# 8D draft, D2-D5: wafer W002721 / run R1540

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W002721 shows a defect class of Edge-Loc with low confidence (0.591). The second most likely class is Edge-Ring (0.4073). Run R1540 is flagged for review due to high failure risk but is treated as separate evidence from the wafer.

## D3. Containment ideas (interim, for human decision)
- Hold W002721 pending root-cause verification.
- Review Run R1540 status separately; do not link run sensors to wafer pattern.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Localized edge contact (handling, clamp, or chuck) at a specific angle relative to the notch. | handling | low | Defect class is Edge-Loc with confidence 0.591; second class is Edge-Ring (0.4073).; Edge-Loc guide lists 'handling' as a cause family for localized edge contact. |
| 2 | Localized edge-bead removal issue on one side of the wafer. | edge bead | low | Defect class is Edge-Loc with confidence 0.591; second class is Edge-Ring (0.4073).; Edge-Loc guide lists 'edge bead' as a cause family for local edge-bead removal issues. |
| 3 | Local edge etch or deposition non-uniformity affecting one region of the edge. | etch | low | Defect class is Edge-Loc with confidence 0.591; second class is Edge-Ring (0.4073).; Edge-Loc guide lists 'etch' as a cause family for local edge etch non-uniformity.; Edge-Ring guide lists 'etch' as a cause family for edge-uniformity problems. |
| 4 | Clamp or chuck contact point causing localized defects. | clamp | low | Defect class is Edge-Loc with confidence 0.591; second class is Edge-Ring (0.4073).; Edge-Loc guide lists 'clamp' as a cause family for localized edge contact. |

## D5. Suggested checks
- Verify if the failing region on W002721 sits at the same angle (notch-relative) on other wafers.
- Inspect handling and clamp contact points for the process steps involved in W002721.
- Check edge-exclusion-zone thickness and CD measurements for W002721.
- Review focus-ring or edge-ring maintenance history (if applicable to the tool used for W002721).
- Verify Run R1540 sensor s059 value (5.6382) against historical baselines; note it raises risk but does not explain W002721 pattern.

## Limitations
- Confidence in Edge-Loc is low (0.591); Edge-Ring probability is high (0.4073).
- Run R1540 and Wafer W002721 are unlinked datasets; run sensors cannot explain wafer pattern.
- SPC alert on sensor s028 (z=0.5713) is present but does not confirm a defect cause.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W002721 defect class is Edge-Loc with confidence 0.591. | `get_defect_class` |
| 2 | Second most likely defect class for W002721 is Edge-Ring with probability 0.4073. | `get_defect_class` |
| 3 | Run R1540 has failure risk 0.1098 and is in the top 4.7% of runs by risk. | `get_failure_risk` |
| 4 | Run R1540 sensor s059 value is 5.6382 (raises risk). | `get_top_sensors` |
| 5 | Run R1540 has one SPC alert: sensor s028, rule WE4, z=0.5713. | `get_spc_alerts` |
| 6 | Edge-Loc cause families are handling, edge bead, clamp, etch. | `lookup_defect_guide` |
| 7 | Edge-Ring cause families are etch, deposition, edge bead, CMP. | `lookup_defect_guide` |

## Self-check (grounding, separation)
- 42/42 numbers and IDs found in tool outputs; draft attempts: 2; result: FAIL
- Discusses the unlinked run as explaining the wafer (ignore): explain wafer pattern

## Tool calls
- `get_defect_class(wafer_id=W002721)`: ok
- `get_similar_wafers(wafer_id=W002721)`: ok
- `get_failure_risk(run_id=R1540)`: ok
- `get_top_sensors(run_id=R1540)`: ok
- `get_spc_alerts(run_id=R1540)`: ok
- `lookup_defect_guide(defect_class=Edge-Loc)`: ok
- `lookup_defect_guide(defect_class=Edge-Ring)`: ok