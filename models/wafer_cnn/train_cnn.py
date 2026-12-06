"""Train the wafer CNN (PRD D-3..D-5). Evaluation, calibration and similar-wafer search are in eval_cnn.py.

Imbalance handling (and why):
- Each epoch draws a FRESH sample of 'none' (capped at 8,000) so the model sees all 102K clean
  wafers over training without them dominating any single epoch.
- Rare classes are oversampled up to 2,000 per epoch WITH dihedral augmentation, so repeats are
  rarely pixel-identical.
- Label smoothing 0.05: WM-811K has label noise (we found identical maps with different labels).
Model selection: epoch with the best VAL macro-F1 (val keeps its natural distribution).
"""
import json
import time
import numpy as np
import pandas as pd
import torch
import torch.nn as nn
from config import INTERIM, PROCESSED, FIG, MODELS, WM_CLASSES, SEED
from models.wafer_cnn.cnn import WaferCNN, one_hot, dihedral
from models.wafer_cnn.evaluate import macro_f1

ART = MODELS / "wafer_cnn" / "artifacts"
ART.mkdir(parents=True, exist_ok=True)
torch.manual_seed(SEED)
rng = np.random.default_rng(SEED)
DEV = torch.device("mps" if torch.backends.mps.is_available() else "cpu")
CLS = {c: i for i, c in enumerate(WM_CLASSES)}
EPOCHS, BS, NONE_CAP, MIN_PER_CLASS = 20, 256, 8000, 2000

lab = pd.read_parquet(PROCESSED / "wm_labeled_split.parquet")
maps = torch.from_numpy(np.load(INTERIM / "wm_maps_64.npz", allow_pickle=True)["maps"])
y = torch.tensor(lab.label.map(CLS).values)
idx = {s: np.flatnonzero(lab.split.values == s) for s in ("train", "val", "test")}
by_class = {c: idx["train"][lab.label.values[idx["train"]] == c] for c in WM_CLASSES}


def epoch_indices():
    parts = []
    for c, ix in by_class.items():
        if c == "none":
            parts.append(rng.choice(ix, NONE_CAP, replace=False))
        elif len(ix) < MIN_PER_CLASS:
            parts.append(np.r_[ix, rng.choice(ix, MIN_PER_CLASS - len(ix), replace=True)])
        else:
            parts.append(ix)
    out = np.concatenate(parts)
    rng.shuffle(out)
    return out


@torch.no_grad()
def predict(model, ix, bs=2048):
    model.eval()
    logits, embs = [], []
    for i in range(0, len(ix), bs):
        xb = one_hot(maps[ix[i:i + bs]]).to(DEV)
        e = model.embed(xb)
        logits.append(model.head(e).cpu()); embs.append(e.cpu())
    return torch.cat(logits), torch.cat(embs)


def ece(probs, y_true, bins=15):
    conf, pred = probs.max(1)
    acc = (pred == y_true).float()
    e = torch.zeros(1)
    for lo in torch.linspace(0, 1, bins + 1)[:-1]:
        m = (conf > lo) & (conf <= lo + 1 / bins)
        if m.any():
            e += m.float().mean() * (conf[m].mean() - acc[m].mean()).abs()
    return float(e)


def plot_history(hist, best_epoch):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    h = pd.DataFrame(hist)
    fig, ax = plt.subplots(figsize=(7, 3.8))
    l1 = ax.plot(h.epoch, h.train_loss, "o-", label="train loss (balanced epochs)")
    ax2 = ax.twinx()
    l2 = ax2.plot(h.epoch, h.val_macro_f1, "s-", color="#c44e52", label="val macro-F1 (natural dist.)")
    ax2.axvline(best_epoch, ls=":", c="grey")
    ax.set(xlabel="epoch", ylabel="loss", title=f"CNN training (best val epoch {best_epoch}, dotted)")
    ax2.set_ylabel("val macro-F1")
    ax.legend(l1 + l2, [l.get_label() for l in l1 + l2], loc="center right", fontsize=8)
    fig.tight_layout(); fig.savefig(FIG / "wm_cnn_training.png", dpi=130); plt.close(fig)


if __name__ == "__main__":
    model = WaferCNN().to(DEV)
    n_params = sum(p.numel() for p in model.parameters())
    opt = torch.optim.AdamW(model.parameters(), lr=2e-3, weight_decay=1e-4)
    steps = EPOCHS * int(np.ceil(len(epoch_indices()) / BS))
    sched = torch.optim.lr_scheduler.OneCycleLR(opt, max_lr=2e-3, total_steps=steps)
    lossf = nn.CrossEntropyLoss(label_smoothing=0.05)
    best, hist = (-1, None, -1), []
    yv = lab.label.values[idx["val"]]
    for ep in range(EPOCHS):
        model.train()
        t0, ei, tot = time.time(), epoch_indices(), 0.0
        for i in range(0, len(ei), BS):
            b = ei[i:i + BS]
            xb = dihedral(one_hot(maps[b]).to(DEV))
            loss = lossf(model(xb), y[b].to(DEV))
            opt.zero_grad(); loss.backward(); opt.step(); sched.step()
            tot += loss.item() * len(b)
        lv, _ = predict(model, idx["val"])
        f1v = macro_f1(yv, np.array(WM_CLASSES)[lv.argmax(1).numpy()])
        hist.append({"epoch": ep + 1, "train_loss": tot / len(ei), "val_macro_f1": f1v, "sec": time.time() - t0})
        print(hist[-1], flush=True)
        if f1v > best[0]:
            best = (f1v, {k: v.detach().clone() for k, v in model.state_dict().items()}, ep + 1)
    model.load_state_dict(best[1])
    torch.save(model.state_dict(), ART / "cnn.pt")
    plot_history(hist, best[2])

    (ART / "train_history.json").write_text(json.dumps(
        {"history": hist, "best_epoch": best[2], "val_macro_f1_best": best[0], "params": n_params, "device": str(DEV)}, indent=1))
    print("saved cnn.pt; now run: python -m models.wafer_cnn.eval_cnn", flush=True)
