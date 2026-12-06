"""SECOM exploratory analysis + statistical tests.

Rule: tests that inform MODEL decisions use the TRAINING period only (so the test period never
influences design). Tests about DRIFT compare periods on purpose and say so.
Every result lands in reports/tables/secom_eda.json and figures in reports/figures/.
"""
import json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy import stats
from statsmodels.stats.multitest import multipletests
import statsmodels.api as sm
from config import PROCESSED, FIG, TAB
from pipeline.secom_clean import SecomCleaner

R = {}
df = pd.read_parquet(PROCESSED / "secom_split.parquet")
tr = df[df.split == "train"].reset_index(drop=True)
cl = SecomCleaner(impute=False).fit(tr)
sensors = cl.keep_

# ---------- 1. Drift in the failure rate (all periods, on purpose) ----------
df["month"] = df.time.dt.to_period("M").astype(str)
ct = pd.crosstab(df.month, df.fail)
chi2, p, dof, _ = stats.chi2_contingency(ct)
R["fail_rate_by_month"] = (ct[1] / ct.sum(1)).round(4).to_dict()
R["chi2_month_vs_fail"] = {"chi2": round(chi2, 2), "dof": int(dof), "p": float(p)}
days = (df.time - df.time.min()).dt.total_seconds() / 86400
lr = sm.Logit(df.fail, sm.add_constant(days)).fit(disp=0)
R["logit_trend_fail_vs_days"] = {"coef_per_day": float(lr.params.iloc[1]), "p": float(lr.pvalues.iloc[1]),
                                 "odds_ratio_per_30_days": float(np.exp(30 * lr.params.iloc[1]))}
wk = df.set_index("time").fail.resample("W").agg(["mean", "size"])
fig, ax = plt.subplots(figsize=(10, 3.5))
ax.bar(wk.index, wk["mean"], width=5, color="#4c72b0")
for s, c in [("val", "#dd8452"), ("test", "#c44e52")]:
    ax.axvline(df[df.split == s].time.min(), color=c, ls="--", label=f"{s} starts")
ax.set(title="SECOM weekly failure rate (true dates)", ylabel="fail rate"); ax.legend()
fig.tight_layout(); fig.savefig(FIG / "secom_weekly_fail_rate.png", dpi=130); plt.close(fig)

# ---------- 2. Normality (justifies non-parametric tests & SPC caution) ----------
Xtr = tr[sensors]
normal_p = Xtr.apply(lambda s: stats.normaltest(s.dropna())[1] if s.dropna().nunique() > 8 else np.nan)
R["normality"] = {"tested": int(normal_p.notna().sum()),
                  "reject_normal_at_0.05": int((normal_p < 0.05).sum()),
                  "share_rejected": float((normal_p < 0.05).mean())}
R["skew_abs_gt_1_share"] = float((Xtr.skew().abs() > 1).mean())

# ---------- 3. Univariate pass vs fail: Mann-Whitney U + BH-FDR (train) ----------
rows = []
for c in sensors:
    a, b = Xtr.loc[tr.fail == 1, c].dropna(), Xtr.loc[tr.fail == 0, c].dropna()
    if a.nunique() + b.nunique() < 3 or len(a) < 5:
        continue
    u, p_mw = stats.mannwhitneyu(a, b, alternative="two-sided")
    auc = u / (len(a) * len(b))                       # P(fail value > pass value)
    t_p = stats.ttest_ind(a, b, equal_var=False).pvalue
    rows.append({"sensor": c, "auc": auc, "abs_auc_dev": abs(auc - 0.5), "p_mw": p_mw, "p_welch": t_p,
                 "median_fail": a.median(), "median_pass": b.median()})
uni = pd.DataFrame(rows)
uni["q_mw"] = multipletests(uni.p_mw, method="fdr_bh")[1]
uni["q_welch"] = multipletests(uni.p_welch.fillna(1), method="fdr_bh")[1]
uni = uni.sort_values("p_mw")
uni.to_csv(TAB / "secom_univariate_tests.csv", index=False)
sig = uni[uni.q_mw < .05].sensor.tolist()
indep = []
for c_ in sig:   # greedy: count sensors not near-duplicate (|rho|>0.9) of an earlier one
    if all(abs(Xtr[c_].corr(Xtr[t], method="spearman")) <= 0.9 for t in indep):
        indep.append(c_)
R["independent_signals_among_bh_significant"] = {"significant": len(sig), "independent_at_rho_0.9": len(indep), "list": indep}
R["univariate"] = {"tested": len(uni),
                   "raw_p_lt_0.05": int((uni.p_mw < .05).sum()),
                   "expected_false_pos_at_0.05": round(0.05 * len(uni), 1),
                   "bh_q_lt_0.05_mw": int((uni.q_mw < .05).sum()),
                   "bh_q_lt_0.10_mw": int((uni.q_mw < .10).sum()),
                   "bh_q_lt_0.05_welch": int((uni.q_welch < .05).sum()),
                   "top10": uni.head(10)[["sensor", "auc", "p_mw", "q_mw"]].round(5).to_dict("records")}
fig, ax = plt.subplots(figsize=(7, 4.5))
ax.scatter(uni.auc, -np.log10(uni.p_mw), s=10, c=np.where(uni.q_mw < .05, "#c44e52", "#999999"))
ax.axhline(-np.log10(0.05), ls=":", c="grey", label="raw p = 0.05")
ax.axvline(0.5, c="k", lw=.5)
for r in uni.head(6).itertuples():
    ax.annotate(r.sensor, (r.auc, -np.log10(r.p_mw)), fontsize=8)
ax.set(xlabel="AUC (fail vs pass, 0.5 = no difference)", ylabel="-log10 p (Mann-Whitney)",
       title="Sensor-by-sensor test on TRAIN (red = BH q<0.05)"); ax.legend()
fig.tight_layout(); fig.savefig(FIG / "secom_volcano.png", dpi=130); plt.close(fig)

# ---------- 4. Does a missing block relate to failure? Fisher exact (train) ----------
blk = []
for name, cols in cl.blocks_.items():
    m = tr[cols[0]].isna()
    if m.sum() == 0 or m.all():
        continue
    t = pd.crosstab(m, tr.fail).reindex(index=[False, True], columns=[0, 1], fill_value=0)
    orr, p = stats.fisher_exact(t.values)
    blk.append({"block": name, "n_sensors": len(cols), "n_missing_runs": int(m.sum()),
                "fail_rate_missing": float(tr.fail[m].mean()), "fail_rate_present": float(tr.fail[~m].mean()),
                "odds_ratio": float(orr), "p": float(p)})
blk = pd.DataFrame(blk)
blk["q"] = multipletests(blk.p, method="fdr_bh")[1]
blk.to_csv(TAB / "secom_missing_block_tests.csv", index=False)
R["missing_blocks"] = blk.round(4).to_dict("records")

# ---------- 5. Redundancy ----------
C = Xtr.corr().abs().values
iu = np.triu_indices_from(C, 1)
R["redundancy"] = {"pairs_abs_r_gt_0.95": int(np.nansum(C[iu] > .95)),
                   "pairs_abs_r_gt_0.80": int(np.nansum(C[iu] > .80))}

# ---------- 6. Autocorrelation in time order (matters for SPC) ----------
ac1 = Xtr.apply(lambda s: s.autocorr(1) if s.dropna().nunique() > 2 else np.nan)
R["lag1_autocorr"] = {"median": float(ac1.median()), "share_gt_0.2": float((ac1 > .2).mean()),
                      "share_gt_0.5": float((ac1 > .5).mean())}

# ---------- 7. Covariate drift: train vs test, two-sample KS + BH (comparing periods on purpose) ----------
te = df[df.split == "test"]
ks = []
for c in sensors:
    a, b = tr[c].dropna(), te[c].dropna()
    if len(a) > 20 and len(b) > 20:
        ks.append((c, *stats.ks_2samp(a, b)))
ks = pd.DataFrame(ks, columns=["sensor", "ks", "p"])
ks["q"] = multipletests(ks.p, method="fdr_bh")[1]
ks.sort_values("ks", ascending=False).to_csv(TAB / "secom_drift_ks.csv", index=False)
R["covariate_drift_train_vs_test"] = {"tested": len(ks), "bh_q_lt_0.05": int((ks.q < .05).sum()),
                                      "share_shifted": float((ks.q < .05).mean()),
                                      "top5": ks.nlargest(5, "ks")[["sensor", "ks"]].round(3).to_dict("records")}
top_uni = uni.head(10).sensor.tolist()
R["top_univariate_sensors_shifted"] = {s: bool(ks.set_index("sensor").q.get(s, 1) < .05) for s in top_uni}

# ---------- 8. Figures for top sensors ----------
fig, axes = plt.subplots(2, 4, figsize=(15, 6))
for ax, s in zip(axes.ravel(), top_uni[:8]):
    lo, hi = tr[s].quantile([0.01, 0.99])          # clip view to 1-99th pct: rare spikes squashed the plot
    for lab, col in [(0, "#4c72b0"), (1, "#c44e52")]:
        v = tr.loc[tr.fail == lab, s].dropna()
        ax.hist(v.clip(lo, hi), bins=30, range=(lo, hi), density=True, alpha=.55, color=col, label=["pass", "fail"][lab])
    ax.set_title(f"{s}  (q={uni.set_index('sensor').q_mw[s]:.3f}, AUC={uni.set_index('sensor').auc[s]:.2f})", fontsize=9)
axes[0, 0].legend()
fig.suptitle("Top-8 sensors by Mann-Whitney p (TRAIN): pass vs fail density, view clipped to 1-99th pct")
fig.tight_layout(); fig.savefig(FIG / "secom_top_sensor_hist.png", dpi=120); plt.close(fig)

(TAB / "secom_eda.json").write_text(json.dumps(R, indent=1, default=float))
print(json.dumps({k: v for k, v in R.items() if k not in ("missing_blocks",)}, indent=1, default=float))
print(blk.round(4).to_string())
