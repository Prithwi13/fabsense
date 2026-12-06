"""Log every layer's results to MLflow (PRD F-9). One run per layer, numeric metrics flattened.

Why a separate step: the training scripts stay free of tracking side effects, and the tracked
numbers are exactly the JSON files the README cites (one source of truth).
View with: .venv/bin/mlflow ui --backend-store-uri sqlite:///mlflow.db
"""
import json
import os
import re
import mlflow
from config import ROOT, TAB, FIG

os.environ.setdefault("MLFLOW_DISABLE_AGENT_HINT", "1")
mlflow.set_tracking_uri(f"sqlite:///{ROOT / 'mlflow.db'}")
mlflow.set_experiment("fabsense-v1")


def flatten(d, prefix=""):
    out = {}
    for k, v in d.items():
        key = f"{prefix}{k}".replace(" ", "_").replace("%", "pct")
        if isinstance(v, dict):
            out.update(flatten(v, key + "."))
        elif isinstance(v, bool):
            out[key] = float(v)
        elif isinstance(v, (int, float)) and v == v:
            out[key] = float(v)
        elif isinstance(v, list) and len(v) == 2 and all(isinstance(x, (int, float)) for x in v):
            out[key + ".lo"], out[key + ".hi"] = float(v[0]), float(v[1])
    return out


LAYERS = {
    "data_quality": (None, ["data_quality.md"]),
    "secom_eda": ("secom_eda.json", ["secom_weekly_fail_rate.png", "secom_volcano.png", "secom_top_sensor_hist.png"]),
    "wm_eda": ("wm_eda.json", ["wm_class_heatmaps.png", "wm_failfrac_by_class.png"]),
    "spc": ("spc_summary.json", [p.name for p in FIG.glob("spc_*.png")]),
    "secom_xgb": ("secom_model_results.json", ["secom_shap_beeswarm.png", "secom_rolling_auc.png", "secom_reliability.png"]),
    "wafer_baseline": ("wm_baseline_results.json", ["wm_confusion_baseline.png"]),
    "wafer_cnn": ("wm_cnn_results.json", ["wm_confusion_cnn.png", "wm_cnn_training.png"]),
    "yield": ("yield_summary.json", ["yield_loss_pareto.png", "yield_by_class_and_slot.png"]),
    "wafer_cv": ("wm_cv_results.json", []),
    "edge": ("edge_benchmark.json", []),
    "copilot_eval_template": ("copilot_eval_template.json", []),
    "copilot_eval_claude": ("copilot_eval_claude.json", []),
}

if __name__ == "__main__":
    for name, (js, figs) in LAYERS.items():
        if js and not (TAB / js).exists():
            print(f"skipped {name}: {js} not produced yet"); continue
        with mlflow.start_run(run_name=name):
            if js and (TAB / js).exists():
                d = json.loads((TAB / js).read_text())
                d.pop("history", None)
                m = flatten(d)
                mlflow.log_metrics({re.sub(r"[^\w\-. :/]", "_", k)[:250]: v for k, v in m.items()})   # MLflow allows only these chars
                mlflow.log_artifact(str(TAB / js))
            for f in figs:
                p = FIG / f if f.endswith(".png") else ROOT / "reports" / f
                if p.exists():
                    mlflow.log_artifact(str(p))
            print(f"logged {name}")
