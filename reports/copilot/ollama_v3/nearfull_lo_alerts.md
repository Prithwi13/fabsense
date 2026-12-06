# 8D draft, D2-D5: wafer W247675 / run R1439

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W247675 exhibits a 'Near-full' defect class with high confidence (0.9838), indicating almost every die fails. The run R1439 is flagged as low risk (ranked in the top 97.5% of runs by risk, meaning it is among the least risky) and was not flagged for review. One SPC alert exists on sensor s477 (Rule WE4, z=-0.2749), but no alerts are present on the top SHAP sensors (s059, s033, s130, s445, s488).

## D3. Containment ideas (interim, for human decision)
- Hold wafer W247675 pending root-cause verification.
- Do not release any wafers from the same lot or tool until the cause is resolved.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Gross failure (e.g., recipe error, skipped step, or tool excursion causing total die loss). | gross failure | high | Defect class 'Near-full' with probability 0.9838 (source: get_defect_class).; Defect guide defines 'Near-full' as typical of gross process failures or misprocessing (source: lookup_defect_guide). |
| 2 | Misprocessing (e.g., wrong recipe, skipped/repeated step). | misprocessing | high | Defect guide lists 'misprocessing' as a primary cause for 'Near-full' defects (source: lookup_defect_guide). |
| 3 | Test or probe problem rather than a process problem. | gross failure | high | Defect guide explicitly suggests checking for test or probe issues as a cause for 'Near-full' (source: lookup_defect_guide). |

## D5. Suggested checks
- Verify process history for wafer W247675 to confirm no steps were skipped or repeated.
- Re-test wafer W247675 on a different tester/probe card to rule out equipment issues.
- Review tool logs and recipe versions used during the processing of wafer W247675 for excursions or errors.
- Inspect sensor s477 (Rule WE4) history to determine if the alert correlates with the defect onset.

## Limitations
- Run R1439 is ranked in the top 97.5% of runs by risk (among the least risky) and was not flagged for review; therefore, run-level sensor anomalies are unlikely to explain the 'Near-full' pattern on wafer W247675.
- No SPC alerts were found on the top SHAP sensors (s059, s033, s130, s445, s488) for run R1439.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W247675 defect class is 'Near-full' with confidence 0.9838. | `get_defect_class` |
| 2 | Run R1439 risk score is 0.0414, ranked in the top 97.5% of runs by risk (least risky), and not flagged for review. | `get_failure_risk` |
| 3 | One SPC alert exists on sensor s477 (Rule WE4, z=-0.2749); no alerts on top SHAP sensors. | `get_spc_alerts` |
| 4 | Top SHAP sensors for run R1439 are s059 (-3.5064), s033 (8.3675), s130 (0.6567), s445 (0.4128), s488 (736.0324). | `get_top_sensors` |
| 5 | 'Near-full' defect class is associated with cause families: gross failure, excursion, misprocessing. | `lookup_defect_guide` |

## Self-check (grounding)
- 47/47 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W247675)`: ok
- `get_similar_wafers(wafer_id=W247675)`: ok
- `get_failure_risk(run_id=R1439)`: ok
- `get_top_sensors(run_id=R1439)`: ok
- `get_spc_alerts(run_id=R1439)`: ok
- `lookup_defect_guide(defect_class=Near-full)`: ok