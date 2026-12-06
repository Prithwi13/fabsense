"""Create the train/val/test splits ONCE and save them. Every later layer reads these files.

SECOM  -> time-ordered 70/15/15. Why: in a fab you train on the past and predict the future;
          a random split lets the model peek at future process states (we measured the
          optimism: ROC-AUC 0.72 random vs ~0.55 time-ordered in the exploration notebook).
WM-811K -> lot-grouped, stratified 70/15/15. Why: inside a lot, defective wafers usually share
          one pattern (median within-lot share = 100%), so wafers from one lot must not be
          split across train and test, or near-duplicates leak.
"""
import numpy as np
import pandas as pd
from sklearn.model_selection import StratifiedGroupKFold
from config import INTERIM, PROCESSED, SPLIT, SEED


def secom_split(n: int) -> np.ndarray:
    a, b = int(round(n * SPLIT["train"])), int(round(n * (SPLIT["train"] + SPLIT["val"])))
    s = np.empty(n, dtype=object)
    s[:a], s[a:b], s[b:] = "train", "val", "test"
    return s


def wm_split(meta_lab: pd.DataFrame, n_folds: int = 20) -> np.ndarray:
    """20 lot-grouped stratified folds -> 3 test (15%), 3 val (15%), 14 train (70%)."""
    sgkf = StratifiedGroupKFold(n_splits=n_folds, shuffle=True, random_state=SEED)
    fold = np.empty(len(meta_lab), dtype=int)
    for k, (_, te) in enumerate(sgkf.split(meta_lab, meta_lab["label"], groups=meta_lab["lot"])):
        fold[te] = k
    return np.where(fold < 3, "test", np.where(fold < 6, "val", "train"))


if __name__ == "__main__":
    sec = pd.read_parquet(INTERIM / "secom.parquet")
    assert sec["time"].is_monotonic_increasing
    sec["split"] = secom_split(len(sec))
    sec.to_parquet(PROCESSED / "secom_split.parquet", index=False)
    print(sec.groupby("split", sort=False).agg(n=("fail", "size"), fails=("fail", "sum"),
          fail_rate=("fail", "mean"), start=("time", "min"), end=("time", "max")))

    meta = pd.read_parquet(INTERIM / "wm_meta.parquet")
    lab = meta[meta["label"].notna()].reset_index(drop=True)
    lab["split"] = wm_split(lab)
    lab.to_parquet(PROCESSED / "wm_labeled_split.parquet", index=False)
    print(pd.crosstab(lab["label"], lab["split"], margins=True))
