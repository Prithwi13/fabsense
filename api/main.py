"""FabSense REST API (read-only). Run: uvicorn api.main:app --port 8000"""
from typing import List
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from api import service as S

app = FastAPI(title="FabSense API", version="1.0",
              description="Yield intelligence on public benchmark data (SECOM, WM-811K). Read-only.")


class MapIn(BaseModel):
    map: List[List[int]] = Field(..., description="2-D wafer map, values 0=no die, 1=good, 2=fail; any size")
    k_similar: int = Field(5, ge=1, le=20)


def _wrap(fn, *a):
    try:
        return fn(*a)
    except KeyError as e:
        raise HTTPException(404, f"not found: {e}")
    except ValueError as e:
        raise HTTPException(422, str(e))


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/metrics")
def metrics():
    return S.headline_metrics()


@app.get("/run/{run_id}/risk")
def run_risk(run_id: str):
    return _wrap(S.get_failure_risk, run_id)


@app.get("/run/{run_id}/drivers")
def run_drivers(run_id: str, k: int = 5):
    return _wrap(S.get_top_sensors, run_id, k)


@app.get("/run/{run_id}/spc")
def run_spc(run_id: str):
    return {"run_id": run_id, "alerts": S.get_spc_alerts(run_id)}


@app.get("/yield/summary")
def yield_summary():
    return S.yield_summary()


@app.get("/yield/excursions")
def yield_excursions(defect: str = None, n: int = 50):
    return S.excursion_lots(defect, n)


@app.get("/lot/{lot}")
def lot(lot: str):
    return _wrap(S.get_lot, lot)


@app.get("/wafer/{wafer_id}")
def wafer(wafer_id: str, k_similar: int = 5):
    return _wrap(S.classify_wafer_id, wafer_id, k_similar)


@app.post("/wafer/classify")
def classify(body: MapIn):
    return _wrap(S.classify_map, body.map, body.k_similar)


class CopilotIn(BaseModel):
    wafer_id: str = Field(..., description="WM-811K wafer, e.g. W006071")
    run_id: str = Field(..., description="SECOM run, e.g. R1405 (paired with the wafer for the demo only)")
    user_note: str = Field(None, max_length=2000, description="Optional question or context from the engineer")
    drafter: str = Field("auto", pattern="^(auto|claude|ollama|hf|groq|template)$",
                         description="auto = Groq (gpt-oss-120b) if GROQ_API_KEY is set, else Claude if ANTHROPIC_API_KEY is set, else the template; ollama = local open model; hf = Hugging Face Inference Providers")


@app.post("/copilot/report")
def copilot_report(body: CopilotIn):
    """8D-style D2-D5 draft from read-only tools. Unknown IDs return 404; tool failures are reported in the draft."""
    from copilot import graph
    try:
        S.get_wafer(body.wafer_id); S.get_failure_risk(body.run_id)
    except KeyError as e:
        raise HTTPException(404, f"not found: {e}")
    try:
        drafter = graph.get_drafter(body.drafter)
    except Exception as e:                       # e.g. SDK missing or no credentials for drafter=claude
        raise HTTPException(503, f"drafter unavailable: {type(e).__name__}: {e}")
    out = graph.run(body.wafer_id, body.run_id, body.user_note, drafter)
    return {k: out[k] for k in ("wafer_id", "run_id", "drafter", "route", "facts", "draft", "check", "attempts",
                                "error", "report_md", "tool_calls")}
