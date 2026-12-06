# 8D draft, D2-D5: wafer W001463 / run R1401

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W001463 exhibits an Edge-Loc defect pattern with high confidence (0.9913). The associated run R1401 is flagged for review due to a failure-risk score of 0.1033, placing it in the top 6.0% of runs by risk during the period. SPC alerts are unavailable for this run.

## D3. Containment ideas (interim, for human decision)
- Hold wafer W001463 pending root-cause verification.
- Review run R1401 logs and sensor data given its top-6% risk ranking.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Localized edge contact during handling or clamping at a specific notch-relative angle. | handling | high | Defect class is Edge-Loc with 99.13% probability (tool: get_defect_class).; All five similar wafers share the same Edge-Loc label and high cosine similarity (~0.986) (tool: get_similar_wafers). |
| 2 | Non-uniform edge-bead removal on one side of the wafer. | edge bead | high | Defect class is Edge-Loc with 99.13% probability (tool: get_defect_class).; Pattern description in defect guide notes localized edge issues often stem from edge-bead removal (tool: lookup_defect_guide). |
| 3 | Localized chuck or clamp contact point causing damage at a specific angle. | clamp | high | Defect class is Edge-Loc with 99.13% probability (tool: get_defect_class).; Defect guide lists clamp as a typical cause for localized edge failures (tool: lookup_defect_guide). |
| 4 | Local edge etch or deposition non-uniformity affecting one region. | etch | high | Defect class is Edge-Loc with 99.13% probability (tool: get_defect_class).; Defect guide lists local edge etch/deposition non-uniformity as a typical cause (tool: lookup_defect_guide). |

## D5. Suggested checks
- Inspect wafer W001463 visually or via SEM to confirm the failing region sits at a consistent notch-relative angle compared to other wafers in lot43501, lot44602, lot5519, lot19119, and lot42662.
- Verify handling and clamp contact points for the process steps involved in wafer W001463's manufacturing history.
- Check run R1401 sensor logs for s033 (value: 9.9095) and s333 (value: 8.0089), which are identified as raising risk, to see if they correlate with the timing of edge processing steps.
- Review run R1401 for any SPC alerts; note that the get_spc_alerts tool returned an error indicating unavailability.

## Limitations
- Run R1401 SPC alerts are unavailable due to a simulated tool outage; correlation between sensor spikes and defect timing cannot be verified programmatically.
- Wafer W001463 and run R1401 are paired only for this demo; no causal link is established between the run's sensor values and the wafer's defect pattern.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Defect class is Edge-Loc with confidence 0.9913. | `get_defect_class` |
| 2 | Run R1401 has a risk score of 0.1033 and is in the top 6.0% of runs by risk. | `get_failure_risk` |
| 3 | Five similar wafers (W711846, W738997, W073992, W313680, W691046) all share the Edge-Loc label. | `get_similar_wafers` |
| 4 | Defect guide lists handling, edge bead, clamp, and etch as cause families for Edge-Loc. | `lookup_defect_guide` |
| 5 | Run R1401 sensors s033 (9.9095) and s333 (8.0089) raise risk; s059 (-0.5345) and s562 (272.888) lower risk. | `get_top_sensors` |
| 6 | SPC alerts for run R1401 are unavailable. | `get_spc_alerts` |

## Self-check (grounding)
- 48/48 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W001463)`: ok
- `get_similar_wafers(wafer_id=W001463)`: ok
- `get_failure_risk(run_id=R1401)`: ok
- `get_top_sensors(run_id=R1401)`: ok
- `get_spc_alerts(run_id=R1401)`: FAILED: RuntimeError: tool unavailable (simulated outage)
- `lookup_defect_guide(defect_class=Edge-Loc)`: ok