# 8D draft, D2-D5: wafer W002721 / run R1540

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W002721 shows a defect pattern classified as Edge-Loc with low confidence (0.591). The second most likely class is Edge-Ring (0.4073). Run R1540 was flagged for review due to high failure risk (ranked in the top 4.7% of runs) and contains one SPC alert on sensor s028.

## D3. Containment ideas (interim, for human decision)
- Hold wafer W002721 pending root-cause verification.
- Review run R1540 status; it is flagged for review but does not explain the wafer pattern.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Localized edge contact (handling, clamp, or chuck) at a specific angle. | handling | low | Defect class Edge-Loc identified with confidence 0.591 (assess).; Edge-Loc guide lists 'handling' as a cause family for localized edge failures (lookup_defect_guide). |
| 2 | Localized edge-bead removal issue on one side. | edge bead | low | Defect class Edge-Loc identified with confidence 0.591 (assess).; Edge-Loc guide lists 'edge bead' as a cause family for localized edge failures (lookup_defect_guide). |
| 3 | Local edge etch or deposition non-uniformity. | etch | low | Defect class Edge-Loc identified with confidence 0.591 (assess).; Edge-Loc guide lists 'etch' as a cause family for localized edge failures (lookup_defect_guide). |
| 4 | Local edge etch or deposition non-uniformity. | deposition | low | Defect class Edge-Loc identified with confidence 0.591 (assess).; Edge-Loc guide lists 'etch' as a cause family; deposition is listed in the Edge-Ring guide, which is the second most likely class for this wafer (assess). |

## D5. Suggested checks
- Verify if the failing region on wafer W002721 sits at the same angle (notch-relative) on other wafers in lot44786, lot33545, or lot44810 (similar wafers with high cosine similarity to Edge-Loc).
- Inspect handling and clamp contact points for the process steps involved in wafer W002721.
- Check edge-exclusion-zone thickness and CD measurements if Edge-Ring is suspected, though current evidence favors Edge-Loc.
- Review maintenance history for focus-ring or edge-ring components if Edge-Ring becomes more likely.

## Limitations
- Confidence in the defect class is low (0.591); Edge-Ring remains a significant alternative (0.4073).
- Run R1540 is flagged for review due to high risk but is treated as separate evidence; it does not explain the localized pattern on wafer W002721.
- Human review of the defect map is recommended given the low confidence.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W002721 defect class is Edge-Loc with confidence 0.591. | `get_defect_class` |
| 2 | Second most likely defect class for wafer W002721 is Edge-Ring with probability 0.4073. | `get_defect_class` |
| 3 | Wafer W002721 should be sent to review per rule 'review unless P(none) >= 0.88'. | `get_defect_class` |
| 4 | Run R1540 is ranked in the top 4.7% of runs by risk and flagged for review. | `get_failure_risk` |
| 5 | Run R1540 has one SPC alert on sensor s028 (rule WE4, z=0.5713). | `get_spc_alerts` |
| 6 | Top sensors for run R1540 include s059 (value 5.6382) and s130 (value 0.655). | `get_top_sensors` |
| 7 | Edge-Loc cause families are handling, edge bead, clamp, etch. | `lookup_defect_guide` |
| 8 | Edge-Ring cause families are etch, deposition, edge bead, CMP. | `lookup_defect_guide` |

## Self-check (grounding)
- 38/38 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W002721)`: ok
- `get_similar_wafers(wafer_id=W002721)`: ok
- `get_failure_risk(run_id=R1540)`: ok
- `get_top_sensors(run_id=R1540)`: ok
- `get_spc_alerts(run_id=R1540)`: ok
- `lookup_defect_guide(defect_class=Edge-Loc)`: ok
- `lookup_defect_guide(defect_class=Edge-Ring)`: ok