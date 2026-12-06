# 8D draft, D2-D5: wafer W247675 / run R1439

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:4b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W247675 shows a 'Near-full' defect pattern with high confidence (0.9838). Run R1439 has a low failure risk score (0.0414) and is not flagged for review.

## D3. Containment ideas (interim, for human decision)
- No immediate containment action required as the run is below the review threshold.
- Hold production on W247675 until process history is verified.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Gross process failure or misprocessing (wrong recipe, skipped/repeated step) | gross failure | high | Defect class 'Near-full' has 0.9838 probability from get_defect_class.; Defect guide lists 'gross failure' as a primary cause for Near-full defects. |
| 2 | Tool excursion | excursion | high | Defect guide lists 'tool excursion' as a typical cause for Near-full defects. |
| 3 | Test or probe problem rather than process problem | misprocessing | high | Defect guide lists 'test or probe problem' as a typical cause for Near-full defects. |

## D5. Suggested checks
- Review process history for W247675 to identify skipped or repeated steps.
- Verify recipe execution logs for the specific process steps on W247675.
- Inspect probe card and tester configuration files used during testing of W247675.
- Check tool excursion logs for any known excursions during the processing window of W247675.

## Limitations
- Run R1439 data does not explain the defect pattern on W247675; run analysis is independent.
- No specific machine ID or sensor value from the run can be linked to the wafer's defect class.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W247675 has a 'Near-full' defect class with 0.9838 confidence. | `get_defect_class` |
| 2 | Run R1439 is not flagged for review due to low risk (0.0414) and being below the cutoff (0.0988). | `get_failure_risk` |
| 3 | Defect guide identifies 'gross failure', 'excursion', and 'misprocessing' as cause families for Near-full defects. | `lookup_defect_guide` |

## Self-check (grounding, separation)
- 17/17 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W247675)`: ok
- `get_similar_wafers(wafer_id=W247675)`: ok
- `get_failure_risk(run_id=R1439)`: ok
- `get_top_sensors(run_id=R1439)`: ok
- `get_spc_alerts(run_id=R1439)`: ok
- `lookup_defect_guide(defect_class=Near-full)`: ok