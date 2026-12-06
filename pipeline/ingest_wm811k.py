"""Ingest WM-811K (LSWMD.pkl) safely and convert it once to Parquet + NPZ.

Why a custom unpickler: the file is a Python-2 / pandas-0.x pickle. Modern pandas can't load it
(module `pandas.indexes` no longer exists), and unpickling an unknown file can execute code.
An opcode scan showed it only references the pandas/numpy classes in ALLOW, so we permit
exactly those and block everything else.

Outputs
  interim/wm_meta.parquet      all 811,457 wafers: ids, lot, label, original shape, fail stats
  interim/wm_maps_64.npz       labeled maps only, resized to 64x64 uint8 (0/1/2), aligned by wafer_id
"""
import importlib
import pickle
import cv2
import numpy as np
import pandas as pd
from config import WM811K_PKL, INTERIM, MAP_SIZE

REMAP = {"pandas.indexes.base": "pandas.core.indexes.base",
         "pandas.indexes.range": "pandas.core.indexes.range",
         "__builtin__": "builtins"}
ALLOW = {("pandas.core.frame", "DataFrame"), ("pandas.core.internals", "BlockManager"),
         ("pandas.indexes.base", "_new_Index"), ("pandas.indexes.base", "Index"),
         ("pandas.indexes.range", "RangeIndex"), ("numpy.core.multiarray", "_reconstruct"),
         ("numpy.core.multiarray", "scalar"), ("numpy", "ndarray"), ("numpy", "dtype"),
         ("__builtin__", "slice")}


class SafeUnpickler(pickle.Unpickler):
    def find_class(self, module, name):
        if (module, name) not in ALLOW:
            raise pickle.UnpicklingError(f"blocked global: {module}.{name}")
        if (module, name) == ("pandas.core.internals", "BlockManager"):
            from pandas.core.internals import BlockManager
            return BlockManager
        return getattr(importlib.import_module(REMAP.get(module, module)), name)


def _unwrap(v):
    """Labels are stored as nested arrays: [['Center']] -> 'Center', [] -> None."""
    if isinstance(v, np.ndarray):
        return v.ravel()[0] if v.size else None
    return v


def resize_nearest(m: np.ndarray, size: int = MAP_SIZE) -> np.ndarray:
    """Nearest-neighbour keeps values in {0,1,2}. Bilinear would invent '1.5 dies'."""
    return cv2.resize(m.astype(np.uint8), (size, size), interpolation=cv2.INTER_NEAREST)


def load_raw() -> pd.DataFrame:
    with open(WM811K_PKL, "rb") as f:
        return SafeUnpickler(f, encoding="latin1").load()


if __name__ == "__main__":
    df = load_raw()
    df["failureType"] = df["failureType"].map(_unwrap)
    df["trianTestLabel"] = df["trianTestLabel"].map(_unwrap)

    maps = df["waferMap"].values
    meta = pd.DataFrame({
        "wafer_id": [f"W{i:06d}" for i in range(len(df))],
        "lot": df["lotName"].astype(str).values,
        "wafer_index": df["waferIndex"].astype(int).values,
        "die_size": df["dieSize"].values,
        "label": df["failureType"].values,                    # None = unlabeled
        "official_split": df["trianTestLabel"].values,
        "h": [m.shape[0] for m in maps],
        "w": [m.shape[1] for m in maps],
        "n_die": [int((m > 0).sum()) for m in maps],
        "n_fail": [int((m == 2).sum()) for m in maps],
        "values_ok": [bool(np.isin(np.unique(m), [0, 1, 2]).all()) for m in maps],
    })
    meta["fail_frac"] = meta["n_fail"] / meta["n_die"].replace(0, np.nan)
    meta.to_parquet(INTERIM / "wm_meta.parquet", index=False)

    lab_idx = np.flatnonzero(meta["label"].notna().values)
    X = np.stack([resize_nearest(maps[i]) for i in lab_idx])
    np.savez_compressed(INTERIM / "wm_maps_64.npz", maps=X, wafer_id=meta["wafer_id"].values[lab_idx])
    print(f"meta {meta.shape} | labeled maps {X.shape} {X.dtype} | values {np.unique(X)}")
