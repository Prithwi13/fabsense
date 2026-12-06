# 8D draft, D2-D5: wafer W007914 / run R1451

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: openai/gpt-oss-120b via Groq (open-weight, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W007914 shows an Edge‑Loc defect pattern (localized edge failures). Run R1451 has a low failure‑risk score and is not flagged for review.

## D3. Containment ideas (interim, for human decision)
- Hold the lot containing wafer W007914 pending further analysis of the Edge‑Loc pattern.
- No immediate containment required for run R1451 because it is not flagged for review.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Localized handling contact (e.g., chuck or tool edge) may have created the edge defect region. | handling | low | Defect class identified as Edge‑Loc with confidence 0.483 (get_defect_class); Defect guide lists handling as a cause family for Edge‑Loc (lookup_defect_guide) |
| 2 | Non‑uniform edge‑bead removal on one side of the wafer could produce the observed edge defect. | edge bead | low | Defect class identified as Edge‑Loc with confidence 0.483 (get_defect_class); Defect guide lists edge bead as a cause family for Edge‑Loc (lookup_defect_guide) |
| 3 | Improper clamp or chuck pressure at a specific angle may have damaged the edge region. | clamp | low | Defect class identified as Edge‑Loc with confidence 0.483 (get_defect_class); Defect guide lists clamp as a cause family for Edge‑Loc (lookup_defect_guide) |
| 4 | Localized edge etch or deposition non‑uniformity could generate the pattern. | etch | low | Defect class identified as Edge‑Loc with confidence 0.483 (get_defect_class); Defect guide lists etch as a cause family for Edge‑Loc (lookup_defect_guide) |

## D5. Suggested checks
- Inspect handling contact points for the steps that process wafer W007914.
- Measure edge‑bead thickness uniformity on the edge side where defects appear.
- Verify clamp/chuck alignment and pressure during the relevant process steps.
- Check edge etch uniformity and deposition thickness across the wafer edge.
- Compare the defect angle/position on W007914 with similar wafers W653699, W086824, and W086803.

## Limitations
- Defect‑class confidence is low (0.483) and alternative class none has 44.2% probability.
- Only five similar wafers were examined; three share the Edge‑Loc label.
- No SPC alerts were reported for run R1451.
- Run R1451 risk score is low (0.0398) and not flagged for review, limiting actionable insight.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Defect class identified as Edge‑Loc with confidence 0.483 | `get_defect_class` |
| 2 | Alternative class none has probability 0.4417 | `get_defect_class` |
| 3 | Wafer sent to review per rule | `get_defect_class` |
| 4 | Five similar wafers retrieved, three share Edge‑Loc label | `get_similar_wafers` |
| 5 | Run R1451 risk score 0.0398, ranking top 98.7% (least risky) | `get_failure_risk` |
| 6 | Run R1451 not flagged for review | `get_failure_risk` |
| 7 | Top sensors for run R1451 are s059, s033, s460, s562, s130, all lowering risk | `get_top_sensors` |
| 8 | No SPC alerts for run R1451 | `get_spc_alerts` |
| 9 | Defect guide lists families handling, edge bead, clamp, etch for Edge‑Loc | `lookup_defect_guide` |
| 10 | Defect guide for none class indicates no root‑cause needed | `lookup_defect_guide` |

## Self-check (grounding, separation)
- 31/31 numbers and IDs found in tool outputs; draft attempts: 2; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W007914)`: ok
- `get_similar_wafers(wafer_id=W007914)`: ok
- `get_failure_risk(run_id=R1451)`: ok
- `get_top_sensors(run_id=R1451)`: ok
- `get_spc_alerts(run_id=R1451)`: ok
- `lookup_defect_guide(defect_class=Edge-Loc)`: ok
- `lookup_defect_guide(defect_class=none)`: ok