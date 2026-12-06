# FabSense v1: yield intelligence on public fab data

FabSense answers a yield engineer's questions: **where is yield lost** (die-yield Pareto, excursion lots), **is the process drifting** (SPC), **which runs are likely to fail** (SECOM model), **what defect pattern a wafer shows, and where else it occurred** (wafer CNN + similar-wafer search), and **what to check first** (a read-only LangGraph copilot that drafts 8D sections D2–D5 with an open model, gpt-oss-120b on Groq's free tier by default). Everything is served through one API and one dashboard. The CNN also runs as a 0.6 MB INT8 edge model, checked on real Qualcomm phones and IoT boards.

**Live demo:** _link added after deployment_ (Streamlit Community Cloud; runs on a 24 MB subset of the wafer data, every metric computed on the full data). Jump straight to a page with `?page=copilot`, `?page=wafer-defects` or `?page=edge`.

| Overview | Wafer defects + similar wafers |
|---|---|
| ![Overview](reports/screenshots/overview.png) | ![Wafer defects](reports/screenshots/wafer-defects.png) |
| **Copilot: grounded 8D draft** | **Edge: Mac + Qualcomm devices** |
| ![Copilot](reports/screenshots/copilot.png) | ![Edge](reports/screenshots/edge.png) |

Every number below comes from a script in this repo. `reports/VERIFICATION.md` audits each one with impact and severity.

## Results (one verified number per layer)

| Layer | Data | Headline | Honest reading |
|---|---|---|---|
| Data pipeline | SECOM (1,567 runs), WM-811K (811K maps) | **16/16** quality checks pass | Time split for SECOM, lot split for wafers, duplicates removed |
| SPC | SECOM, 10 failure-linked sensors + 2 controls | False alarms **0.32%** on holdout (theory 0.27%) | Detects real drift after training (WE4 alarms 5× expected). Alerts do **not** predict individual failures (p = 0.54) |
| Failure prediction | SECOM | Reviewing the riskiest **5%** of runs finds **2.5×** the random share of failures (p = 0.006, rolling retraining, 80 failures) | Weak but real, and only with regular retraining. The static model has no skill on the 9-failure test. Random-split CV would claim ROC 0.76, which is inflated |
| Defect classification | WM-811K, 9 classes | CNN macro-F1 **0.886** [0.865, 0.900] vs baseline 0.839 | Significant (McNemar p = 3e-59), calibrated (ECE 0.009). An escape-averse mode halves missed defects (9.0% → 4.7%) for 1.4% extra reviews |
| Similar wafers | WM-811K | Precision@5 **0.867** (random 0.111) | Exact cosine search on CNN embeddings |
| Cross-validation | WM-811K, 5 lot-grouped folds | CNN **0.877 ± 0.009** vs baseline 0.843 ± 0.006, better in **5/5 folds** (paired t p = 0.002) | The gain is +3.4 points, below the PRD's +5 target. The baseline is better on Near-full and Donut |
| Yield | WM-811K, 811K wafers, 46K lots | Edge-Loc, Center, Edge-Ring = **62%** of defect-pattern yield loss; **820** excursion lots (2.2% vs 0.13% by chance) | Compared within product (die count). Lot numbers are not a time axis, so no trend chart |
| Edge | CNN on CPU | ONNX INT8: **0.40 ms** vs 1.44 ms PyTorch (3.6×), 0.62 MB, ΔF1 +0.01 pt | PRD acceptance met |
| Edge on Qualcomm hardware | Same CNN via Qualcomm AI Hub, 817 test maps | INT8 on the NPU: **0.07 ms** (Galaxy S24), 0.09 ms (IQ-9075), 0.21 ms (RB3 Gen 2); FP32 predictions **identical** to the Mac | INT8 costs 0.3 macro-F1 points; 99.4–99.6% same predictions |
| Copilot | 18-case eval suite, 5 open models | Default gpt-oss-120b (Groq): **86/87** checks, **4.5 s** per report. Best local model qwen3.5:9b: 82/87, about 65 s | Not deterministic (85–86/87 over 3 runs). Free tier allows about 35–50 reports a day. Small local models (2–4B) linked the run to the wafer when pushed. Claude not scored (no API credits) |

## Limitations (read before quoting a number)
- SECOM's test period has only **9 failures**, so any single SECOM test metric has a very wide CI. It can't be enlarged honestly (see FINDINGS §4), so decisions rest on the rolling evaluation.
- The SECOM score is a **review queue** (top 10% budget), not a yes/no alarm. It only helps when retrained regularly.
- Even in escape-averse mode the CNN misses about 10% of Scratch and Loc defects.
- SECOM has no engineering specs, so Cpk/Ppk use **proxy** specs from the baseline period.
- SECOM and WM-811K come from different fabs and are not linked. The copilot pairs a wafer and a run only as a labelled demo scenario.
- The copilot drafts; engineers decide. It is read-only, and its evaluation (18 cases) is a sanity check, not proof.

## Run it

Raw files are expected at `~/Downloads/secom.zip` and `~/Downloads/LSWMD.pkl` (or set the `SECOM_ZIP` / `WM811K_PKL` environment variables).

```bash
make all
```

Or one layer at a time: `make data`, `make eda`, `make spc`, `make secom`, `make wafer` (the CNN takes about 25 minutes on an Apple-silicon GPU), `make edge`, `make db`, `make track`, `make test`. Not in `all`: `make cv` (about 45 minutes) and `make copilot-eval`.

**Copilot (default: open model on Groq, free).** Create a free key at console.groq.com, then run `scripts/set_groq_key.sh`. It asks for the key without echoing it and writes it to `.env` (git-ignored, mode 600). The API, the dashboard and Docker pick it up; the model is `openai/gpt-oss-120b` (change with `FABSENSE_GROQ_MODEL`). Run `make copilot-eval DRAFTER=groq` for the 18-case evaluation, and `.venv/bin/python -m copilot.evals.compare` for the table of all models. The free tier allows 8,000 tokens a minute and 200,000 a day, about 35–50 reports. When the daily cap is reached, the report says so at once. Drafter order with `FABSENSE_DRAFTER=auto` (the default): Groq if a key is set, then Claude, then the template.

**Copilot with Claude.** The copilot uses `claude-sonnet-5-5` by default (change with `FABSENSE_LLM_MODEL`). Sign in with `ant auth login`, or set `ANTHROPIC_API_KEY`, then run `make copilot-eval DRAFTER=claude` (18 Claude calls, plus retries) or use the dashboard's Copilot page. If Claude Code warns that its own `/login` is expiring, run `/login` first. Without credentials, the API and dashboard fall back to a deterministic template drafter and say so in every report.

**Copilot for free, locally.** With [Ollama](https://ollama.com) running (`ollama serve`) and a model pulled (default `qwen3.5:9b`, change with `FABSENSE_OLLAMA_MODEL`), pick "Local open model" on the dashboard or run `make copilot-eval DRAFTER=ollama`. Nothing leaves your machine. In Docker the containers reach the host's Ollama at `host.docker.internal:11434`. Server-side refusal fallback (`fallbacks: "default"`) is enabled on Claude calls.

```bash
make api
```

```bash
make app
```

The API runs at http://localhost:8000/docs and the dashboard at http://localhost:8501. With Docker (one image for both services, after `make all`):

```bash
docker compose up -d --build
```

MLflow history:

```bash
.venv/bin/mlflow ui --backend-store-uri sqlite:///mlflow.db
```

## Host the dashboard (free)
The repo includes a small demo data set (`demo/`, built by `python -m deploy.make_demo_data`); the app uses it automatically when the full data is absent. On [Streamlit Community Cloud](https://share.streamlit.io): New app → this repo → main file `app/streamlit_app.py` (dependencies: `app/requirements.txt`, CPU-only torch) → Advanced settings → Secrets: `GROQ_API_KEY = "..."`. The key stays on the server; visitors only see the pages. Without a key the copilot uses the template. Each visitor gets 3 live LLM drafts (`FABSENSE_LIVE_DRAFTS`); saved example reports are always shown, and when the free daily quota runs out the page falls back to the template and says so.

## Layout
`pipeline/` ingest, splits, dedupe, cleaning, quality gate, DuckDB · `eda/` statistical tests · `spc/` control charts · `models/secom_xgb/` failure model · `models/wafer_cnn/` baseline, CNN, evaluation, search, CV · `edge/` ONNX/INT8 benchmark + Qualcomm AI Hub runs (`qai_hub_run.py`) · `copilot/` LangGraph agent, tools, defect guide, evals · `api/` FastAPI + shared service layer · `app/` Streamlit (8 pages) · `deploy/` demo data builder, Hugging Face Space bundle · `scripts/` key setup · `tests/` 51 tests · `reports/` FINDINGS.md, VERIFICATION.md, tables, figures.

## Note for macOS
torch ships its own OpenMP runtime. Importing it before XGBoost, or next to faiss, crashes the process. The service imports XGBoost first, and similarity search uses NumPy (see VERIFICATION F5/F6).
