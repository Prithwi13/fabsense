# 8D draft, D2-D5: wafer W001562 / run R1380

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W001562 exhibits a defect pattern classified as 'Random' with high confidence (0.9986). The run R1380 associated with the analysis period shows no SPC alerts and is ranked in the top 99.6% of runs by risk (among the least risky), yet it was not flagged for review under the current budget threshold.

## D3. Containment ideas (interim, for human decision)
- Hold wafer W001562 pending root-cause verification.
- Verify if similar wafers (W252146, W252436, W227973, W252913, W227971) from lots lot15639, lot15651, lot14310, and lot15670 are currently in inventory or on line.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Particle contamination | particle | high | Defect class 'Random' identified with probability 0.9986 (tool: get_defect_class).; Defect guide lists 'particle' as a primary family for Random defects (tool: lookup_defect_guide).; Similar wafers show consistent 'Random' labeling, suggesting a recurring pattern rather than an isolated event (tool: get_similar_wafers). |
| 2 | General contamination spread | contamination | high | Defect guide lists 'contamination' as a primary family for Random defects (tool: lookup_defect_guide).; Pattern description matches 'failures scattered over the wafer with no spatial structure' (tool: lookup_defect_guide). |

## D5. Suggested checks
- Check particle counts and defect-inspection density records for wafer W001562.
- Review environment and chemical-cleanliness records corresponding to the process steps of wafer W001562.
- Inspect similar wafers (W252146, W252436, W227973, W252913, W227971) for recurring particle or contamination events.

## Limitations
- Run R1380 is ranked among the least risky runs (top 99.6% by risk) and was not flagged for review; therefore, no specific sensor anomalies (e.g., s059, s033) were detected in this run to explain the wafer pattern.
- The defect class 'Random' is highly confident (0.9986), but the exact source (particle vs. general contamination) requires physical inspection or record review.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W001562 defect class is 'Random' with confidence 0.9986. | `get_defect_class` |
| 2 | Run R1380 has zero SPC alerts and no flagged sensors. | `get_spc_alerts` |
| 3 | Run R1380 is in the top 99.6% of runs by risk (least risky). | `get_failure_risk` |
| 4 | Defect guide for 'Random' lists cause families: particle, contamination. | `lookup_defect_guide` |
| 5 | Five similar wafers (W252146, W252436, W227973, W252913, W227971) are all labeled 'Random'. | `get_similar_wafers` |

## Self-check (grounding)
- 37/37 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W001562)`: ok
- `get_similar_wafers(wafer_id=W001562)`: ok
- `get_failure_risk(run_id=R1380)`: ok
- `get_top_sensors(run_id=R1380)`: ok
- `get_spc_alerts(run_id=R1380)`: ok
- `lookup_defect_guide(defect_class=Random)`: ok