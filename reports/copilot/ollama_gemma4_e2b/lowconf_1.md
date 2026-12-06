# 8D draft, D2-D5: wafer W002721 / run R1540

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: gemma4:e2b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W002721 exhibited an Edge-Loc defect, and Run R1540 was associated with this process.

## D3. Containment ideas (interim, for human decision)
- The defect class identified for Wafer W002721 is Edge-Loc with a confidence of 0.591.
- The defect guide for Edge-Loc suggests potential causes in the families: handling, edge bead, clamp, etch.
- The run R1540 has a failure risk score of 0.1098, positioning it in the 'top 4.7% of runs in the period by risk (among the riskiest)' and is within the review budget (0.1).
- Sensor s028 on Run R1540 triggered SPC rule WE4 with a value of 72.2444 in phase II.
- Similar wafers to W002721 include W743543 (Edge-Loc), W537139 (Edge-Loc), W744156 (Edge-Loc), W138440 (Edge-Ring), and W236957 (Edge-Ring).
- The defect guide for Edge-Ring suggests potential causes in the families: etch, deposition, edge bead, CMP.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | The Edge-Loc defect is caused by issues related to handling, edge bead, clamp, or etch. | handling, edge bead, clamp, etch | high | lookup_defect_guide for Edge-Loc: families: handling, edge bead, clamp, etch |
| 2 | The Edge-Loc defect is caused by edge-uniformity problems in etch or deposition (edge rings, focus ring wear), which relates to the Edge-Ring class. | etch, deposition, edge bead, CMP | low | lookup_defect_guide for Edge-Ring: families: etch, deposition, edge bead, CMP |

## D5. Suggested checks
- Verify the process parameters related to handling, clamp, or chuck contact points for the steps involved, as suggested by the Edge-Loc defect guide.
- Investigate edge-uniformity and edge-bead removal settings for etch or deposition, as suggested by the Edge-Ring defect guide.
- Review the SPC alert s028 (rule WE4, value 72.2444, phase II) from Run R1540 to understand the context of the process variation.
- Review the sensor data from Run R1540: s059 (value 5.6382, direction raises risk), s130 (value 0.655, direction lowers risk), s460 (value 20.5975, direction lowers risk), s417 (value 11.4775, direction lowers risk), and s247 (value null, direction lowers risk).
- Review the similarity data for wafers W002721 to identify if similar lots or processes exhibit similar defect patterns.

## Limitations
- Confidence in the defect class is low (0.591), and the system flags the need for human review.
- The evidence does not establish a causal link between Run R1540 and the Wafer W002721 pattern.
- The evidence does not allow for naming a specific machine as the cause.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W002721 has a defect class of Edge-Loc with a confidence of 0.591. | `get_defect_class` |
| 2 | The defect guide for Edge-Loc suggests potential causes in the families: handling, edge bead, clamp, etch. | `lookup_defect_guide` |
| 3 | The defect guide for Edge-Ring suggests potential causes in the families: etch, deposition, edge bead, CMP. | `lookup_defect_guide` |
| 4 | Run R1540 has a failure risk score of 0.1098 and is in the 'top 4.7% of runs in the period by risk (among the riskiest)' and is within the review budget (0.1). | `get_failure_risk` |
| 5 | Sensor s028 on Run R1540 triggered SPC rule WE4 with a value of 72.2444 in phase II. | `get_spc_alerts` |
| 6 | The defect guide for Edge-Loc lists families: handling, edge bead, clamp, etch. | `lookup_defect_guide` |
| 7 | The defect guide for Edge-Ring lists families: etch, deposition, edge bead, CMP. | `lookup_defect_guide` |

## Self-check (grounding, separation)
- 46/46 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W002721)`: ok
- `get_similar_wafers(wafer_id=W002721)`: ok
- `get_failure_risk(run_id=R1540)`: ok
- `get_top_sensors(run_id=R1540)`: ok
- `get_spc_alerts(run_id=R1540)`: ok
- `lookup_defect_guide(defect_class=Edge-Loc)`: ok
- `lookup_defect_guide(defect_class=Edge-Ring)`: ok