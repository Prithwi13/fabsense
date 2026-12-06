# 8D draft, D2-D5: wafer W001463 / run R1401

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W001463 exhibits defects classified as Edge-Loc with high confidence (0.9913). Run R1401 is flagged for review due to a failure-risk rank of 5.96% (top 6%), exceeding the 5% threshold used in the static model evaluation, though the note indicates the model lacks significant skill on this specific Oct test period.

## D3. Containment ideas (interim, for human decision)
- Hold Run R1401 pending root-cause verification.
- Inspect Wafer W001463 to confirm defect location matches the Edge-Loc pattern.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Localized edge contact due to handling or clamp/chuck interaction at a specific angle. | handling | high | Defect class is Edge-Loc with 99.13% probability (assess).; All 5 similar wafers share the Edge-Loc label, suggesting a consistent pattern rather than random noise (get_similar_wafers). |
| 2 | Edge-bead removal issue occurring on one side of the wafer. | edge bead | high | Defect class is Edge-Loc (assess).; Defect guide lists 'edge bead' as a family for Edge-Loc failures (lookup_defect_guide). |
| 3 | Local edge etch or deposition non-uniformity affecting a specific region. | etch | high | Defect class is Edge-Loc (assess).; Defect guide lists 'etch' as a family for Edge-Loc failures (lookup_defect_guide). |
| 4 | Localized edge contact due to clamp mechanism. | clamp | high | Defect class is Edge-Loc (assess).; Defect guide lists 'clamp' as a family for Edge-Loc failures (lookup_defect_guide). |

## D5. Suggested checks
- Verify if the failing region on Wafer W001463 aligns with known handling or clamp contact points relative to the wafer notch.
- Inspect edge-bead removal status for Run R1401, specifically checking for asymmetry on one side.
- Review process parameters for local etch or deposition non-uniformity during steps involving the edge region.
- Check sensor s033 (value: 9.9095) and s333 (value: 8.0089), as these raised risk in Run R1401, to see if they correlate with the defect location.

## Limitations
- SPC alerts for Run R1401 are unavailable due to a simulated tool outage; no SPC rule violations can be confirmed or denied.
- The failure-risk score (0.1033) is a ranking metric, not a probability of failure; the run is flagged based on its position in the top 6% of runs.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W001463 defect class is Edge-Loc with confidence 0.9913. | `get_defect_class` |
| 2 | Run R1401 has a failure-risk rank of 5.96% and is flagged for review. | `get_failure_risk` |
| 3 | Top risk-increasing sensors for Run R1401 are s033 (value: 9.9095) and s333 (value: 8.0089). | `get_top_sensors` |
| 4 | Edge-Loc defect guide lists cause families: handling, edge bead, clamp, etch. | `lookup_defect_guide` |
| 5 | Five similar wafers (W711846, W738997, W073992, W313680, W691046) all share the Edge-Loc label. | `get_similar_wafers` |
| 6 | SPC alerts tool returned an error and no data is available for Run R1401. | `get_spc_alerts` |

## Self-check (grounding)
- 35/35 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W001463)`: ok
- `get_similar_wafers(wafer_id=W001463)`: ok
- `get_failure_risk(run_id=R1401)`: ok
- `get_top_sensors(run_id=R1401)`: ok
- `get_spc_alerts(run_id=R1401)`: FAILED: RuntimeError: tool unavailable (simulated outage)
- `lookup_defect_guide(defect_class=Edge-Loc)`: ok