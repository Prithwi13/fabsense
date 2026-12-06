"""SECOM failure-risk model (PRD Layer 4).

Protocol (and why):
1. Tuning uses ROLLING-ORIGIN CV inside the TRAIN period only (train on chunks 1..k, score chunk
   k+1, pool predictions). Why: tuning on random folds would leak the future; pooling folds gives
   more positives than any single fold.
2. Feature selection (top-K by Mann-Whitney) is recomputed inside every training fold. Why:
   selecting on all data then cross-validating is leakage.
3. Fit on train, calibrate on val (Platt/sigmoid: val has only 17 failures, isotonic would overfit),
   pick the threshold on val, then touch the TEST period exactly once.
4. Test has only 9 failures, so every metric gets a stratified-bootstrap 95% CI and a
   label-permutation p-value (is it better than chance at all?).
5. Contrasts: random-split CV (to quantify optimism) and rolling expanding vs sliding windows
   (to test the drift hypothesis).
6. SHAP (TreeExplainer, exact for trees) for global and per-run drivers.
"""
import json
import warnings
import joblib
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import shap
from models.secom_xgb.budget import BUDGETS, REVIEW_BUDGET, at_budget
from itertools import product
from scipy import stats
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.impute import SimpleImputer
from sklearn.model_selection import StratifiedKFold
from sklearn.metrics import (average_precision_score, roc_auc_score, brier_score_loss,
                             balanced_accuracy_score, recall_score, precision_score)
from xgboost import XGBClassifier
from config import PROCESSED, FIG, TAB, MODELS, SEED

warnings.filterwarnings("ignore")
rng = np.random.default_rng(SEED)
ART = MODELS / "secom_xgb" / "artifacts"
ART.mkdir(parents=True, exist_ok=True)
META = ["run_id", "time", "fail", "split"]


# ---------------- helpers ----------------
def mw_rank(X, y):
    """Rank features by Mann-Whitney p on the given (training) rows only."""
    p = {}
    for c in X.columns:
        a, b = X.loc[y == 1, c].dropna(), X.loc[y == 0, c].dropna()
        if len(a) < 3 or a.nunique() + b.nunique() < 3:
            p[c] = 1.0
            continue
        p[c] = stats.mannwhitneyu(a, b).pvalue
    return pd.Series(p).sort_values().index.tolist()


def xgb(depth, n_est, mcw, spw):
    return XGBClassifier(n_estimators=n_est, max_depth=depth, learning_rate=0.05, min_child_weight=mcw,
                         subsample=0.8, colsample_bytree=0.5, reg_lambda=5.0, scale_pos_weight=spw,
                         eval_metric="aucpr", random_state=SEED, n_jobs=4, verbosity=0)


def recall_at_top(y, p, frac=0.10):
    k = max(1, int(round(frac * len(y))))
    idx = np.argsort(-p)[:k]
    return float(np.asarray(y)[idx].sum() / max(1, np.sum(y)))


def metrics(y, p, thr=None):
    y, p = np.asarray(y), np.asarray(p)
    m = {"n": int(len(y)), "positives": int(y.sum()), "prevalence": float(y.mean()),
         "pr_auc": float(average_precision_score(y, p)), "roc_auc": float(roc_auc_score(y, p)),
         "recall_at_top10pct": recall_at_top(y, p), "brier": float(brier_score_loss(y, p))}
    m["brier_skill_vs_prevalence"] = 1 - m["brier"] / float(brier_score_loss(y, np.full(len(y), y.mean())))
    if thr is not None:
        yhat = (p >= thr).astype(int)
        m.update({"threshold": float(thr), "ber": 1 - float(balanced_accuracy_score(y, yhat)),
                  "recall": float(recall_score(y, yhat, zero_division=0)),
                  "precision": float(precision_score(y, yhat, zero_division=0)),
                  "flagged": int(yhat.sum())})
    return m


def bootstrap_ci(y, p, fn, reps=2000):
    """Stratified bootstrap: resample positives and negatives separately (keeps 9 positives in play)."""
    y, p = np.asarray(y), np.asarray(p)
    pos, neg = np.flatnonzero(y == 1), np.flatnonzero(y == 0)
    vals = []
    for _ in range(reps):
        idx = np.r_[rng.choice(pos, len(pos)), rng.choice(neg, len(neg))]
        vals.append(fn(y[idx], p[idx]))
    return [float(np.percentile(vals, 2.5)), float(np.percentile(vals, 97.5))]


def perm_pvalue(y, p, fn, reps=2000):
    obs = fn(y, p)
    null = [fn(rng.permutation(y), p) for _ in range(reps)]
    return float((1 + sum(n >= obs for n in null)) / (1 + reps))


# ---------------- data ----------------
nan_df = pd.read_parquet(PROCESSED / "secom_clean_nan.parquet")
imp_df = pd.read_parquet(PROCESSED / "secom_clean_imputed.parquet")
FEATS = [c for c in nan_df.columns if c not in META]
tr, va, te = (nan_df[nan_df.split == s].reset_index(drop=True) for s in ("train", "val", "test"))
SPW = float((tr.fail == 0).sum() / tr.fail.sum())


def rolling_folds(n, n_chunks=5):
    edges = np.linspace(0, n, n_chunks + 1).astype(int)
    return [(np.arange(0, edges[k]), np.arange(edges[k], edges[k + 1])) for k in range(1, n_chunks)]


FOLDS = rolling_folds(len(tr))

# ---------------- 1. tuning (rolling CV inside train) ----------------
grid = list(product([2, 3], [20, 50, 100, len(FEATS)], [150, 400], [1, 5]))
rank_cache = {i: mw_rank(tr.loc[f, FEATS], tr.fail[f]) for i, (f, _) in enumerate(FOLDS)}
res = []
for depth, K, n_est, mcw in grid:
    ys, ps = [], []
    for i, (fi, vi) in enumerate(FOLDS):
        cols = rank_cache[i][:K]
        m = xgb(depth, n_est, mcw, SPW).fit(tr.loc[fi, cols], tr.fail[fi])
        ys.append(tr.fail[vi].values); ps.append(m.predict_proba(tr.loc[vi, cols])[:, 1])
    y, p = np.concatenate(ys), np.concatenate(ps)
    res.append({"depth": depth, "K": K, "n_est": n_est, "mcw": mcw,
                "cv_pr_auc": average_precision_score(y, p), "cv_roc_auc": roc_auc_score(y, p)})
cv = pd.DataFrame(res).sort_values("cv_pr_auc", ascending=False)
cv.to_csv(TAB / "secom_xgb_tuning.csv", index=False)
best = cv.iloc[0].to_dict()
fold_pos = [int(tr.fail[v].sum()) for _, v in FOLDS]

# L1-logistic baseline tuned the same way
lres = []
for C in [0.005, 0.01, 0.05, 0.1, 0.5]:
    ys, ps = [], []
    for fi, vi in FOLDS:
        lm = make_pipeline(SimpleImputer(strategy="median"), StandardScaler(),
                           LogisticRegression(penalty="l1", C=C, solver="liblinear", class_weight="balanced", random_state=SEED))
        lm.fit(tr.loc[fi, FEATS], tr.fail[fi])
        ys.append(tr.fail[vi].values); ps.append(lm.predict_proba(tr.loc[vi, FEATS])[:, 1])
    lres.append({"C": C, "cv_pr_auc": average_precision_score(np.concatenate(ys), np.concatenate(ps))})
lcv = pd.DataFrame(lres).sort_values("cv_pr_auc", ascending=False)
bestC = float(lcv.iloc[0].C)

# ---------------- 2. final fit, calibration, threshold ----------------
cols = mw_rank(tr[FEATS], tr.fail)[: int(best["K"])]
model = xgb(int(best["depth"]), int(best["n_est"]), int(best["mcw"]), SPW).fit(tr[cols], tr.fail)
raw_va, raw_te = model.predict_proba(va[cols])[:, 1], model.predict_proba(te[cols])[:, 1]
logit = lambda p: np.log(np.clip(p, 1e-6, 1 - 1e-6) / (1 - np.clip(p, 1e-6, 1 - 1e-6)))
cal = LogisticRegression(C=1e6).fit(logit(raw_va).reshape(-1, 1), va.fail)   # Platt scaling
p_va = cal.predict_proba(logit(raw_va).reshape(-1, 1))[:, 1]
p_te = cal.predict_proba(logit(raw_te).reshape(-1, 1))[:, 1]
cands = np.unique(p_va)
# Old rule, kept only for the record: maximise val balanced accuracy. It picked a threshold that flagged
# 56% of test runs (VERIFICATION D5), which no fab would act on.
thr_balacc = float(max(cands, key=lambda t: balanced_accuracy_score(va.fail, (p_va >= t).astype(int))))
# New rule: a review budget. The cut-off is the val risk at which the top REVIEW_BUDGET of runs is flagged.
thr = float(np.quantile(p_va, 1 - REVIEW_BUDGET))

lm = make_pipeline(SimpleImputer(strategy="median"), StandardScaler(),
                   LogisticRegression(penalty="l1", C=bestC, solver="liblinear", class_weight="balanced", random_state=SEED))
lm.fit(tr[FEATS], tr.fail)
lp_te = lm.predict_proba(te[FEATS])[:, 1]

# ---------------- 3. test (touched once) ----------------
yte = te.fail.values
out = {"protocol": "fit=train (Jul19-Sep26), calibrate+threshold=val, test=Oct5-Oct17 (touched once)",
       "best_config": best, "cv_fold_positives": fold_pos, "l1_best_C": bestC,
       "val": metrics(va.fail, p_va, thr), "test_xgb": metrics(yte, p_te, thr),
       "test_l1_logistic": metrics(yte, lp_te), "test_always_pass_pr_auc": float(yte.mean()),
       "decision_rule": {"type": "review budget", "budget": REVIEW_BUDGET, "risk_cutoff_from_val": thr,
                         "old_balanced_accuracy_threshold": thr_balacc,
                         "old_rule_on_test": metrics(yte, p_te, thr_balacc)},
       "budget_val": [at_budget(va.fail.values, p_va, b) for b in BUDGETS],
       "budget_test": [at_budget(yte, p_te, b) for b in BUDGETS]}
for name, fn in [("pr_auc", average_precision_score), ("roc_auc", roc_auc_score)]:
    out["test_xgb"][f"{name}_ci95"] = bootstrap_ci(yte, p_te, fn)
    out["test_xgb"][f"{name}_perm_p"] = perm_pvalue(yte, p_te, fn)
    out["test_l1_logistic"][f"{name}_ci95"] = bootstrap_ci(yte, lp_te, fn)
    out["test_l1_logistic"][f"{name}_perm_p"] = perm_pvalue(yte, lp_te, fn)
# Reliability plot (PRD F-6): 5 quantile bins with counts, because 9-17 positives can't support more
fig, ax = plt.subplots(figsize=(5, 4.5))
for name_, yy_, pp_, col in [("val (calibration set)", va.fail.values, p_va, "#dd8452"), ("test", yte, p_te, "#4c72b0")]:
    q_ = pd.qcut(pp_, 5, labels=False, duplicates="drop")
    g_ = pd.DataFrame({"p": pp_, "y": yy_, "b": q_}).groupby("b").agg(p=("p", "mean"), y=("y", "mean"), n=("y", "size"), k=("y", "sum"))
    ax.plot(g_.p, g_.y, "o-", color=col, label=name_)
    for r_ in g_.itertuples():
        ax.annotate(f"{int(r_.k)}/{int(r_.n)}", (r_.p, r_.y), fontsize=7, color=col, xytext=(3, 3), textcoords="offset points")
lim_ = max(p_va.max(), p_te.max()) * 1.05
ax.plot([0, lim_], [0, lim_], ":", c="grey", label="perfect calibration")
ax.set(xlabel="mean predicted risk", ylabel="observed failure rate", title="SECOM reliability (labels = fails/runs per bin)")
ax.legend(fontsize=8); fig.tight_layout(); fig.savefig(FIG / "secom_reliability.png", dpi=130); plt.close(fig)

# the 24-run data outage at the end of test (36 sensors blank)
_raw = pd.read_parquet(PROCESSED / "secom_split.parquet")
_S = _raw.filter(regex=r"^s\d{3}$")
never_missing_in_train = _S.columns[_S[_raw.split == "train"].notna().all()]
new_gap = _S[never_missing_in_train].isna().sum(1)            # sensors blank that were never blank in train
blank36 = (new_gap[_raw.split == "test"] >= 30).reset_index(drop=True).values
out["test_outage_runs"] = {"n": int(blank36.sum()), "fails": int(yte[blank36].sum()),
                           "mean_risk_outage": float(p_te[blank36].mean()) if blank36.any() else None,
                           "mean_risk_other": float(p_te[~blank36].mean())}

# ---------------- 4. optimism: random stratified CV on ALL runs (same config) ----------------
yall = nan_df.fail.values
ps = np.zeros(len(nan_df))
for f, v in StratifiedKFold(5, shuffle=True, random_state=SEED).split(nan_df, yall):
    c2 = mw_rank(nan_df.loc[f, FEATS], nan_df.fail[f])[: int(best["K"])]
    m2 = xgb(int(best["depth"]), int(best["n_est"]), int(best["mcw"]), SPW).fit(nan_df.loc[f, c2], yall[f])
    ps[v] = m2.predict_proba(nan_df.loc[v, c2])[:, 1]
out["random_split_cv_all_data"] = {"pr_auc": float(average_precision_score(yall, ps)),
                                   "roc_auc": float(roc_auc_score(yall, ps)), "prevalence": float(yall.mean())}

# ---------------- 5. rolling evaluation: expanding vs sliding vs static ----------------
raw = pd.read_parquet(PROCESSED / "secom_split.parquet")
S = [c for c in raw.columns if c.startswith("s") and c[1:].isdigit()]
start = raw.time.min() + pd.Timedelta(days=21)
rows = []
# "expanding_untuned" uses a config fixed BEFORE seeing any results (depth 3, 300 trees, all sensors).
# Why: the tuned config was chosen on Jul-Sep data that the rolling windows also score, which could
# flatter the rolling result. If the untuned run agrees, the result isn't a tuning artifact.
UNTUNED = {"depth": 3, "K": 10**6, "n_est": 300, "mcw": 1}
for scheme in ["expanding", "expanding_untuned", "sliding_28d", "static_first_3w"]:
    cfg = UNTUNED if scheme == "expanding_untuned" else best
    t0 = start
    while t0 < raw.time.max():
        t1 = t0 + pd.Timedelta(days=14)
        if scheme.startswith("expanding"):
            trm = raw.time < t0
        elif scheme == "sliding_28d":
            trm = (raw.time < t0) & (raw.time >= t0 - pd.Timedelta(days=28))
        else:
            trm = raw.time < start
        tem = (raw.time >= t0) & (raw.time < t1)
        if tem.sum() and raw.fail[trm].sum() >= 3:
            c3 = mw_rank(raw.loc[trm, S], raw.fail[trm])[: min(int(cfg["K"]), len(S))]
            spw = float((raw.fail[trm] == 0).sum() / raw.fail[trm].sum())
            m3 = xgb(int(cfg["depth"]), int(cfg["n_est"]), int(cfg["mcw"]), spw).fit(raw.loc[trm, c3], raw.fail[trm])
            for y_, p_ in zip(raw.fail[tem], m3.predict_proba(raw.loc[tem, c3])[:, 1]):
                rows.append({"scheme": scheme, "window_start": t0, "y": int(y_), "p": float(p_)})
        t0 = t1
roll = pd.DataFrame(rows)
roll_sum = {}
for s_, g in roll.groupby("scheme"):
    roll_sum[s_] = {"n": len(g), "positives": int(g.y.sum()), "pooled_pr_auc": float(average_precision_score(g.y, g.p)),
                    "pooled_roc_auc": float(roc_auc_score(g.y, g.p)), "prevalence": float(g.y.mean()),
                    "roc_auc_ci95": bootstrap_ci(g.y.values, g.p.values, roc_auc_score, 1000)}
out["rolling_eval"] = roll_sum

# Review-budget evaluation on the rolling predictions (80 failures, so far more reliable than 9).
# Within each 2-week window, flag the top b of runs; compare recall with random review (= b).
# Permutation p: shuffle risk scores within each window, 2,000 times.
rng_b = np.random.default_rng(SEED)
budget_roll = {}
for s_, g in roll.groupby("scheme"):
    g = g.reset_index(drop=True)
    grp = [np.flatnonzero(g.window_start.values == w) for w in g.window_start.unique()]

    def caught(p_, b):
        c = 0
        for ix in grp:
            k = max(1, int(round(b * len(ix))))
            c += g.y.values[ix[np.argsort(-p_[ix], kind="stable")[:k]]].sum()
        return c
    res = []
    for b in BUDGETS:
        obs = caught(g.p.values, b)
        null = np.array([caught(np.concatenate([rng_b.permutation(g.p.values[ix]) for ix in grp])[np.argsort(np.concatenate(grp))], b)
                         for _ in range(2000)])
        n_flag = sum(max(1, int(round(b * len(ix)))) for ix in grp)
        res.append({"budget": b, "flagged": int(n_flag), "caught": int(obs), "failures": int(g.y.sum()),
                    "recall": obs / g.y.sum(), "random_review_recall_mean": float(null.mean() / g.y.sum()),
                    "lift": (obs / n_flag) / g.y.mean(), "perm_p_one_sided": float((1 + (null >= obs).sum()) / 2001)})
    budget_roll[s_] = res
out["budget_rolling"] = budget_roll
win = roll.groupby(["scheme", "window_start"]).apply(
    lambda g: roc_auc_score(g.y, g.p) if 0 < g.y.sum() < len(g) else np.nan).unstack(0)
fig, ax = plt.subplots(figsize=(9, 3.5))
win.plot(ax=ax, marker="o")
ax.axhline(0.5, ls=":", c="grey"); ax.set(title="Rolling 2-week ROC-AUC by retraining scheme", ylabel="ROC-AUC", xlabel="")
fig.tight_layout(); fig.savefig(FIG / "secom_rolling_auc.png", dpi=130); plt.close(fig)

# ---------------- 6. SHAP ----------------
expl = shap.TreeExplainer(model)
X_all = nan_df[cols]
sv = expl.shap_values(X_all)
imp = pd.Series(np.abs(sv[nan_df.split.values == "train"]).mean(0), index=cols).sort_values(ascending=False)
out["shap_top15_train"] = imp.head(15).round(4).to_dict()
uni_top = pd.read_csv(TAB / "secom_univariate_tests.csv").head(15).sensor.tolist()
out["shap_top15_overlap_with_univariate_top15"] = sorted(set(imp.head(15).index) & set(uni_top))
plt.figure()
shap.summary_plot(sv[nan_df.split.values == "train"], X_all[nan_df.split.values == "train"], max_display=15, show=False)
plt.title("SHAP (train): what pushes failure risk up"); plt.tight_layout()
plt.savefig(FIG / "secom_shap_beeswarm.png", dpi=120); plt.close("all")
top5 = []
for i in range(len(nan_df)):
    o = np.argsort(-np.abs(sv[i]))[:5]
    top5.append([{"sensor": cols[j], "value": None if pd.isna(X_all.iat[i, j]) else float(X_all.iat[i, j]),
                  "shap": float(sv[i, j]), "direction": "raises risk" if sv[i, j] > 0 else "lowers risk"} for j in o])
raw_all = model.predict_proba(X_all)[:, 1]
pred = pd.DataFrame({"run_id": nan_df.run_id, "time": nan_df.time, "split": nan_df.split, "fail": nan_df.fail,
                     "risk": cal.predict_proba(logit(raw_all).reshape(-1, 1))[:, 1],
                     "flagged": cal.predict_proba(logit(raw_all).reshape(-1, 1))[:, 1] >= thr,   # top-10% budget cut-off
                     "top_sensors": [json.dumps(t) for t in top5]})
pred["risk_rank_pct_in_split"] = pred.groupby("split").risk.rank(pct=True, ascending=False)   # 0.03 = top 3%
pred.to_parquet(TAB / "secom_predictions.parquet", index=False)
pred[pred.split == "test"].to_parquet(TAB / "secom_test_predictions.parquet", index=False)

joblib.dump({"model": model, "calibrator": cal, "features": cols, "threshold": thr, "review_budget": REVIEW_BUDGET,
             "base_value": float(np.ravel(expl.expected_value)[0])}, ART / "secom_xgb.joblib")
(TAB / "secom_model_results.json").write_text(json.dumps(out, indent=1, default=str))
print(json.dumps(out, indent=1, default=str))
