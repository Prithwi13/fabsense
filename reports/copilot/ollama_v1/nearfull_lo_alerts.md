# 8D draft, D2-D5: wafer W247675 / run R1439

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W247675 exhibits a 'Near-full' defect class with high confidence (0.9838), indicating almost every die fails. Run R1439 is flagged for review due to this defect pattern, despite the run itself not being ranked in the top failure-risk tier.

## D3. Containment ideas (interim, for human decision)
- Hold wafer W247675 pending root-cause verification.
- Verify if lot associated with W247675 has a history of skipped or repeated process steps.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Gross failure | gross failure | high | Defect class 'Near-full' with probability 0.9838 (source: get_defect_class).; Guide text states 'Almost every die fails' is typical for gross failure (source: lookup_defect_guide). |
| 2 | Misprocessing | misprocessing | high | Defect class 'Near-full' with probability 0.9838 (source: get_defect_class).; Guide text lists 'wrong recipe, skipped or repeated step' as typical causes for misprocessing (source: lookup_defect_guide). |
| 3 | Excursion | excursion | high | Defect class 'Near-full' with probability 0.9838 (source: get_defect_class).; Guide text lists 'tool excursion' as a typical cause (source: lookup_defect_guide). |
| 4 | Test or probe problem | misprocessing | high | Guide text explicitly suggests 'test or probe problem rather than a process problem' as a possibility for Near-full defects (source: lookup_defect_guide). |

## D5. Suggested checks
- Review process history for wafer W247675 to identify skipped or repeated steps.
- Re-test wafer W247675 to rule out probe-card or tester issues.
- Inspect tool logs for Run R1439 to check for gross failures or excursions, noting sensor s477 triggered a WE4 alert (source: get_spc_alerts).
- Compare process parameters of the lot containing W247675 against similar wafers (W736049, W810407, W251713, W745371, W763120) to identify deviations.

## Limitations
- Run R1439 was not flagged for review based on failure-risk ranking (rank_pct_in_period: 0.9745; risk: 0.0414), though the wafer defect class drives the current investigation.
- No direct link established between Run R1439 and Wafer W247675; they are treated as separate evidence sources.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W247675 defect class is 'Near-full' with confidence 0.9838. | `get_defect_class` |
| 2 | Run R1439 has a failure risk of 0.0414 and is not flagged for review (flagged_for_review: false). | `get_failure_risk` |
| 3 | Sensor s477 triggered an SPC alert (rule WE4, value 4.9671) during Run R1439. | `get_spc_alerts` |
| 4 | Top sensors for Run R1439 include s059 (-3.5064), s033 (8.3675), s130 (0.6567), s445 (0.4128), and s488 (736.0324). | `get_top_sensors` |
| 5 | Defect guide for 'Near-full' lists cause families: gross failure, excursion, misprocessing. | `lookup_defect_guide` |
| 6 | Five similar wafers (W736049, W810407, W251713, W745371, W763120) are all labeled 'Near-full' with cosine similarity > 0.97. | `get_similar_wafers` |

## Self-check (grounding)
- 49/49 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W247675)`: ok
- `get_similar_wafers(wafer_id=W247675)`: ok
- `get_failure_risk(run_id=R1439)`: ok
- `get_top_sensors(run_id=R1439)`: ok
- `get_spc_alerts(run_id=R1439)`: ok
- `lookup_defect_guide(defect_class=Near-full)`: ok