"""Ingest SECOM from the original UCI zip into one tidy Parquet table.

Why the zip and not the Kaggle CSV: the CSV has 582 timestamps with day and month swapped
(verified). The zip's labels file is the source of truth for time.
"""
import zipfile
import numpy as np
import pandas as pd
from config import SECOM_ZIP, INTERIM


def load_secom() -> pd.DataFrame:
    with zipfile.ZipFile(SECOM_ZIP) as z:
        X = pd.read_csv(z.open("secom.data"), sep=" ", header=None)
        lab = pd.read_csv(z.open("secom_labels.data"), sep=" ", header=None, names=["label", "time"])
    assert len(X) == len(lab), "feature and label files must align row-for-row"
    X.columns = [f"s{c:03d}" for c in X.columns]          # s000..s589: explicit sensor ids
    df = pd.concat([lab, X], axis=1)
    df["time"] = pd.to_datetime(df["time"], format="%d/%m/%Y %H:%M:%S")  # day-first, verified
    df["fail"] = (df["label"] == 1).astype(np.int8)       # UCI: -1 pass, 1 fail
    df = df.drop(columns="label")
    df["orig_row"] = np.arange(len(df))                   # keep link to original file order
    df = df.sort_values(["time", "orig_row"], kind="stable").reset_index(drop=True)
    df.insert(0, "run_id", [f"R{i:04d}" for i in range(len(df))])
    return df


if __name__ == "__main__":
    df = load_secom()
    out = INTERIM / "secom.parquet"
    df.to_parquet(out, index=False)
    print(f"wrote {out}  shape={df.shape}  fails={df.fail.sum()}  "
          f"time={df.time.min()} -> {df.time.max()}  monotonic={df.time.is_monotonic_increasing}")
