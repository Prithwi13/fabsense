# 8D draft, D2-D5: wafer W084160 / run R1333

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: openai/gpt-oss-120b via Groq (open-weight, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W084160 exhibits a Center defect pattern (fails in the middle of the die array).

## D3. Containment ideas (interim, for human decision)
- Quarantine wafer W084160 from any further processing.
- Hold the lot containing W084160 pending investigation.
- Prevent shipment of any product derived from this wafer.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Radial non‑uniformity in CMP removal rate causing excessive material removal at the wafer centre. | CMP | high | Defect class for wafer W084160 is Center (confidence 0.9992).; Defect guide for Center lists CMP as a possible cause.; Five most similar wafers all have Center label with cosine similarity 0.9956‑0.9947. |
| 2 | Spin‑coat thickness peaks at the centre, leading to centre‑focused defects. | spin coat | high | Defect class for wafer W084160 is Center (confidence 0.9992).; Defect guide for Center lists spin coat as a possible cause.; Five most similar wafers all have Center label with cosine similarity 0.9956‑0.9947. |
| 3 | Deposition gas‑flow profile is centred, creating a thickness excess at the wafer centre. | deposition | high | Defect class for wafer W084160 is Center (confidence 0.9992).; Defect guide for Center lists deposition as a possible cause.; Five most similar wafers all have Center label with cosine similarity 0.9956‑0.9947. |
| 4 | Centre‑hot thermal profile during processing creates centre‑focused failures. | thermal | high | Defect class for wafer W084160 is Center (confidence 0.9992).; Defect guide for Center lists thermal as a possible cause.; Five most similar wafers all have Center label with cosine similarity 0.9956‑0.9947. |

## D5. Suggested checks
- Measure centre‑vs‑edge film thickness after CMP; compare removal‑rate profile with specification.
- Inspect spin‑coat thickness uniformity across the wafer; focus on centre region.
- Verify deposition uniformity (gas‑flow, thickness) across wafer centre vs edge.
- Review thermal profile logs for centre‑hot spots during the suspect step.
- Examine sensor s059 (value 6.2636, shap 0.5093) and sensor s333 (value 7.2975, shap 0.2475) and sensor s477 (value 8.6184, shap 0.1965) as they raise risk for run R1333.
- Check SPC alert on sensor s033 (rule WE4, value 9.7571, z 1.7547) for any out‑of‑spec behaviour.

## Limitations
- The wafer and run data are unrelated; run‑level sensor information cannot be directly linked to the wafer defect.
- Root‑cause hypotheses rely on the defect‑guide families; no direct measurement evidence is available yet.
- Sensor and SPC alerts are for run R1333 only; they may not reflect conditions that produced wafer W084160.
- Only the five most similar wafers are considered; broader population trends are unknown.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Defect class for wafer W084160 is Center with confidence 0.9992. | `get_defect_class` |
| 2 | Five most similar wafers (W628064, W394150, W195756, W574382, W574400) all have Center label with cosine similarity 0.9956, 0.9955, 0.9952, 0.9949, 0.9947. | `get_similar_wafers` |
| 3 | Run R1333 risk score 0.1315, rank top 0.9% of runs in the period by risk, flagged for review. | `get_failure_risk` |
| 4 | Top risk‑raising sensors for run R1333: s059 (value 6.2636, shap 0.5093), s333 (value 7.2975, shap 0.2475), s477 (value 8.6184, shap 0.1965). | `get_top_sensors` |
| 5 | SPC alert on sensor s033: rule WE4, value 9.7571, z‑score 1.7547, phase II, role top. | `get_spc_alerts` |
| 6 | Defect guide for Center lists cause families CMP, spin coat, deposition, thermal and recommends centre‑vs‑edge film thickness or removal‑rate checks. | `lookup_defect_guide` |
| 7 | Assessment indicates low_confidence false; defect class confidence 0.9992; send_to_review true. | `assess` |

## Self-check (grounding, separation)
- 65/65 numbers and IDs found in tool outputs; draft attempts: 2; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W084160)`: ok
- `get_similar_wafers(wafer_id=W084160)`: ok
- `get_failure_risk(run_id=R1333)`: ok
- `get_top_sensors(run_id=R1333)`: ok
- `get_spc_alerts(run_id=R1333)`: ok
- `lookup_defect_guide(defect_class=Center)`: ok