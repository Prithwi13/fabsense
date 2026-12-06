# 8D draft, D2-D5: wafer W001562 / run R1380

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: llama3.2 via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W001562 failed with a defect class of Random

## D3. Containment ideas (interim, for human decision)
- Random

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Particle contamination on the wafer | particle | high | Assess: defect class is Random (get_defect_class); Assess: similar wafers have a high cosine similarity to W001562 (get_similar_wafers); Assess: risk position is top 99.6% of runs in the period by risk (get_failure_risk) |

## D5. Suggested checks
- Check particle counts for the wafer (get_defect_class)
- Check defect-inspection density for the wafer (get_defect_class)
- Check environment and chemical-cleanliness records for the wafer (lookup_defect_guide)
- Check similar wafers for similar defect classes (get_similar_wafers)
- Check risk position for the run (get_failure_risk)

## Limitations
- Assess: low confidence in the defect class (get_defect_class)
- Assess: low confidence in the similar wafers (get_similar_wafers)
- Assess: low confidence in the risk position (get_failure_risk)

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | The wafer W001562 failed with a defect class of Random | `get_defect_class` |
| 2 | Similar wafers have a high cosine similarity to W001562 | `get_similar_wafers` |
| 3 | The risk position of the run R1380 is top 99.6% of runs in the period by risk | `get_failure_risk` |

## Self-check (grounding, separation)
- 7/7 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W001562)`: ok
- `get_similar_wafers(wafer_id=W001562)`: ok
- `get_failure_risk(run_id=R1380)`: ok
- `get_top_sensors(run_id=R1380)`: ok
- `get_spc_alerts(run_id=R1380)`: ok
- `lookup_defect_guide(defect_class=Random)`: ok