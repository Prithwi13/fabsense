# 8D draft, D2-D5: wafer W000001 / run R1513

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:4b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W000001 shows no detected defects (class: none). Run R1513 is flagged for review due to high risk ranking, despite having only one SPC alert.

## D3. Containment ideas (interim, for human decision)
- No immediate containment action required as the wafer defect class is 'none' with 99.95% confidence.
- Continue standard monitoring of Run R1513 while it remains in the review queue.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | The wafer pattern is background yield loss consistent with isolated failures. | none | high | Wafer defect class 'none' with 0.9995 probability (assess: confidence 0.9995).; Defect guide states no root-cause hypothesis is needed for isolated failures. |
| 2 | Run R1513 may have elevated risk due to sensor s059 or s477 elevation, though this does not explain the wafer's 'none' class. | process_monitoring | low | Run R1513 has risk 0.1105 (rank_pct_in_period: 0.0383) and is flagged for review.; Sensors s059 (value: 4.7573) and s477 (value: 6.981) are listed as raising risk. |

## D5. Suggested checks
- Review the wafer map for W000001 to confirm no unlisted defects exist, given the 'none' class is a derived assessment.
- Analyze sensor trends for s059 and s477 in Run R1513 to understand why they are flagged as raising risk.
- Check if any other runs with similar sensor profiles (s059, s477) have known yield impacts.

## Limitations
- The defect class 'none' for W000001 is a derived assessment; manual review of the map is required to confirm absence of defects.
- Run R1513's high risk ranking does not imply a specific cause; it reflects historical failure distribution.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W000001 has defect class 'none' with 99.95% confidence. | `get_defect_class` |
| 2 | Run R1513 is in the top 3.8% of runs by risk and flagged for review. | `get_failure_risk` |
| 3 | Sensors s059 and s477 are raising risk in Run R1513. | `get_top_sensors` |
| 4 | Defect guide states no root-cause hypothesis is needed for isolated failures. | `lookup_defect_guide` |

## Self-check (grounding, separation)
- 31/31 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W000001)`: ok
- `get_similar_wafers(wafer_id=W000001)`: ok
- `get_failure_risk(run_id=R1513)`: ok
- `get_top_sensors(run_id=R1513)`: ok
- `get_spc_alerts(run_id=R1513)`: ok
- `lookup_defect_guide(defect_class=none)`: ok