"""Lot-grouped 5-fold cross-validation of BOTH wafer models (baseline and CNN) on identical folds.

Why: the headline uses one lot-grouped split + a lot bootstrap. Cross-validation shows how much the score
moves when different lots are held out, and gives a paired, fold-by-fold model comparison.

Protocol per fold (k = 1..5):
- test = fold k (whole lots); inside the other 4 folds a lot-grouped 1/8 becomes val (early stopping,
  model selection, prior-correction tau); the rest is train.
- test maps pixel-identical to a map in that fold's train are excluded (same rule as the headline).
- Baseline: identical to train_baseline.fit. CNN: identical recipe to train_cnn, but EPOCHS_CV = 10
  (5 x 20 epochs would take ~2 h on a laptop GPU). This budget is stated next to every CV number.
Every labeled wafer is tested exactly once (out-of-fold), so pooled OOF metrics use all 172,950 wafers.
"""
import json
import time
import xgboost  # noqa: F401  MUST come before torch on macOS (torch's libomp segfaults XGBoost; VERIFICATION F6)
import numpy as np
import pandas as pd
import torch
import torch.nn as nn
from scipy import stats
from sklearn.model_selection import StratifiedGroupKFold
from statsmodels.stats.contingency_tables import mcnemar
from config import PROCESSED, TAB, WM_CLASSES, SEED
from models.wafer_cnn.cnn import WaferCNN, one_hot, dihedral
from models.wafer_cnn.evaluate import macro_f1, DEFECTS
from models.wafer_cnn.train_baseline import get_features, downsample_none, fit as fit_baseline
from models.wafer_cnn.train_cnn import maps, DEV, NONE_CAP, MIN_PER_CLASS, BS, predict

EPOCHS_CV, K = 10, 5
CLS = {c: i for i, c in enumerate(WM_CLASSES)}
lab = pd.read_parquet(PROCESSED / "wm_labeled_split.parquet")
y_np = lab.label.map(CLS).values
y_t = torch.tensor(y_np)


def train_cnn_fold(tr, va, seed):
    torch.manual_seed(seed)
    rng = np.random.default_rng(seed)
    by_class = {c: tr[lab.label.values[tr] == c] for c in WM_CLASSES}

    def epoch_idx():
        parts = []
        for c, ix in by_class.items():
            if c == "none":
                parts.append(rng.choice(ix, min(NONE_CAP, len(ix)), replace=False))
            elif len(ix) < MIN_PER_CLASS:
                parts.append(np.r_[ix, rng.choice(ix, MIN_PER_CLASS - len(ix), replace=True)])
            else:
                parts.append(ix)
        out = np.concatenate(parts); rng.shuffle(out); return out
    model = WaferCNN().to(DEV)
    opt = torch.optim.AdamW(model.parameters(), lr=2e-3, weight_decay=1e-4)
    steps = EPOCHS_CV * int(np.ceil(len(epoch_idx()) / BS))
    sched = torch.optim.lr_scheduler.OneCycleLR(opt, max_lr=2e-3, total_steps=steps)
    lossf = nn.CrossEntropyLoss(label_smoothing=0.05)
    best = (-1, None)
    yv = lab.label.values[va]
    for ep in range(EPOCHS_CV):
        model.train()
        ei = epoch_idx()
        for i in range(0, len(ei), BS):
            b = ei[i:i + BS]
            loss = lossf(model(dihedral(one_hot(maps[b]).to(DEV))), y_t[b].to(DEV))
            opt.zero_grad(); loss.backward(); opt.step(); sched.step()
        lv, _ = predict(model, va)
        f = macro_f1(yv, np.array(WM_CLASSES)[lv.argmax(1).numpy()])
        if f > best[0]:
            best = (f, {k: v.detach().clone() for k, v in model.state_dict().items()})
    model.load_state_dict(best[1])
    # prior correction tuned on fold-val (same as eval_cnn)
    n_ep = np.array([min(NONE_CAP, len(by_class["none"])) if c == "none" else max(len(by_class[c]), MIN_PER_CLASS)
                     for c in WM_CLASSES], float)
    pi_nat = np.array([(lab.label.values[tr] == c).mean() for c in WM_CLASSES])
    lr_ = torch.tensor(np.log(pi_nat / (n_ep / n_ep.sum())), dtype=torch.float32)
    lv, _ = predict(model, va)
    taus = np.round(np.arange(0, 1.51, 0.1), 2)
    tau = max(taus, key=lambda t: macro_f1(yv, np.array(WM_CLASSES)[(lv + t * lr_).argmax(1).numpy()]))
    return model, lr_, float(tau)


if __name__ == "__main__":
    F = get_features().values
    outer = StratifiedGroupKFold(n_splits=K, shuffle=True, random_state=SEED)
    oof = pd.DataFrame({"wafer_id": lab.wafer_id, "lot": lab.lot, "label": lab.label, "fold": -1,
                        "dup_of_fold_train": False, "pred_base": None, "pred_cnn": None})
    folds = []
    for k, (rest, te) in enumerate(outer.split(np.zeros(len(lab)), y_np, groups=lab.lot.values)):
        t0 = time.time()
        inner = StratifiedGroupKFold(n_splits=8, shuffle=True, random_state=SEED + k)
        tr_rel, va_rel = next(inner.split(np.zeros(len(rest)), y_np[rest], groups=lab.lot.values[rest]))
        tr, va = rest[tr_rel], rest[va_rel]
        assert not set(lab.lot.values[te]) & set(lab.lot.values[rest]), "lot leak"
        dup = lab.hash.values[te]
        dup = np.isin(dup, lab.hash.values[tr])
        # baseline
        tr_b = downsample_none(lab.iloc[tr], SEED + k)
        mb = fit_baseline(F[tr_b], y_np[tr_b], F[va], y_np[va])
        pb = np.array(WM_CLASSES)[mb.predict_proba(F[te]).argmax(1)]
        print(f"fold {k + 1}: baseline done ({(time.time() - t0) / 60:.1f} min), training CNN", flush=True)
        # CNN
        model, lr_, tau = train_cnn_fold(tr, va, SEED + k)
        lt, _ = predict(model, te)
        pc = np.array(WM_CLASSES)[(lt + tau * lr_).argmax(1).numpy()]
        # assign column by column: np.c_ would turn every value (incl. the bool flag) into strings
        oof.loc[te, "fold"] = k
        oof.loc[te, "dup_of_fold_train"] = dup
        oof.loc[te, "pred_base"] = pb
        oof.loc[te, "pred_cnn"] = pc
        keep = ~dup
        yt = lab.label.values[te][keep]
        row = {"fold": k + 1, "test_wafers": int(keep.sum()), "excluded_dups": int(dup.sum()),
               "test_lots": int(len(set(lab.lot.values[te]))), "near_full_in_test": int((yt == "Near-full").sum()),
               "baseline_macro_f1_9": macro_f1(yt, pb[keep]), "cnn_macro_f1_9": macro_f1(yt, pc[keep]),
               "baseline_macro_f1_8": macro_f1(yt, pb[keep], DEFECTS), "cnn_macro_f1_8": macro_f1(yt, pc[keep], DEFECTS),
               "cnn_tau": tau, "minutes": (time.time() - t0) / 60}
        folds.append(row)
        print(row, flush=True)
    fd = pd.DataFrame(folds)
    oof.to_parquet(TAB / "wm_cv_oof_predictions.parquet", index=False)
    assert (oof.fold >= 0).all() and oof.dup_of_fold_train.dtype == bool
    o = oof[~oof.dup_of_fold_train]
    diff = fd.cnn_macro_f1_9 - fd.baseline_macro_f1_9
    okc, okb = (o.pred_cnn == o.label).values, (o.pred_base == o.label).values
    tbl = [[int((okc & okb).sum()), int((okc & ~okb).sum())], [int((~okc & okb).sum()), int((~okc & ~okb).sum())]]
    per_class = pd.DataFrame({
        m: {c: float(np.mean([macro_f1(o[o.fold == f].label, o[o.fold == f][f"pred_{m}"], [c]) for f in range(K)]))
            for c in WM_CLASSES} for m in ("base", "cnn")})
    per_class_sd = pd.DataFrame({
        m: {c: float(np.std([macro_f1(o[o.fold == f].label, o[o.fold == f][f"pred_{m}"], [c]) for f in range(K)], ddof=1))
            for c in WM_CLASSES} for m in ("base", "cnn")})
    R = {"protocol": __doc__.strip().splitlines()[0], "k": K, "cnn_epochs_per_fold": EPOCHS_CV, "folds": folds,
         "baseline_macro_f1_9_mean_sd": [float(fd.baseline_macro_f1_9.mean()), float(fd.baseline_macro_f1_9.std(ddof=1))],
         "cnn_macro_f1_9_mean_sd": [float(fd.cnn_macro_f1_9.mean()), float(fd.cnn_macro_f1_9.std(ddof=1))],
         "cnn_minus_baseline_per_fold": diff.round(4).tolist(),
         "cnn_better_in_folds": int((diff > 0).sum()),
         "paired_t_test_over_folds": dict(zip(["t", "p"], map(float, stats.ttest_rel(fd.cnn_macro_f1_9, fd.baseline_macro_f1_9)))),
         "pooled_oof": {"wafers": int(len(o)), "baseline_macro_f1_9": macro_f1(o.label, o.pred_base),
                        "cnn_macro_f1_9": macro_f1(o.label, o.pred_cnn),
                        "mcnemar_table_[cnn_ok][base_ok]": tbl,
                        "mcnemar_p": float(mcnemar(tbl, exact=False, correction=True).pvalue)},
         "per_class_f1_mean": per_class.round(4).to_dict(), "per_class_f1_sd": per_class_sd.round(4).to_dict()}
    (TAB / "wm_cv_results.json").write_text(json.dumps(R, indent=1, default=float))
    print(json.dumps({k: v for k, v in R.items() if k not in ("folds",)}, indent=1, default=float))
