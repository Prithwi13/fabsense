"""SECOM cleaner, fitted on the TRAINING period only (PRD P-4).

Steps and why:
1. Drop sensors >50% missing in train  - too little signal to impute credibly.
2. Drop sensors constant in train      - zero variance means zero information for the model.
3. Add one indicator per co-missing block - a block of sensors going blank together means a
   tool/station was skipped; that event itself may relate to failure, and one flag per block
   avoids dozens of redundant flags.
4. Median-impute (optional)            - robust to the heavy tails seen in many sensors.
   XGBoost handles NaN natively, so it uses impute=False; linear models and SPC use impute=True.
"""
import hashlib
import json
import numpy as np
import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin
from config import MAX_MISSING_FRAC, PROCESSED, TAB


def sensor_cols(df):
    return [c for c in df.columns if c.startswith("s") and c[1:].isdigit()]


class SecomCleaner(BaseEstimator, TransformerMixin):
    def __init__(self, max_missing=MAX_MISSING_FRAC, impute=True, block_min_frac=0.01):
        self.max_missing, self.impute, self.block_min_frac = max_missing, impute, block_min_frac

    def fit(self, X, y=None):
        X = pd.DataFrame(X)[sensor_cols(X)]
        miss, nun = X.isna().mean(), X.nunique(dropna=True)
        self.dropped_missing_ = sorted(miss.index[miss > self.max_missing])
        self.dropped_constant_ = sorted(set(nun.index[nun <= 1]) - set(self.dropped_missing_))
        self.keep_ = [c for c in X.columns if c not in self.dropped_missing_ + self.dropped_constant_]
        groups = {}
        for c in X.columns:                      # blocks judged on all sensors, incl. dropped ones
            if miss[c] >= self.block_min_frac:
                key = hashlib.md5(np.packbits(X[c].isna().values).tobytes()).hexdigest()
                groups.setdefault(key, []).append(c)
        self.blocks_ = {f"miss_block_{i:02d}": g for i, g in
                        enumerate(sorted([g for g in groups.values() if len(g) >= 2], key=len, reverse=True))}
        self.medians_ = X[self.keep_].median()
        return self

    def transform(self, X):
        X = pd.DataFrame(X)
        out = X[self.keep_].copy()
        if self.impute:
            out = out.fillna(self.medians_)
        flags = pd.DataFrame({name: X[cols[0]].isna().astype(np.int8)  # block flag = representative is NaN
                              for name, cols in self.blocks_.items()}, index=X.index)
        return pd.concat([out, flags], axis=1)

    def summary(self):
        return {"kept_sensors": len(self.keep_), "dropped_missing": len(self.dropped_missing_),
                "dropped_constant": len(self.dropped_constant_),
                "blocks": {k: v for k, v in self.blocks_.items()}}


if __name__ == "__main__":
    df = pd.read_parquet(PROCESSED / "secom_split.parquet")
    tr = df[df.split == "train"]
    for impute in (True, False):
        cl = SecomCleaner(impute=impute).fit(tr)
        X = cl.transform(df)
        out = pd.concat([df[["run_id", "time", "fail", "split"]], X], axis=1)
        name = "secom_clean_imputed.parquet" if impute else "secom_clean_nan.parquet"
        out.to_parquet(PROCESSED / name, index=False)
        assert not impute or not X.isna().any().any(), "imputed table must have no NaN"
    s = cl.summary()
    (TAB / "secom_cleaning_summary.json").write_text(json.dumps(s, indent=1))
    print({k: v for k, v in s.items() if k != "blocks"}, "| blocks:", {k: len(v) for k, v in s["blocks"].items()})
    print("final feature columns:", X.shape[1])
