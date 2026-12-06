# 8D draft, D2-D5: wafer W002721 / run R1540

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W002721 exhibits defects classified as Edge-Loc with low confidence (0.591). Run R1540 is flagged for review due to a high failure-risk rank (4.7% in period) and exceeds the risk cutoff (0.0988), though the model shows no significant skill on this specific test period.

## D3. Containment ideas (interim, for human decision)
- Hold wafer W002721 pending root-cause verification.
- Review run R1540 sensor logs for sensors s059, s028, and others listed in top_sensors.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Localized handling or clamp contact at a specific edge angle. | handling | low | Defect class is Edge-Loc with confidence 0.591 (assess).; Second most likely class is Edge-Ring (prob 0.4073), suggesting ambiguity between localized vs. uniform edge issues (assess). |
| 2 | Localized edge-bead removal issue on one side. | edge bead | low | Defect class is Edge-Loc with confidence 0.591 (assess). |
| 3 | Local edge etch or deposition non-uniformity. | etch | low | Defect class is Edge-Loc with confidence 0.591 (assess). |
| 4 | Local edge etch or deposition non-uniformity. | deposition | low | Defect class is Edge-Loc with confidence 0.591 (assess). |
| 5 | Localized clamp contact point issue. | clamp | low | Defect class is Edge-Loc with confidence 0.591 (assess). |

## D5. Suggested checks
- Verify if the failing region on W002721 sits at the same angle relative to the notch on other wafers.
- Inspect handling and clamp contact points for steps involved in run R1540.
- Check edge-exclusion-zone thickness and CD measurements for run R1540.
- Review focus-ring or edge-ring maintenance history for run R1540.
- Analyze sensor s059 (value 5.6382) which raises risk, and sensor s028 (SPC alert WE4, value 72.2444) for anomalies.

## Limitations
- Defect class confidence is low (0.591); Edge-Ring is a strong alternative hypothesis.
- Run R1540 risk model shows no significant skill on the Oct test period; failure-risk score is a ranking metric, not a probability of failure.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W002721 defect class is Edge-Loc with confidence 0.591. | `get_defect_class` |
| 2 | Run R1540 failure risk rank is 4.7% (0.0468) in period, flagged for review. | `get_failure_risk` |
| 3 | Top sensor raising risk for run R1540 is s059 with value 5.6382. | `get_top_sensors` |
| 4 | SPC alert exists for sensor s028 (rule WE4, value 72.2444) in run R1540. | `get_spc_alerts` |
| 5 | Edge-Loc cause families are handling, edge bead, clamp, etch. | `lookup_defect_guide` |
| 6 | Edge-Ring cause families are etch, deposition, edge bead, CMP. | `lookup_defect_guide` |

## Self-check (grounding)
- 38/38 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W002721)`: ok
- `get_similar_wafers(wafer_id=W002721)`: ok
- `get_failure_risk(run_id=R1540)`: ok
- `get_top_sensors(run_id=R1540)`: ok
- `get_spc_alerts(run_id=R1540)`: ok
- `lookup_defect_guide(defect_class=Edge-Loc)`: ok
- `lookup_defect_guide(defect_class=Edge-Ring)`: ok