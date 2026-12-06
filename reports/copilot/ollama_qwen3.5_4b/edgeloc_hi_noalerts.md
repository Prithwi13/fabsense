# 8D draft, D2-D5: wafer W001463 / run R1344

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:4b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W001463 shows a defect pattern classified as Edge-Loc with high confidence (0.9913). Run R1344 has been flagged for review due to elevated risk ranking, though no SPC alerts were triggered.

## D3. Containment ideas (interim, for human decision)
- Hold production release of W001463 pending root cause analysis.
- Suspend further processing of lot43501 (W711846) until similar pattern verification is complete.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Localized edge contact issue during handling or clamping. | handling | high | Defect guide lists 'handling' as a typical cause for Edge-Loc failures involving localized edge contact. |
| 2 | Edge bead removal issue on one side of the wafer. | edge bead | high | Defect guide identifies 'edge-bead removal issue on one side' as a typical cause for Edge-Loc. |
| 3 | Local edge etch or deposition non-uniformity. | etch | high | Defect guide notes 'local edge etch or deposition non-uniformity' as a typical cause for Edge-Loc. |
| 4 | Clamp contact point failure. | clamp | high | Defect guide lists 'clamp' as a cause for localized edge contact failures. |

## D5. Suggested checks
- Verify if the failing region on W001463 aligns with the same angle (notch-relative) as defects in similar wafers (W711846, W738997, W073992, W313680, W691046).
- Review handling and clamp contact points for the specific process steps involved in W001463.
- Inspect edge bead removal parameters for the lot associated with W001463.

## Limitations
- Run R1344 data does not provide evidence to confirm or deny the cause of the defect pattern on W001463. Run-level analysis cannot explain wafer patterns.
- No SPC alerts were found for run R1344.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W001463 defect class is Edge-Loc with confidence 0.9913. | `get_defect_class` |
| 2 | Run R1344 has a risk rank of top 0.4% in the period and is flagged for review. | `get_failure_risk` |
| 3 | Run R1344 has no SPC alerts. | `get_spc_alerts` |
| 4 | Defect guide lists 'handling', 'edge bead', 'clamp', and 'etch' as cause families for Edge-Loc. | `lookup_defect_guide` |

## Self-check (grounding, separation)
- 22/22 numbers and IDs found in tool outputs; draft attempts: 2; result: FAIL
- Discusses the unlinked run as explaining the wafer (ignore): Run-level analysis cannot explain wafer

## Tool calls
- `get_defect_class(wafer_id=W001463)`: ok
- `get_similar_wafers(wafer_id=W001463)`: ok
- `get_failure_risk(run_id=R1344)`: ok
- `get_top_sensors(run_id=R1344)`: ok
- `get_spc_alerts(run_id=R1344)`: ok
- `lookup_defect_guide(defect_class=Edge-Loc)`: ok