# 8D draft, D2-D5: wafer W007914 / run R1451

> **Demo scenario: wafer and run are paired for illustration; the public datasets are not linked.**
> Drafted by: llama3.2 via Ollama (local, temperature 0). Read-only: no data, recipe or tool was changed. Engineers decide.

## Result
The drafter failed: ReadTimeout: timed out. No draft was written.

## Tool calls
- `get_defect_class(wafer_id=W007914)`: ok
- `get_similar_wafers(wafer_id=W007914)`: ok
- `get_failure_risk(run_id=R1451)`: ok
- `get_top_sensors(run_id=R1451)`: ok
- `get_spc_alerts(run_id=R1451)`: ok
- `lookup_defect_guide(defect_class=Edge-Loc)`: ok
- `lookup_defect_guide(defect_class=none)`: ok