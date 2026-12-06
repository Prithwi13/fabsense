# 8D draft, D2-D5: wafer W001463 / run R1344

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W001463 exhibits an Edge-Loc defect pattern with high confidence (0.9913). The run R1344 is flagged for review due to a high failure-risk score (0.1392), ranking in the top 0.4% of runs by risk during the period, and exceeds the review budget threshold (0.0988). No SPC alerts were generated for the run.

## D3. Containment ideas (interim, for human decision)
- Hold wafer W001463 pending root-cause verification.
- Review run R1344 logs and sensor data as part of the review budget allocation.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Localized edge contact during handling or clamping. | handling | high | Defect class is Edge-Loc with 99.13% probability (assess).; Defect guide lists 'handling' as a cause family for localized edge failures (lookup_defect_guide). |
| 2 | Localized edge bead removal issue on one side. | edge bead | high | Defect class is Edge-Loc with 99.13% probability (assess).; Defect guide lists 'edge bead' as a cause family for localized edge failures (lookup_defect_guide). |
| 3 | Localized clamp or chuck contact point issue. | clamp | high | Defect class is Edge-Loc with 99.13% probability (assess).; Defect guide lists 'clamp' as a cause family for localized edge failures (lookup_defect_guide). |
| 4 | Local edge etch or deposition non-uniformity. | etch | high | Defect class is Edge-Loc with 99.13% probability (assess).; Defect guide lists 'etch' as a cause family for localized edge failures (lookup_defect_guide). |

## D5. Suggested checks
- Verify if the failing region on wafer W001463 aligns with known handling or clamp contact points for the relevant process steps.
- Inspect wafers from similar lots (lot43501, lot44602, lot5519, lot19119, lot42662) to see if the defect angle is consistent relative to the notch.
- Review sensor s000 (value: 2964.69) and s460 (value: 37.3638) for run R1344, as these sensors raised risk in the model.

## Limitations
- The defect class is derived from pattern matching; it does not identify the specific physical mechanism.
- Run R1344 has no SPC alerts (get_spc_alerts returned empty), so sensor anomalies are not explicitly flagged by control limits.
- Similar wafers analysis confirms the pattern type but does not isolate the root cause.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W001463 defect class is Edge-Loc with confidence 0.9913. | `get_defect_class` |
| 2 | Run R1344 risk score is 0.1392, ranking in top 0.4% of runs. | `get_failure_risk` |
| 3 | Run R1344 has no SPC alerts. | `get_spc_alerts` |
| 4 | Top risk-raising sensors for run R1344 are s000 (2964.69) and s460 (37.3638). | `get_top_sensors` |
| 5 | Edge-Loc cause families include handling, edge bead, clamp, etch. | `lookup_defect_guide` |

## Self-check (grounding)
- 35/35 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W001463)`: ok
- `get_similar_wafers(wafer_id=W001463)`: ok
- `get_failure_risk(run_id=R1344)`: ok
- `get_top_sensors(run_id=R1344)`: ok
- `get_spc_alerts(run_id=R1344)`: ok
- `lookup_defect_guide(defect_class=Edge-Loc)`: ok