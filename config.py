"""Central configuration: paths, seeds and split fractions. Every module imports from here
so a result can always be traced back to one set of settings."""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
MODELS = ROOT / "models"
EMB_DIR = MODELS / "wafer_cnn" / "artifacts"          # CNN embeddings of the training wafers (similar-wafer search)
# Demo mode (hosted dashboard): the full wafer data (~170 MB) is not in the repo. deploy/make_demo_data.py writes a
# ~20 MB subset to demo/ (all defect wafers, a sample of clean ones); it is used when the full data is absent.
DEMO = os.environ.get("FABSENSE_DEMO") == "1" or (
    not (DATA / "processed" / "wm_labeled_split.parquet").exists() and (ROOT / "demo" / "data").exists())
if DEMO:
    DATA, EMB_DIR = ROOT / "demo" / "data", ROOT / "demo"
RAW, INTERIM, PROCESSED = DATA / "raw", DATA / "interim", DATA / "processed"
REPORTS = ROOT / "reports"
FIG, TAB = REPORTS / "figures", REPORTS / "tables"
DUCKDB_PATH = DATA / "fabsense.duckdb"

# Raw inputs (override with env vars if the files live elsewhere)
SECOM_ZIP = Path(os.environ.get("SECOM_ZIP", Path.home() / "Downloads" / "secom.zip"))
WM811K_PKL = Path(os.environ.get("WM811K_PKL", Path.home() / "Downloads" / "LSWMD.pkl"))

SEED = 42
SPLIT = {"train": 0.70, "val": 0.15, "test": 0.15}

# SECOM cleaning thresholds (decided in the PRD, P-4)
MAX_MISSING_FRAC = 0.50
# Wafer maps
MAP_SIZE = 64
WM_CLASSES = ["none", "Center", "Donut", "Edge-Loc", "Edge-Ring", "Loc", "Near-full", "Random", "Scratch"]

for p in (RAW, INTERIM, PROCESSED, FIG, TAB):
    p.mkdir(parents=True, exist_ok=True)
