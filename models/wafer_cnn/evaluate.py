"""Shared evaluation for wafer classifiers, so baseline and CNN are scored identically.

- Headline: macro-F1 over 9 classes on the lot-grouped TEST split, excluding maps that are exact
  copies of a training map (dup_of_train). Also reported: macro-F1 over the 8 defect classes, and
  on the full test split (with duplicates) for transparency.
- CIs: LOT-CLUSTER bootstrap. Why: wafers in a lot are correlated, so resampling single wafers
  would understate uncertainty. We resample whole lots.
"""
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.metrics import f1_score, precision_recall_fscore_support, confusion_matrix
from config import WM_CLASSES, SEED

DEFECTS = [c for c in WM_CLASSES if c != "none"]


def macro_f1(y, p, labels=WM_CLASSES):
    return float(f1_score(y, p, labels=labels, average="macro", zero_division=0))


def per_class(y, p):
    pr, rc, f1, sup = precision_recall_fscore_support(y, p, labels=WM_CLASSES, zero_division=0)
    return pd.DataFrame({"class": WM_CLASSES, "precision": pr, "recall": rc, "f1": f1, "support": sup})


def lot_bootstrap(y, p, lots, fn, reps=1000, seed=SEED):
    rng = np.random.default_rng(seed)
    y, p, lots = np.asarray(y), np.asarray(p), np.asarray(lots)
    uniq, inv = np.unique(lots, return_inverse=True)
    members = [np.flatnonzero(inv == i) for i in range(len(uniq))]
    vals = []
    for _ in range(reps):
        idx = np.concatenate([members[i] for i in rng.integers(0, len(uniq), len(uniq))])
        vals.append(fn(y[idx], p[idx]))
    return [float(np.percentile(vals, 2.5)), float(np.percentile(vals, 97.5))]


def per_class_ci(y, p, lots, reps=500, seed=SEED):
    rng = np.random.default_rng(seed)
    y, p, lots = np.asarray(y), np.asarray(p), np.asarray(lots)
    uniq, inv = np.unique(lots, return_inverse=True)
    members = [np.flatnonzero(inv == i) for i in range(len(uniq))]
    rows = []
    for _ in range(reps):
        idx = np.concatenate([members[i] for i in rng.integers(0, len(uniq), len(uniq))])
        rows.append(f1_score(y[idx], p[idx], labels=WM_CLASSES, average=None, zero_division=0))
    rows = np.array(rows)
    return pd.DataFrame({"class": WM_CLASSES, "f1_lo": np.percentile(rows, 2.5, 0), "f1_hi": np.percentile(rows, 97.5, 0)})


def full_report(name, df_test, pred_col="pred"):
    """df_test needs: label, lot, dup_of_train, pred."""
    clean = df_test[~df_test.dup_of_train]
    y, p, lots = clean.label.values, clean[pred_col].values, clean.lot.values
    pc = per_class(y, p).merge(per_class_ci(y, p, lots), on="class")
    return {
        "model": name,
        "test_rows_headline": int(len(clean)), "excluded_dup_of_train": int(df_test.dup_of_train.sum()),
        "macro_f1_9": macro_f1(y, p), "macro_f1_9_ci95": lot_bootstrap(y, p, lots, macro_f1),
        "macro_f1_8_defects": macro_f1(y, p, DEFECTS),
        "macro_f1_9_incl_dups": macro_f1(df_test.label.values, df_test[pred_col].values),
        "accuracy_for_reference_only": float((y == p).mean()),
    }, pc


def plot_confusion(y, p, title, path):
    cm = confusion_matrix(y, p, labels=WM_CLASSES)
    cmn = cm / cm.sum(1, keepdims=True)
    fig, ax = plt.subplots(figsize=(7.5, 6.5))
    ax.imshow(cmn, cmap="Blues", vmin=0, vmax=1)
    for i in range(len(WM_CLASSES)):
        for j in range(len(WM_CLASSES)):
            ax.text(j, i, f"{cmn[i, j]:.2f}\n({cm[i, j]})", ha="center", va="center", fontsize=6.5,
                    color="white" if cmn[i, j] > .6 else "black")
    ax.set_xticks(range(9), WM_CLASSES, rotation=45, ha="right"); ax.set_yticks(range(9), WM_CLASSES)
    ax.set(xlabel="predicted", ylabel="true", title=title)
    fig.tight_layout(); fig.savefig(path, dpi=130); plt.close(fig)
