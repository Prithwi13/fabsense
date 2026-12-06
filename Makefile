# FabSense v1 - every step reproducible from the raw files.
PY := .venv/bin/python

.PHONY: all data eda spc secom wafer cv edge db copilot-eval track test api app

all: data eda spc secom wafer edge db track test

# Not in `all`: cv takes ~45 min; copilot-eval calls an LLM 18+ times (Groq free tier by default: ~80k of its 200k daily tokens).

data:            ## ingest -> splits -> dedupe -> cleaning -> quality report
	$(PY) -m pipeline.ingest_secom
	$(PY) -m pipeline.ingest_wm811k
	$(PY) -m pipeline.splits
	$(PY) -m pipeline.dedupe
	$(PY) -m pipeline.secom_clean
	$(PY) -m pipeline.quality

eda:
	$(PY) -m eda.secom_eda
	$(PY) -m eda.wm_eda
	$(PY) -m eda.yield_analysis

spc:
	$(PY) -m spc.engine

secom:
	$(PY) -m models.secom_xgb.train

wafer:
	$(PY) -m models.wafer_cnn.train_baseline
	$(PY) -m models.wafer_cnn.train_cnn
	$(PY) -m models.wafer_cnn.eval_cnn
	$(PY) -m models.wafer_cnn.official_split

cv:              ## lot-grouped 5-fold CV of baseline and CNN (~45 min)
	$(PY) -m models.wafer_cnn.cv

edge:            ## ONNX FP32 + static INT8 export and CPU benchmark
	$(PY) -m edge.benchmark

copilot-eval:    ## 18-case copilot eval. DRAFTER=groq (default, free key) | ollama (free, local) | claude | hf | template; then copilot.evals.compare
	$(PY) -m copilot.evals.run_evals --drafter $(or $(DRAFTER),groq)
	$(PY) -m copilot.evals.compare

db:
	$(PY) -m pipeline.build_db

track:           ## log every layer to MLflow (sqlite:///mlflow.db)
	$(PY) -m models.track

test:
	$(PY) -m pytest -q tests

api:
	.venv/bin/uvicorn api.main:app --port 8000

app:
	.venv/bin/streamlit run app/streamlit_app.py
