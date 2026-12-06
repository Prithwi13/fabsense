# 8D draft, D2-D5: wafer W007934 / run R1483

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W007934 exhibits a 'Donut' defect pattern with high confidence (0.9955). The run R1483 has no SPC alerts and a low failure-risk score (0.0314), placing it in the top 100.0% of runs by risk (among the least risky).

## D3. Containment ideas (interim, for human decision)
- Hold wafer W007934 pending review.
- Flag run R1483 for standard monitoring; no immediate hold required as it is not flagged for review.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | CMP process non-uniformity (e.g., pad or retaining-ring wear) causing a ring-shaped defect. | CMP | high | Defect class identified as 'Donut' with probability 0.9955 from get_defect_class. |
| 2 | Deposition process non-uniformity (e.g., gas-distribution or showerhead pattern) causing a ring-shaped defect. | deposition | high | Defect class identified as 'Donut' with probability 0.9955 from get_defect_class. |
| 3 | Thermal process non-uniformity (ring-shaped thermal profile) causing a ring-shaped defect. | thermal | high | Defect class identified as 'Donut' with probability 0.9955 from get_defect_class. |
| 4 | Etch process non-uniformity (e.g., gas-distribution or showerhead pattern) causing a ring-shaped defect. | etch | high | Defect class identified as 'Donut' with probability 0.9955 from get_defect_class. |

## D5. Suggested checks
- Perform radial profile measurements on wafer W007934 at the ring radius to verify the defect location.
- Check if the ring radius is stable across other wafers in the same lot or similar lots (e.g., compare with W007906, W007905, W007907, W278977, W278981).
- Inspect CMP tool pads and retaining rings for wear consistent with the observed ring radius.
- Review deposition and etch tool logs for showerhead or gas-distribution anomalies corresponding to the ring radius.
- Verify thermal profile uniformity across the wafer surface.

## Limitations
- Run R1483 sensor data (s059, s460, s562, s130, s417) and SPC alerts are separate from wafer W007934 evidence. Run-level metrics do not explain the specific defect pattern on this wafer.
- Run R1483 is ranked in the top 100.0% of runs by risk (among the least risky) with a failure-risk score of 0.0314, which is below the review budget threshold of 0.0988.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W007934 defect class is 'Donut' with confidence 0.9955. | `get_defect_class` |
| 2 | Five similar wafers (W007906, W007905, W007907, W278977, W278981) are all labeled 'Donut' with cosine similarity > 0.98. | `get_similar_wafers` |
| 3 | Run R1483 has a failure-risk score of 0.0314 and is not flagged for review. | `get_failure_risk` |
| 4 | Top sensors for run R1483 are s059 (0.2327), s460 (14.7246), s562 (271.466), s130 (0.6543), and s417 (11.3917). | `get_top_sensors` |
| 5 | No SPC alerts were generated for run R1483. | `get_spc_alerts` |
| 6 | Defect guide lists 'CMP', 'deposition', 'thermal', and 'etch' as cause families for 'Donut' defects. | `lookup_defect_guide` |

## Self-check (grounding, separation)
- 50/50 numbers and IDs found in tool outputs; draft attempts: 2; result: FAIL
- Discusses the unlinked run as explaining the wafer (ignore): Run-level metrics do not explain the specific defect pattern on this wafer

## Tool calls
- `get_defect_class(wafer_id=W007934)`: ok
- `get_similar_wafers(wafer_id=W007934)`: ok
- `get_failure_risk(run_id=R1483)`: ok
- `get_top_sensors(run_id=R1483)`: ok
- `get_spc_alerts(run_id=R1483)`: ok
- `lookup_defect_guide(defect_class=Donut)`: ok