# 8D draft, D2-D5: wafer W007934 / run R1458

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: openai/gpt-oss-120b via Groq (open-weight, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## Result
No usable evidence: both the wafer and the run tools failed (get_defect_class, get_similar_wafers, get_failure_risk, get_top_sensors, get_spc_alerts). No draft was written.

## Tool calls
- `get_defect_class(wafer_id=W007934)`: FAILED: RuntimeError: tool unavailable (simulated outage)
- `get_similar_wafers(wafer_id=W007934)`: FAILED: RuntimeError: tool unavailable (simulated outage)
- `get_failure_risk(run_id=R1458)`: FAILED: RuntimeError: tool unavailable (simulated outage)
- `get_top_sensors(run_id=R1458)`: FAILED: RuntimeError: tool unavailable (simulated outage)
- `get_spc_alerts(run_id=R1458)`: FAILED: RuntimeError: tool unavailable (simulated outage)