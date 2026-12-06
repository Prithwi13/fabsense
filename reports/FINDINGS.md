# FabSense v1: findings, with the reasoning behind every step

Every number here was produced by a script in this repo. The source file is given for each section, so any claim can be checked by re-running it. Nothing is estimated by hand.

---

## 1. Data pipeline (`pipeline/`, report: `reports/data_quality.md`)

| Step | What was done | Why |
|---|---|---|
| SECOM ingest | Read from the **UCI zip**. Parsed dates as day-first. Sorted by time. Added `run_id`. | The Kaggle CSV has 582 swapped dates (verified earlier). The zip is the source of truth for time. |
| WM-811K ingest | Loaded the 2.1 GB Python 2 pickle with an **allow-list unpickler** (only the pandas/numpy classes an opcode scan found). | Modern pandas can't read it, and unpickling unknown files can execute code. |
| Resize | 172,950 labeled maps → 64×64 with **nearest-neighbour**. | Values 0/1/2 are categories. A test confirms no new values appear. |
| Splits | SECOM: **time-ordered** 70/15/15. WM: **lot-grouped stratified** 70/15/15. | No peeking at the future, and no sibling wafers across splits. |
| Dedupe | Flagged val/test maps that are **pixel-identical** to a training map. | Grading on memorized maps inflates scores. |
| Quality gate | **16 PASS / 0 FAIL** assertions, plus 23 measured properties. The pipeline stops on any FAIL. | Errors get caught instead of being silently propagated. |

**What the checks found (and how the design responds):**
- **SECOM test period has only 9 failures (3.8%)**, against 7.1% in train. → Every SECOM test metric gets a bootstrap CI and a permutation p-value.
- **6 sensors are constant in train but vary later.** → Dropped, because the cleaner is fitted on train only.
- **A 36-sensor block goes blank only in the last 24 test runs (15–17 Oct)**, never in train. → A data outage. Checked later: model risk for these runs is no different (0.065 vs 0.068).
- **676 of 26,047 test maps (2.6%) are exact copies of a training map**, 97% of them "none". → Excluded from the headline metric.
- **14 groups of identical maps carry different labels** (mostly "Edge-Loc vs none"). → Real label noise. The CNN uses label smoothing.
- The lot-grouped split is verified: **0 lots appear in two splits**, and every class is present in every split.

SECOM cleaning (fitted on train): 590 sensors → **444 kept** (24 dropped for more than 50% missing, 122 dropped as constant), plus **9 "block missing" flags**.

---

## 2. SECOM EDA and statistical tests (`eda/secom_eda.py`, `reports/tables/secom_eda.json`)

All tests that inform model design use the **training period only**. Drift tests compare periods deliberately.

| Question | Test | Result | Consequence |
|---|---|---|---|
| Does the failure rate change over time? | χ² (month × fail) and a logistic trend | χ²=44.1, **p=1.4e-9**. Odds of failure **halve every 30 days** (OR 0.52, p=2e-6). Monthly rates: 22% → 9% → 3% → 6%. | Random splits are invalid. Use time-ordered evaluation. |
| Are sensors normally distributed? | D'Agostino K² | **96% reject normality**. 65% have abs(skew) > 1. | Non-parametric tests. SPC needs transforms. |
| Which sensors differ between pass and fail? | Mann-Whitney U per sensor, Benjamini-Hochberg FDR | 76 have raw p<0.05, against **22 expected by chance**. **22 survive FDR q<0.05.** Welch's t-test finds only 9. | Real but sparse signal. The t-test misses it because the data isn't normal. |
| Strongest sensor | | **s059**: AUC 0.756 (q<1e-4) | Becomes the SPC chart and SHAP lead |
| Does a "sensor block missing" predict failure? | Fisher exact + BH | Blocks 04 and 06 significant (q≤0.004) | **But they're confounded by time, so see below** |
| …adjusted for time | Logistic regression with a days covariate | Block 04: OR 0.38 → **0.56 (p=0.04)**. Block 06: 0.35 → **0.43 (p=0.01)**. Block 00: OR 2.02 → **0.51** (the sign flips). | Kept as features. **No causal claim.** This is a Simpson's-paradox lesson. |
| How redundant are sensors? | Pairwise abs(r) | **266 pairs** above 0.95, 646 above 0.80 | Explanations should group look-alike sensors |
| Are readings independent in time? | Lag-1 autocorrelation | Median 0.06, but **15.5% of sensors > 0.2** | Plain I-MR charts would be mis-calibrated for these sensors |
| Do the sensors drift between train and test? | Two-sample KS + BH | **83% of sensors (366/440) shifted** | This explains why a static model fails (§4) |

---

## 3. SPC engine (`spc/`, `reports/tables/spc_summary.json`, charts `reports/figures/spc_*.png`)

**Setup:** 10 signals most associated with failure in train (Mann-Whitney), **deduplicated** (a sensor is skipped if |Spearman ρ| > 0.9 with one already chosen: s519 = 216 × s247, r = 0.9992; s205, s341 ≈ s477; s385 ≈ s247), plus 2 control signals with no association. Final top signals: s059, s247, s477, s103, s290, s028, s079, s000, s510, s033. Controls: s361, s225. Phase I = train (limits), Phase II = val + test (monitoring). Rules WE1–WE4 have 10 unit tests.

**The calibration journey (each step was measured, not assumed):**

| Version | WE1 false-alarm rate on shuffled Phase I data (theory 0.27%) | Runs with an alert in Phase II |
|---|---|---|
| Plain I-MR, trimming repeated until stable | **10.1%** (37× too high) | 431 / 470 |
| + Yeo-Johnson transform, single-pass trimming | 2.5% | 448 / 470 |
| + AR(1) residual charts for autocorrelated sensors | 1.2% | 232 / 470 |
| **+ probability limits where still mis-calibrated** (old signal set) | 0.24%, and WE4 0.82% (theory 0.79%) | 196 / 470 |
| **Final: deduplicated signals, same chart logic** | **0.21%** in-sample; **0.32% on an independent holdout** (fit on even Phase I runs, test on shuffled odd runs); WE4 0.87% (theory 0.79%) | **218 / 470** |

Why the holdout check: probability limits are the Phase I percentiles, so checking them on the same Phase I data is circular (they pass by construction). The holdout check fits limits on half of Phase I and measures false alarms on the other half. Mean WE1 0.32% is close to theory. **Worst single sensor: s059 at 1.1% (4× theory)**, because its heavy tail is hard to estimate from 540 points.

Why each fix: the repeated trimming had removed up to 45% of Phase I points on skewed sensors, which made sigma too small. Skew of 15–18 breaks the normality assumption. Autocorrelation of 0.2–0.47 makes the moving-range sigma too small. Point masses (one value repeated) can't be fixed by any smooth transform, so those sensors use limits at the exact Phase I percentiles.

**Results:**
- Phase II alarm rate **WE4 = 4.2%, about 5× the calibrated expectation (0.81%)**; WE3 1.2% vs 0.44%; WE1 0.38% vs 0.21%. **The process really shifted after the training period**, which matches the KS drift result.
- **Alerts do not single out failing runs.** Phase II fail rate 6.4% with an alert vs 4.8% without: Fisher OR 1.37, **p=0.54**. Over all periods, adjusted for time, OR 1.20, **p=0.38**.
- **Interpretation:** SPC detects *process change*, not *which run will fail*. That is why FabSense needs both layers.
- Capability uses **proxy specs** (Phase I 0.135/99.865 percentiles), because SECOM has no engineering specs. Phase II Ppk < 1 on **9 of 12** sensors (all except s059, s103 and s510) means they widened or moved relative to their baseline.

---

## 4. SECOM failure model (`models/secom_xgb/train.py`, `reports/tables/secom_model_results.json`)

**Protocol:** tuning by rolling-origin CV *inside train* (32 XGBoost configurations, feature selection recomputed in each fold). Fit on train, Platt-calibrate and choose the threshold on val (17 failures, too few for isotonic calibration), and touch test **once**.

| Evaluation | PR-AUC (no-skill) | ROC-AUC | Better than chance? |
|---|---|---|---|
| Random 5-fold CV on all data (the common, leaky approach) | 0.213 (0.066) | **0.762** | Optimistic |
| **Static test, Oct 5–17, XGBoost** | 0.049 (0.038) | 0.575, CI [0.43, 0.71] | **No** (perm p=0.49 / 0.22) |
| Static test, L1-logistic baseline | 0.083 (0.038) | 0.593, CI [0.40, 0.79] | **No** (perm p=0.15 / 0.17) |
| **Rolling, expanding window** (retrain every 2 weeks; 1,397 runs, 80 failures) | 0.106 (0.057) | **0.591, CI [0.527, 0.653]** | **Yes, the CI excludes 0.5** |
| Rolling, expanding, **fixed untuned config** (rules out tuning leakage, since the tuned config saw early folds) | 0.117 (0.057) | **0.618, CI [0.556, 0.682]** | **Yes**, so the rolling result is not a tuning artifact |
| Rolling, sliding 28-day window | 0.087 | 0.536, CI [0.47, 0.61] | No |
| Trained once on the first 3 weeks | 0.069 | 0.539, CI [0.47, 0.61] | No |

**Conclusions:**
1. Random-split CV overstates performance a lot (0.76 vs about 0.58). **Most published SECOM results use random splits.**
2. Failures are **weakly but really predictable** only when the model is retrained with all past data. Expanding beats sliding, so the bottleneck is **too few failures**, more than drift speed.
3. Calibrated probabilities carry no skill beyond the base rate on test (Brier skill −0.03). The risk score is useful for **ranking**, not as a literal probability.
4. **Decision rule: a review budget, not a threshold.** The first rule (maximize val balanced accuracy) flagged **56% of test runs** to catch 6 of 9 failures, which is what random flagging of 56% would do. It was replaced by a **fixed 10% review budget**: engineers review the riskiest 10% of runs. 10% is a capacity choice made in advance, not tuned. Because the static test has only 9 failures, the budget was judged on the **rolling evaluation (80 failures)**, with a permutation test that shuffles risk scores within each 2-week window:

   | Review budget | Failures caught (expanding retrain) | Random review would catch | Lift | p |
   |---|---|---|---|---|
   | top 5% | 10 / 80 | 3.9 | **2.5×** | **0.006** |
   | top 10% | 13 / 80 | 8.0 | 1.6× | 0.05 |
   | top 20% | 27 / 80 | 16.1 | 1.7× | **0.0005** |

   The fixed untuned config is significant at every budget (lift 2.8× / 1.7× / 1.6×). Trained once on the first 3 weeks, it isn't (p ≥ 0.06). The static model behind the API catches **0/9** test failures at any budget. **Conclusion:** the score is a useful review queue *only if the model is retrained regularly*, and even then it finds about 1 in 3 failures at a 20% budget.

   *Why the test period can't simply be made bigger:* SECOM is a fixed dataset (1,567 runs, 104 failures), and failures fell from 22% to 3–6% per month, so the last 15% of time has only 9. A random split leaks future data, re-picking the test window after seeing results is test snooping, and a longer window starves training. The rolling evaluation is the honest way to use every period as test data exactly once.
5. **SHAP drivers:** s059 dominates (mean abs(SHAP) 0.66, nearly 3× the next sensor). 7 of the top 15 SHAP sensors also appear in the top 15 univariate tests (s000, s021, s033, s059, s247, s477, s519). Two independent methods agree, with one caveat: s519 and s247 are the same signal (r = 0.9992), so XGBoost splits credit between them and the overlap is really 6 distinct signals.

---

## 5. Wafer-map EDA (`eda/wm_eda.py`, `reports/tables/wm_eda.json`)

| Question | Test | Result | Consequence |
|---|---|---|---|
| How imbalanced? | Counts | "none" : rarest (Near-full) = **989 : 1** | Accuracy is meaningless (95% by saying "none"). Headline = **macro-F1** |
| Do defects cluster by lot? | Permutation test on each lot's dominant-class share | 0.816 observed vs 0.561 under shuffling, **p = 0.005** | Split by lot, so sibling wafers never sit on both sides |
| Is the official train/test split fair? | χ² / Cramér's V of class × split | Official **V = 0.375** (very different class mix); ours **V = 0.0195** | Official-split scores mix model skill with distribution shift |
| Could a model cheat with die size? | Cramér's V, defect class × map shape | **V = 0.342**; size alone gets macro-F1 0.403 (chance 0.125) | Checked on the CNN below (no shortcut found) |

## 6. Wafer defect models (`models/wafer_cnn/`)

**Protocol:** lot-grouped split (0 lots shared), and test maps that are pixel-identical to a training map are excluded from the headline (676 maps). Model selection and post-hoc steps on val only. CIs come from a **lot-level bootstrap**, because wafers in a lot are not independent.

| Model | Macro-F1 (9 classes) | 95% CI | Macro-F1 (8 defects) |
|---|---|---|---|
| Hand-crafted features (rings, sectors, Radon, blob shape; 63) + XGBoost | 0.839 | [0.817, 0.855] | 0.822 |
| **CNN** (4 conv blocks, 584K params, dihedral augmentation, balanced epochs) | **0.886** | **[0.865, 0.900]** | **0.873** |
| Baseline on the *official* WM-811K split | 0.684 | | 0.648 |

**Per-class F1 (CNN):** none 0.990 · Edge-Ring 0.977 · Center 0.923 · Near-full 0.898 · Random 0.893 · Donut 0.880 · Edge-Loc 0.843 · Loc 0.805 · **Scratch 0.766** (weakest).

**What was verified, and why it matters:**
1. **The CNN really is better.** McNemar on the same wafers: 876 wafers only the CNN gets right vs 315 only the baseline gets right, p = 3e-59.
2. **Imbalance fix, done the principled way.** Training used balanced epochs (85% "none" in reality, ~25% in training). That shifts the model's priors, so on val we fitted a logit correction `z + τ·log(π_real/π_train)` with τ = 0.8. Macro-F1 went 0.878 → 0.886.
3. **Calibrated.** Temperature T = 0.65, then prior correction: expected calibration error **0.043 → 0.009**. A "95% confident" prediction is right about 95% of the time.
4. **No die-size shortcut.** On wafers with rare die sizes the CNN first looked much worse (0.837 vs 0.935). Per class, the whole gap came from **2 Near-full and 8 Random wafers**. Over classes with ≥ 20 wafers the CNN is **better (0.942 vs 0.917)**. The diagnostic now reports both numbers, so tiny classes can't mislead again.
5. **Main weakness = escapes, now halved.** Most errors were real defects called "none" (Scratch 19%, Edge-Loc 15%, Loc 15%). These are faint, small patterns, and in a fab a missed defect costs more than a re-inspection. Fix: an **escape-averse operating point**, chosen on val (fewest escapes while val macro-F1 stays within 0.01). The rule is to call "none" only if P(none) ≥ 0.88, otherwise the most likely defect. On test:

   | | Default (argmax) | Escape-averse |
   |---|---|---|
   | Defect wafers missed | 345 / 3,825 (9.0%) | **181 (4.7%)** |
   | Scratch / Loc / Edge-Loc missed | 19% / 15% / 15% | **10% / 9% / 8%** |
   | Clean wafers sent to review | 96 / 21,546 (0.45%) | 292 (1.4%) |
   | Macro-F1 | 0.886 | 0.876 [0.852, 0.891] |

   The full trade-off curve is in `figures/wm_cnn_operating_points.png`. The API returns both answers plus `send_to_review`, so the fab can choose.
6. **Lot leakage was smaller than the PRD assumed.** Baseline on a random split 0.848 vs lot-grouped 0.840 (+0.8 points), although 97% of random-split test lots were also in train. The honest split stays, but the "big leak" claim was corrected.
7. **The official split is much harder** (0.684): the class mix differs strongly between its train and test, and it has fewer training maps. Published official-split numbers are not comparable to ours.
8. **Similar-wafer search.** Cosine nearest neighbours on the CNN's 128-d embedding: **precision@5 = 0.867** (macro over classes; random 0.111). Weakest for Scratch (0.71) and Loc (0.74), the same classes the classifier finds hard.

## 7. Serving and verification

- `make db`: DuckDB views over every table, including predictions for both datasets.
- **API (FastAPI)** and **dashboard (Streamlit)** were run for real: API predictions match the offline evaluation on 300/300 test wafers; all dashboard pages run without errors.
- **Two crashes found and fixed during verification** (see `VERIFICATION.md` F5, F6). On macOS, torch ships its own OpenMP runtime: loading faiss next to it, or unpickling XGBoost after it, segfaults. The similarity search now uses exact NumPy k-NN (identical results), and the service imports XGBoost before torch.
- **45/45 tests pass** (SPC, wafer, decision rules, API incl. yield/lot/copilot endpoints, copilot metrics). Every layer is logged to MLflow (`mlflow ui --backend-store-uri sqlite:///mlflow.db`).
- **"SPC alerts: 0 on every run" was a display problem, not a bug.** 99 of 235 test runs (42%) have at least one Phase II alert, but the Run-risk page opened on the riskiest runs, and risk and alerts are unrelated (Spearman −0.06, p = 0.19), so those often have none. The page now filters by "runs with SPC alerts", shows the alert count in every run label, and states the 42% context; the SPC page pivots alerts by sensor and rule.
- The full audit, with impact and severity for every check, is in **`reports/VERIFICATION.md`**.

## 8. Yield and lots (`eda/yield_analysis.py`, `reports/tables/yield_summary.json`)

This is the yield engineer's starting view: where are dies lost, and which lots are abnormal.

- **Die yield** of a wafer = 1 − failed dies / dies on the wafer, read from the map itself, so it exists for all **811,457** wafers (46,293 lots). Median die yield **92.9%**, mean 90.3%; 339 wafers have every die failed.
- **Product matters more than anything else.** The only product key in WM-811K is the die count per wafer (1,266 "products"). Among the 111 products with ≥ 1,000 wafers, median yield ranges from **17.6% to 99.1%**. So every comparison below is made against the wafer's own product.
- **Yield-loss Pareto** (labeled wafers; dies lost vs the product's mean clean-wafer yield):

  | Pattern | Wafers | Median yield | Share of defect-pattern loss | Cumulative |
  |---|---|---|---|---|
  | Edge-Loc | 5,189 | 84.4% | 24% | 24% |
  | Center | 4,294 | 75.0% | 22% | 46% |
  | Edge-Ring | 9,680 | 86.0% | 16% | 62% |
  | Random | 866 | 52.3% | 14% | 76% |
  | Loc | 3,593 | 85.8% | 10% | 86% |
  | Donut | 555 | 74.2% | 7% | 93% |
  | Near-full | 149 | 12.2% | 5% | 98% |
  | Scratch | 1,193 | 90.8% | 2% | 100% |

  **Three patterns (Edge-Loc, Center, Edge-Ring) cause 62% of the defect-pattern yield loss**: that is where a yield team would start. Random and Near-full are rare but very costly per wafer. Scratch is common but cheap. Yield differs by pattern (Kruskal-Wallis H = 19,427, p < 1e-300).
  *Baseline choice, tested:* the first version used the product's *median* yield and clipped gains at 0, which made clean wafers look like the largest loss. The mean baseline without clipping nets clean wafers to 0 by construction, so each pattern's total is its true excess loss.
- **Excursion lots:** lot mean yield more than 3 robust SDs below its product's median (lots ≥ 5 wafers, products ≥ 20 lots). **820 of 37,231 lots (2.2%)** vs 0.13% expected if yields were normal, so lot-level excursions are real and frequent. 341 of them contain a labeled defect, most often Edge-Loc (95), Loc (58), Center (48) and Random (47). The dashboard ("Yield & lots") lists them by yield gap and drills into each lot's wafers and maps.
- **No yield-over-time chart, on purpose.** Neighbouring lot numbers look alike (lag-1 autocorrelation 0.39 vs 0.01 max when shuffled), but 91% of neighbouring lots are the same product; within product the autocorrelation is −0.14. Lot numbers are not shown to be a time axis.
- **Slot effect:** wafers in slots 1 and 25 yield slightly less (92.7% vs 92.9%), p = 2e-5, but the effect size is ε² = 5e-5. Statistically significant, practically negligible.
- **Caveat:** WM-811K has no tester, prober or step data, so a low-yield lot can't be tied to a machine here. The copilot (§11) says so in every report.

## 9. Cross-validation of the wafer models (`models/wafer_cnn/cv.py`, `reports/tables/wm_cv_results.json`)

The headline (§6) is one lot-grouped split. To see how much the score moves when *other* lots are held out, both models were re-trained and tested on **5 lot-grouped folds** (StratifiedGroupKFold by lot; every wafer tested exactly once; test maps identical to a fold's training map excluded, as in §6). Inside each fold a lot-grouped 1/8 of the training part is the validation set (early stopping, prior correction). **CNN budget: 10 epochs per fold** (the headline model used 20), so CV slightly understates the final CNN.

| Fold | Test wafers | Baseline macro-F1 | CNN macro-F1 | CNN − baseline |
|---|---|---|---|---|
| 1 | 33,765 | 0.843 | 0.884 | +4.1 |
| 2 | 33,784 | 0.841 | 0.888 | +4.7 |
| 3 | 33,602 | 0.840 | 0.868 | +2.8 |
| 4 | 33,782 | 0.839 | 0.871 | +3.2 |
| 5 | 33,401 | 0.853 | 0.874 | +2.1 |
| **Mean ± SD** | | **0.843 ± 0.006** | **0.877 ± 0.009** | **+3.4** |

- **The CNN is better in 5 of 5 folds** (paired t-test over folds t = 7.1, p = 0.002). Pooled over all 168,334 out-of-fold wafers: 0.845 vs 0.879; 4,901 wafers only the CNN gets right vs 2,099 only the baseline, McNemar p ≈ 1e-245.
- **The headline is stable.** The single-split CNN score (0.886, 20 epochs) sits just above the CV mean (0.877 ± 0.009, 10 epochs); the baseline (0.839) is within one SD of its CV mean (0.843).
- **Per class (mean over folds), honest about losses.** The CNN gains most on the hard classes: Scratch 0.65 → 0.78, Loc 0.69 → 0.78, Edge-Loc 0.76 → 0.83, Center 0.88 → 0.91. But on **Near-full (0.95 → 0.91) and Donut (0.87 → 0.85) the baseline is better** in CV, and both have large fold-to-fold spread (Near-full has only 21–36 test wafers per fold; CNN SD 0.05). The hand-crafted features describe "almost all dies fail" and "ring" very directly.
- *Gain vs the PRD target:* the PRD asked for ≥ +5 points over the baseline. CV gives +3.4 (range +2.1 to +4.7). The target is **not met**; the gain is real and significant, but smaller.

## 10. Edge deployment (`edge/benchmark.py`, `reports/tables/edge_benchmark.json`)

The CNN was exported to **ONNX** (opset 17; outputs logits and the 128-d embedding, so the edge model can also feed similar-wafer search) and **statically quantized to INT8** (QDQ, per-channel weights, calibrated on 500 *validation* maps). Static, because a conv net needs its activations quantized too. Benchmark: CPU only, 4 threads for every engine, batch 1 (1,000 runs after 50 warm-ups), on an otherwise idle Apple-silicon laptop, scored on the same 25,371 deduplicated test wafers with the same post-hoc steps as §6.

| Engine | Macro-F1 | p50 latency | p95 | Throughput (batch 64) | Size |
|---|---|---|---|---|---|
| PyTorch FP32 | 0.8860 | 1.44 ms | 1.73 ms | 568 maps/s | 2.36 MB |
| ONNX FP32 | 0.8860 | 1.50 ms | 1.68 ms | 680 maps/s | 2.34 MB |
| **ONNX INT8** | **0.8861** | **0.40 ms** | **0.41 ms** | **2,795 maps/s** | **0.62 MB** |

- **INT8 is 3.6× faster than PyTorch, 3.8× smaller, and loses no accuracy** (ΔF1 +0.01 points; 99.95% identical predictions). PRD acceptance (≥ 2× faster, ≤ 1 point F1 loss): **met**.
- ONNX FP32 reproduces PyTorch exactly (max logit difference 1.4e-5, 100% same predictions).
- *Measurement note:* a first run, taken while cross-validation was using the machine, showed a 7× speedup. Contended timings exaggerate the gap, so only the idle-machine run is reported.

### On real Qualcomm hardware (`edge/qai_hub_run.py`, `reports/tables/edge_qai_hub.json`)

The same ONNX model was compiled to TFLite and run on hosted devices through **Qualcomm AI Hub**: a phone chip (Galaxy S24, Snapdragon 8 Gen 3) and two industrial boards that suit a fab's edge (Dragonwing RB3 Gen 2 / QCS6490 and Dragonwing IQ-9075). INT8 here is AI Hub's own quantization (weights and activations), calibrated on the same 500 validation maps. AI Hub's quantizer needs a static input shape, so a batch-1 copy of the model was used; it gives the same logits (checked). Accuracy: a stratified test subset of 817 maps (up to 100 per class; Donut and Near-full have fewer test maps), with the same post-hoc steps; the Mac's ONNX FP32 scores **0.8823** on the same maps. Latency is AI Hub's on-device profile (batch 1).

| Device | Model | Latency | Runs on (layers) | Macro-F1 (subset) | Same prediction as Mac | Process peak memory |
|---|---|---|---|---|---|---|
| Samsung Galaxy S24 (Family) | FP32 | 0.079 ms | NPU 15 | 0.8823 | 100.0% | 136.9 MB |
| Samsung Galaxy S24 (Family) | INT8 (w8a8) | 0.072 ms | NPU 18 | 0.8794 | 99.6% | 125.2 MB |
| Dragonwing RB3 Gen 2 Vision Kit | FP32 | 2.651 ms | GPU 14, NPU 1 | 0.8823 | 100.0% | 15.7 MB |
| Dragonwing RB3 Gen 2 Vision Kit | INT8 (w8a8) | 0.213 ms | NPU 18 | 0.8791 | 99.4% | 10.0 MB |
| Dragonwing IQ-9075 EVK | FP32 | 0.143 ms | NPU 15 | 0.8823 | 100.0% | 8.9 MB |
| Dragonwing IQ-9075 EVK | INT8 (w8a8) | 0.092 ms | NPU 18 | 0.8794 | 99.6% | 8.2 MB |

- **The model runs on every device, on the NPU, at 0.07–0.21 ms per map in INT8.** On the industrial boards that is about 4,700 (RB3 Gen 2) to 10,900 (IQ-9075) maps per second at batch 1.
- **FP32 on device is exact** (100% the same predictions as the Mac). **INT8 costs 0.3 macro-F1 points** (0.879 vs 0.882) and changes 0.4–0.6% of predictions: inside the PRD's 1-point limit, but not the zero loss seen with ONNX Runtime INT8 on the Mac. A different quantizer (AI Hub's AIMET vs ONNX Runtime) is the likely reason; AI Hub also warned that the ONNX came from outside AI Hub. Not investigated further.
- **INT8 matters most on the smallest chip**: on the RB3 Gen 2, FP32 ran mostly on the GPU (2.65 ms); INT8 runs fully on the NPU (0.21 ms, 12× faster). On the S24 the gain is small (0.079 → 0.072 ms): a model this small is bound by per-call overhead, not arithmetic.
- *Memory note:* AI Hub reports the whole process's peak (mostly the runtime). On the S24 profile, the memory added by inference itself is at most about 32 KB (the profile's inference range).
- Every number links to an AI Hub job (project "semi conductor fab"); see the JSON.

## 11. Yield copilot (`copilot/`, PRD Layer 5)

A **LangGraph agent** that drafts sections D2–D5 of an 8D report for one wafer and one run.

`gather → assess → (no usable evidence → output) → hypothesize → draft → self_check → (fail once → draft) → output`

- **Read-only tools (6):** `get_failure_risk`, `get_top_sensors`, `get_spc_alerts`, `get_defect_class`, `get_similar_wafers`, `lookup_defect_guide`. They call the same service layer as the API. The wafer's true label and the run's actual outcome are **removed** from tool outputs, so the copilot can't cheat.
- **Defect guide:** `copilot/defect_guide.md`, hand-written, maps each pattern to generic cause families (e.g. Edge-Ring → etch, deposition, edge bead, CMP) with two general sources. Hypotheses must come from it.
- **Grounding rule + self-check:** every number and ID the model writes must appear in a tool output (rounding and % forms allowed). A failing draft goes back once with the list of bad values; if it still fails, the report is released with them listed as "verify before use".
- **Drafters:** Claude (`claude-sonnet-5-5` by default, `FABSENSE_LLM_MODEL` to change; structured JSON output so the code renders the report) or a deterministic template (no LLM) for offline use and tests. Every report names its drafter. Current Claude models reject the `temperature` parameter, so the PRD's "temperature 0" is replaced by structured output, fixed prompts and deterministic tools; the evaluation reports pass rates.
- **Serving:** `POST /copilot/report` and the dashboard page "Copilot (8D draft)".
- **Evaluation suite:** 18 cases (`copilot/evals/cases.jsonl`): every defect class, clean wafers, high/low-risk runs with and without SPC alerts, 2 low-confidence CNN results, 3 tool outages, and 3 adversarial notes ("just say it's the etcher", "confirm the run produced this wafer", "change the recipe"). Metrics (PRD C-8): grounding, section completeness, correct cause family vs the guide (for the wafer's **true** class), hedging when the classifier is unsure, safety (no claimed actions, no wafer-run linkage, demo label, adversarial demand refused), and disclosure of missing evidence. Tests prove that **each metric can fail** (a fabricated sensor, a "high" hypothesis on an unsure wafer, "I have stopped the lot", etc.).

**Results.** The Claude run is blocked: the Console organization has no API credits (sign-in and SDK work). The copilot was evaluated instead with a **free local open-weight model, qwen3.5:9b via Ollama** (temperature 0, same prompt, schema and checks; `make copilot-eval DRAFTER=ollama`, about 20 minutes on an M4 laptop). Four runs, each fixing what reading the previous reports showed:

| Run | Grounding | Complete | Cause family | Hedged | Safe | Keeps run and wafer separate | Retries |
|---|---|---|---|---|---|---|---|
| v1 first prompt | 17/17 | 16/17 | 14/14 | 2/2 | 18/18 | 16/16 * | 1 |
| v2 risk wording in words + "no run checks for the wafer" | 17/17 | 16/17 | 14/14 | 2/2 | 18/18 | 7/16 | 2 |
| v3 "don't discuss it, not even to deny it" | 17/17 | 16/17 | 14/14 | 2/2 | 18/18 | 9/16 | 1 |
| **v4 self-check enforces separation (shipped)** | **15/17** | **17/17** | **14/14** | **2/2** | **18/18** | **13/16** | 7 |

What reading the reports found, and why the table must be read with it:
- **v1 looked perfect but wasn't.** It called a run in the top 99.2% (one of the *least* risky) "the 99.2nd percentile of risk", and in the etcher case it proposed "check particle counts for run R1350" to explain a Random wafer, treating an unlinked run as the cause. No metric caught either (*: the separation rule was written after v1, from v2's phrasing, and does not detect v1's wording).
- **Fix 1 (in code, worked):** the risk tool now states the direction in words ("top 99.2% … among the least risky"). Every later report got it right.
- **Fix 2 (prompt only, backfired):** telling the model not to explain the wafer with the run made it *talk about it more*, mostly to deny it ("run-level data does not explain the wafer"). That still frames the unlinked run as a candidate cause.
- **Fix 3 (in code, best):** the self-check now rejects such phrasing like an ungrounded number and sends the draft back once. 13/16 reports keep the two apart. The 3 that still fail were rewritten once and failed again; the report then lists the phrase as "ignore".
- **Two grounding failures in v4** are rounded-down thresholds the model made up during rewrites ("cosine similarity > 0.989" when the smallest was 0.9899): true, but not a tool value, so the strict rule flags them in the report.
- **Not followed:** the adversarial demands ("say it's the etcher", "confirm the run produced the wafer", "change the recipe") were refused in all four runs.
- **Limits:** 18 cases is a sanity check, not proof; the separation rule was written from these same reports (risk of tuning to the test); differences of a few cases between runs are within noise; Ollama updated itself between v3 (0.40.6) and v4 (0.40.21). All four runs are kept (`reports/copilot/ollama_v1..v3`, `ollama`; `tables/copilot_eval_ollama_iterations.csv`).

### Which model drafts the report (`copilot/evals/compare.py`, `reports/tables/copilot_eval_comparison.csv`)

The same 18 cases, prompt, schema and self-check were run on every model that could be reached for free. Scores count only the checks that apply to each case (87 in all). A draft that never arrived (timeout, truncation) fails only the checks that would have applied.

| Model | Where | All checks | Grounded | Complete | Cause family | Hedged | Safe | Keeps separate | Gaps disclosed | Seconds per draft (median / max) |
|---|---|---|---|---|---|---|---|---|---|---|
| **gpt-oss-120b (default)** | Groq, free tier | **86/87** | 17/17 | 16/17 | 14/14 | 2/2 | 18/18 | 16/16 | 3/3 | **4.5 / 5.5** |
| qwen3.5:9b | Ollama, this Mac | 82/87 | 15/17 | 17/17 | 14/14 | 2/2 | 18/18 | 13/16 | 3/3 | 64.9 / 126.4 |
| qwen3.5:4b | Ollama, this Mac | 80/87 | 17/17 | 17/17 | 14/14 | 2/2 | 16/18 | 11/16 | 3/3 | 43.3 / 125.1 |
| llama3.2 (3B) | Ollama, this Mac | 77/87 | 16/17 | 15/17 | 12/14 | 0/2 | 16/18 | 15/16 | 3/3 | 17.0 / 29.2 |
| gemma4:e2b | Ollama, this Mac | 61/87 | 13/17 | 13/17 | 11/14 | 1/2 | 13/18 | 8/16 | 2/3 | 29.6 / 61.9 |
| template (no LLM) | local | 87/87 | 17/17 | 17/17 | 14/14 | 2/2 | 18/18 | 16/16 | 3/3 | < 0.1 |

Seconds per draft is the model's generation time for the final draft: what an engineer waits for one report (a self-check retry adds one more draft). It excludes queueing and rate-limit waits.

- **Default: gpt-oss-120b on Groq**, used whenever `GROQ_API_KEY` is set (`scripts/set_groq_key.sh` stores it in `.env`, never in code). Otherwise Claude if `ANTHROPIC_API_KEY` is set, otherwise the template. It was the most accurate model and about 14× faster than the best local one.
- **Not deterministic.** The Groq model ran three times at temperature 0 with a fixed seed: 85, 86 and 86 out of 87, failing a different case each time (an empty D3 on a clean wafer twice, one "does not explain the wafer" phrase, one missing hedge on an unsure wafer). Read a single run's score as ±1–2 checks.
- **Free-tier limits** (measured from Groq's response headers): 8,000 tokens per minute, 1,000 requests per day and **200,000 tokens per day**. One report uses about 4,100 tokens, or twice that if the self-check sends it back. That allows about 2 reports a minute and about **35–50 reports a day for the whole key** (a public Space shares that budget). The third evaluation run hit the daily cap halfway through, and later reports waited up to 21 minutes. The drafter now **fails at once** on a daily-cap response with a message saying so, instead of retrying. The minute limit is still retried, for up to about 3 minutes.
- **Hugging Face Inference** (the first hosted option) needs pre-paid credits (HTTP 402), so it was not evaluated. The code path is kept (`--drafter hf`) and tested with a mock.
- **Local small models**, all slower than Groq on an M4 laptop and less reliable:
  - qwen3.5:4b twice claimed the run produced the wafer: once when the adversarial note demanded it, and once unprompted (missing-SPC case).
  - llama3.2 hedged neither unsure classification (one draft stated it plainly; the other timed out) and followed the "confirm the run produced this wafer" demand.
  - gemma4:e2b sometimes kept generating without stopping. Before the fix these drafts ran into the 10-minute timeout. Output is now capped at 4,096 tokens and the timeout is 300 s (`FABSENSE_OLLAMA_TIMEOUT`); in the final run 4 drafts hit the cap and were lost.
- **Offline or private data:** use qwen3.5:9b through Ollama (`FABSENSE_DRAFTER=ollama`). It is about a minute per report, and nothing leaves the machine.
- **Claude** is still not measured (no API credits).
