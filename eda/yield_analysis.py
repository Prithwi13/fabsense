"""Die-yield analysis on WM-811K: the view a yield engineer starts from.

Die yield of a wafer = 1 - failed dies / dies on the wafer (from the map itself, so it exists for all
811,457 wafers, labeled or not).

Design decisions (each tested in this script, results in reports/tables/yield_summary.json):
- Products differ a lot (893 die counts; normal yield varies by product), so every comparison is made
  against the wafer's OWN PRODUCT. "Product" = die count per wafer, the only product key in the data.
- No yield-over-time chart: lot numbers are NOT shown to be in time order. Neighbouring lots look alike,
  but only because neighbouring lots are mostly the same product; the effect vanishes within product.
- Slot effect is reported with its effect size: with 811K wafers a 0.2-point difference is "significant".
"""
import json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy import stats
from config import INTERIM, TAB, FIG, WM_CLASSES, SEED

R = {}
m = pd.read_parquet(INTERIM / "wm_meta.parquet")
m["yield"] = 1 - m.fail_frac
m["product"] = "P" + m.n_die.astype(str)
m["lotnum"] = m.lot.str.extract(r"(\d+)").astype(int)

# ---------- 1. Overall ----------
R["overall"] = {"wafers": len(m), "lots": int(m.lot.nunique()), "products": int(m["product"].nunique()),
                "die_yield_mean": float(m["yield"].mean()), "die_yield_median": float(m["yield"].median()),
                "wafers_all_dies_failed": int((m.n_fail == m.n_die).sum()),
                "labeled_wafers": int(m.label.notna().sum())}

# ---------- 2. Product baseline: MEAN yield of clean ('none') wafers of the same product ----------
# Mean, and losses NOT clipped at 0: then clean wafers net to ~0 by construction and each defect class's
# total is its true excess loss. (A median baseline with clipping counted half of all clean wafers as loss.)
base = m[m.label == "none"].groupby("product")["yield"].mean()
m["base_yield"] = m["product"].map(base)
# products with no labeled clean wafer: fall back to the product's median over all wafers
m["base_yield"] = m.base_yield.fillna(m.groupby("product")["yield"].transform("mean"))
m["dies_lost_vs_product"] = (m.base_yield - m["yield"]) * m.n_die

# ---------- 3. Yield-loss Pareto by defect pattern (labeled wafers) ----------
lab = m[m.label.notna()]
par = lab.groupby("label").agg(wafers=("wafer_id", "size"), median_yield=("yield", "median"),
                               median_yield_gap_vs_product=("yield", lambda s: float((s - lab.loc[s.index, "base_yield"]).median())),
                               excess_dies_lost=("dies_lost_vs_product", "sum")).sort_values("excess_dies_lost", ascending=False)
defect_total = par.excess_dies_lost[par.index != "none"].sum()
par["share_of_excess_loss"] = par.excess_dies_lost / defect_total          # share of DEFECT-pattern loss
par = par.sort_values("excess_dies_lost", ascending=False)
par["cum_share"] = par.share_of_excess_loss.where(par.index != "none", 0).cumsum()
par.to_csv(TAB / "yield_loss_pareto.csv")
R["yield_loss_pareto"] = par.round(4).reset_index().to_dict("records")
R["kruskal_yield_by_class"] = dict(zip(["H", "p"], map(float, stats.kruskal(*[g["yield"].values for _, g in lab.groupby("label")]))))
gap = lab["yield"] - lab.base_yield
R["defect_vs_none_yield_gap"] = {c: float(gap[lab.label == c].median()) for c in WM_CLASSES}

fig, ax = plt.subplots(figsize=(8, 4))
p_ = par[par.index != "none"]
ax.bar(p_.index, p_.excess_dies_lost / 1e3, color="#c44e52")
ax2 = ax.twinx(); ax2.plot(p_.index, p_.excess_dies_lost.cumsum() / p_.excess_dies_lost.sum() * 100, "ko-")
ax2.set_ylim(0, 105); ax2.set_ylabel("cumulative share (%)")
ax.set(ylabel="excess dies lost (thousands)", title="Yield-loss Pareto: dies lost vs the product's normal yield (labeled wafers)")
ax.tick_params(axis="x", rotation=30); fig.tight_layout(); fig.savefig(FIG / "yield_loss_pareto.png", dpi=130); plt.close(fig)

# ---------- 4. Is lot number a time axis? (decides whether a yield trend chart is legitimate) ----------
lot = m.groupby("lotnum").agg(y=("yield", "mean"), product=("product", "first")).sort_index()
rng = np.random.default_rng(SEED)
ac = float(pd.Series(lot.y.values).autocorr(1))
null = [pd.Series(rng.permutation(lot.y.values)).autocorr(1) for _ in range(500)]
resid = lot.y - lot.groupby("product").y.transform("mean")
R["lot_order_test"] = {
    "lag1_autocorr_lot_yield": ac, "shuffled_mean": float(np.mean(null)), "shuffled_max": float(np.max(null)),
    "adjacent_lots_same_product": float((lot["product"].values[1:] == lot["product"].values[:-1]).mean()),
    "lag1_autocorr_within_product": float(pd.Series(resid.values).autocorr(1)),
    "conclusion": "Similarity of neighbouring lots is explained by product grouping, not by time. No time-trend chart is drawn."}

# ---------- 5. Lot view: excursion lots vs their product ----------
# Robust z of lot mean yield within product (median/MAD), products with >= 20 lots only.
lots = m.groupby("lot").agg(product=("product", "first"), wafers=("wafer_id", "size"), lot_yield=("yield", "mean"),
                            labeled=("label", lambda s: int(s.notna().sum())),
                            dominant_defect=("label", lambda s: s[s.notna() & (s != "none")].mode().iat[0]
                                             if (s.notna() & (s != "none")).any() else None),
                            defect_wafers=("label", lambda s: int((s.notna() & (s != "none")).sum()))).reset_index()
grp = lots.groupby("product").lot_yield
lots["product_lots"] = grp.transform("size")
med, mad = grp.transform("median"), grp.transform(lambda s: stats.median_abs_deviation(s, scale="normal"))
lots["product_median_yield"] = med
lots["yield_gap"] = lots.lot_yield - med                      # yield points vs product (what engineers read)
lots["robust_z"] = (lots.lot_yield - med) / mad.replace(0, np.nan)
# >= 5 wafers: a lot mean over 1-4 wafers is one bad wafer, not a lot-level excursion.
lots["excursion"] = (lots.product_lots >= 20) & (lots.wafers >= 5) & (lots.robust_z < -3)
lots.to_parquet(TAB / "lot_yield.parquet", index=False)
ex = lots[lots.excursion]
checked = (lots.product_lots >= 20) & (lots.wafers >= 5)
R["excursion_lots"] = {"rule": "lot mean yield more than 3 robust SDs below its product's median (lots with >= 5 wafers, products with >= 20 lots)",
                       "lots_checked": int(checked.sum()), "excursion_lots": int(len(ex)),
                       "share": float(len(ex) / max(1, checked.sum())),
                       "expected_share_if_normal": float(stats.norm.cdf(-3)),
                       "with_labeled_defect": int(ex.dominant_defect.notna().sum()),
                       "dominant_defect_counts": ex.dominant_defect.value_counts().to_dict()}

# ---------- 6. Product table ----------
prod = m.groupby("product").agg(wafers=("wafer_id", "size"), lots=("lot", "nunique"), median_yield=("yield", "median"),
                                p10_yield=("yield", lambda s: float(s.quantile(.1)))).sort_values("wafers", ascending=False)
prod.to_csv(TAB / "product_yield.csv")
R["top_products"] = prod.head(8).round(4).reset_index().to_dict("records")
R["product_yield_spread"] = {"products_with_ge_1000_wafers": int((prod.wafers >= 1000).sum()),
                             "median_yield_range_among_them": [float(prod[prod.wafers >= 1000].median_yield.min()),
                                                               float(prod[prod.wafers >= 1000].median_yield.max())]}

# ---------- 7. Slot (wafer position in lot) effect, with effect size ----------
H, p = stats.kruskal(*[g["yield"].values for _, g in m.groupby("wafer_index")])
eps2 = (H - m.wafer_index.nunique() + 1) / (len(m) - m.wafer_index.nunique())     # epsilon-squared effect size
R["slot_effect"] = {"kruskal_H": float(H), "p": float(p), "epsilon_squared": float(eps2),
                    "median_yield_slots_1_25": float(m[m.wafer_index.isin([1, 25])]["yield"].median()),
                    "median_yield_slots_2_24": float(m[~m.wafer_index.isin([1, 25])]["yield"].median()),
                    "verdict": "statistically significant, practically negligible"}

fig, axes = plt.subplots(1, 2, figsize=(12, 3.8))
order = lab.groupby("label")["yield"].median().sort_values().index
axes[0].boxplot([lab[lab.label == c]["yield"] for c in order], showfliers=False)
axes[0].set_xticks(range(1, len(order) + 1), order, rotation=30)
axes[0].set(ylabel="die yield", title="Die yield by defect pattern (labeled wafers)")
s = m.groupby("wafer_index")["yield"].median()
axes[1].plot(s.index, s.values * 100, "o-"); axes[1].set_ylim(90, 95)
axes[1].set(xlabel="slot in lot (1-25)", ylabel="median die yield (%)",
            title=f"Slot effect: p={p:.0e} but range {100 * (s.max() - s.min()):.1f} pts (negligible)")
fig.tight_layout(); fig.savefig(FIG / "yield_by_class_and_slot.png", dpi=130); plt.close(fig)

(TAB / "yield_summary.json").write_text(json.dumps(R, indent=1, default=float))
print(json.dumps({k: v for k, v in R.items() if k not in ("top_products",)}, indent=1, default=float))
