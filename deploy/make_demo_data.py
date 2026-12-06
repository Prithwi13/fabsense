"""Write the small data set the hosted dashboard runs on (demo/, about 20 MB, committed to the repo).

    python -m deploy.make_demo_data        # needs the full pipeline outputs (make all)

The full wafer data (173K labeled 64x64 maps, 120K training embeddings, ~170 MB) is too large for a git repo.
The demo keeps:
- every wafer the dashboard lists (the first 200 deduplicated test wafers of each class) and every wafer in the
  copilot evaluation cases;
- a similar-wafer index of ALL defect training wafers plus 10,000 sampled clean ones (embeddings stored as float16);
- the wafer metadata of all 811K wafers (die counts, lots; no maps), so the lot pages are complete.
Everything else (models, result tables, figures) is already in the repo. Classification is unchanged; similar-wafer
search runs over the smaller index, so neighbours can differ from the full run (the dashboard says so).
"""
import json
import shutil
import duckdb
import numpy as np
import pandas as pd
from config import ROOT, TAB, SEED, MODELS

SRC = ROOT / "data"
OUT = ROOT / "demo"
N_CLEAN_INDEX = 10_000


def main():
    lab = pd.read_parquet(SRC / "processed" / "wm_labeled_split.parquet")
    maps = np.load(SRC / "interim" / "wm_maps_64.npz", allow_pickle=True)["maps"]
    art = MODELS / "wafer_cnn" / "artifacts"
    emb = np.load(art / "train_embeddings.npy")
    ids = np.load(art / "train_embedding_ids.npy", allow_pickle=True).astype(str)

    p = pd.read_parquet(TAB / "wafer_test_predictions.parquet")
    p = p[~p.dup_of_train]
    shown = set(p.groupby("label").head(200).wafer_id)                       # what api.service.test_wafer_ids lists
    cases = [json.loads(l) for l in (ROOT / "copilot" / "evals" / "cases.jsonl").read_text().splitlines()]
    shown |= {c["wafer_id"] for c in cases if c.get("wafer_id")}

    rng = np.random.default_rng(SEED)
    lab_by_id = lab.set_index("wafer_id").label
    idx_label = lab_by_id.reindex(ids).values
    defect = np.flatnonzero(idx_label != "none")
    clean = rng.choice(np.flatnonzero(idx_label == "none"), N_CLEAN_INDEX, replace=False)
    keep_idx = np.sort(np.concatenate([defect, clean]))

    keep = shown | set(ids[keep_idx])
    rows = np.flatnonzero(lab.wafer_id.isin(keep).values)
    missing = keep - set(lab.wafer_id.values[rows])
    assert not missing, f"wafers not in the labeled set: {sorted(missing)[:5]}"

    for d in ("interim", "processed"):
        (OUT / "data" / d).mkdir(parents=True, exist_ok=True)
    lab.iloc[rows].reset_index(drop=True).to_parquet(OUT / "data" / "processed" / "wm_labeled_split.parquet", index=False)
    np.savez_compressed(OUT / "data" / "interim" / "wm_maps_64.npz", maps=maps[rows])
    shutil.copy(SRC / "interim" / "wm_meta.parquet", OUT / "data" / "interim" / "wm_meta.parquet")
    np.save(OUT / "train_embeddings.npy", emb[keep_idx].astype(np.float16))
    np.save(OUT / "train_embedding_ids.npy", ids[keep_idx].astype(object), allow_pickle=True)

    db = OUT / "data" / "fabsense.duckdb"
    db.unlink(missing_ok=True)
    con = duckdb.connect(str(db))                     # views hold paths relative to the project root
    views = {"wm_meta": "demo/data/interim/wm_meta.parquet", "wm_labeled": "demo/data/processed/wm_labeled_split.parquet",
             "lot_yield": "reports/tables/lot_yield.parquet", "secom_predictions": "reports/tables/secom_predictions.parquet",
             "spc_alerts": "reports/tables/spc_alerts.parquet", "cpk": "reports/tables/cpk_table.parquet",
             "wafer_predictions": "reports/tables/wafer_test_predictions.parquet"}
    for v, f in views.items():
        con.execute(f"CREATE VIEW {v} AS SELECT * FROM read_parquet('{f}')")
    con.close()

    size = sum(f.stat().st_size for f in OUT.rglob("*") if f.is_file()) / 1e6
    print(f"demo: {len(rows):,} wafers with maps ({len(shown):,} listed, index {len(keep_idx):,} = "
          f"{len(defect):,} defect + {len(clean):,} clean), {size:.1f} MB in {OUT}")


if __name__ == "__main__":
    main()
