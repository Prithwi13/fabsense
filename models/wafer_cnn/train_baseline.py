"""Baseline: hand-crafted spatial features + XGBoost (PRD D-2).

Imbalance handling: 'none' is downsampled in TRAIN only to 3x the largest defect class, and the
remaining classes get balanced sample weights. Test keeps its natural distribution.
Also runs the LEAKAGE experiment: the same model on a random (non-lot-grouped) split, to measure
how much a random split would inflate the score.
"""
import json
import numpy as np
import pandas as pd
from joblib import Parallel, delayed
from sklearn.model_selection import train_test_split
from sklearn.utils.class_weight import compute_sample_weight
from xgboost import XGBClassifier
from config import INTERIM, PROCESSED, TAB, FIG, MODELS, WM_CLASSES, SEED
from models.wafer_cnn.features_baseline import features, NAMES
from models.wafer_cnn.evaluate import full_report, plot_confusion, macro_f1

ART = MODELS / "wafer_cnn" / "artifacts"
ART.mkdir(parents=True, exist_ok=True)
FEAT_PATH = PROCESSED / "wm_features.parquet"
CLS = {c: i for i, c in enumerate(WM_CLASSES)}


def get_features():
    if FEAT_PATH.exists():
        return pd.read_parquet(FEAT_PATH)
    maps = np.load(INTERIM / "wm_maps_64.npz", allow_pickle=True)["maps"]
    F = Parallel(n_jobs=10, batch_size=512)(delayed(features)(m) for m in maps)
    F = pd.DataFrame(np.stack(F), columns=NAMES)
    F.to_parquet(FEAT_PATH, index=False)
    return F


def downsample_none(idx_df, rng):
    cap = 3 * idx_df[idx_df.label != "none"].label.value_counts().max()
    none = idx_df[idx_df.label == "none"]
    keep = none.sample(n=min(cap, len(none)), random_state=rng) if len(none) > cap else none
    return pd.concat([idx_df[idx_df.label != "none"], keep]).index.values


def fit(Xtr, ytr, Xva, yva):
    m = XGBClassifier(n_estimators=1500, max_depth=6, learning_rate=0.08, subsample=0.8, colsample_bytree=0.8,
                      objective="multi:softprob", num_class=9, eval_metric="mlogloss",
                      early_stopping_rounds=50, tree_method="hist", random_state=SEED, n_jobs=10, verbosity=0)
    m.fit(Xtr, ytr, sample_weight=compute_sample_weight("balanced", ytr), eval_set=[(Xva, yva)], verbose=False)
    return m


if __name__ == "__main__":
    lab = pd.read_parquet(PROCESSED / "wm_labeled_split.parquet")
    F = get_features()
    y = lab.label.map(CLS).values
    tr_i = downsample_none(lab[lab.split == "train"], SEED)
    va_i = np.flatnonzero(lab.split.values == "val")
    te_i = np.flatnonzero(lab.split.values == "test")
    m = fit(F.values[tr_i], y[tr_i], F.values[va_i], y[va_i])
    prob = m.predict_proba(F.values[te_i])
    test = lab.iloc[te_i][["wafer_id", "lot", "label", "dup_of_train"]].copy()
    test["pred"] = [WM_CLASSES[k] for k in prob.argmax(1)]
    rep, pc = full_report("features+XGBoost", test)
    rep["best_iteration"] = int(m.best_iteration)
    rep["train_rows_after_none_downsampling"] = int(len(tr_i))
    plot_confusion(test[~test.dup_of_train].label, test[~test.dup_of_train].pred,
                   "Baseline (features+XGBoost), lot-grouped test", FIG / "wm_confusion_baseline.png")
    pc.to_csv(TAB / "wm_baseline_per_class.csv", index=False)
    np.save(ART / "baseline_test_proba.npy", prob)
    m.save_model(ART / "baseline_xgb.json")
    imp = pd.Series(m.feature_importances_, index=NAMES).sort_values(ascending=False)
    rep["top_features_gain"] = imp.head(10).round(4).to_dict()

    # Leakage experiment: same model, RANDOM stratified split of the same labeled pool, same sizes
    idx = np.arange(len(lab))
    r_tr, r_te = train_test_split(idx, test_size=len(te_i), stratify=lab.label, random_state=SEED)
    r_tr, r_va = train_test_split(r_tr, test_size=len(va_i), stratify=lab.label.values[r_tr], random_state=SEED)
    r_tr = downsample_none(lab.iloc[r_tr], SEED)
    r_tr = lab.index.get_indexer(r_tr)
    mr = fit(F.values[r_tr], y[r_tr], F.values[r_va], y[r_va])
    pr_ = np.array(WM_CLASSES)[mr.predict_proba(F.values[r_te]).argmax(1)]
    rep["leakage_experiment"] = {
        "random_split_macro_f1_9": macro_f1(lab.label.values[r_te], pr_),
        "lot_grouped_macro_f1_9_incl_dups": rep["macro_f1_9_incl_dups"],
        "share_of_random_test_lots_also_in_train": float(np.isin(lab.lot.values[r_te], lab.lot.values[r_tr]).mean()),
    }
    (TAB / "wm_baseline_results.json").write_text(json.dumps(rep, indent=1))
    print(json.dumps(rep, indent=1)); print(pc.round(3).to_string())
