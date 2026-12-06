# 8D draft, D2-D5: wafer W247675 / run R1439

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W247675 exhibits a 'Near-full' defect class with high confidence (0.9838), indicating almost every die fails. The run R1439 is flagged as low risk (ranked in the top 97.5% of runs by risk, meaning it is among the least risky) and was not flagged for review. One SPC alert exists on sensor s477 (Rule WE4, z=-0.2749), but no alerts are present on the top SHAP sensors (s059, s033, s130, s445, s488).

## D3. Containment ideas (interim, for human decision)
- Hold wafer W247675 pending root-cause verification.
- Verify if run R1439 is within the review budget; current status: not flagged.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Gross failure | gross failure | high | Defect class 'Near-full' with probability 0.9838 (source: get_defect_class).; Guide text states 'Almost every die fails' is typical for this class (source: lookup_defect_guide). |
| 2 | Excursion | excursion | high | Defect class 'Near-full' with probability 0.9838 (source: get_defect_class).; Guide text lists 'tool excursion' as a typical cause (source: lookup_defect_guide). |
| 3 | Misprocessing | misprocessing | high | Defect class 'Near-full' with probability 0.9838 (source: get_defect_class).; Guide text lists 'wrong recipe, skipped or repeated step' as typical causes (source: lookup_defect_guide). |
| 4 | Test or probe problem | gross failure | high | Guide text explicitly suggests 'test or probe problem rather than a process problem' as a possibility (source: lookup_defect_guide). |

## D5. Suggested checks
- Check the process history of wafer W247675 for skipped or repeated steps (source: lookup_defect_guide).
- Re-test wafer W247675 to rule out a probe-card or tester issue (source: lookup_defect_guide).
- Verify if run R1439 is within the review budget; current status: not flagged (source: get_failure_risk).
- Investigate sensor s477 alert (Rule WE4, z=-0.2749) as it is the only SPC alert present (source: get_spc_alerts).

## Limitations
- Run R1439 is ranked in the top 97.5% of runs by risk (among the least risky), suggesting a low probability of run-level failure contribution, but this does not rule out gross failures or misprocessing on the wafer (source: get_failure_risk).
- No SPC alerts were found on the top SHAP sensors for run R1439 (s059, s033, s130, s445, s488), which lowers the likelihood of a sensor excursion driving the defect pattern (source: get_top_sensors).

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W247675 has defect class 'Near-full' with confidence 0.9838. | `get_defect_class` |
| 2 | Run R1439 is ranked in the top 97.5% of runs by risk (among the least risky). | `get_failure_risk` |
| 3 | Run R1439 has one SPC alert on sensor s477 (Rule WE4, z=-0.2749). | `get_spc_alerts` |
| 4 | Top SHAP sensors for run R1439 are s059, s033, s130, s445, s488; none have SPC alerts. | `get_top_sensors` |
| 5 | Defect guide for 'Near-full' lists families: gross failure, excursion, misprocessing. | `lookup_defect_guide` |

## Self-check (grounding, separation)
- 45/45 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W247675)`: ok
- `get_similar_wafers(wafer_id=W247675)`: ok
- `get_failure_risk(run_id=R1439)`: ok
- `get_top_sensors(run_id=R1439)`: ok
- `get_spc_alerts(run_id=R1439)`: ok
- `lookup_defect_guide(defect_class=Near-full)`: ok