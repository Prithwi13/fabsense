# 8D draft, D2-D5: wafer W084160 / run R1333

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: qwen3.5:4b via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W084160 shows a defect class of 'Center' with high confidence (0.9992). Run R1333 is flagged for review due to elevated risk position ('top 0.9% of runs in the period by risk') and an SPC alert on sensor s033 under rule WE4.

## D3. Containment ideas (interim, for human decision)
- Hold production release for W084160 pending root cause analysis.
- Suspend further processing of lot lot39479 (associated with similar Center defects) until investigation is complete.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | CMP removal-rate profile non-uniformity peaking at the centre. | CMP | high | Defect class 'Center' is explicitly listed in the defect guide families for Center defects.; The defect guide text states: 'Typical causes: radial non-uniformity that peaks at the centre: CMP removal-rate profile...'. |
| 2 | Spin-coat thickness non-uniformity peaking at the centre. | spin coat | high | Defect class 'Center' is listed in defect guide families.; Defect guide text states: 'Typical causes: ... spin-coat thickness at the centre...'. |
| 3 | Deposition or gas-flow profile non-uniformity centred on the wafer. | deposition | high | Defect class 'Center' is listed in defect guide families.; Defect guide text states: 'Typical causes: ... deposition or gas-flow profile centred on the wafer...'. |
| 4 | Centre-hot thermal profile non-uniformity. | thermal | high | Defect class 'Center' is listed in defect guide families.; Defect guide text states: 'Typical causes: ... centre-hot thermal profile...'. |

## D5. Suggested checks
- Measure film thickness or removal-rate profile across the wafer diameter for W084160, specifically comparing center vs. edge values.
- Review spin-coat process parameters (e.g., viscosity, flow rate) and compare center-to-edge thickness uniformity against historical data for lot39479.
- Inspect deposition tool gas-flow profiles or pressure maps to identify any central bias or non-uniformity.
- Analyze thermal chamber temperature distribution logs for W084160 to check for a 'centre-hot' profile during the relevant process step.
- Compare SPC data for sensor s033 (WE4) in run R1333 against historical baselines to understand the nature of the alert.

## Limitations
- The defect class 'Center' has high confidence (0.9992), but the specific root cause remains unverified.
- Run R1333 is in the top 0.9% risk position, but no direct correlation between run sensors and wafer defects can be established as they are separate datasets.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Defect class for W084160 is 'Center' with confidence 0.9992. | `get_defect_class` |
| 2 | Run R1333 has a risk position of 'top 0.9% of runs in the period by risk (among the riskiest)' and is flagged for review. | `get_failure_risk` |
| 3 | Defect class 'Center' families include CMP, spin coat, deposition, and thermal. | `lookup_defect_guide` |

## Self-check (grounding, separation)
- 21/21 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W084160)`: ok
- `get_similar_wafers(wafer_id=W084160)`: ok
- `get_failure_risk(run_id=R1333)`: ok
- `get_top_sensors(run_id=R1333)`: ok
- `get_spc_alerts(run_id=R1333)`: ok
- `lookup_defect_guide(defect_class=Center)`: ok