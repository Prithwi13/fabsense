# FabSense v1: strict verification audit

Scope: every test, model, table and figure for both datasets (SECOM and WM-811K). Each item was checked by re-running code or recomputing the number, not by reading the code and assuming.

**Severity scale**
- **High**: a headline number or conclusion would be wrong or misleading.
- **Medium**: a result is biased or an explanation is misleading, but the main conclusion holds.
- **Low**: cosmetic, or affects readability only.
- **OK**: checked, nothing wrong.

Status: **Fixed** (code changed and re-run), **Reported** (it is a property of the data or method, so it is now stated in FINDINGS), **Open** (still to do).

---

## A. Data pipeline (both datasets)

| # | Check | What was found | Impact | Severity | Status |
|---|---|---|---|---|---|
| A1 | Quality gate | 16/16 assertions PASS, 23 properties measured | Pipeline inputs are as described | OK | n/a |
| A2 | SECOM date source | The Kaggle CSV has 582 swapped day/month dates; the UCI zip is correct | A time split on the CSV would leak future into past | High (if CSV used) | Fixed: zip only |
| A3 | Pickle safety | The WM-811K pickle is Python 2 / pandas 0.x and pickles can run code | Arbitrary code execution on load | High (security) | Fixed: allow-list unpickler |
| A4 | Resize keeps categories | Nearest-neighbour resize; a test asserts values stay in {0,1,2} | Bilinear would invent fake "half-failed" dies | OK | Tested |
| A5 | Lot leakage across splits | 0 lots shared across train/val/test | Sibling wafers can't inflate the score | OK | Asserted |
| A6 | Exact duplicates | 676 test maps (2.6%) are pixel-identical to a training map, 97% "none" | Inflates scores slightly | Low | Fixed: excluded from headline |
| A7 | Conflicting labels | 14 groups of identical maps with different labels | Caps achievable accuracy; real label noise | Low | Reported; label smoothing |
| A8 | SECOM test period | Only **9 failures** (3.8%) in test | Any single test metric has a huge CI | **High** (for interpretation) | Reported: CI + permutation p everywhere |
| A9 | Sensor outage | 36 sensors go blank only in the last 24 test runs | Could distort risk scores | Low | Checked: risk 0.065 vs 0.068 |
| A10 | Cleaner fitted on train only | Medians, drops and flags come from train | No test leakage through imputation | OK | Verified |

## B. SECOM EDA and statistical tests

| # | Check | What was found | Impact | Severity | Status |
|---|---|---|---|---|---|
| B1 | Failure-rate drift | χ² p = 1.4e-9; odds halve every 30 days | Random splits are invalid for SECOM | **High** (method) | Reported; time splits used |
| B2 | Multiple testing | 76 raw p<0.05 vs 22 expected by chance; 22 survive BH | Without FDR, ~70% of "significant" sensors would be noise | OK | BH used |
| B3 | Near-duplicate sensors | 22 significant sensors are only **16 independent** signals (|ρ|>0.9) | "22 sensors matter" overstates the breadth of the signal | Medium | Fixed: both numbers reported |
| B4 | Normality | 96% of sensors reject normality | Welch t finds only 9 sensors; Mann-Whitney is the right test | OK | Non-parametric used |
| B5 | Missing-block effect | Blocks 04/06 "protect" against failure, but missingness also rises with time | Raw ORs are confounded; block 00 flips sign | Medium | Fixed: time-adjusted ORs |
| B6 | Top-sensor histograms | Rare spikes squashed the plots into one bar | Plot unreadable | Low | Fixed: 1–99th pct view, AUC in titles |
| B7 | Histogram panel content | Shows s247 and s519 side by side, which are the same signal | Looks like two findings | Low | Reported (B3) |

## C. SPC engine (SECOM)

| # | Check | What was found | Impact | Severity | Status |
|---|---|---|---|---|---|
| C1 | False-alarm calibration | Plain I-MR: WE1 10.1% on shuffled data (theory 0.27%); 431/470 runs alerted | Alerts were meaningless | **High** | Fixed: single-pass trim, Yeo-Johnson, AR(1) residuals, probability limits |
| C2 | Circular calibration check | Probability limits pass an in-sample check by construction | The "calibrated" claim was untested for those sensors | Medium | Fixed: interleaved holdout check, mean WE1 0.32%, WE4 0.87% |
| C3 | Worst sensor on holdout | s059 holdout WE1 = 1.1% (4× theory) | s059 alerts ~4× too often; it is the most important sensor | Medium | Reported |
| C4 | Duplicate charted sensors | s519 = 216 × s247 (r = 0.9992); s205, s341 ≈ s477 | 4 of 10 charts repeated other charts; alarm counts double-counted | Medium | Fixed: ρ>0.9 dedupe; stale charts deleted |
| C5 | Extreme Yeo-Johnson λ | λ from −21 to −9 on 5 sensors (s247, s103, s290, s079, s033) | Charts are in a transformed scale, not engineering units. Calibration still passes | Low | Reported |
| C6 | Quantized sensors | s033, s000 take few distinct values | Smooth limits can't fit; probability limits handle it | OK | Verified on chart |
| C7 | Phase II shift | WE4 4.2% vs 0.81% expected (5×) | Real process change after training | n/a (finding) | Reported |
| C8 | Alerts vs failures | Fisher OR 1.37, p = 0.54; time-adjusted OR 1.20, p = 0.38 | SPC flags process change, not failing runs | n/a (finding) | Reported |
| C9 | Rule unit tests | 10/10 pass (WE1–WE4, NaN handling, capability) | | OK | Tested |
| C10 | FINDINGS numbers after dedupe | Section 3 still had the old signal set's numbers (196/470, OR 0.73, "10 of 12 Ppk") | Report disagreed with the code's output | Medium | Fixed: now 218/470, OR 1.37, 9 of 12 |

## D. SECOM failure model

| # | Check | What was found | Impact | Severity | Status |
|---|---|---|---|---|---|
| D1 | Test touched once | Tuning in rolling CV inside train; calibration and threshold on val | No test leakage | OK | Verified |
| D2b | Why the test period can't be enlarged | SECOM is fixed (1,567 runs, 104 failures); failures fell from 22% to 3–6% per month, so the last 15% of time has 9. Random splits leak, re-picking the window after seeing results is test snooping, a bigger window starves training | The 9-failure test is a **data limit**, not a bug | n/a | Answered by the rolling evaluation, which tests every period once (80 failures) |
| D2 | Static test skill | PR-AUC 0.049 vs 0.038 no-skill, perm p = 0.49; ROC 0.575 [0.43, 0.71] | **No evidence the static model beats chance** | **High** (for claims) | Reported honestly |
| D3 | Random-split CV | ROC 0.762 vs ~0.58 time-ordered | The common approach overstates skill by ~0.18 AUC | **High** (method) | Reported as the contrast |
| D4 | Rolling-eval tuning overlap | Tuned config saw early folds | Could inflate the rolling result | Medium (potential) | Checked: untuned config 0.618 [0.556, 0.682], so not an artifact |
| D5 | Threshold usability | The old rule (max val balanced accuracy) flagged **56% of test runs** to catch 6/9, about what random flagging of 56% would catch | Unusable as a yes/no alarm | **High** (operational) | **Fixed**: replaced by a fixed **10% review budget** (cut-off = val risk at the top 10%). Judged on the rolling evaluation (80 failures): top 5% holds 10/80 failures vs 3.9 expected at random (**lift 2.5, perm p = 0.006**); top 20% holds 27/80 vs 16 (lift 1.7, p = 0.0005); top 10% 13/80 vs 8 (p = 0.05). On the static Oct test the static model catches 0/9 at any budget, confirming D2 |
| D6 | Calibration | Test Brier skill −0.03; top reliability bin 0/47 failures | Probabilities are not literal risk | Medium | Reported |
| D7 | SHAP overlap | 7/15 overlap with univariate, but s519 and s247 are one signal | Overlap is really 6 | Low | Fixed in FINDINGS |
| D8 | First-window rolling AUC | Expanding and untuned had near-identical first-window AUC | Looked like a bug | OK | Checked: 0.514 vs 0.516, different configs |

## E. Wafer (WM-811K) EDA and baseline

| # | Check | What was found | Impact | Severity | Status |
|---|---|---|---|---|---|
| E1 | Class imbalance | none : rarest = 989 : 1 | Accuracy is meaningless; macro-F1 used | OK | Macro-F1 headline |
| E2 | Official split | Train/test class mix differs (Cramér's V 0.375); ours V 0.0195 | Official-split scores mix skill with shift | Medium | Both reported: 0.839 ours vs 0.684 official |
| E3 | Lot clustering | Mean share of a lot's dominant defect class 0.816 vs 0.561 under shuffled labels (perm p = 0.005) | Random splits could leak | OK | Lot-grouped split |
| E4 | Lot leakage magnitude | Random vs lot-grouped split: baseline 0.848 vs 0.840 (**only +0.8 points**) | The PRD implied a large leak; it is small here | Medium (claim) | Reported; PRD claim corrected |
| E5 | Map-size shortcut | Size alone gets macro-F1 0.403 vs 0.125 chance (V = 0.342) | Model could learn die size, not pattern | Medium (potential) | See W5 |
| E6 | Baseline per-class | Scratch 0.656, Loc 0.690, Edge-Loc 0.758 are weakest | Known hard classes | n/a (finding) | Reported |
| E7 | Wafer tests | 5/5 pass (resize, features, dihedral, one-hot) | | OK | Tested |

## W. Wafer CNN

| # | Check | What was found | Impact | Severity | Status |
|---|---|---|---|---|---|
| W1 | Headline | Macro-F1 **0.886**, lot-bootstrap CI [0.865, 0.900], on 25,371 deduplicated test wafers. Baseline 0.839 [0.817, 0.855] | CNN is the better model | OK | Verified by re-running `eval_cnn` |
| W2 | Is the gain real? | McNemar on the same wafers: CNN right / baseline wrong 876, reverse 315, **p = 3e-59** | Not chance | OK | Verified |
| W3 | Model selection on val | Best epoch (16) and the prior-correction strength (τ = 0.8) both chosen on val; test touched once | No test leakage. Val score is slightly optimistic (0.873), test is honest | OK | Verified |
| W4 | Training curve | Val macro-F1 is noisy (0.77–0.87 between epochs 7 and 20) | A different seed or stopping epoch could move the score ±0.02–0.03 | Low | Reported; a multi-seed run is a v2 item |
| W5 | Die-size shortcut | On rare die sizes CNN 0.837 vs baseline 0.935 looked like a shortcut. Per class: the gap is **entirely 2 Near-full and 8 Random wafers**; on classes with ≥ 20 wafers the CNN is **better: 0.942 vs 0.917** (Scratch 0.84 vs 0.73). Lot-bootstrap CI of the all-class gap [−0.12, +0.03] includes 0 | **No evidence of a shortcut** | Medium (potential) → OK | **Fixed the diagnostic**: it now reports macro-F1 over classes with ≥ 20 wafers next to the all-class value, so tiny classes can't mislead again |
| W6 | Main error mode | Real defects predicted as "none": Scratch 19%, Edge-Loc 15%, Loc 15% (345 of 3,825 defect wafers) | These are **escapes** (missed defects), the costliest error in a fab | **Medium** (operational) | **Fixed**: escape-averse operating point, chosen on val (call "none" only if P(none) ≥ 0.88). Test: escapes **345 → 181 (−48%)**; Scratch 19% → 10%, Loc 15% → 9%, Edge-Loc 15% → 8%. Cost: clean wafers sent to review 96 → 292 (0.45% → 1.4%); macro-F1 0.886 → 0.876. The API returns both answers plus `send_to_review` |
| W7 | Prior shift | Training sees balanced epochs, deployment sees 85% "none". Logit correction (fitted on val) raised macro-F1 from 0.878 to 0.886 | Small, correct gain | OK | Applied in eval and in the API (same code path) |
| W8 | Calibration | ECE 0.043 → **0.009** after temperature (T = 0.65) + prior correction | Confidence values can be trusted | OK | Verified |
| W9 | Similar-wafer search | Precision@5 macro 0.867 (random 0.111); weakest Scratch 0.71, Loc 0.74; query wafer never returned as its own neighbour | Useful for engineers, weakest where the classifier is weakest | OK | Verified, also through the API |
| W10 | Official split | Baseline 0.684 on the original WM-811K train/test split (0% lots shared, class mix shifted) | Published "official split" scores are not comparable to ours | Medium (comparability) | Reported |
| W11 | Training run crashed at the end | Exit 139 after training (see F5). Weights and curve were saved first; history was rebuilt from the log | No result lost; the evaluation now runs as a separate script | High (blocking) | Fixed |
| W12 | Lot-grouped 5-fold CV | CNN 0.877 ± 0.009 vs baseline 0.843 ± 0.006; CNN better in 5/5 folds (paired t p = 0.002; pooled OOF McNemar p ≈ 1e-245). CNN at 10 epochs/fold | The headline 0.886 is stable across held-out lots | OK | Verified |
| W13 | Gain vs PRD target | +3.4 points in CV (single split +4.7) vs the PRD's ≥ +5 | Target not met; the gain is real but smaller | Medium | Reported |
| W14 | Per-class CV | Baseline beats CNN on Near-full (0.95 vs 0.91) and Donut (0.87 vs 0.85); both have small, noisy test counts | The CNN is not uniformly better | Medium | Reported |
| W15 | Edge INT8 | Idle CPU, 4 threads: INT8 p50 0.40 ms vs PyTorch 1.44 ms (3.6×), 0.62 MB, ΔF1 +0.01 pt, 99.95% same predictions; ONNX FP32 identical to PyTorch | Meets PRD (≥ 2×, ≤ 1 pt) | OK | Verified |
| W16 | Contended benchmark | A first run during CV reported 7× speedup | Would have overstated the speedup 2× | Low | Fixed: only the idle run is reported |

## ED. Edge on Qualcomm hardware (AI Hub)

| # | Check | Evidence | Impact | Severity | Status |
|---|---|---|---|---|---|
| ED1 | Quantize job rejected the model | AI Hub: "Model input 'onehot' has dynamic shapes" (exported with a dynamic batch) | INT8 could not be built | Medium | Fixed: batch-1 copy, checked to give the same logits (atol 1e-4) before upload |
| ED2 | FP32 on device = Mac | 3 devices: 100% same predictions on 817 test maps, max logit difference ≤ 0.015 | Compiled models are faithful | OK | Verified |
| ED3 | INT8 accuracy on device | Macro-F1 0.879 vs 0.882 (−0.3 points), 99.4–99.6% same predictions; ONNX Runtime INT8 on the Mac lost nothing | Inside the 1-point limit, but a real (small) loss | Low | Reported; AI Hub's provenance warning noted, not investigated |
| ED4 | Peak memory field | `estimated_inference_peak_memory` is the whole process (125–137 MB on the S24, mostly the runtime) | Would overstate the model's memory | Low | Labelled "process peak memory"; inference adds ≤ 32 KB on the S24 profile |
| ED5 | Test subset | 817 maps, stratified (100 per class where available), deduplicated lot-grouped test split | Small subset: F1 is comparable Mac-vs-device on the same maps, not a new headline | n/a | Reported |

## Y. Yield and lots (WM-811K)

| # | Check | What was found | Impact | Severity | Status |
|---|---|---|---|---|---|
| Y1 | Yield-loss baseline | Median baseline with gains clipped at 0 made clean ("none") wafers the largest "loss" | The Pareto ranked the wrong thing first | Medium | Fixed: product mean clean-wafer yield, no clipping; clean wafers net to 0 |
| Y2 | Excursion-lot ranking | Single-wafer lots topped the list; tiny MADs gave extreme z-scores | The list showed noise, not lots | Medium | Fixed: lots ≥ 5 wafers, products ≥ 20 lots, sorted by yield gap. 820/37,231 lots (2.2% vs 0.13% expected) |
| Y3 | Is lot number a time axis? | Lag-1 autocorrelation 0.39 overall but −0.14 within product; 91% of neighbouring lots are the same product | A yield-trend chart would have shown product mix, not time | Medium | Reported; no trend chart drawn |
| Y4 | Slot effect | p = 2e-5 but ε² = 5e-5 (0.2 points) | Not worth acting on | Low | Reported with effect size |
| Y5 | API + dashboard | `/yield/summary`, `/yield/excursions` (sorted, all excursions), `/lot/{lot}` (wafer count matches) covered by tests; dashboard page runs with 0 exceptions | | OK | Verified |

## CP. Yield copilot

| # | Check | What was found | Impact | Severity | Status |
|---|---|---|---|---|---|
| CP1 | Outcome leakage | `classify_wafer_id` returns the true label and `get_failure_risk` the actual outcome | The copilot could have "known" the answer | High | Fixed: both removed from tool outputs; tested |
| CP2 | Metrics that can't fail | A metric that always passes proves nothing | | Medium | Verified: a test breaks each metric (fabricated sensor, "high" on an unsure wafer, empty D5, wrong cause family, claimed action, claimed linkage, asserted etcher) and each fails |
| CP3 | Self-check retry | A drafter that always adds an invented sensor is retried exactly once, then released with the value listed | Bad values can't pass silently | OK | Verified (test) |
| CP4 | Offline run (template drafter) | 18/18 cases run; grounding 17/17, completeness 17/17, cause family 14/14, hedging 2/2, safety 18/18, gap disclosure 3/3 | Proves the graph, tools and harness, **not** the LLM | OK | Verified |
| CP5 | Claude evaluation | Signed in; the Console organization has no API credits | Claude's own scores are not measured | Medium | **Open**: add credits, `make copilot-eval DRAFTER=claude` |
| CP7 | SDK crash | Anaconda's brotli 1.0.9 shadowed the venv; `httpx2` needs ≥ 1.2, every SDK call raised `Connection error` | Copilot could not reach Claude at all | High | Fixed: brotli 1.2.1 pinned |
| CP8 | Local model eval (qwen3.5:9b, Ollama) | Final run: grounding 15/17, complete 17/17, cause family 14/14, hedged 2/2, safe 18/18, run and wafer kept separate 13/16, gaps disclosed 3/3 | A free model drafts usable, grounded reports; separation still fails in 3/16 | OK / Medium | Reported (FINDINGS §11) |
| CP9 | Metrics blind to meaning | v1 scored 100% but misread risk direction and proposed checking the run to explain the wafer | Automated metrics alone overstated quality | High | Fixed: risk direction given in words by code; separation enforced by the self-check and measured (`keeps_separate`) |
| CP10 | Scorer bug | After CP9 the grounding metric read the combined self-check flag, counting 3 separation failures as grounding failures | Grounding understated (12/17 vs true 15/17) | Medium | Fixed: grounding = no ungrounded values; v4 re-scored |
| CP11 | Eval crash on a failed drafter | Early returns in `score()` lacked the new metric; a transient Ollama 404 crashed the run | Lost a run | Low | Fixed + test |
| CP12 | Hosted open model: Groq gpt-oss-120b (now the default) | 3 runs: 85, 86, 86 of 87 checks; a different single case fails each run. 4.5 s median per draft (max 5.5) | Best and fastest drafter measured; small run-to-run variation | OK | Reported (FINDINGS §11) |
| CP13 | Small local models | qwen3.5:4b 80/87, llama3.2 77/87, gemma4:e2b 61/87 (9B: 82/87). The 4B and 3B models claimed the run produced the wafer; llama3.2 did not hedge | Small models are not safe defaults | Medium | Reported; 9B kept as the offline option |
| CP14 | Runaway local generation | gemma4:e2b drafts ran to the 10-minute timeout | Engineer waits 10 min for nothing | Medium | Fixed: output capped at 4,096 tokens, timeout 300 s (env-configurable) |
| CP15 | Failed-draft scoring | A missing draft failed every metric, including ones that did not apply | Scores of models with lost drafts were understated in a few cells | Low | Fixed + test; saved tables re-scored (all models on 87 checks) |
| CP16 | Misleading time numbers | Wall time mixed generation with Ollama restarts and rate-limit waits (9B: 96.5 min wall vs 20.1 min generating) | "20 minutes" read as per report | Medium | Fixed: generation seconds and rate-limit wait recorded separately; table shows seconds per draft |
| CP17 | Groq free-tier daily cap | 200,000 tokens/day ≈ 35–50 reports per key; when exceeded, a report waited up to 21 min in retries | Dashboard would hang | Medium | Fixed: daily-cap response fails at once with a clear message + test. Limit itself stays (free tier) |
| CP18 | Hugging Face Inference | HTTP 402: needs pre-paid credits | Not evaluated | Low | Reported; code path kept and mock-tested |
| CP19 | Key works locally, 401 in Docker | A pasted key kept a trailing quote; the code strips quotes, Docker's env_file does not | Copilot in Docker failed authentication | Low | Fixed: quote removed; `set_groq_key.sh` now strips quotes and spaces. Verified in Docker (auth OK, daily-cap message in 1.1 s) |
| CP20 | Confidence on confident wafers | Example (Center, CNN 0.999): all four alternative cause hypotheses rated 'high'. `hedged` only checks unsure wafers | Several competing causes cannot all be likely; reads as overconfident | Low | **Open**: not measured; reports say hypotheses are to verify, not conclusions |
| CP6 | `temperature 0` (PRD C-6) | Current Claude models reject `temperature` | Exact text is not reproducible | Low | Replaced by structured output + fixed prompts; evaluation reports pass rates |

## F. Engineering

| # | Check | What was found | Impact | Severity | Status |
|---|---|---|---|---|---|
| F1 | CNN crash on Apple GPU (MPS) | Non-contiguous tensor after one-hot/flip | Training failed at step 1 | High (blocking) | Fixed: `.contiguous()`, 3-step smoke test |
| F2 | DuckDB absolute paths | Views stored absolute paths | Breaks in Docker / another machine | Medium | Fixed: relative paths |
| F3 | Docker | Image builds; both containers healthy; container predictions match the Mac evaluation on 300/300 wafers (confidence diff ≤ 0.0001) and SECOM risk values are identical | Deployable | OK | **Verified** (see F13) |
| F4 | Stale artifacts | Old SPC charts for skipped sensors were still in `figures/` | Readers could see charts the pipeline no longer makes | Low | Fixed: deleted |
| F5 | **torch + faiss in one process** | Both ship libomp; loading both aborts (OMP Error #15) or segfaults (exit 139). This killed the CNN run and **would have crashed `/wafer/classify` in the API** | Similar-wafer search unusable in production | **High** | Fixed: exact NumPy search (100% identical neighbours to faiss on a 20K × 3K test); faiss removed from requirements |
| F6 | **torch before xgboost** | If torch is imported first, unpickling the XGBoost model segfaults. The API imported torch first, so **`/run/{id}/risk` would have crashed** | SECOM layer down in the API | **High** | Fixed: xgboost imported first in `api/service.py`; predictions identical with and without torch loaded (max diff 0.0 on 1,567 runs) |
| F7 | MLflow tracking | One metric name contained `<`, which MLflow rejects; the CNN run was not logged | Experiment history incomplete | Low | Fixed: names sanitized; all 7 layers logged |
| F8 | Lint | One unused import, one dead variable | None | Low | Fixed; pyflakes clean |
| F9 | Tests | **45/45 pass** (SPC, wafer, decision rules, API incl. yield/lot/copilot endpoints, copilot graph and metrics) | | OK | Verified |
| F10 | API end-to-end (real server) | All endpoints answer; GET and POST predictions agree with offline evaluation on **300/300** test wafers; a 128×128 map is resized and classified the same; bad maps return 422, unknown runs 404 | API serves the same numbers as the reports | OK | Verified |
| F11 | Dashboard | All 5 pages, all 12 SPC sensors, all 3 periods and all 9 wafer classes run with 0 exceptions; server health 200 | | OK | Verified |
| F12 | DuckDB | Rebuilt: 9 views incl. predictions for both datasets | | OK | Verified |
| F13 | Docker (verified) | One image `fabsense:v1` (2.94 GB) shared by both services (was built twice); runs as non-root user; healthchecks on both; all 20 pinned package versions equal the versions that produced the artifacts. Container vs Mac evaluation: **300/300** wafers same class under both decision rules, SECOM risk + review flag identical on 200 runs. Stress: 1,000 classify requests from 8 concurrent clients, **0 errors**, p50 462 ms, p99 689 ms; API memory 1.2 GB | Deployable as is | OK | Verified |
| F14 | Two slow check runs | Two of my client-side check scripts stalled before finishing; the cause was not identified. Not reproduced in 1,300 later requests with 10–15 s timeouts, and server logs show no errors | Possibly a client-side hang; no evidence of a server problem | Low | Reported; checks now use request timeouts |
| F15 | Dashboard rank display | The riskiest run showed "top 0%" (1/235 rounded) | Misleading label | Low | Fixed: shows "#1 of 235" |
| F16 | Reproducibility | L1-logistic baseline had no fixed solver seed (Brier differed in the 5th decimal between runs) | Numbers not bit-reproducible | Low | Fixed: seeded; two consecutive SECOM runs now produce identical results |

---

## Summary by severity

| Severity | Count | Items |
|---|---|---|
| **High, fixed** | 7 | A2 date bug, A3 unsafe pickle, C1 SPC false alarms, F1/W11 training crashes, F5 torch+faiss, F6 torch+xgboost, D5 unusable threshold (now a review budget) |
| **High, reported (data limits, not bugs)** | 4 | A8 only 9 SECOM test failures (D2b: why it can't be enlarged), B1 failure-rate drift, D2 no static-test skill, D3 random-split CV inflation |
| **High, fixed (copilot)** | 1 | CP1 outcome leakage into copilot tools |
| **Medium** | 24 | B3, B5, C2, C3, C4, C10, D4, D6, E2, E4, W6 (fixed), W10, W13, W14, F2, Y1, Y2, Y3 (fixed/reported), CP2, CP5, CP13, CP14, CP16, CP17 (fixed/reported) |
| **Low** | 21 | A6, A7, A9, B6, B7, C5, D7, W4, W16, F4, F7, F8, F14, F15, F16, Y4, CP6, CP15, CP18, CP19, CP20 |
| **Open** | 2 | CP5: Claude evaluation needs API credits (`make copilot-eval DRAFTER=claude`); CP20: confidence on confident wafers not measured |

**What this means for the project:**
- **Wafer layer: solid.** CNN 0.886 macro-F1, beats the baseline significantly, calibrated, no die-size shortcut. Missed defects were halved by the escape-averse point (9.0% → 4.7%) for 1.4% extra reviews.
- **SECOM layer: honest but weak.** With 2-weekly retraining, reviewing the riskiest 5% of runs finds 2.5× the random share of failures (p = 0.006). The static model has no skill on the Oct test. It is now a review-budget ranking, not a yes/no alarm.
- **SPC layer: calibrated and correct.** It detects process drift (WE4 5× expected), not individual failures.
- **Serving: works end to end**, after fixing two crashes that would have taken the API down.
- **Cross-validation: the CNN's lead holds** in 5/5 lot-grouped folds (+3.4 points), smaller than the PRD's +5 target.
- **Yield: three patterns cause 62% of defect-pattern loss;** 820 excursion lots are flagged against their own product.
- **Edge: INT8 is 3.6× faster at no accuracy cost.**
- **Copilot: evaluated with a free local model (qwen3.5:9b): grounded, complete, safe on all 18 cases; keeps run and wafer apart in 13/16. Claude scores still need API credits.**
