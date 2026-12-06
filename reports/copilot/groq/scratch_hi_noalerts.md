# 8D draft, D2-D5: wafer W005206 / run R1374

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: openai/gpt-oss-120b via Groq (open-weight, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## D2. Problem description
Wafer W005206 exhibits a Scratch defect pattern.

## D3. Containment ideas (interim, for human decision)
- Quarantine wafer W005206 and any downstream lots until root cause is verified.
- Suspend further processing of the lot containing W005206.
- Perform visual inspection of all wafers in the same lot for similar scratches.

## D4. Root-cause hypotheses (to verify, not conclusions)
| # | Hypothesis | Cause family | Confidence | Supporting evidence |
|---|---|---|---|---|
| 1 | Mechanical contact during wafer handling or transfer introduced a line/arc scratch. | handling | high | Defect class identified as Scratch (get_defect_class).; Defect guide lists handling as a cause family for Scratch (lookup_defect_guide). |
| 2 | CMP pad or slurry debris caused a scratch on the wafer surface. | CMP | high | Defect class identified as Scratch (get_defect_class).; Defect guide lists CMP as a cause family for Scratch (lookup_defect_guide). |
| 3 | External abrasive contamination (e.g., particles, tooling) produced the observed line defect. | scratch | high | Defect class identified as Scratch (get_defect_class).; Defect guide includes generic "scratch" cause family (lookup_defect_guide). |

## D5. Suggested checks
- Review handling equipment logs and operator procedures for the time window of wafer W005206.
- Inspect handling tools (robotic grippers, carriers) for wear or contamination.
- Examine CMP pad condition, slurry composition, and debris levels for the lot containing W005206.
- Check for any recent pad conditioning or maintenance events prior to the run.
- Verify cleanroom particle counts and any recent tool cleaning activities.
- Review run R1374 sensor readings: s059, s333, s460 (risk‑raising) and s562 (risk‑lowering).
- Confirm that no SPC alerts were triggered for run R1374 (get_spc_alerts).

## Limitations
- Analysis is based on a single wafer; broader lot‑level data may reveal additional patterns.
- No inspection images or detailed process step logs are available for verification.
- Sensor data is limited to the top five contributors; other sensors may also influence risk.

## Evidence
| # | Claim | Source tool |
|---|---|---|
| 1 | Defect class is Scratch with 99.04% confidence. | `get_defect_class` |
| 2 | Defect guide lists handling, CMP, and scratch as cause families for Scratch. | `lookup_defect_guide` |
| 3 | Five most similar wafers (cosine > 0.98) are also labeled Scratch. | `get_similar_wafers` |
| 4 | Run R1374 ranks in the top 1.3% of risk (risk = 0.1199) and is flagged for review. | `get_failure_risk` |
| 5 | Top risk‑raising sensors for run R1374 are s059, s333, s460; risk‑lowering sensor is s562. | `get_top_sensors` |
| 6 | No SPC alerts were generated for run R1374. | `get_spc_alerts` |
| 7 | Assess module confirms high confidence in defect class and that review is required. | `assess` |

## Self-check (grounding, separation)
- 22/22 numbers and IDs found in tool outputs; draft attempts: 1; result: PASS

## Tool calls
- `get_defect_class(wafer_id=W005206)`: ok
- `get_similar_wafers(wafer_id=W005206)`: ok
- `get_failure_risk(run_id=R1374)`: ok
- `get_top_sensors(run_id=R1374)`: ok
- `get_spc_alerts(run_id=R1374)`: ok
- `lookup_defect_guide(defect_class=Scratch)`: ok