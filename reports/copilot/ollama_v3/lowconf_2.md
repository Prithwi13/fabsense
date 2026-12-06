# 8D draft, D2-D5: wafer W007914 / run R1451

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W007914 shows a defect pattern classified as Edge-Loc with low confidence (0.483). The model also assigns high probability to the 'none' class (0.4417), indicating uncertainty between a localized edge failure and background noise. Run R1451 is flagged for review due to this wafer, but the run itself has a very low failure risk score (0.0398) and ranks in the top 98.7% of runs by risk (among the least risky). No SPC alerts were generated for the run.

## D3. Containment ideas (interim, for human decision)
- Hold Wafer W007914 pending root-cause verification.
- Do not release lot containing W007914 until defect class is resolved.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Localized edge contact during handling or clamping. | handling | low | Defect class is Edge-Loc with low confidence (0.483) per get_defect_class.; Alternative 'none' class has high probability (0.4417), suggesting the pattern may be background noise. |
| 2 | Edge bead removal issue on one side. | edge bead | low | Defect class is Edge-Loc with low confidence (0.483) per get_defect_class. |
| 3 | Local edge etch or deposition non-uniformity. | etch | low | Defect class is Edge-Loc with low confidence (0.483) per get_defect_class. |
| 4 | Localized contact at a specific clamp or chuck point. | clamp | low | Defect class is Edge-Loc with low confidence (0.483) per get_defect_class. |

## D5. Suggested checks
- Verify if the failing region on W007914 aligns with known handling or clamp contact points for the relevant process steps.
- Inspect whether the defect location corresponds to a specific notch-relative angle consistent across similar Edge-Loc wafers (e.g., W653699, W086824).
- Review edge bead removal logs for the specific region on W007914.
- Check deposition or etch uniformity maps for localized non-uniformities at the edge of W007914.

## Limitations
- The defect class is uncertain (confidence 0.483); the 'none' class is nearly as likely.
- Run R1451 shows no SPC alerts and a low failure risk score, so run-level sensor data does not provide evidence to explain the wafer pattern.
- No direct link exists between Run R1451 and Wafer W007914 in the provided data; checks must target the wafer's own process steps.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W007914 is classified as Edge-Loc with confidence 0.483. | `get_defect_class` |
| 2 | Probability of 'none' class for W007914 is 0.4417. | `get_defect_class` |
| 3 | Run R1451 has failure risk score 0.0398 and ranks in the top 98.7% of runs by risk (least risky). | `get_failure_risk` |
| 4 | No SPC alerts were generated for Run R1451. | `get_spc_alerts` |
| 5 | Top sensors for Run R1451 include s059 (-3.7245), s033 (8.1605), s460 (16.8014), s562 (274.576), and s130 (0.6567). | `get_top_sensors` |
| 6 | Edge-Loc defect guide lists cause families: handling, edge bead, clamp, etch. | `lookup_defect_guide` |

## Self-check (grounding)
- 41/41 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W007914)`: ok
- `get_similar_wafers(wafer_id=W007914)`: ok
- `get_failure_risk(run_id=R1451)`: ok
- `get_top_sensors(run_id=R1451)`: ok
- `get_spc_alerts(run_id=R1451)`: ok
- `lookup_defect_guide(defect_class=Edge-Loc)`: ok
- `lookup_defect_guide(defect_class=none)`: ok