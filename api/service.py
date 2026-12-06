"""Read-only FabSense service layer. The API, the dashboard and (in v2) the copilot all call these
functions, so every surface returns the same numbers. Nothing here writes to data or models.
"""
import json
import os
from functools import lru_cache
import duckdb
import joblib
import numpy as np
import pandas as pd
# xgboost MUST be imported before torch. On macOS torch bundles its own libomp; if torch loads first,
# unpickling the XGBoost model segfaults (exit 139). Verified: xgb-first loads fine and gives identical
# predictions to an xgboost-only process (see reports/VERIFICATION.md, F5).
import xgboost  # noqa: F401
import torch
from config import ROOT, DUCKDB_PATH, INTERIM, PROCESSED, TAB, MODELS, EMB_DIR, WM_CLASSES
from pipeline.ingest_wm811k import resize_nearest
from models.wafer_cnn.cnn import WaferCNN, one_hot
from models.wafer_cnn.search import knn
from models.wafer_cnn.operating import NONE, decide

ART_W = MODELS / "wafer_cnn" / "artifacts"
ART_S = MODELS / "secom_xgb" / "artifacts"


def _q(sql, params=None):
    os.chdir(ROOT)            # DuckDB views hold project-relative paths
    con = duckdb.connect(str(DUCKDB_PATH), read_only=True)
    try:
        return con.execute(sql, params or []).df()
    finally:
        con.close()


# ---------------- SECOM ----------------
@lru_cache
def _secom_pred():
    return pd.read_parquet(TAB / "secom_predictions.parquet").set_index("run_id")


@lru_cache
def secom_bundle():
    return joblib.load(ART_S / "secom_xgb.joblib")


def list_runs(split=None):
    p = _secom_pred()
    return p.index.tolist() if split is None else p.index[p.split == split].tolist()


def get_failure_risk(run_id: str) -> dict:
    p = _secom_pred()
    if run_id not in p.index:
        raise KeyError(run_id)
    r = p.loc[run_id]
    b = secom_bundle()
    return {"run_id": run_id, "time": str(r.time), "split": r.split, "risk": round(float(r.risk), 4),
            "rank_pct_in_period": round(float(r.risk_rank_pct_in_split), 4),
            "review_budget": b["review_budget"], "risk_cutoff": round(float(b["threshold"]), 4),
            "flagged_for_review": bool(r.flagged), "actual_fail": int(r.fail),
            "note": ("Use as a ranking: review the riskiest runs up to your capacity. With 2-weekly retraining the "
                     "top 5% of runs held 2.5x the random share of failures (p=0.006); the static model shown "
                     "here has no significant skill on the Oct test period (9 failures).")}


def get_top_sensors(run_id: str, k: int = 5) -> list:
    p = _secom_pred()
    if run_id not in p.index:
        raise KeyError(run_id)
    return json.loads(p.loc[run_id, "top_sensors"])[:k]


def get_spc_alerts(run_id: str) -> list:
    df = _q("SELECT sensor, rule, value, z, phase, role FROM spc_alerts WHERE run_id = ? ORDER BY sensor, rule", [run_id])
    return df.round(4).to_dict("records")


def spc_sensors():
    return pd.read_csv(TAB / "spc_limits.csv")[["sensor", "role", "chart_type"]].to_dict("records")


def spc_context(split: str) -> dict:
    """How common SPC alerts are in a period, so a run's own count can be read in context."""
    d = _q("""SELECT count(*) runs, count(a.run_id) runs_with_alert FROM secom_predictions p
              LEFT JOIN (SELECT DISTINCT run_id FROM spc_alerts) a USING (run_id) WHERE p.split = ?""", [split])
    r = d.iloc[0]
    return {"split": split, "runs": int(r.runs), "runs_with_alert": int(r.runs_with_alert),
            "share_with_alert": float(r.runs_with_alert / r.runs)}


def spc_alert_counts(split: str) -> pd.DataFrame:
    """Alerts per run in a period (0 for runs without alerts)."""
    return _q("""SELECT p.run_id, count(a.rule) alerts FROM secom_predictions p
                 LEFT JOIN spc_alerts a USING (run_id) WHERE p.split = ? GROUP BY 1""", [split])


def spc_alert_summary() -> list:
    """Phase II alerts by sensor and rule."""
    return _q("""SELECT sensor, role, rule, count(*) alerts FROM spc_alerts WHERE phase = 'II'
                 GROUP BY 1, 2, 3 ORDER BY 4 DESC""").to_dict("records")


# ---------------- Yield (WM-811K die yield, all 811K wafers) ----------------
def yield_summary() -> dict:
    return json.loads((TAB / "yield_summary.json").read_text())


def excursion_lots(defect: str = None, n: int = 200) -> list:
    """Lots whose mean die yield is > 3 robust SDs below their product's median."""
    q = "SELECT * FROM lot_yield WHERE excursion"
    args = []
    if defect:
        q += " AND dominant_defect = ?"
        args.append(defect)
    return _q(q + " ORDER BY yield_gap LIMIT " + str(int(n)), args).round(4).to_dict("records")


def get_lot(lot: str) -> dict:
    row = _q("SELECT * FROM lot_yield WHERE lot = ?", [lot])
    if row.empty:
        raise KeyError(lot)
    w = _q("""SELECT wafer_id, wafer_index slot, die_size, n_die, n_fail, 1 - fail_frac die_yield, label
              FROM wm_meta WHERE lot = ? ORDER BY wafer_index""", [lot])
    lab, _, pos = _wafers()
    w["has_map"] = w.wafer_id.isin(pos.keys())        # 64x64 maps are stored for labeled wafers only
    return {**row.round(4).iloc[0].to_dict(), "wafers": w.round(4).to_dict("records")}


# ---------------- Wafer maps ----------------
@lru_cache
def _wafers():
    lab = pd.read_parquet(PROCESSED / "wm_labeled_split.parquet")
    maps = np.load(INTERIM / "wm_maps_64.npz", allow_pickle=True)["maps"]
    return lab, maps, {w: i for i, w in enumerate(lab.wafer_id.values)}


@lru_cache
def _cnn():
    m = WaferCNN()
    m.load_state_dict(torch.load(ART_W / "cnn.pt", map_location="cpu"))
    m.eval()
    cal = json.loads((ART_W / "temperature.json").read_text())
    adj = cal["tau"] * torch.tensor(cal["log_ratio"], dtype=torch.float32)   # same prior correction as eval_cnn
    base = np.load(EMB_DIR / "train_embeddings.npy").astype(np.float32)      # already L2-normalised
    ids = np.load(EMB_DIR / "train_embedding_ids.npy", allow_pickle=True)
    return m, cal["T"], adj, base, ids, cal["t_none"]


def get_wafer(wafer_id: str) -> dict:
    lab, maps, pos = _wafers()
    if wafer_id not in pos:
        raise KeyError(wafer_id)
    r = lab.iloc[pos[wafer_id]]
    return {"wafer_id": wafer_id, "lot": r.lot, "label": r.label, "split": r.split,
            "map64": maps[pos[wafer_id]].tolist()}


@torch.no_grad()
def classify_map(map_any_size, k_similar: int = 5) -> dict:
    """Classify a wafer map (2-D array of 0/1/2, any size) and return similar past wafers."""
    arr = np.asarray(map_any_size, dtype=np.uint8)
    if arr.ndim != 2 or not set(np.unique(arr)) <= {0, 1, 2}:
        raise ValueError("map must be a 2-D array with values in {0,1,2}")
    m64 = resize_nearest(arr) if arr.shape != (64, 64) else arr
    model, T, adj, base, ids, t_none = _cnn()
    x = one_hot(torch.from_numpy(m64[None]))
    emb = model.embed(x)
    pt = (model.head(emb) / T + adj).softmax(1)
    probs = pt[0].numpy()
    ea = WM_CLASSES[int(decide(pt, t_none)[0])]
    sims, nn = knn(base, emb.numpy(), k_similar)
    lab, _, pos = _wafers()
    similar = [{"wafer_id": str(ids[j]), "label": lab.label.iat[pos[str(ids[j])]], "lot": lab.lot.iat[pos[str(ids[j])]],
                "cosine": round(float(s), 4)} for j, s in zip(nn[0], sims[0])]
    order = np.argsort(-probs)
    return {"defect_class": WM_CLASSES[order[0]], "confidence": round(float(probs[order[0]]), 4),
            "probabilities": {WM_CLASSES[i]: round(float(probs[i]), 4) for i in order},
            "escape_averse_class": ea, "send_to_review": bool(probs[NONE] < t_none),
            "review_rule": f"review unless P(none) >= {t_none:.2f} (halves missed defects; chosen on val)",
            "similar_wafers": similar}


def classify_wafer_id(wafer_id: str, k_similar: int = 5) -> dict:
    w = get_wafer(wafer_id)
    out = classify_map(np.array(w["map64"], dtype=np.uint8), k_similar)
    out["similar_wafers"] = [s for s in out["similar_wafers"] if s["wafer_id"] != wafer_id]
    return {"wafer_id": wafer_id, "true_label": w["label"], "split": w["split"], **out}


def test_wafer_ids(label=None, n=200):
    p = pd.read_parquet(TAB / "wafer_test_predictions.parquet")
    p = p[~p.dup_of_train]
    if label:
        p = p[p.label == label]
    return p.wafer_id.head(n).tolist()


# ---------------- Headline metrics ----------------
def headline_metrics() -> dict:
    s = json.loads((TAB / "secom_model_results.json").read_text())
    c = json.loads((TAB / "wm_cnn_results.json").read_text())
    b = json.loads((TAB / "wm_baseline_results.json").read_text())
    spc = json.loads((TAB / "spc_summary.json").read_text())
    q = pd.read_csv(TAB / "quality_checks.csv")
    return {
        "data_quality": {"pass": int((q.status == "PASS").sum()), "fail": int((q.status == "FAIL").sum())},
        "spc": {"signals": len(spc["signals_top"]) + len(spc["signals_control"]),
                "calibrated": spc["all_calibrated_WE1"],
                "phaseII_WE4_rate": spc["alert_rate_phaseII_mean_over_sensors"]["WE4"],
                "expected_WE4_rate": spc["expected_rate_permuted_phase1_mean"]["WE4"]},
        "secom": {"test_pr_auc": s["test_xgb"]["pr_auc"], "test_no_skill": s["test_always_pass_pr_auc"],
                  "test_perm_p": s["test_xgb"]["pr_auc_perm_p"],
                  "rolling_roc_auc": s["rolling_eval"]["expanding"]["pooled_roc_auc"],
                  "rolling_roc_auc_ci95": s["rolling_eval"]["expanding"]["roc_auc_ci95"],
                  "random_split_roc_auc": s["random_split_cv_all_data"]["roc_auc"],
                  "review_top5": next(r for r in s["budget_rolling"]["expanding"] if r["budget"] == 0.05)},
        "wafer": {"cnn_macro_f1": c["macro_f1_9"], "cnn_macro_f1_ci95": c["macro_f1_9_ci95"],
                  "baseline_macro_f1": b["macro_f1_9"], "precision_at_5": c["similar_wafers"]["precision_at_5_macro_over_classes"],
                  "escape_rate_default": c["operating_points"]["default_argmax"]["escape_rate"],
                  "escape_rate_escape_averse": c["operating_points"]["escape_averse"]["escape_rate"],
                  "false_alarm_rate_escape_averse": c["operating_points"]["escape_averse"]["false_alarm_rate"]},
    }
