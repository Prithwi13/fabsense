# 8D draft, D2-D5: wafer W002721 / run R1540

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:9b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W002721 shows a defect pattern classified as Edge-Loc with low confidence (0.591). The second most likely class is Edge-Ring (0.4073). Run R1540 is flagged for review due to high failure risk (ranked in the top 4.7% of runs) and contains one SPC alert on sensor s028.

## D3. Containment ideas (interim, for human decision)
- Hold wafer W002721 pending root-cause verification.
- Review run R1540 status; it is flagged for review.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Localized edge contact (handling, clamp, or chuck) at a specific angle relative to the notch. | handling | low | Defect class Edge-Loc identified with confidence 0.591 (assess).; Edge-Loc guide lists 'handling' as a cause family for localized edge failures (lookup_defect_guide). |
| 2 | Localized edge-bead removal issue on one side of the wafer. | edge bead | low | Defect class Edge-Loc identified with confidence 0.591 (assess).; Edge-Loc guide lists 'edge bead' as a cause family for localized edge failures (lookup_defect_guide). |
| 3 | Local edge etch or deposition non-uniformity affecting only one region. | etch | low | Defect class Edge-Loc identified with confidence 0.591 (assess).; Edge-Loc guide lists 'etch' as a cause family for localized edge failures (lookup_defect_guide). |
| 4 | Local edge etch or deposition non-uniformity affecting only one region. | deposition | low | Defect class Edge-Loc identified with confidence 0.591 (assess).; Edge-Loc guide lists 'etch' as a cause family for localized edge failures (lookup_defect_guide). |
| 5 | Edge-uniformity problem in etch or deposition causing a full ring pattern. | etch | low | Defect class Edge-Ring identified with probability 0.4073 (assess).; Edge-Ring guide lists 'etch' as a cause family for full-ring failures (lookup_defect_guide). |
| 6 | Edge-uniformity problem in deposition causing a full ring pattern. | deposition | low | Defect class Edge-Ring identified with probability 0.4073 (assess).; Edge-Ring guide lists 'deposition' as a cause family for full-ring failures (lookup_defect_guide). |
| 7 | Edge-bead removal setting issue causing a full ring pattern. | edge bead | low | Defect class Edge-Ring identified with probability 0.4073 (assess).; Edge-Ring guide lists 'edge bead' as a cause family for full-ring failures (lookup_defect_guide). |
| 8 | CMP edge over-polish causing a full ring pattern. | CMP | low | Defect class Edge-Ring identified with probability 0.4073 (assess).; Edge-Ring guide lists 'CMP' as a cause family for full-ring failures (lookup_defect_guide). |

## D5. Suggested checks
- Verify if the defect region on wafer W002721 aligns with known handling or clamp contact points at the same notch-relative angle.
- Inspect edge-bead removal settings and results for the steps involved in wafer W002721.
- Check for localized non-uniformity in etch or deposition processes affecting only one region of wafer W002721.
- Review edge-exclusion-zone thickness and CD measurements for run R1540 to assess potential full-ring causes.
- Check focus-ring or edge-ring maintenance history for run R1540.

## Limitations
- Confidence in Edge-Loc classification is low (0.591); Edge-Ring remains a significant alternative (0.4073).
- Run R1540 sensors show no SPC alerts directly linked to the wafer's defect pattern; s028 alert exists but its specific impact on W002721 is unverified.
- No direct causal link established between run R1540 sensor values and wafer W002721 defects.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Wafer W002721 defect class is Edge-Loc with confidence 0.591. | `get_defect_class` |
| 2 | Probability of Edge-Ring for wafer W002721 is 0.4073. | `get_defect_class` |
| 3 | Run R1540 is ranked in the top 4.7% of runs by risk and flagged for review. | `get_failure_risk` |
| 4 | Run R1540 has one SPC alert on sensor s028 (rule WE4, z=0.5713). | `get_spc_alerts` |
| 5 | Edge-Loc cause families include handling, edge bead, clamp, etch. | `lookup_defect_guide` |
| 6 | Edge-Ring cause families include etch, deposition, edge bead, CMP. | `lookup_defect_guide` |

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