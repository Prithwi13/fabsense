# 8D draft, D2-D5: wafer W014016 / run R1424

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W014016 exhibits an Edge-Ring defect pattern with high confidence (0.9993). The run R1424 is flagged for review due to a high failure-risk score (0.1177), ranking in the top 2.1% of runs by risk during the period.

## D3. Containment ideas (interim, for human decision)
- Hold wafer W014016 pending root-cause verification.
- Review run R1424 status; no SPC alerts were generated.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Etch process caused the Edge-Ring pattern. | etch | high | Defect class is Edge-Ring with 99.93% confidence (assess).; Edge-Ring guide lists 'etch' as a cause family (lookup_defect_guide). |
| 2 | Deposition process caused the Edge-Ring pattern. | deposition | high | Defect class is Edge-Ring with 99.93% confidence (assess).; Edge-Ring guide lists 'deposition' as a cause family (lookup_defect_guide). |
| 3 | Edge bead removal or edge exclusion settings caused the pattern. | edge bead | high | Defect class is Edge-Ring with 99.93% confidence (assess).; Edge-Ring guide lists 'edge bead' as a cause family (lookup_defect_guide). |
| 4 | CMP edge over-polish caused the pattern. | CMP | high | Defect class is Edge-Ring with 99.93% confidence (assess).; Edge-Ring guide lists 'CMP' as a cause family (lookup_defect_guide). |

## D5. Suggested checks
- Verify edge-exclusion-zone thickness and CD measurements on wafer W014016.
- Check focus-ring or edge-ring maintenance history for the tool used to process wafer W014016.
- Inspect sensor s333 (value: 7.2144) and s477 (value: 7.9017) on run R1424, as these raised risk in the model (get_top_sensors).
- Confirm no SPC alerts were missed for run R1424 (get_spc_alerts returned empty).

## Limitations
- Run R1424 data is unlinked to wafer W014016; the run's sensor values cannot explain the wafer's specific defect pattern.
- The model indicates no significant skill on the Oct test period (get_failure_risk note), so risk scores should be treated as a ranking for review capacity, not a probability of failure.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W014016 defect class is Edge-Ring with confidence 0.9993. | `get_defect_class` |
| 2 | Run R1424 risk score is 0.1177, ranking in the top 2.1% of runs. | `get_failure_risk` |
| 3 | Top sensors for run R1424 are s460 (20.4165), s333 (7.2144), s477 (7.9017), s000 (3077.47), and s033 (9.4749). | `get_top_sensors` |
| 4 | No SPC alerts were recorded for run R1424. | `get_spc_alerts` |
| 5 | Edge-Ring cause families are etch, deposition, edge bead, and CMP. | `lookup_defect_guide` |

## Self-check (grounding, separation)
- 38/38 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W014016)`: ok
- `get_similar_wafers(wafer_id=W014016)`: ok
- `get_failure_risk(run_id=R1424)`: ok
- `get_top_sensors(run_id=R1424)`: ok
- `get_spc_alerts(run_id=R1424)`: ok
- `lookup_defect_guide(defect_class=Edge-Ring)`: ok