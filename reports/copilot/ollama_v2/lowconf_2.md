# 8D draft, D2-D5: wafer W007914 / run R1451

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W007914 shows a defect pattern classified as Edge-Loc with low confidence (0.483). The model also assigns high probability to the 'none' class (0.4417), indicating uncertainty between a localized edge failure and background noise. Run R1451 is flagged for review due to this wafer, despite having a low risk score (0.0398) and no SPC alerts.

## D3. Containment ideas (interim, for human decision)
- Hold Wafer W007914 pending root-cause verification.
- Review Run R1451 logs for any manual overrides or parameter changes during the steps associated with W007914.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Localized edge contact due to handling, clamp, or chuck. | handling | low | Defect class is Edge-Loc with confidence 0.483 (assess).; Second most likely class is 'none' with probability 0.4417 (assess). |
| 2 | Edge-bead removal issue on one side. | edge bead | low | Defect class is Edge-Loc with confidence 0.483 (assess). |
| 3 | Local edge etch or deposition non-uniformity. | etch | low | Defect class is Edge-Loc with confidence 0.483 (assess). |

## D5. Suggested checks
- Inspect Wafer W007914 map to verify if the failing region aligns with a specific notch angle or contact point.
- Verify handling and clamp contact points for the process steps involved in Wafer W007914.
- Check Run R1451 logs for any manual parameter overrides during the relevant steps.

## Limitations
- The defect class 'Edge-Loc' is assigned with low confidence (0.483), and the alternative class 'none' has a comparable probability (0.4417).
- Run R1451 shows no SPC alerts and is ranked in the top 98.7% of runs by risk (among the least risky).

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W007914 defect class is Edge-Loc with confidence 0.483. | `get_defect_class` |
| 2 | Probability of 'none' class for Wafer W007914 is 0.4417. | `get_defect_class` |
| 3 | Run R1451 risk score is 0.0398 and is not flagged for review. | `get_failure_risk` |
| 4 | Run R1451 has no SPC alerts. | `get_spc_alerts` |
| 5 | Edge-Loc cause families are handling, edge bead, clamp, etch. | `lookup_defect_guide` |

## Self-check (grounding)
- 26/26 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W007914)`: ok
- `get_similar_wafers(wafer_id=W007914)`: ok
- `get_failure_risk(run_id=R1451)`: ok
- `get_top_sensors(run_id=R1451)`: ok
- `get_spc_alerts(run_id=R1451)`: ok
- `lookup_defect_guide(defect_class=Edge-Loc)`: ok
- `lookup_defect_guide(defect_class=none)`: ok