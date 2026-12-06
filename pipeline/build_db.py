"""Register every Parquet table as a DuckDB view.

Why DuckDB views (not copies): one serverless SQL entry point for the API, the dashboard and the
copilot, while Parquet stays the single source of truth (no second copy to drift out of sync).
"""
import duckdb
import os
from config import ROOT, DUCKDB_PATH, INTERIM, PROCESSED, TAB

VIEWS = {
    "secom_raw": INTERIM / "secom.parquet",
    "secom_split": PROCESSED / "secom_split.parquet",
    "secom_clean": PROCESSED / "secom_clean_imputed.parquet",
    "wm_meta": INTERIM / "wm_meta.parquet",
    "wm_labeled": PROCESSED / "wm_labeled_split.parquet",
}
OPTIONAL = {  # created by later layers
    "spc_alerts": TAB / "spc_alerts.parquet",
    "cpk": TAB / "cpk_table.parquet",
    "secom_predictions": TAB / "secom_predictions.parquet",
    "wafer_predictions": TAB / "wafer_test_predictions.parquet",
    "lot_yield": TAB / "lot_yield.parquet",
}

if __name__ == "__main__":
    os.chdir(ROOT)            # views use paths RELATIVE to the project root, so they work in Docker too
    con = duckdb.connect(str(DUCKDB_PATH))
    for name, path in {**VIEWS, **{k: v for k, v in OPTIONAL.items() if v.exists()}}.items():
        con.execute(f"CREATE OR REPLACE VIEW {name} AS SELECT * FROM read_parquet('{path.relative_to(ROOT)}')")
        n = con.execute(f"SELECT COUNT(*) FROM {name}").fetchone()[0]
        print(f"{name:20s} {n:>9,} rows")
    print(con.execute("SELECT split, COUNT(*) n, SUM(fail) fails FROM secom_split GROUP BY 1 ORDER BY 1").df())
    con.close()
