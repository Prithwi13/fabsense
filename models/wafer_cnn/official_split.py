"""Secondary result on the OFFICIAL trianTestLabel split (PRD D-7), for comparison with papers.

Same features + XGBoost recipe as the baseline; val = 15% of official Training (lot-grouped).
Also measures whether the official split shares lots between train and test.
"""
import json
import numpy as np
from sklearn.model_selection import GroupShuffleSplit
import pandas as pd
from config import PROCESSED, TAB, WM_CLASSES, SEED
from models.wafer_cnn.train_baseline import get_features, downsample_none, fit, CLS
from models.wafer_cnn.evaluate import macro_f1, DEFECTS

if __name__ == "__main__":
    lab = pd.read_parquet(PROCESSED / "wm_labeled_split.parquet")
    F = get_features()
    y = lab.label.map(CLS).values
    off_tr = np.flatnonzero(lab.official_split.values == "Training")
    off_te = np.flatnonzero(lab.official_split.values == "Test")
    g = GroupShuffleSplit(1, test_size=0.15, random_state=SEED)
    a, b = next(g.split(off_tr, groups=lab.lot.values[off_tr]))
    tr_i, va_i = off_tr[a], off_tr[b]
    tr_i = lab.index.get_indexer(downsample_none(lab.iloc[tr_i], SEED))
    m = fit(F.values[tr_i], y[tr_i], F.values[va_i], y[va_i])
    pred = np.array(WM_CLASSES)[m.predict_proba(F.values[off_te]).argmax(1)]
    yt = lab.label.values[off_te]
    shared = np.isin(lab.lot.values[off_te], lab.lot.values[off_tr])
    rep = {"official_train_rows": int(len(off_tr)), "official_test_rows": int(len(off_te)),
           "macro_f1_9": macro_f1(yt, pred), "macro_f1_8_defects": macro_f1(yt, pred, DEFECTS),
           "share_of_official_test_wafers_whose_lot_is_in_official_train": float(shared.mean()),
           "macro_f1_9_on_unshared_lots_only": macro_f1(yt[~shared], pred[~shared]) if (~shared).any() else None}
    (TAB / "wm_official_split_results.json").write_text(json.dumps(rep, indent=1))
    print(json.dumps(rep, indent=1))
