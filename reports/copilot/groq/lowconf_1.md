# 8D draft, D2-D5: wafer W002721 / run R1540

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: openai/gpt-oss-120b via Groq (open-weight, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W002721 exhibits an Edge-Loc defect pattern (localized edge failures) as identified by the defect classification model.

## D3. Containment ideas (interim, for human decision)
- Quarantine wafer W002721 to prevent further processing.
- Hold any lot containing W002721 until root cause investigation is complete.
- Document the defect pattern and notify downstream teams.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Localized handling or clamp contact point caused edge damage on one side of the wafer. | handling | low | Defect class Edge-Loc from get_defect_class; Handling family listed in lookup_defect_guide for Edge-Loc; Similar wafers with Edge-Loc label from get_similar_wafers |
| 2 | Edge‑bead removal was non‑uniform, leaving residue on a single edge region. | edge bead | low | Defect class Edge-Loc from get_defect_class; Edge bead family listed in lookup_defect_guide for Edge-Loc |
| 3 | Clamp or chuck contact point was misaligned, creating a localized edge defect. | clamp | low | Defect class Edge-Loc from get_defect_class; Clamp family listed in lookup_defect_guide for Edge-Loc |
| 4 | Local edge etch non‑uniformity produced the observed defect region. | etch | low | Defect class Edge-Loc from get_defect_class; Etch family listed in lookup_defect_guide for Edge-Loc |
| 5 | If the true class is Edge‑Ring, a uniform edge‑ring issue (etch or deposition) could be responsible. | edge ring (alternative) | low | Second‑most probable class Edge-Ring from assess; Edge‑Ring families (etch, deposition, edge bead, CMP) from lookup_defect_guide for Edge-Ring |

## D5. Suggested checks
- Inspect handling and clamp contact points for the steps that process wafer edges.
- Measure edge‑bead removal uniformity across the wafer circumference.
- Check edge etch uniformity and deposition thickness at the affected edge region.
- Compare the angular position of the defect on W002721 with other wafers in the same lot.
- If Edge‑Ring is possible, verify edge‑exclusion zone thickness and focus‑ring condition.
- Review recent maintenance logs for edge‑related tooling (etch, deposition, CMP).

## Limitations
- Defect class confidence is low (0.591) and an alternative class (Edge‑Ring) has substantial probability (0.4073).
- Only a single wafer is examined; patterns may not generalize to the lot.
- No direct causal link between run R1540 and wafer W002721 can be established from the provided data.
- Sensor s247 reported a null value, limiting full risk attribution.
- SPC alerts are limited to one sensor (s028) with a modest Z‑score.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Defect class Edge-Loc with confidence 0.591 for wafer W002721. | `get_defect_class` |
| 2 | Alternative class Edge-Ring probability 0.4073. | `assess` |
| 3 | Three of the five most similar wafers are labeled Edge-Loc. | `get_similar_wafers` |
| 4 | Run R1540 risk score 0.1098, ranked in the top 4.7% of runs. | `get_failure_risk` |
| 5 | Sensor s059 (value 5.6382) raises risk for run R1540. | `get_top_sensors` |
| 6 | SPC alert on sensor s028, rule WE4, value 72.2444, Z 0.5713. | `get_spc_alerts` |
| 7 | Defect guide lists handling, edge bead, clamp, etch families for Edge-Loc. | `lookup_defect_guide` |
| 8 | Defect guide lists etch, deposition, edge bead, CMP families for Edge-Ring. | `lookup_defect_guide` |
| 9 | Assess reports low confidence in defect class assignment. | `assess` |

## Self-check (grounding, separation)
- 23/23 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W002721)`: ok
- `get_similar_wafers(wafer_id=W002721)`: ok
- `get_failure_risk(run_id=R1540)`: ok
- `get_top_sensors(run_id=R1540)`: ok
- `get_spc_alerts(run_id=R1540)`: ok
- `lookup_defect_guide(defect_class=Edge-Loc)`: ok
- `lookup_defect_guide(defect_class=Edge-Ring)`: ok