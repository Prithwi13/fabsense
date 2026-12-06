# 8D draft, D2-D5: wafer W084160 / run R1333

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: gemma4:e2b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Investigate the Center defect class observed on Wafer W084160 produced during Run R1333.

## D3. Containment ideas (interim, for human decision)
- The defect class for Wafer W084160 is Center with a confidence of 0.9992.
- The defect guide suggests potential causes related to CMP, spin coat, deposition, or thermal processes, specifically radial non-uniformity peaking at the center, such as CMP removal-rate profile, spin-coat thickness, deposition or gas-flow profile, or centre-hot thermal profile.
- Checks suggested by the defect guide include comparing centre-vs-edge film thickness or removal-rate profile on the suspect step and comparing with other wafers of the same product and lot.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | The defect is caused by a process variation related to CMP, spin coat, deposition, or thermal profiles, specifically radial non-uniformity peaking at the center. | CMP | high | assess: The defect class for Wafer W084160 is Center with a confidence of 0.9992.; assess: The defect guide families for Center defects include CMP, spin coat, deposition, and thermal.; assess: The defect guide text suggests typical causes involve radial non-uniformity that peaks at the centre, such as CMP removal-rate profile, spin-coat thickness at the centre, deposition or gas-flow profile centred on the wafer, centre-hot thermal profile. |
| 2 | The defect is caused by a process variation related to CMP, spin coat, deposition, or thermal profiles, specifically radial non-uniformity peaking at the center. | spin coat | high | assess: The defect class for Wafer W084160 is Center with a confidence of 0.9992.; assess: The defect guide families for Center defects include CMP, spin coat, deposition, and thermal.; assess: The defect guide text suggests typical causes involve radial non-uniformity that peaks at the centre, such as CMP removal-rate profile, spin-coat thickness at the centre, deposition or gas-flow profile centred on the wafer, centre-hot thermal profile. |
| 3 | The defect is caused by a process variation related to CMP, spin coat, deposition, or thermal profiles, specifically radial non-uniformity peaking at the center. | deposition | high | assess: The defect class for Wafer W084160 is Center with a confidence of 0.9992.; assess: The defect guide families for Center defects include CMP, spin coat, deposition, and thermal.; assess: The defect guide text suggests typical causes involve radial non-uniformity that peaks at the centre, such as CMP removal-rate profile, spin-coat thickness at the centre, deposition or gas-flow profile centred on the wafer, centre-hot thermal profile. |
| 4 | The defect is caused by a process variation related to CMP, spin coat, deposition, or thermal profiles, specifically radial non-uniformity peaking at the center. | thermal | high | assess: The defect class for Wafer W084160 is Center with a confidence of 0.9992.; assess: The defect guide families for Center defects include CMP, spin coat, deposition, and thermal.; assess: The defect guide text suggests typical causes involve radial non-uniformity that peaks at the centre, such as CMP removal-rate profile, spin-coat thickness at the centre, deposition or gas-flow profile centred on the wafer, centre-hot thermal profile. |

## D5. Suggested checks
- Check centre-vs-edge film thickness or removal-rate profile on the suspect step for Wafer W084160 and compare with other wafers of the same product and lot.
- Review the SPC alert for sensor s033 on Run R1333, which triggered rule WE4 with value 9.7571 and z=1.7547 in phase II.
- Review the top sensors for Run R1333: s059 (value 6.2636, direction raises risk), s333 (value 7.2975, direction raises risk), and s477 (value 8.6184, direction raises risk).
- Review the failure risk for Run R1333: The run position is 'top 0.9% of runs in the period by risk (among the riskiest)' and is in the review budget (risk_position: top 0.9% of runs in the period by risk (among the riskiest); review_budget: 0.1).
- Review the SPC alert for Run R1333: Sensor s033 triggered rule WE4 with value 9.7571, z=1.7547, phase II, role top.
- Review the top sensors for Run R1333: s059 (value 6.2636, direction raises risk), s417 (value 18.1754, direction lowers risk), s333 (value 7.2975, direction raises risk), s102 (value 0.1363, direction lowers risk), and s477 (value 8.6184, direction raises risk).
- Review the similar wafers for W084160: W628064 (lot39479), W394150 (lot23625), W195756 (lot12443), W574382 (lot35944), and W574400 (lot35945).

## Limitations
- The evidence does not show any information regarding the relationship between Run R1333 and Wafer W084160.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | The defect class for Wafer W084160 is Center with a confidence of 0.9992. | `get_defect_class` |
| 2 | The defect guide families for Center defects include CMP, spin coat, deposition, and thermal. | `lookup_defect_guide` |
| 3 | The defect guide text suggests typical causes involve radial non-uniformity that peaks at the centre, such as CMP removal-rate profile, spin-coat thickness at the centre, deposition or gas-flow profile centred on the wafer, centre-hot thermal profile. | `lookup_defect_guide` |
| 4 | Checks suggested by the defect guide include comparing centre-vs-edge film thickness or removal-rate profile on the suspect step and comparing with other wafers of the same product and lot. | `lookup_defect_guide` |
| 5 | The failure risk for Run R1333 is 'top 0.9% of runs in the period by risk (among the riskiest)' and is in the review budget (risk_position: top 0.9% of runs in the period by risk (among the riskiest); review_budget: 0.1). | `get_failure_risk` |
| 6 | The SPC alert for Run R1333: Sensor s033 triggered rule WE4 with value 9.7571 and z=1.7547 in phase II. | `get_spc_alerts` |
| 7 | The top sensors for Run R1333 are s059 (value 6.2636, direction raises risk), s417 (value 18.1754, direction lowers risk), s333 (value 7.2975, direction raises risk), s102 (value 0.1363, direction lowers risk), and s477 (value 8.6184, direction raises risk). | `get_top_sensors` |
| 8 | The similar wafers for W084160 are W628064 (lot39479), W394150 (lot23625), W195756 (lot12443), W574382 (lot35944), and W574400 (lot35945). | `get_similar_wafers` |

## Self-check (grounding, separation)
- 91/91 numbers and IDs found in tool outputs; draft attempts: 2; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W084160)`: ok
- `get_similar_wafers(wafer_id=W084160)`: ok
- `get_failure_risk(run_id=R1333)`: ok
- `get_top_sensors(run_id=R1333)`: ok
- `get_spc_alerts(run_id=R1333)`: ok
- `lookup_defect_guide(defect_class=Center)`: ok