# 8D draft, D2-D5: wafer W001562 / run R1350

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W001562 exhibits defects classified as 'Random' with high confidence (0.9986). Run R1350 is flagged for review due to a failure-risk rank of 2.5% in the period, exceeding the risk cutoff of 0.0988.

## D3. Containment ideas (interim, for human decision)
- Hold wafer W001562 pending root-cause verification.
- Review run R1350 within the current review budget (flagged: true).

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Particle contamination | particle | high | Defect class 'Random' identified with probability 0.9986 (tool: get_defect_class).; Similar wafers (W252146, W252436, W227973, W252913, W227971) all labeled 'Random' with cosine similarity > 0.986 (tool: get_similar_wafers).; Defect guide for 'Random' lists 'particle' as a primary family (tool: lookup_defect_guide). |
| 2 | General contamination spread | contamination | high | Defect guide for 'Random' lists 'contamination' as a primary family (tool: lookup_defect_guide).; Description matches failures scattered over the wafer with no spatial structure (tool: lookup_defect_guide). |

## D5. Suggested checks
- Verify particle counts and defect-inspection density for run R1350.
- Review environment and chemical-cleanliness records associated with run R1350.
- Inspect sensor s460 (value: 48.8463) which raises risk, as it may correlate with contamination sources.

## Limitations
- No SPC alerts were generated for run R1350 (tool: get_spc_alerts returned empty list).
- The defect class is derived from a model; physical verification of particle/contamination sources is required to confirm the root cause.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Defect class is Random with confidence 0.9986 | `get_defect_class` |
| 2 | Run R1350 has failure risk 0.116 and rank 2.5% in period | `get_failure_risk` |
| 3 | Top sensors include s460 (value: 48.8463) which raises risk | `get_top_sensors` |
| 4 | No SPC alerts exist for run R1350 | `get_spc_alerts` |
| 5 | Defect guide for Random lists families: particle, contamination | `lookup_defect_guide` |

## Self-check (grounding)
- 26/26 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W001562)`: ok
- `get_similar_wafers(wafer_id=W001562)`: ok
- `get_failure_risk(run_id=R1350)`: ok
- `get_top_sensors(run_id=R1350)`: ok
- `get_spc_alerts(run_id=R1350)`: ok
- `lookup_defect_guide(defect_class=Random)`: ok