# 8D draft, D2-D5: wafer W001463 / run R1401

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:4b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W001463 shows a defect pattern classified as Edge-Loc with high confidence (0.9913). The run R1401 is flagged for review due to elevated risk, though SPC alerts are unavailable.

## D3. Containment ideas (interim, for human decision)
- Hold production on lot containing W001463 pending root cause analysis.
- Suspend further processing of wafers from the same lot as W001463.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Localized edge contact issue (handling or clamp) affecting a specific region. | handling | high | Defect class Edge-Loc strongly correlates with localized edge contact per defect guide.; Similar wafers W711846, W738997, W073992, W313680, and W691046 all share the Edge-Loc label. |
| 2 | Edge-bead removal issue on one side of the wafer. | edge bead | high | Defect guide lists edge-bead removal as a typical cause for Edge-Loc failures. |
| 3 | Local edge etch or deposition non-uniformity. | etch | high | Defect guide identifies local edge etch or deposition non-uniformity as typical causes. |
| 4 | Run R1401 sensor s033 or s333 indicates elevated risk. | process | low | Sensor s033 (value 9.9095) and s333 (value 8.0089) are listed as raising risk in run R1401.; Sensors s059, s562, and s090 show directions lowering risk. |

## D5. Suggested checks
- Verify whether the failing region on W001463 sits at the same angle (notch-relative) on other wafers from the same lot.
- Inspect handling and clamp contact points for the steps involved in the process flow of W001463.
- Review edge-bead removal procedures to ensure uniformity across the wafer edge.
- Analyze sensor s033 and s333 data from run R1401 to determine if they correlate with specific process steps.

## Limitations
- SPC alerts for run R1401 are unavailable due to a simulated outage.
- No definitive conclusion can be drawn regarding whether run R1401 caused the defect pattern on W001463; they are separate pieces of evidence.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Defect class for W001463 is Edge-Loc with confidence 0.9913. | `get_defect_class` |
| 2 | Similar wafers W711846, W738997, W073992, W313680, and W691046 all have Edge-Loc defects. | `get_similar_wafers` |
| 3 | Run R1401 has a risk score of 0.1033, ranking in the top 6.0% of runs by risk. | `get_failure_risk` |
| 4 | Sensors s033 and s333 in run R1401 are raising risk; sensors s059, s562, and s090 are lowering risk. | `get_top_sensors` |
| 5 | SPC alerts for run R1401 are unavailable. | `get_spc_alerts` |
| 6 | Defect guide lists handling, edge bead, clamp, and etch as cause families for Edge-Loc. | `lookup_defect_guide` |

## Self-check (grounding, separation)
- 46/46 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W001463)`: ok
- `get_similar_wafers(wafer_id=W001463)`: ok
- `get_failure_risk(run_id=R1401)`: ok
- `get_top_sensors(run_id=R1401)`: ok
- `get_spc_alerts(run_id=R1401)`: FAILED: RuntimeError: tool unavailable (simulated outage)
- `lookup_defect_guide(defect_class=Edge-Loc)`: ok