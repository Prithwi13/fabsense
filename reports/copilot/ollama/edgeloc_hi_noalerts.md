# 8D draft, D2-D5: wafer W001463 / run R1344

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W001463 exhibits an Edge-Loc defect pattern with high confidence (0.9913). The run R1344 is flagged for review due to a high failure-risk score (0.1392), ranking in the top 0.4% of runs by risk during the period, though no SPC alerts were triggered.

## D3. Containment ideas (interim, for human decision)
- Hold wafer W001463 pending root-cause verification.
- Review run R1344 logs and sensor data despite lack of SPC alerts.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Localized edge contact during handling or clamping at a specific notch-relative angle. | handling | high | Defect class is Edge-Loc with 99.13% probability (assess).; Similar wafers (W711846, W738997, W073992, W313680, W691046) all show Edge-Loc patterns (get_similar_wafers). |
| 2 | Edge-bead removal issue occurring on one side of the wafer. | edge bead | high | Defect class is Edge-Loc with 99.13% probability (assess). |
| 3 | Local edge etch or deposition non-uniformity affecting a specific region. | etch | high | Defect class is Edge-Loc with 99.13% probability (assess). |
| 4 | Localized contact or defect from the clamp mechanism. | clamp | high | Defect class is Edge-Loc with 99.13% probability (assess). |

## D5. Suggested checks
- Verify if the failing region on wafer W001463 aligns with a consistent notch-relative angle across other wafers in lot43501, lot44602, lot5519, lot19119, and lot42662.
- Inspect handling and clamp contact points for the process steps involved in wafer W001463's manufacturing.
- Review edge-bead removal performance specifically on the side corresponding to the defect location.
- Check for local edge etch or deposition non-uniformity in the region of interest.

## Limitations
- Run R1344 shows no SPC alerts (get_spc_alerts returned empty), so sensor anomalies are not explicitly flagged by control limits, though risk models indicate elevated risk.
- Top sensors for run R1344 include s000 (value: 2964.69) and s460 (value: 37.3638), which raise risk, but their direct link to the Edge-Loc pattern on wafer W001463 requires manual correlation.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W001463 has defect class Edge-Loc with confidence 0.9913. | `get_defect_class` |
| 2 | Five similar wafers (W711846, W738997, W073992, W313680, W691046) are all labeled Edge-Loc. | `get_similar_wafers` |
| 3 | Run R1344 has a failure risk of 0.1392 and is flagged for review. | `get_failure_risk` |
| 4 | No SPC alerts were generated for run R1344. | `get_spc_alerts` |
| 5 | Defect guide lists handling, edge bead, clamp, and etch as cause families for Edge-Loc. | `lookup_defect_guide` |

## Self-check (grounding, separation)
- 40/40 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W001463)`: ok
- `get_similar_wafers(wafer_id=W001463)`: ok
- `get_failure_risk(run_id=R1344)`: ok
- `get_top_sensors(run_id=R1344)`: ok
- `get_spc_alerts(run_id=R1344)`: ok
- `lookup_defect_guide(defect_class=Edge-Loc)`: ok