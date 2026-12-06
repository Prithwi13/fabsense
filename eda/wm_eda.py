"""WM-811K exploratory analysis + statistical tests (labeled maps).

Questions, each answered with a test, not an eyeball:
 1. How imbalanced is it?                          -> counts, imbalance ratio
 2. Does fail fraction differ by class?            -> Kruskal-Wallis + pairwise effect (shows count alone is not enough)
 3. Could map SIZE be a shortcut for the label?    -> chi-square / Cramer's V of class vs size bucket
 4. Do defects really cluster within lots?         -> permutation test of within-lot label homogeneity
 5. Is the official train/test split skewed?       -> chi-square of class distribution, official train vs test
 6. What does each class look like on average?     -> per-pixel mean failure heatmaps + examples
"""
import json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy import stats
from config import INTERIM, PROCESSED, FIG, TAB, WM_CLASSES, SEED

rng = np.random.default_rng(SEED)
R = {}
lab = pd.read_parquet(PROCESSED / "wm_labeled_split.parquet")
maps = np.load(INTERIM / "wm_maps_64.npz", allow_pickle=True)["maps"]
meta = pd.read_parquet(INTERIM / "wm_meta.parquet", columns=["label"])

# 1. Imbalance
cnt = lab.label.value_counts()
R["counts"] = cnt.to_dict()
R["labeled_share_of_all"] = float(meta.label.notna().mean())
R["imbalance_ratio_none_to_rarest"] = round(cnt.max() / cnt.min(), 1)
R["imbalance_ratio_largest_defect_to_rarest"] = round(cnt.drop("none").max() / cnt.min(), 1)

# 2. Fail fraction by class
groups = [lab.loc[lab.label == c, "fail_frac"].dropna() for c in WM_CLASSES]
H, p = stats.kruskal(*groups)
n = sum(len(g) for g in groups)
R["fail_frac_kruskal"] = {"H": round(H, 1), "p": float(p), "epsilon_sq": round(H / (n - 1), 3)}
R["fail_frac_median_by_class"] = lab.groupby("label").fail_frac.median().round(3).to_dict()
# overlap example: can fail fraction alone separate Scratch from Loc?
a, b = lab.fail_frac[lab.label == "Scratch"], lab.fail_frac[lab.label == "Loc"]
R["scratch_vs_loc_auc_on_fail_frac"] = round(stats.mannwhitneyu(a, b)[0] / (len(a) * len(b)), 3)
fig, ax = plt.subplots(figsize=(10, 4))
lab.boxplot(column="fail_frac", by="label", ax=ax, showfliers=False)
ax.set(title="Fraction of failed dies by class", xlabel="", ylabel="failed / total dies"); plt.suptitle("")
fig.tight_layout(); fig.savefig(FIG / "wm_failfrac_by_class.png", dpi=130); plt.close(fig)

# 3. Size shortcut: class vs map-size bucket
lab["size_bucket"] = pd.qcut(lab.h * lab.w, 5, labels=False, duplicates="drop")
ct = pd.crosstab(lab.label, lab.size_bucket)
chi2, p, dof, _ = stats.chi2_contingency(ct)
V = np.sqrt(chi2 / (ct.values.sum() * (min(ct.shape) - 1)))
R["class_vs_size"] = {"chi2": round(chi2, 1), "p": float(p), "cramers_v": round(float(V), 3)}
dct = pd.crosstab(lab.label[lab.label != "none"], lab.size_bucket[lab.label != "none"])
chi2d, pd_, _, _ = stats.chi2_contingency(dct)
R["defect_class_vs_size_cramers_v"] = round(float(np.sqrt(chi2d / (dct.values.sum() * (min(dct.shape) - 1)))), 3)

# 4. Within-lot clustering: permutation test (defect wafers, lots with >=3 defect wafers)
d = lab[lab.label != "none"]
d = d[d.groupby("lot").label.transform("size") >= 3]
codes = d.label.astype("category").cat.codes.values
lots = d.lot.astype("category").cat.codes.values


def mean_dominant_share(c):
    t = pd.crosstab(lots, c)
    return float((t.max(1) / t.sum(1)).mean())


obs = mean_dominant_share(codes)
null = [mean_dominant_share(rng.permutation(codes)) for _ in range(200)]
R["lot_clustering"] = {"lots": int(len(np.unique(lots))), "observed_mean_dominant_share": round(obs, 3),
                       "null_mean": round(float(np.mean(null)), 3), "null_max": round(float(np.max(null)), 3),
                       "perm_p": float((1 + sum(n_ >= obs for n_ in null)) / (1 + len(null)))}

# 5. Official split skew
off = lab[lab.official_split.isin(["Training", "Test"])]
ct = pd.crosstab(off.label, off.official_split)
chi2, p, dof, _ = stats.chi2_contingency(ct)
R["official_split_skew"] = {"chi2": round(chi2, 1), "p": float(p),
                            "cramers_v": round(float(np.sqrt(chi2 / ct.values.sum())), 3),
                            "share_in_official_test": (ct["Test"] / ct.sum(1)).round(3).to_dict()}
ours = pd.crosstab(lab.label, lab.split)
chi2o, po, _, _ = stats.chi2_contingency(ours)
R["our_split_balance"] = {"chi2": round(chi2o, 1), "p": float(po),
                          "cramers_v": round(float(np.sqrt(chi2o / (ours.values.sum() * 2))), 4)}

# 6. Mean failure heatmaps + examples (train split only)
fig, axes = plt.subplots(2, 9, figsize=(20, 5))
for j, c in enumerate(WM_CLASSES):
    idx = np.flatnonzero((lab.label == c).values & (lab.split == "train").values)
    axes[0, j].imshow((maps[idx] == 2).mean(0), cmap="magma", vmin=0, vmax=1)
    axes[0, j].set_title(f"{c}\nn={len(idx)}", fontsize=9)
    axes[1, j].imshow(maps[rng.choice(idx)], cmap="viridis", vmin=0, vmax=2)
for ax in axes.ravel():
    ax.axis("off")
axes[0, 0].text(-12, 32, "mean\nfail rate", fontsize=9, va="center", ha="right")
axes[1, 0].text(-12, 32, "random\nexample", fontsize=9, va="center", ha="right")
fig.tight_layout(); fig.savefig(FIG / "wm_class_heatmaps.png", dpi=110); plt.close(fig)

(TAB / "wm_eda.json").write_text(json.dumps(R, indent=1, default=float))
print(json.dumps(R, indent=1, default=float))
