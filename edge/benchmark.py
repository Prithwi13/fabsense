"""Edge layer (PRD E-4, E-5): CNN -> ONNX (opset 17) -> static INT8, then benchmark all three.

Why static INT8 (not dynamic): dynamic quantization mainly speeds up Linear layers; a conv net needs its
activations quantized too, which requires calibration data (static).
Calibration: 500 VALIDATION maps (never test). Accuracy: macro-F1 on the deduplicated lot-grouped test
set with the same post-hoc steps as eval_cnn (temperature + prior correction), so the dF1 is apples to apples.
Latency: CPU only, 4 threads for every engine, batch 1 (1,000 runs after 50 warm-up) and batch 64.
Acceptance (PRD): INT8 >= 2x faster than FP32 PyTorch and loses <= 1 macro-F1 point.
"""
import json
import time
from pathlib import Path
import numpy as np
import pandas as pd
import torch
import onnx
import onnxruntime as ort
from onnxruntime.quantization import quantize_static, CalibrationDataReader, QuantType, QuantFormat
from onnxruntime.quantization.shape_inference import quant_pre_process
from config import INTERIM, PROCESSED, TAB, MODELS, WM_CLASSES, SEED
from models.wafer_cnn.cnn import WaferCNN, one_hot
from models.wafer_cnn.evaluate import macro_f1

ART = MODELS / "wafer_cnn" / "artifacts"
OUT = Path(__file__).resolve().parent / "artifacts"
OUT.mkdir(exist_ok=True)
THREADS = 4
torch.set_num_threads(THREADS)


class Wrapped(torch.nn.Module):
    """Exports logits AND the 128-d embedding, so the edge model can also feed similar-wafer search."""
    def __init__(self, m):
        super().__init__()
        self.m = m

    def forward(self, x):
        e = self.m.embed(x)
        return self.m.head(e), e


def export(model):
    path = OUT / "wafer_cnn_fp32.onnx"
    torch.onnx.export(Wrapped(model).eval(), torch.zeros(1, 3, 64, 64), str(path), opset_version=17,
                      input_names=["onehot"], output_names=["logits", "embedding"],
                      dynamic_axes={"onehot": {0: "batch"}, "logits": {0: "batch"}, "embedding": {0: "batch"}},
                      dynamo=False)
    onnx.checker.check_model(str(path))
    return path


class Calib(CalibrationDataReader):
    def __init__(self, x):
        self.it = iter([{"onehot": x[i:i + 50]} for i in range(0, len(x), 50)])

    def get_next(self):
        return next(self.it, None)


def quantize(fp32, calib_x):
    pre = OUT / "wafer_cnn_fp32_pre.onnx"
    quant_pre_process(str(fp32), str(pre))
    q = OUT / "wafer_cnn_int8.onnx"
    quantize_static(str(pre), str(q), Calib(calib_x), quant_format=QuantFormat.QDQ, per_channel=True,
                    activation_type=QuantType.QInt8, weight_type=QuantType.QInt8)
    pre.unlink()
    return q


def session(path):
    so = ort.SessionOptions()
    so.intra_op_num_threads = THREADS
    so.inter_op_num_threads = 1
    return ort.InferenceSession(str(path), so, providers=["CPUExecutionProvider"])


def bench(fn, x1, x64, n=1000, warm=50):
    for _ in range(warm):
        fn(x1)
    t = []
    for _ in range(n):
        t0 = time.perf_counter(); fn(x1); t.append(time.perf_counter() - t0)
    tb = []
    for _ in range(50):
        t0 = time.perf_counter(); fn(x64); tb.append(time.perf_counter() - t0)
    return {"p50_ms": 1e3 * float(np.percentile(t, 50)), "p95_ms": 1e3 * float(np.percentile(t, 95)),
            "throughput_maps_per_s_batch64": float(64 / np.median(tb))}


if __name__ == "__main__":
    lab = pd.read_parquet(PROCESSED / "wm_labeled_split.parquet")
    maps = np.load(INTERIM / "wm_maps_64.npz", allow_pickle=True)["maps"]
    cal = json.loads((ART / "temperature.json").read_text())
    adj = cal["tau"] * np.array(cal["log_ratio"], dtype=np.float32)

    model = WaferCNN(); model.load_state_dict(torch.load(ART / "cnn.pt", map_location="cpu")); model.eval()
    rng = np.random.default_rng(SEED)
    va = rng.choice(np.flatnonzero(lab.split.values == "val"), 500, replace=False)
    te = np.flatnonzero((lab.split.values == "test") & ~lab.dup_of_train.values)
    X = lambda ix: one_hot(torch.from_numpy(maps[ix])).numpy()
    fp32 = export(model)
    int8 = quantize(fp32, X(va))
    s32, s8 = session(fp32), session(int8)
    engines = {
        "pytorch_fp32": lambda x: model(torch.from_numpy(x)).detach().numpy(),
        "onnx_fp32": lambda x: s32.run(["logits"], {"onehot": x})[0],
        "onnx_int8": lambda x: s8.run(["logits"], {"onehot": x})[0],
    }
    y = lab.label.values[te]
    res, preds, ref = {}, {}, None
    with torch.no_grad():
        for name, fn in engines.items():
            logits = np.concatenate([fn(X(te[i:i + 1024])) for i in range(0, len(te), 1024)])
            ref = logits if ref is None else ref                       # first engine = PyTorch reference
            preds[name] = (logits / cal["T"] + adj).argmax(1)
            res[name] = {"macro_f1_9": macro_f1(y, np.array(WM_CLASSES)[preds[name]]),
                         "max_abs_logit_diff_vs_pytorch": float(np.abs(logits - ref).max()),
                         "argmax_agreement_vs_pytorch": float((preds[name] == preds["pytorch_fp32"]).mean())}
            res[name].update(bench(fn, X(te[:1]), X(te[:64])))
    for name, path in [("pytorch_fp32", ART / "cnn.pt"), ("onnx_fp32", fp32), ("onnx_int8", int8)]:
        res[name]["size_mb"] = path.stat().st_size / 1e6
    base = res["pytorch_fp32"]
    summary = {"threads": THREADS, "test_wafers": int(len(te)), "calibration_maps": "500 val",
               "engines": res,
               "int8_speedup_p50_vs_pytorch": base["p50_ms"] / res["onnx_int8"]["p50_ms"],
               "int8_speedup_p50_vs_onnx_fp32": res["onnx_fp32"]["p50_ms"] / res["onnx_int8"]["p50_ms"],
               "int8_delta_macro_f1_points": 100 * (res["onnx_int8"]["macro_f1_9"] - base["macro_f1_9"]),
               "int8_size_reduction": res["onnx_fp32"]["size_mb"] / res["onnx_int8"]["size_mb"]}
    summary["prd_acceptance"] = {"speedup_ge_2x_vs_pytorch": summary["int8_speedup_p50_vs_pytorch"] >= 2,
                                 "delta_f1_le_1pt": abs(summary["int8_delta_macro_f1_points"]) <= 1}
    (TAB / "edge_benchmark.json").write_text(json.dumps(summary, indent=1, default=float))
    print(json.dumps(summary, indent=1, default=float))
