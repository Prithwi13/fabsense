"""SPC engine on SECOM (PRD Layer 2).

Design decisions (and why):
- Signals: the 10 sensors most associated with failure in the TRAIN period (Mann-Whitney,
  BH-corrected, from eda/secom_eda.py) + 2 'control' sensors with no association. Engineers
  chart the critical few; the controls show what normal alarm noise looks like.
- Phase I = train period (limits estimated, out-of-control points iteratively removed).
  Phase II = val + test (monitoring). Limits never see the period they judge.
- Expected false alarms are SIMULATED, not assumed: (a) iid normal; (b) permuted Phase-I data,
  which keeps each sensor's real non-normal shape but removes time order.
- Each sensor is Yeo-Johnson transformed (fitted on Phase I only) before I-MR charting.
  Why: 96% of sensors reject normality and several have skew > 15. Untransformed, even SHUFFLED
  Phase-I data alarmed ~10% on WE1 (theory 0.27%), i.e. the chart was mis-calibrated, not the
  process. Limits are back-transformed to original units for the plots.
- Calibration check per sensor: alarm rate of permuted Phase-I data. Sensors whose permuted WE1
  rate stays > 3x theory are marked 'not chartable with I-MR' (e.g. zero-inflated signals).
- Cpk/Ppk use PROXY spec limits = Phase-I 0.135th/99.865th percentiles (SECOM has no specs).
  By construction Phase-I capability is ~1; Phase-II values below 1 mean the process moved or
  widened relative to its own baseline. Every capability number is labeled 'proxy'.
- Alert-to-failure check: Fisher exact, then logistic regression adjusted for time, because the
  failure rate itself drifts (EDA: chi2 p=1.4e-9).
"""
import json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import statsmodels.api as sm
from scipy import stats
from config import PROCESSED, FIG, TAB, SEED
from sklearn.preprocessing import PowerTransformer
from spc.rules import phase1_limits, western_electric, capability

RULES = ["WE1", "WE2", "WE3", "WE4"]
AR_THRESHOLD = 0.2   # lag-1 autocorrelation above which we chart AR(1) residuals
THEORY_WE1 = 0.0027  # P(|Z| > 3) for a normal in-control process


def perm_null(y1, center, sigma, reps=50):
    """Alarm rates on shuffled Phase-I data: keeps the real distribution, removes time order."""
    return np.mean([list(alarm_rate((rng.permutation(y1) - center) / sigma).values()) for _ in range(reps)], axis=0)


def normal_scores(y, ref):
    """Map values to N(0,1) scores via the mid-rank empirical CDF of the Phase-I reference."""
    ref = np.sort(ref)
    out = np.full(len(y), np.nan)
    ok = ~np.isnan(y)
    lo = np.searchsorted(ref, y[ok], side="left")
    hi = np.searchsorted(ref, y[ok], side="right")
    F = ((lo + hi) / 2 + 0.5) / (len(ref) + 1)
    out[ok] = stats.norm.ppf(F)
    return out


def ar1_residuals(x, mu, phi):
    """e_t = (x_t - mu) - phi (x_prev - mu), x_prev = last OBSERVED value (NaNs skipped)."""
    e = np.full(len(x), np.nan)
    prev = np.nan
    for i, v in enumerate(x):
        if np.isnan(v):
            continue
        if not np.isnan(prev):
            e[i] = (v - mu) - phi * (prev - mu)
        prev = v
    return e
rng = np.random.default_rng(SEED)


def pick_signals(n_top=10, n_ctrl=2, max_rho=0.9):
    """Top sensors by train Mann-Whitney p, skipping near-duplicates.

    Why the de-duplication: audit found s519 = 216 x s247 (r=0.999) and s477/s205/s341 at r~0.99.
    Charting copies of one signal inflates the apparent number of independent alarms.
    A candidate is skipped if |Spearman rho| > max_rho (train period) with any sensor already chosen.
    """
    uni = pd.read_csv(TAB / "secom_univariate_tests.csv").sort_values("p_mw")
    df = pd.read_parquet(PROCESSED / "secom_split.parquet")
    tr = df[df.split == "train"]
    top, skipped = [], {}
    for s in uni.sensor:
        if len(top) == n_top:
            break
        rho = [abs(tr[s].corr(tr[t], method="spearman")) for t in top]
        if rho and max(rho) > max_rho:
            skipped[s] = top[int(np.argmax(rho))]
            continue
        top.append(s)
    ctrl = uni[(uni.q_mw > 0.9)].sort_values("abs_auc_dev").sensor.head(n_ctrl).tolist()
    pick_signals.skipped = skipped
    return top, ctrl


def alarm_rate(z):
    r = western_electric(z)
    return {k: float(v[~np.isnan(z)].mean()) for k, v in r.items()}


def build_chart(x_raw, fit_mask):
    """Fit the full charting recipe on rows in fit_mask; return z for ALL rows + fitted pieces.
    Recipe: Yeo-Johnson -> (AR(1) residuals if lag-1 autocorr > 0.2) -> I-MR limits, falling back to
    probability limits if shuffled fit-data alarms > 3x theory on WE1."""
    ph1 = pd.Series(fit_mask)
    pt = PowerTransformer(method="yeo-johnson", standardize=False)
    obs1 = ph1.values & ~np.isnan(x_raw)
    pt.fit(x_raw[obs1].reshape(-1, 1))
    x = np.full_like(x_raw, np.nan)
    ok = ~np.isnan(x_raw)
    x[ok] = pt.transform(x_raw[ok].reshape(-1, 1)).ravel()
    inv = lambda v: float(pt.inverse_transform(np.array([[v]]))[0, 0])
    lim_x = phase1_limits(x[ph1.values])               # process-level limits (capability, plots)
    # Autocorrelated sensors: chart AR(1) residuals (Montgomery, SPC for autocorrelated data)
    x1o = pd.Series(x[ph1.values]).dropna()
    phi = float(x1o.autocorr(1))
    use_ar = phi > AR_THRESHOLD
    if use_ar:
        y = ar1_residuals(x, mu=float(x1o.mean()), phi=phi)
    else:
        y = x
    lim = phase1_limits(y[ph1.values])
    y1 = y[ph1.values]
    y1 = y1[~np.isnan(y1)]
    z = (y - lim["center"]) / lim["sigma"]
    perm = perm_null(y1, lim["center"], lim["sigma"])
    mode = "AR(1) residual, I-MR limits" if use_ar else "I-MR on Yeo-Johnson values"
    if perm[0] > 3 * THEORY_WE1:
        # Still mis-calibrated (point masses / heavy tails): distribution-free probability limits.
        # z = normal score of the Phase-I empirical CDF, so +-1/2/3 'sigma' sit at the exact
        # Phase-I percentiles a normal chart would use.
        z = normal_scores(y, y1)
        perm = perm_null(normal_scores(y1, y1), 0.0, 1.0)
        mode = ("AR(1) residual, " if use_ar else "") + "probability limits (Phase-I percentiles)"
    return {"z": z, "x": x, "y": y, "y1": y1, "lim": lim, "lim_x": lim_x, "perm": perm, "mode": mode,
            "pt": pt, "inv": inv, "phi": phi, "use_ar": use_ar, "obs1": obs1}


def holdout_calibration(x_raw, ph1_mask):
    """Independent calibration check: fit on EVEN-indexed Phase-I runs, measure WE alarm rate on the
    shuffled ODD-indexed Phase-I runs (interleaving avoids confounding with drift inside Phase I)."""
    idx = np.flatnonzero(ph1_mask)
    fit = np.zeros(len(x_raw), bool); fit[idx[::2]] = True
    hold = np.zeros(len(x_raw), bool); hold[idx[1::2]] = True
    c = build_chart(x_raw, fit)
    zh = c["z"][hold]
    zh = zh[~np.isnan(zh)]
    return np.mean([list(alarm_rate(rng.permutation(zh)).values()) for _ in range(50)], axis=0)


def run():
    df = pd.read_parquet(PROCESSED / "secom_split.parquet")
    top, ctrl = pick_signals()
    ph1 = df.split == "train"
    alerts, cap_rows, lim_rows = [], [], []

    for s in top + ctrl:
        x_raw = df[s].values.astype(float)
        c = build_chart(x_raw, ph1.values)
        z, x, y, y1, lim, lim_x, perm, mode = (c[k] for k in ("z", "x", "y", "y1", "lim", "lim_x", "perm", "mode"))
        pt, inv, phi, use_ar, obs1 = c["pt"], c["inv"], c["phi"], c["use_ar"], c["obs1"]
        hold = holdout_calibration(x_raw, ph1.values)
        flags = western_electric(z)
        for rule in RULES:
            for i in np.flatnonzero(flags[rule]):
                alerts.append({"run_id": df.run_id.iat[i], "time": df.time.iat[i], "split": df.split.iat[i],
                               "phase": "I" if ph1.iat[i] else "II", "sensor": s, "rule": rule,
                               "value": x_raw[i], "z": z[i], "role": "top" if s in top else "control"})
        x1 = x[ph1.values]
        x1 = x1[~np.isnan(x1)]
        obs2 = alarm_rate(z[~ph1.values])
        lim_rows.append({"sensor": s, "role": "top" if s in top else "control", **{k: lim[k] for k in
                         ["center", "sigma", "lcl", "ucl", "n_phase1_used"]},
                         "skew_raw_phase1": float(stats.skew(x_raw[obs1])), "skew_transformed_phase1": float(stats.skew(x1)),
                         "yj_lambda": float(pt.lambdas_[0]), "lag1_autocorr_phase1": phi,
                         "chart_type": mode,
                         "lag1_autocorr_charted": float(pd.Series(y1).autocorr(1)),
                         **{f"phaseII_rate_{k}": obs2[k] for k in RULES},
                         **{f"perm_null_rate_{k}": perm[j] for j, k in enumerate(RULES)},
                         "calibrated_WE1": bool(perm[0] <= 3 * THEORY_WE1),
                         **{f"holdout_rate_{k}": hold[j] for j, k in enumerate(RULES)}})
        # proxy-spec capability
        lsl, usl = np.nanpercentile(x1, [0.135, 99.865])          # proxy spec in transformed space
        for period, mask in [("Phase I (train)", ph1.values), ("Phase II (val+test)", ~ph1.values)]:
            c = capability(x[mask], lsl, usl, lim_x["sigma"])
            cap_rows.append({"sensor": s, "period": period, "proxy_lsl": inv(lsl), "proxy_usl": inv(usl), **c,
                             "spec_type": "proxy (Phase-I percentiles)"})
        # chart
        fig, ax = plt.subplots(figsize=(11, 3.2))
        anyf = np.any([flags[r] for r in RULES], axis=0)
        if "probability" in mode:   # normal-score chart: limits at +-1/2/3
            yy, lines, unit = z, {"ucl": 3, "lcl": -3, "center": 0}, "normal score (Phase-I percentile)"
            sig = [1, -1, 2, -2]
        elif use_ar:   # residual chart: limits live on the residual scale
            yy, lines, unit = y, {k: lim[k] for k in ("ucl", "lcl", "center")}, "AR(1) residual (YJ scale)"
            sig = [lim["center"] + sg * k * lim["sigma"] for k in (1, 2) for sg in (1, -1)]
        else:        # value chart: back-transform limits to original units
            yy, lines, unit = x_raw, {k: inv(lim[k]) for k in ("ucl", "lcl", "center")}, "original units"
            sig = [inv(lim["center"] + sg * k * lim["sigma"]) for k in (1, 2) for sg in (1, -1)]
        ax.plot(df.time, yy, ".", ms=3, color="#4c72b0", label="value")
        for k, col in [("ucl", "r"), ("lcl", "r"), ("center", "g")]:
            ax.axhline(lines[k], color=col, lw=1, ls="--" if k != "center" else "-")
        for v in sig:
            ax.axhline(v, color="grey", lw=.4, ls=":")
        ax.plot(df.time[anyf], yy[anyf], "o", mfc="none", mec="orange", ms=5, label="WE alert")
        ax.plot(df.time[df.fail == 1], yy[df.fail.values == 1], "x", color="k", ms=4, label="failed run")
        ax.axvline(df.time[~ph1].min(), color="purple", lw=1)
        ax.set(ylabel=unit, title=f"{s} ({'top' if s in top else 'control'}) | "
               f"{mode} | Phase I = train, purple = Phase II")
        ax.legend(loc="upper left", fontsize=7, ncol=4)
        fig.tight_layout(); fig.savefig(FIG / f"spc_{s}.png", dpi=110); plt.close(fig)

    # iid-normal null for the same length (theoretical-shape baseline)
    zn = rng.normal(size=(200, (~ph1).sum()))
    iid = {k: float(np.mean([western_electric(r)[k].mean() for r in zn])) for k in RULES}

    A = pd.DataFrame(alerts)
    L = pd.DataFrame(lim_rows)
    C = pd.DataFrame(cap_rows)
    A.to_parquet(TAB / "spc_alerts.parquet", index=False)
    L.to_csv(TAB / "spc_limits.csv", index=False)
    C.to_parquet(TAB / "cpk_table.parquet", index=False)

    # Alert-to-failure (Phase II only, top sensors): do runs with alerts fail more?
    ph2 = df[~ph1].copy()
    a2 = A[(A.phase == "II") & (A.role == "top")]
    ph2["has_alert"] = ph2.run_id.isin(a2.run_id).astype(int)
    t = pd.crosstab(ph2.has_alert, ph2.fail).reindex(index=[0, 1], columns=[0, 1], fill_value=0)
    orr, p = stats.fisher_exact(t.values)
    # Same on Phase I (in-sample for the limits, but labels unused) adjusted for time
    full = df.copy()
    full["has_alert"] = full.run_id.isin(A[A.role == "top"].run_id).astype(int)
    full["days"] = (full.time - full.time.min()).dt.total_seconds() / 86400
    lr = sm.Logit(full.fail, sm.add_constant(full[["has_alert", "days"]])).fit(disp=0)

    summary = {
        "signals_top": top, "signals_control": ctrl,
        "skipped_as_duplicates": getattr(pick_signals, "skipped", {}),
        "chart_types": L.set_index("sensor").chart_type.to_dict(),
        "all_calibrated_WE1": bool(L.calibrated_WE1.all()),
        "holdout_rate_mean": {k: float(L[f"holdout_rate_{k}"].mean()) for k in RULES},
        "holdout_rate_max_WE1": float(L["holdout_rate_WE1"].max()),
        "alerts_total": len(A), "alerts_by_rule_phaseII": A[A.phase == "II"].rule.value_counts().to_dict(),
        "alert_rate_phaseII_mean_over_sensors": {k: float(L[f"phaseII_rate_{k}"].mean()) for k in RULES},
        "expected_rate_iid_normal": iid,
        "expected_rate_permuted_phase1_mean": {k: float(L[f"perm_null_rate_{k}"].mean()) for k in RULES},
        "phaseII_runs": int(len(ph2)), "phaseII_runs_with_top_alert": int(ph2.has_alert.sum()),
        "phaseII_fail_rate_with_alert": float(ph2.fail[ph2.has_alert == 1].mean()) if ph2.has_alert.any() else None,
        "phaseII_fail_rate_without_alert": float(ph2.fail[ph2.has_alert == 0].mean()),
        "phaseII_fisher": {"odds_ratio": float(orr), "p": float(p), "table": t.values.tolist()},
        "all_periods_logit_alert_adj_time": {"odds_ratio": float(np.exp(lr.params["has_alert"])),
                                             "p": float(lr.pvalues["has_alert"])},
        "cpk_phaseII_proxy": C[C.period.str.startswith("Phase II")].set_index("sensor").cpk.round(3).to_dict(),
        "ppk_phaseII_proxy": C[C.period.str.startswith("Phase II")].set_index("sensor").ppk.round(3).to_dict(),
    }
    (TAB / "spc_summary.json").write_text(json.dumps(summary, indent=1, default=float))
    print(json.dumps(summary, indent=1, default=float))
    print(L[["sensor", "chart_type", "lag1_autocorr_charted",
         "perm_null_rate_WE1", "holdout_rate_WE1", "holdout_rate_WE4", "phaseII_rate_WE1", "phaseII_rate_WE4"]].round(4).to_string())


if __name__ == "__main__":
    run()
