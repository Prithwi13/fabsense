"""Edge layer on real Qualcomm hardware (PRD E-4, E-5) via Qualcomm AI Hub.

    python -m edge.qai_hub_run --list-devices
    python -m edge.qai_hub_run --devices "Samsung Galaxy S24 (Family)" "QCS6490 (Proxy)"

Needs an AI Hub API token, configured once by the user: `qai-hub configure --api_token <token>`.

What runs, per device, all in the AI Hub project given by --project:
1. Two model variants from the same exported ONNX (edge/artifacts/wafer_cnn_fp32.onnx, copied with batch fixed
   to 1 because AI Hub's quantizer rejects dynamic shapes; the copy is checked to give the same logits):
   - fp32: compiled as is (the runtime may execute it in fp16 on the NPU);
   - w8a8: quantized by AI Hub's quantize job (INT8 weights and activations), calibrated on the same
     500 VALIDATION maps as the Mac INT8 model (never test maps).
2. Compile job -> TFLite (default; --runtime qnn_context_binary or onnx also possible).
3. Profile job: on-device latency (estimated inference time) and peak memory, as reported by AI Hub.
4. Inference job on N test maps (stratified by class, deduplicated lot-grouped test split; default 900:
   100 per class, so rare classes are represented). Same post-hoc steps as on the Mac (temperature T, then
   tau * log_ratio prior correction), so the on-device macro-F1 is directly comparable with the Mac's
   ONNX fp32 on the SAME subset, plus the argmax agreement between them.

Results: reports/tables/edge_qai_hub.json. Job URLs are kept so every number can be checked in AI Hub.
"""
import argparse
import json
import time
from pathlib import Path
import numpy as np
import pandas as pd
import onnxruntime as ort
import torch
from config import INTERIM, PROCESSED, TAB, MODELS, WM_CLASSES, SEED
from models.wafer_cnn.cnn import one_hot
from models.wafer_cnn.evaluate import macro_f1
from edge.benchmark import OUT

ART = MODELS / "wafer_cnn" / "artifacts"
SHAPE = (1, 3, 64, 64)


def data(n_per_class: int):
    lab = pd.read_parquet(PROCESSED / "wm_labeled_split.parquet")
    maps = np.load(INTERIM / "wm_maps_64.npz", allow_pickle=True)["maps"]
    rng = np.random.default_rng(SEED)
    va = rng.choice(np.flatnonzero(lab.split.values == "val"), 500, replace=False)      # same as edge/benchmark.py
    te_all = np.flatnonzero((lab.split.values == "test") & ~lab.dup_of_train.values)
    te = np.concatenate([rng.choice(ix, min(n_per_class, len(ix)), replace=False)
                         for c in WM_CLASSES if len(ix := te_all[lab.label.values[te_all] == c])])
    X = lambda ix: one_hot(torch.from_numpy(maps[ix])).numpy()
    return X(va), X(te), lab.label.values[te]


def static_b1(src: Path) -> Path:
    """AI Hub's quantizer needs static shapes: copy the ONNX with the batch dimension fixed to 1."""
    import onnx
    from onnx.tools.update_model_dims import update_inputs_outputs_dims
    m = onnx.load(str(src))
    m = update_inputs_outputs_dims(m, {"onehot": list(SHAPE)}, {"logits": [1, len(WM_CLASSES)], "embedding": [1, 128]})
    m = onnx.shape_inference.infer_shapes(m)
    onnx.checker.check_model(m)
    dst = src.with_name(src.stem + "_b1.onnx")
    onnx.save(m, str(dst))
    return dst


def logits_from(out: dict) -> np.ndarray:
    """AI Hub returns {output_name: [array per sample]}; the logits are the 9-wide output."""
    for v in out.values():
        a = np.concatenate([np.asarray(x).reshape(-1, np.asarray(x).shape[-1]) for x in v])
        if a.shape[-1] == len(WM_CLASSES):
            return a
    raise ValueError(f"no {len(WM_CLASSES)}-wide output in {list(out)}")


def main():
    import qai_hub as hub
    ap = argparse.ArgumentParser()
    ap.add_argument("--list-devices", action="store_true")
    ap.add_argument("--devices", nargs="+", default=["Samsung Galaxy S24 (Family)", "QCS6490 (Proxy)"])
    ap.add_argument("--runtime", default="tflite")
    ap.add_argument("--per-class", type=int, default=100)
    ap.add_argument("--project", default=None, help="AI Hub project id (optional)")
    a = ap.parse_args()
    if a.list_devices:
        for d in hub.get_devices():
            print(f"{d.name:45s} {d.os:8s} {', '.join(x for x in d.attributes if x.startswith(('chipset', 'format')))}")
        return

    cal = json.loads((ART / "temperature.json").read_text())
    adj = cal["tau"] * np.array(cal["log_ratio"], dtype=np.float32)
    post = lambda lg: (lg / cal["T"] + adj).argmax(1)
    calib, xt, y = data(a.per_class)
    print(f"test subset: {len(y)} maps; calibration: {len(calib)} val maps")

    fp32 = OUT / "wafer_cnn_fp32.onnx"
    b1 = static_b1(fp32)
    s = ort.InferenceSession(str(fp32), providers=["CPUExecutionProvider"])
    mac_logits = np.concatenate([s.run(["logits"], {"onehot": xt[i:i + 256]})[0] for i in range(0, len(xt), 256)])
    mac_pred = post(mac_logits)
    s1 = ort.InferenceSession(str(b1), providers=["CPUExecutionProvider"])      # the static copy is the same model
    assert np.allclose(np.concatenate([s1.run(["logits"], {"onehot": x[None]})[0] for x in xt[:50]]), mac_logits[:50], atol=1e-4)
    res = {"subset": {"maps": int(len(y)), "per_class": a.per_class, "split": "test, deduplicated, lot-grouped"},
           "mac_onnx_fp32_macro_f1_on_subset": macro_f1(y, np.array(WM_CLASSES)[mac_pred]),
           "runtime": a.runtime, "devices": {}}

    kw = {"project": a.project} if a.project else {}
    src = hub.upload_model(str(b1), name="wafer_cnn_fp32_b1", **kw)
    ds_test = hub.upload_dataset({"onehot": [x[None] for x in xt]}, name=f"wafer_test_{len(y)}", **kw)
    qjob = hub.submit_quantize_job(src, calibration_data={"onehot": [x[None] for x in calib]},
                                   weights_dtype=hub.QuantizeDtype.INT8, activations_dtype=hub.QuantizeDtype.INT8,
                                   name="wafer_cnn_w8a8", **kw)
    variants = {"fp32": src, "w8a8": qjob.get_target_model()}
    if variants["w8a8"] is None:
        raise RuntimeError(f"quantize job failed: {qjob.url}")

    for dname in a.devices:
        dev = hub.Device(dname)
        res["devices"][dname] = {}
        for vname, model in variants.items():
            r = {}
            t0 = time.time()
            cj = hub.submit_compile_job(model, dev, name=f"wafer_cnn_{vname}", input_specs={"onehot": SHAPE},
                                        options=f"--target_runtime {a.runtime}", **kw)
            r["compile_job"] = cj.url
            tm = cj.get_target_model()
            if tm is None:
                r["error"] = f"compile failed: {cj.get_status().message}"
                res["devices"][dname][vname] = r; print(dname, vname, r["error"]); continue
            pj = hub.submit_profile_job(tm, dev, name=f"wafer_cnn_{vname}", **kw)
            ij = hub.submit_inference_job(tm, dev, ds_test, name=f"wafer_cnn_{vname}", **kw)
            r["profile_job"], r["inference_job"] = pj.url, ij.url
            prof = pj.download_profile()
            if prof:
                ex = prof["execution_summary"]
                r["latency_ms"] = ex["estimated_inference_time"] / 1e3                 # reported in microseconds
                r["peak_memory_mb"] = ex["estimated_inference_peak_memory"] / 1e6
                units = [l.get("compute_unit") for l in prof.get("execution_detail", [])]
                r["layers_by_compute_unit"] = {u: units.count(u) for u in sorted(set(units), key=str)}
            else:
                r["profile_error"] = pj.get_status().message
            out = ij.download_output_data()
            if out:
                lg = logits_from(out)
                pred = post(lg)
                r["macro_f1_on_subset"] = macro_f1(y, np.array(WM_CLASSES)[pred])
                r["argmax_agreement_vs_mac_fp32"] = float((pred == mac_pred).mean())
                r["max_abs_logit_diff_vs_mac_fp32"] = float(np.abs(lg - mac_logits).max())
            else:
                r["inference_error"] = ij.get_status().message
            r["wall_minutes"] = (time.time() - t0) / 60
            res["devices"][dname][vname] = r
            print(dname, vname, {k: v for k, v in r.items() if not k.endswith("_job")}, flush=True)
            (TAB / "edge_qai_hub.json").write_text(json.dumps(res, indent=1, default=float))   # save as we go
    print(json.dumps(res, indent=1, default=float))


if __name__ == "__main__":
    main()
