# 8D draft, D2-D5: wafer W001562 / run R1350

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W001562 exhibits a defect pattern classified as 'Random' with high confidence (0.9986). The run R1350 is flagged for review due to a high failure-risk score (0.116), placing it in the top 2.5% of runs by risk during the period.

## D3. Containment ideas (interim, for human decision)
- Hold wafer W001562 pending root-cause verification.
- Review run R1350 logs and sensor data as part of the review budget allocation.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Particle contamination | particle | high | Defect class 'Random' identified with probability 0.9986 (tool: get_defect_class).; Defect guide lists 'particle' as a primary family for 'Random' patterns (tool: lookup_defect_guide). |
| 2 | General contamination spread | contamination | high | Defect guide lists 'contamination' as a primary family for 'Random' patterns (tool: lookup_defect_guide). |

## D5. Suggested checks
- Verify particle counts and defect-inspection density records for the process steps associated with wafer W001562.
- Review environment and chemical-cleanliness records corresponding to the manufacturing timeline of wafer W001562.
- Inspect sensor s460 (value: 48.8463) on run R1350, as it is the only top sensor identified as raising risk (tool: get_top_sensors).
- Confirm that no SPC alerts were triggered for run R1350 (tool: get_spc_alerts returned empty list).

## Limitations
- The defect class 'Random' is derived from the wafer pattern; it does not identify a specific tool or process step as the source.
- Run R1350 shows elevated risk but no SPC alerts; this run cannot be definitively linked to the wafer's defect pattern without further correlation analysis.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W001562 defect class is 'Random' with confidence 0.9986. | `get_defect_class` |
| 2 | Run R1350 has a risk score of 0.116 and is in the top 2.5% of runs by risk. | `get_failure_risk` |
| 3 | Top sensors for run R1350 include s460 (value: 48.8463, raises risk) and s333, s000, s280, s247 (lower risk). | `get_top_sensors` |
| 4 | No SPC alerts were recorded for run R1350. | `get_spc_alerts` |
| 5 | Defect guide associates 'Random' class with 'particle' and 'contamination' families. | `lookup_defect_guide` |

## Self-check (grounding)
- 28/28 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W001562)`: ok
- `get_similar_wafers(wafer_id=W001562)`: ok
- `get_failure_risk(run_id=R1350)`: ok
- `get_top_sensors(run_id=R1350)`: ok
- `get_spc_alerts(run_id=R1350)`: ok
- `lookup_defect_guide(defect_class=Random)`: ok