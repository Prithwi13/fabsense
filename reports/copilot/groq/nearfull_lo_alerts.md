# 8D draft, D2-D5: wafer W247675 / run R1439

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: openai/gpt-oss-120b via Groq (open-weight, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W247675 shows a Near-full defect pattern (almost every die fails). Run R1439 is ranked among the least risky runs (top 97.5% by risk) with no review flag.

## D3. Containment ideas (interim, for human decision)
- Quarantine wafer W247675 and halt any further processing until re‑test is completed.
- Schedule a full retest of wafer W247675 to verify whether the failure is due to test/probe equipment.
- Document the run R1439 but no immediate containment is required because it is not flagged for review.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | A gross process failure caused almost all dies on wafer W247675 to fail. | gross failure | medium | Wafer classified as Near-full with 98.38% confidence (get_defect_class).; Defect guide lists "gross failure" as a primary family for Near-full defects (lookup_defect_guide).; All 5 similar wafers are also labeled Near-full (get_similar_wafers). |
| 2 | An equipment excursion (out‑of‑spec sensor drift or tool deviation) during processing led to the Near-full failure on wafer W247675. | excursion | medium | Defect guide includes "excursion" as a possible cause for Near-full defects (lookup_defect_guide).; Wafer classification Near-full with high confidence (get_defect_class). |
| 3 | A misprocessing step (wrong recipe, skipped or repeated operation) caused the Near-full failure on wafer W247675. | misprocessing | medium | Defect guide lists "misprocessing" as a cause family for Near-full defects (lookup_defect_guide).; Wafer classified as Near-full with 98.38% confidence (get_defect_class). |

## D5. Suggested checks
- Review the process history of wafer W247675 for any skipped, repeated, or out‑of‑spec steps.
- Verify the recipe version and tool settings used for wafer W247675.
- Perform a full retest of wafer W247675 to rule out probe‑card or tester issues.
- Inspect SPC alert on sensor s477 (rule WE4) for run R1439 and confirm it is within control limits.
- Monitor the top‑impact sensors (s059, s033, s130, s445, s488) for any abnormal trends in future runs.

## Limitations
- No direct tool logs or detailed process step data are available for wafer W247675.
- Run R1439 risk assessment is based on a statistical model; it does not pinpoint specific failure mechanisms.
- Defect‑class confidence is high, but the exact cause family cannot be confirmed without additional process data.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W247675 classified as Near-full with confidence 0.9838. | `get_defect_class` |
| 2 | Similar wafers (5) all labeled Near-full with cosine similarity >0.97. | `get_similar_wafers` |
| 3 | Run R1439 risk score 0.0414, ranked in the top 97.5% (least risky) and not flagged for review. | `get_failure_risk` |
| 4 | SPC alert on sensor s477 triggered rule WE4 (value 4.9671, z -0.2749) during phase II. | `get_spc_alerts` |
| 5 | Defect guide for Near-full lists cause families: gross failure, excursion, misprocessing. | `lookup_defect_guide` |
| 6 | Assess indicates defect class Near-full with high confidence and no low‑confidence flag. | `assess` |

## Self-check (grounding, separation)
- 36/36 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W247675)`: ok
- `get_similar_wafers(wafer_id=W247675)`: ok
- `get_failure_risk(run_id=R1439)`: ok
- `get_top_sensors(run_id=R1439)`: ok
- `get_spc_alerts(run_id=R1439)`: ok
- `lookup_defect_guide(defect_class=Near-full)`: ok