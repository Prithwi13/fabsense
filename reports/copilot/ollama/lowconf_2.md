# 8D draft, D2-D5: wafer W007914 / run R1451

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W007914 shows a defect pattern classified as Edge-Loc with low confidence (0.483). The model also assigns high probability to the 'none' class (0.4417), indicating uncertainty between a localized edge failure and background noise. Run R1451 is flagged for review due to this wafer, but the run itself has low failure risk (ranked in the top 98.7% of runs by risk, meaning it is among the least risky) and no SPC alerts.

## D3. Containment ideas (interim, for human decision)
- Hold Wafer W007914 pending root-cause verification.
- Do not release lot containing W007914 until defect class is resolved.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Localized edge contact during handling or clamping. | handling | low | Defect class is Edge-Loc with low confidence (0.483) per get_defect_class. |
| 2 | Edge bead removal issue on one side. | edge bead | low | Defect class is Edge-Loc with low confidence (0.483) per get_defect_class. |
| 3 | Localized chuck contact point issue. | clamp | low | Defect class is Edge-Loc with low confidence (0.483) per get_defect_class. |
| 4 | Local edge etch or deposition non-uniformity. | etch | low | Defect class is Edge-Loc with low confidence (0.483) per get_defect_class. |
| 5 | No specific failure pattern; isolated failures are expected background yield loss. | none | low | Defect class 'none' has probability 0.4417 per get_defect_class. |

## D5. Suggested checks
- Verify if the failing region on W007914 sits at the same angle (notch-relative) on other wafers in the lot.
- Inspect handling and clamp contact points for the process steps involved in W007914.
- Review edge bead removal logs for the specific side where defects appear on W007914.
- Check local edge etch or deposition uniformity maps for W007914.

## Limitations
- The defect class is uncertain (confidence 0.483 vs 0.4417 for 'none'); human review of the wafer map is required before finalizing the cause family.
- Run R1451 has low failure risk and no SPC alerts; it is not a likely source of the defect pattern on W007914 based on current data.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W007914 has defect class Edge-Loc with confidence 0.483. | `get_defect_class` |
| 2 | Probability of 'none' class for W007914 is 0.4417. | `get_defect_class` |
| 3 | Run R1451 has failure risk 0.0398 and is ranked in the top 98.7% of runs by risk (least risky). | `get_failure_risk` |
| 4 | Run R1451 has no SPC alerts. | `get_spc_alerts` |
| 5 | Edge-Loc cause families are: handling, edge bead, clamp, etch. | `lookup_defect_guide` |

## Self-check (grounding, separation)
- 28/28 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W007914)`: ok
- `get_similar_wafers(wafer_id=W007914)`: ok
- `get_failure_risk(run_id=R1451)`: ok
- `get_top_sensors(run_id=R1451)`: ok
- `get_spc_alerts(run_id=R1451)`: ok
- `lookup_defect_guide(defect_class=Edge-Loc)`: ok
- `lookup_defect_guide(defect_class=none)`: ok