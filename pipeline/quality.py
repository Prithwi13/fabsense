"""Automated data-quality checks. Every check is computed, never assumed.

Each check returns (name, status, detail). Status:
  PASS  - an expectation that must hold (pipeline stops on FAIL)
  INFO  - a measured property we report and design around (not a pass/fail condition)
Writes reports/data_quality.md and reports/tables/quality_checks.csv.
"""
import hashlib
import sys
import numpy as np
import pandas as pd
from config import INTERIM, PROCESSED, REPORTS, TAB, MAX_MISSING_FRAC, WM_CLASSES

checks = []


def check(name, ok, detail=""):
    checks.append({"check": name, "status": "PASS" if ok else "FAIL", "detail": detail})


def info(name, detail):
    checks.append({"check": name, "status": "INFO", "detail": detail})


def missing_blocks(X: pd.DataFrame, min_frac=0.01):
    """Group columns whose missing-value pattern is IDENTICAL (same rows blank)."""
    miss = X.isna()
    cols = [c for c in X.columns if miss[c].mean() >= min_frac]
    groups = {}
    for c in cols:
        key = hashlib.md5(np.packbits(miss[c].values).tobytes()).hexdigest()
        groups.setdefault(key, []).append(c)
    return [g for g in groups.values()]


def secom_checks():
    df = pd.read_parquet(PROCESSED / "secom_split.parquet")
    S = df.filter(regex=r"^s\d{3}$")
    check("SECOM rows = 1567", len(df) == 1567, str(len(df)))
    check("SECOM sensors = 590", S.shape[1] == 590, str(S.shape[1]))
    check("SECOM failures = 104", int(df.fail.sum()) == 104, str(int(df.fail.sum())))
    check("SECOM time range Jul-Oct 2008",
          df.time.min() >= pd.Timestamp("2008-07-01") and df.time.max() <= pd.Timestamp("2008-10-31"),
          f"{df.time.min()} -> {df.time.max()}")
    check("SECOM sorted by time", df.time.is_monotonic_increasing)
    check("SECOM no infinite values", not np.isinf(S.to_numpy(dtype=float, na_value=0)).any())
    info("SECOM original file order == time order", str(bool((df.orig_row.diff().dropna() > 0).all())))
    info("SECOM duplicate timestamps", int(df.time.duplicated().sum()))
    info("SECOM fully duplicated sensor rows", int(S.duplicated().sum()))

    tr = S[df.split == "train"]
    miss = tr.isna().mean()
    nun = tr.nunique(dropna=True)
    info("SECOM cells missing (all data)", f"{S.isna().values.mean():.2%}")
    info("SECOM rows with >=1 missing", f"{S.isna().any(axis=1).sum()} / {len(S)}")
    info(f"SECOM sensors >{MAX_MISSING_FRAC:.0%} missing (train)", int((miss > MAX_MISSING_FRAC).sum()))
    info("SECOM constant sensors (train)", int((nun <= 1).sum()))
    info("SECOM constant in train but varying later",
         int(((nun <= 1) & (S.nunique(dropna=True) > 1)).sum()))
    blocks = missing_blocks(S)
    sizes = sorted([len(b) for b in blocks if len(b) > 1], reverse=True)
    info("SECOM co-missing blocks (>=2 sensors, identical NaN rows)", f"{len(sizes)} blocks, sizes {sizes}")
    for s in ["train", "val", "test"]:
        d = df[df.split == s]
        info(f"SECOM {s}", f"n={len(d)} fails={int(d.fail.sum())} rate={d.fail.mean():.1%} "
                           f"{d.time.min():%Y-%m-%d} -> {d.time.max():%Y-%m-%d}")
    check("SECOM splits are time-disjoint",
          df[df.split == "train"].time.max() <= df[df.split == "val"].time.min()
          and df[df.split == "val"].time.max() <= df[df.split == "test"].time.min())


def wm_checks():
    meta = pd.read_parquet(INTERIM / "wm_meta.parquet")
    lab = pd.read_parquet(PROCESSED / "wm_labeled_split.parquet")
    z = np.load(INTERIM / "wm_maps_64.npz", allow_pickle=True)
    maps, ids = z["maps"], z["wafer_id"]
    check("WM rows = 811,457", len(meta) == 811457, f"{len(meta):,}")
    check("WM labeled = 172,950", len(lab) == 172950, f"{len(lab):,}")
    check("WM all map values in {0,1,2}", bool(meta.values_ok.all()))
    check("WM labels in known 9 classes", set(lab.label) == set(WM_CLASSES), str(sorted(set(lab.label))))
    check("WM resized maps aligned with labels", np.array_equal(ids, lab.wafer_id.values))
    check("WM resized values in {0,1,2}", set(np.unique(maps)) <= {0, 1, 2})
    check("WM wafer_index in 1..25", meta.wafer_index.between(1, 25).all(),
          f"{meta.wafer_index.min()}..{meta.wafer_index.max()}")
    info("WM maps with zero dies", int((meta.n_die == 0).sum()))
    info("WM distinct original shapes", int(meta[["h", "w"]].drop_duplicates().shape[0]))
    info("WM duplicate (lot, wafer_index) pairs", int(meta.duplicated(["lot", "wafer_index"]).sum()))
    info("WM labeled lots", f"{lab.lot.nunique():,}")

    # Lot leakage guard: no lot in more than one split
    per_lot = lab.groupby("lot").split.nunique()
    check("WM no lot appears in two splits", bool((per_lot == 1).all()), f"violations={(per_lot > 1).sum()}")
    for s in ["train", "val", "test"]:
        info(f"WM {s} size", f"{(lab.split == s).sum():,} ({(lab.split == s).mean():.1%})")
    check("WM every class present in every split",
          bool((pd.crosstab(lab.label, lab.split) > 0).all().all()))

    # Exact duplicate maps (on the 64x64 version + original shape)
    h = pd.Series([hashlib.md5(m.tobytes()).hexdigest() for m in maps]) + \
        "_" + lab.h.astype(str).values + "x" + lab.w.astype(str).values
    lab = lab.assign(hash=h.values)
    dup = lab[lab.hash.duplicated(keep=False)]
    info("WM labeled maps sharing an identical map with another", f"{len(dup):,}")
    conflict = dup.groupby("hash").label.nunique()
    info("WM identical maps with DIFFERENT labels (label noise)", int((conflict > 1).sum()))
    cross = dup.groupby("hash").split.nunique()
    info("WM identical maps spread across splits", int((cross > 1).sum()))
    dd = dup[dup.label != "none"]
    info("  ...of which involve a defect class (not 'none')",
         int((dd.groupby("hash").split.nunique() > 1).sum()))
    lab[["wafer_id", "hash"]].to_parquet(PROCESSED / "wm_hash.parquet", index=False)


def write_report():
    t = pd.DataFrame(checks)
    t.to_csv(TAB / "quality_checks.csv", index=False)
    n_fail = (t.status == "FAIL").sum()
    lines = ["# Data quality report", "",
             f"Checks: **{(t.status == 'PASS').sum()} PASS, {n_fail} FAIL, {(t.status == 'INFO').sum()} INFO**", "",
             "| Check | Status | Detail |", "|---|---|---|"]
    lines += [f"| {r.check} | {r.status} | {r.detail} |" for r in t.itertuples()]
    (REPORTS / "data_quality.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    return n_fail


if __name__ == "__main__":
    secom_checks()
    wm_checks()
    sys.exit(1 if write_report() else 0)
