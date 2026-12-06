"""Flag val/test wafer maps that are EXACT copies of a training map.

Why: lot-grouping removes sibling leakage, but identical maps can still occur in different lots.
If a test map is pixel-identical to a training map, the model is graded on something it has
literally seen. We keep those rows (for transparency) but flag them, and the headline test
metric excludes them. Also flags maps whose identical twins carry different labels (label noise).
"""
import hashlib
import numpy as np
import pandas as pd
from config import INTERIM, PROCESSED

if __name__ == "__main__":
    lab = pd.read_parquet(PROCESSED / "wm_labeled_split.parquet")
    maps = np.load(INTERIM / "wm_maps_64.npz", allow_pickle=True)["maps"]
    lab["hash"] = [hashlib.md5(m.tobytes()).hexdigest() for m in maps]
    lab["hash"] = lab["hash"] + "_" + lab.h.astype(str) + "x" + lab.w.astype(str)

    train_hashes = set(lab.loc[lab.split == "train", "hash"])
    lab["dup_of_train"] = (lab.split != "train") & lab["hash"].isin(train_hashes)
    nlab = lab.groupby("hash").label.nunique()
    lab["label_conflict"] = lab["hash"].map(nlab) > 1
    lab.to_parquet(PROCESSED / "wm_labeled_split.parquet", index=False)

    print(pd.crosstab([lab.split, lab.label], lab.dup_of_train).loc[["val", "test"]])
    print("label-conflict rows:", int(lab.label_conflict.sum()))
    print(lab[lab.label_conflict].groupby("hash").label.agg(lambda s: sorted(set(s))).value_counts().head(10))
