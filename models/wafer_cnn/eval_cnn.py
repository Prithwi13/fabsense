"""Evaluate the trained CNN (loads artifacts/cnn.pt). Separate from training so post-hoc steps never
require retraining, and every run is scored the same way.

Post-hoc steps, all fitted on VAL only:
1. Temperature scaling (calibrates confidence; argmax unchanged).
2. Logit adjustment for prior shift: training used balanced epochs (none capped at 8k, rare classes
   oversampled to 2k) but deployment sees the natural mix (85% none). Bayes-correct logits are
   z + tau * log(pi_natural / pi_train). pi_natural comes from the TRAIN split's natural label
   counts (no test information); tau in [0, 1.5] is chosen by val macro-F1. tau = 0 means no change.
Then: test report, McNemar vs baseline, map-size shortcut diagnostic, similar-wafer search.
"""
import json
import numpy as np
import pandas as pd
import torch
import torch.nn as nn
from statsmodels.stats.contingency_tables import mcnemar
from config import TAB, MODELS, WM_CLASSES, FIG
from models.wafer_cnn.cnn import WaferCNN
from models.wafer_cnn.train_cnn import (lab, idx, y, by_class, predict, ece, NONE_CAP, MIN_PER_CLASS, DEV)
from models.wafer_cnn.search import l2_normalize, knn
from models.wafer_cnn.operating import NONE, decide, escape_stats
from models.wafer_cnn.evaluate import full_report, plot_confusion, macro_f1

ART = MODELS / "wafer_cnn" / "artifacts"


def fit_temperature(logits, yt):
    logT = torch.zeros(1, requires_grad=True)
    o = torch.optim.LBFGS([logT], lr=0.1, max_iter=200)

    def closure():
        o.zero_grad()
        l = nn.functional.cross_entropy(logits / logT.exp(), yt)
        l.backward()
        return l
    o.step(closure)
    return float(logT.exp())


if __name__ == "__main__":
    model = WaferCNN().to(DEV)
    model.load_state_dict(torch.load(ART / "cnn.pt", map_location=DEV))
    lv, _ = predict(model, idx["val"])
    lt, et = predict(model, idx["test"])
    yv, yt = y[idx["val"]], y[idx["test"]]
    T = fit_temperature(lv, yv)

    # priors
    n_train_epoch = np.array([NONE_CAP if c == "none" else max(len(by_class[c]), MIN_PER_CLASS) for c in WM_CLASSES], float)
    pi_train = n_train_epoch / n_train_epoch.sum()
    nat = lab.label.values[idx["train"]]
    pi_nat = np.array([(nat == c).mean() for c in WM_CLASSES])
    log_ratio = torch.tensor(np.log(pi_nat / pi_train), dtype=torch.float32)
    yv_lab = lab.label.values[idx["val"]]
    taus = np.round(np.arange(0, 1.51, 0.1), 2)
    val_f1 = {float(t): macro_f1(yv_lab, np.array(WM_CLASSES)[(lv / T + t * log_ratio).argmax(1).numpy()]) for t in taus}
    tau = max(val_f1, key=val_f1.get)

    # Escape-averse operating point, chosen on VAL: fewest missed defects while macro-F1 stays within
    # 0.01 of the default (argmax) point. Why: in a fab a missed defect costs more than a re-inspection.
    pv = (lv / T + tau * log_ratio).softmax(1)
    f1_default_val = val_f1[tau]
    sweep = []
    for t in np.round(np.arange(0.50, 0.996, 0.01), 3):
        pr = np.array(WM_CLASSES)[decide(pv, t).numpy()]
        sweep.append({"t_none": float(t), "val_macro_f1": macro_f1(yv_lab, pr), **escape_stats(yv_lab, pr)})
    sweep = pd.DataFrame(sweep)
    ok = sweep[sweep.val_macro_f1 >= f1_default_val - 0.01]
    t_none = float(ok.sort_values(["escapes", "t_none"]).iloc[0].t_none)

    test = lab.iloc[idx["test"]][["wafer_id", "lot", "label", "dup_of_train", "h", "w"]].copy()
    adj = lt / T + tau * log_ratio
    p_cal = adj.softmax(1)
    test["pred"] = np.array(WM_CLASSES)[p_cal.argmax(1).numpy()]
    test["pred_no_adjust"] = np.array(WM_CLASSES)[lt.argmax(1).numpy()]
    test["confidence"] = p_cal.max(1).values.numpy()
    test["p_none"] = p_cal[:, NONE].numpy()
    test["pred_escape_averse"] = np.array(WM_CLASSES)[decide(p_cal, t_none).numpy()]
    rep, pc = full_report("CNN", test)
    rep_ea, pc_ea = full_report("CNN escape-averse", test, "pred_escape_averse")
    cl_ = test[~test.dup_of_train]
    rep["operating_points"] = {
        "chosen_on": "val: fewest escapes with val macro-F1 >= default - 0.01",
        "t_none": t_none,
        "default_argmax": {"macro_f1_9": rep["macro_f1_9"], **escape_stats(cl_.label, cl_.pred),
                           "escape_rate_by_class": cl_[cl_.label != "none"].groupby("label").pred.apply(lambda s: float((s == "none").mean())).round(3).to_dict()},
        "escape_averse": {"macro_f1_9": rep_ea["macro_f1_9"], "macro_f1_9_ci95": rep_ea["macro_f1_9_ci95"],
                          **escape_stats(cl_.label, cl_.pred_escape_averse),
                          "escape_rate_by_class": cl_[cl_.label != "none"].groupby("label").pred_escape_averse.apply(lambda s: float((s == "none").mean())).round(3).to_dict()},
        "val_sweep": sweep.round(4).to_dict("records")}
    pc_ea.to_csv(TAB / "wm_cnn_per_class_escape_averse.csv", index=False)
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(sweep.false_alarm_rate * 100, sweep.escape_rate * 100, "-", c="#4c72b0", label="val: sweep of the 'none' cut-off")
    for name_, col_, c_ in [("default (argmax)", "pred", "#c44e52"), (f"escape-averse (P(none) >= {t_none:.2f})", "pred_escape_averse", "#55a868")]:
        e_ = escape_stats(cl_.label, cl_[col_])
        ax.scatter(e_["false_alarm_rate"] * 100, e_["escape_rate"] * 100, s=60, c=c_, zorder=3, label=f"test, {name_}")
    ax.set(xlabel="false alarms: clean wafers sent to review (%)", ylabel="escapes: defect wafers missed (%)",
           title="CNN operating points: missed defects vs extra reviews")
    ax.legend(fontsize=8); fig.tight_layout(); fig.savefig(FIG / "wm_cnn_operating_points.png", dpi=130); plt.close(fig)
    rep_noadj, _ = full_report("CNN (no logit adjustment)", test, "pred_no_adjust")
    prev = json.loads((ART / "train_history.json").read_text())   # written by train_cnn
    hist = prev["history"]
    rep.update({"temperature": T, "logit_adjust_tau": tau, "val_macro_f1_by_tau": val_f1,
                "macro_f1_9_without_adjustment": rep_noadj["macro_f1_9"],
                "ece_test_raw": ece(lt.softmax(1), yt), "ece_test_final": ece(p_cal, yt),
                "params": sum(p.numel() for p in model.parameters()), "history": hist,
                "best_epoch": prev.get("best_epoch"), "val_macro_f1_best_epoch": prev.get("val_macro_f1_best"),
                "device": str(DEV)})
    pc.to_csv(TAB / "wm_cnn_per_class.csv", index=False)
    clean = test[~test.dup_of_train]
    plot_confusion(clean.label, clean.pred, "CNN, lot-grouped test (dups of train excluded)", FIG / "wm_confusion_cnn.png")

    # McNemar vs baseline on identical (deduplicated) test wafers
    bprob = np.load(ART / "baseline_test_proba.npy")
    bpred = np.array(WM_CLASSES)[bprob.argmax(1)]
    keep = ~test.dup_of_train.values
    c_ok, b_ok = (test.pred.values == test.label.values)[keep], (bpred == test.label.values)[keep]
    tbl = [[int((c_ok & b_ok).sum()), int((c_ok & ~b_ok).sum())], [int((~c_ok & b_ok).sum()), int((~c_ok & ~b_ok).sum())]]
    mc = mcnemar(tbl, exact=False, correction=True)
    rep["mcnemar_vs_baseline"] = {"table_[cnn_ok][base_ok]": tbl, "statistic": float(mc.statistic), "p": float(mc.pvalue)}

    # Map-size shortcut diagnostic: F1 on wafers whose original shape is RARE in train vs COMMON
    tr_shape = (lab.h.astype(str) + "x" + lab.w.astype(str)).values[idx["train"]]
    counts = pd.Series(tr_shape).value_counts()
    shape = (clean.h.astype(str) + "x" + clean.w.astype(str)).map(counts).fillna(0).values
    base_clean = bpred[keep]
    diag = {}
    for name_, m_ in [("rare_shape_<200_train_maps", shape < 200), ("common_shape_>=200", shape >= 200)]:
        dd = clean[m_]
        big = [c for c in WM_CLASSES if (dd.label == c).sum() >= 20]    # macro-F1 on 2-10 wafers is noise
        diag[name_] = {"n": int(m_.sum()), "defect_share": float((dd.label != "none").mean()),
                       "cnn_macro_f1_all_classes": macro_f1(dd.label, dd.pred),
                       "baseline_macro_f1_all_classes": macro_f1(dd.label, base_clean[m_]),
                       "classes_with_ge20": big,
                       "cnn_macro_f1_ge20": macro_f1(dd.label, dd.pred, big),
                       "baseline_macro_f1_ge20": macro_f1(dd.label, base_clean[m_], big),
                       "support": dd.label.value_counts().to_dict()}
    rep["size_shortcut_diagnostic"] = diag

    # Similar-wafer search over TRAIN embeddings
    _, etr = predict(model, idx["train"])
    xb = l2_normalize(etr.numpy())
    _, nn_ = knn(xb, et.numpy()[keep], 5)
    ytr_lab = lab.label.values[idx["train"]]
    qlab = test.label.values[keep]
    hits = (ytr_lab[nn_] == qlab[:, None]).mean(1)
    by_c = pd.Series(hits).groupby(qlab).mean()
    ptr = pd.Series(ytr_lab).value_counts(normalize=True)
    rep["similar_wafers"] = {"precision_at_5_micro": float(hits.mean()),
                             "precision_at_5_macro_over_classes": float(by_c.mean()),
                             "per_class": by_c.round(3).to_dict(),
                             "random_guess_macro": float(np.mean([ptr.get(c, 0) for c in WM_CLASSES]))}
    np.save(ART / "train_embeddings.npy", xb)
    np.save(ART / "train_embedding_ids.npy", lab.wafer_id.values[idx["train"]])
    (ART / "temperature.json").write_text(json.dumps({"T": T, "tau": tau, "log_ratio": log_ratio.tolist(), "t_none": t_none}))
    test.to_parquet(TAB / "wafer_test_predictions.parquet", index=False)
    (TAB / "wm_cnn_results.json").write_text(json.dumps(rep, indent=1, default=float))
    print(json.dumps({k: (v if k != "operating_points" else {kk: vv for kk, vv in v.items() if kk != "val_sweep"})
                      for k, v in rep.items() if k not in ("history", "val_macro_f1_by_tau")}, indent=1, default=float))
    print("val macro-F1 by tau:", {k: round(v, 4) for k, v in val_f1.items()})
    print(pc.round(3).to_string())
