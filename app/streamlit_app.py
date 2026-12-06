"""FabSense dashboard. Run: streamlit run app/streamlit_app.py

Organized around the yield engineer's questions (PRD 1.1): Where is yield lost? Is the process drifting?
Will this run fail and why? What does the failure look like? What should I check first?
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
import streamlit as st
from config import FIG, TAB, REPORTS, WM_CLASSES, DEMO, ROOT
from api import service as S

st.set_page_config(page_title="FabSense", layout="wide")
WAFER_CMAP = ListedColormap(["#f2f2f2", "#7fb3d5", "#c0392b"])   # no die / good / fail
DEFECTS = [c for c in WM_CLASSES if c != "none"]


def wafer_fig(m, title="", size=2.6):
    fig, ax = plt.subplots(figsize=(size, size))
    ax.imshow(np.asarray(m), cmap=WAFER_CMAP, vmin=0, vmax=2, interpolation="nearest")
    ax.set_title(title, fontsize=8); ax.axis("off")
    return fig


st.sidebar.title("FabSense v1")
st.sidebar.caption("Public benchmark data only (SECOM, WM-811K). The two datasets are not linked.")
PAGES = ["Overview", "Yield & lots", "Wafer defects", "Edge (on-device)", "SPC (process drift)", "Run risk",
         "Copilot (8D draft)", "Data quality"]
_slug = lambda p: p.split(" (")[0].lower().replace(" & ", "-").replace(" ", "-")   # ?page=copilot, ?page=wafer-defects
_q = st.query_params.get("page", "")
page = st.sidebar.radio("Page", PAGES, index=next((i for i, p in enumerate(PAGES) if _slug(p) == _q), 0))
st.sidebar.markdown("---")
st.sidebar.caption("Wafer maps: red = failed die, blue = good die, grey = no die.")
if DEMO:
    st.sidebar.info("Hosted demo: runs on a 24 MB subset of the wafer data (all defect wafers, 10,000 clean ones). "
                    "All metrics shown were computed on the full data. Code: see the GitHub repo.")

# ============================================================ Overview
if page == "Overview":
    st.title("FabSense: what failed, why, and what to check next")
    y, m = S.yield_summary(), S.headline_metrics()
    par = pd.DataFrame(y["yield_loss_pareto"]).set_index("label")
    par = par[par.index != "none"]
    ex = y["excursion_lots"]
    st.subheader("Fab health (WM-811K wafer test, 811K wafers)")
    c = st.columns(4)
    c[0].metric("Median die yield", f"{y['overall']['die_yield_median']:.1%}", f"{y['overall']['wafers']:,} wafers", delta_color="off")
    c[1].metric("Excursion lots", f"{ex['excursion_lots']:,}", f"{ex['share']:.1%} of lots (chance {ex['expected_share_if_normal']:.2%})", delta_color="off")
    top3 = par.head(3)
    c[2].metric("Top yield-loss pattern", top3.index[0], f"{top3.share_of_excess_loss.iloc[0]:.0%} of defect loss", delta_color="off")
    c[3].metric("Top 3 patterns", ", ".join(top3.index), f"{top3.share_of_excess_loss.sum():.0%} of defect loss", delta_color="off")
    spc = m["spc"]
    st.subheader("Process and models")
    c = st.columns(4)
    c[0].metric("SPC drift (SECOM)", f"{spc['phaseII_WE4_rate'] / spc['expected_WE4_rate']:.1f}× alarms",
                "WE4 rate after training vs calibrated expectation", delta_color="off")
    w_, r5 = m["wafer"], m["secom"]["review_top5"]
    c[1].metric("Defect classifier macro-F1", f"{w_['cnn_macro_f1']:.3f}", f"{w_['cnn_macro_f1'] - w_['baseline_macro_f1']:+.3f} vs feature baseline")
    c[2].metric("Missed defects (review mode)", f"{w_['escape_rate_escape_averse']:.1%}",
                f"{w_['escape_rate_escape_averse'] - w_['escape_rate_default']:+.1%} vs default", delta_color="inverse")
    c[3].metric("Run-risk ranking (SECOM)", f"{r5['lift']:.1f}× lift", f"top 5% of runs, p = {r5['perm_p_one_sided']:.2g}", delta_color="off")
    l, r = st.columns(2)
    l.image(str(FIG / "yield_loss_pareto.png"), caption="Where die yield is lost, by defect pattern (vs each product's normal yield)")
    r.image(str(FIG / "wm_class_heatmaps.png"), caption="What each pattern looks like: mean failure map per class")
    st.info(f"Honest notes. SECOM: reviewing the riskiest 5% of runs (2-weekly retraining) caught {r5['caught']} of "
            f"{r5['failures']} failures vs {r5['random_review_recall_mean'] * r5['failures']:.1f} by random review; the static "
            f"model has no significant skill on the 9-failure October test. Yield: lot numbers are not a time axis "
            f"(tested), so no yield trend is drawn. The two datasets come from different fabs.")

# ============================================================ Yield & lots
elif page == "Yield & lots":
    st.title("Die yield, yield-loss Pareto and excursion lots (WM-811K)")
    y = S.yield_summary()
    st.caption("Die yield = 1 − failed dies / dies on the wafer, for all 811,457 wafers. Each lot is compared with the "
               "normal yield of its own product (die count), because products differ widely.")
    par = pd.DataFrame(y["yield_loss_pareto"]).set_index("label")
    l, r = st.columns([3, 2])
    l.image(str(FIG / "yield_loss_pareto.png"))
    show = par[par.index != "none"][["wafers", "median_yield", "median_yield_gap_vs_product", "share_of_excess_loss", "cum_share"]]
    r.dataframe(show.rename(columns={"median_yield": "median yield", "median_yield_gap_vs_product": "gap vs product",
                                     "share_of_excess_loss": "share of loss", "cum_share": "cumulative"})
                .style.format({"median yield": "{:.1%}", "gap vs product": "{:+.1%}", "share of loss": "{:.0%}", "cumulative": "{:.0%}"}))
    r.caption("Edge-Ring costs only ~0.5 points per wafer vs its own product, but it is the most common pattern, "
              "so it still ranks high. Near-full is catastrophic per wafer but rare.")
    st.image(str(FIG / "yield_by_class_and_slot.png"))

    st.subheader("Excursion lots")
    ex = y["excursion_lots"]
    st.caption(f"Rule: {ex['rule']}. {ex['excursion_lots']:,} of {ex['lots_checked']:,} lots flagged "
               f"({ex['share']:.1%}; {ex['expected_share_if_normal']:.2%} expected by chance). "
               f"{ex['with_labeled_defect']} have a labeled defect pattern. A whole lot near 0% yield usually means a "
               f"tester/prober problem rather than a process defect: check that before root-causing.")
    f = st.selectbox("Dominant defect in lot", ["any (incl. unlabeled)"] + DEFECTS)
    lots = pd.DataFrame(S.excursion_lots(None if f.startswith("any") else f, 200))
    st.dataframe(lots[["lot", "product", "wafers", "lot_yield", "product_median_yield", "yield_gap", "dominant_defect", "defect_wafers"]]
                 .style.format({"lot_yield": "{:.1%}", "product_median_yield": "{:.1%}", "yield_gap": "{:+.1%}"}),
                 height=240, use_container_width=True)
    if len(lots):
        lot_id = st.selectbox("Open lot", lots.lot)
        L = S.get_lot(lot_id)
        w = pd.DataFrame(L["wafers"])
        c = st.columns(4)
        c[0].metric("Lot yield", f"{L['lot_yield']:.1%}", f"{L['yield_gap']:+.1%} vs product {L['product']}", delta_color="inverse")
        c[1].metric("Wafers", len(w))
        c[2].metric("Labeled defect wafers", int(L["defect_wafers"]))
        c[3].metric("Dominant defect", L["dominant_defect"] or "unlabeled")
        fig, ax = plt.subplots(figsize=(9, 2.4))
        colors = ["#c0392b" if (isinstance(l_, str) and l_ != "none") else "#7fb3d5" for l_ in w.label]
        ax.bar(w.slot, w.die_yield * 100, color=colors)
        ax.axhline(L["product_median_yield"] * 100, ls="--", c="k", lw=1, label="product median")
        ax.set(xlabel="slot", ylabel="die yield (%)", title="Yield by wafer slot (red = labeled defect pattern)")
        ax.legend(fontsize=8); fig.tight_layout(); st.pyplot(fig)
        mapped = w[w.has_map]
        if len(mapped):
            st.caption("Wafer maps (stored for labeled wafers only)")
            cols = st.columns(6)
            for i, row in enumerate(mapped.head(12).itertuples()):
                cols[i % 6].pyplot(wafer_fig(S.get_wafer(row.wafer_id)["map64"], f"slot {row.slot}: {row.label} ({row.die_yield:.0%})", 2))
        else:
            st.caption("No wafer in this lot is labeled, so no maps are stored; yield comes from die counts.")

# ============================================================ Wafer defects
elif page == "Wafer defects":
    st.title("Wafer-map defect classification (WM-811K)")
    lab = st.selectbox("Show test wafers of class", DEFECTS + ["none"])
    wid = st.selectbox("Wafer", S.test_wafer_ids(lab))
    out = S.classify_wafer_id(wid, 6)
    w = S.get_wafer(wid)
    c1, c2 = st.columns([1, 2])
    c1.pyplot(wafer_fig(w["map64"], f"{wid} | true: {w['label']}", 3.2))
    c2.metric("Predicted", out["defect_class"], f"confidence {out['confidence']:.1%}", delta_color="off")
    if out["send_to_review"] and out["defect_class"] == "none":
        c2.warning(f"Review mode: send to review as possible **{out['escape_averse_class']}** "
                   f"(P(none) {out['probabilities']['none']:.1%} is below the cut-off).")
    c2.bar_chart(pd.Series(out["probabilities"]))
    st.subheader("Most similar past wafers (CNN embedding, cosine)")
    if DEMO:
        st.caption("Demo index: all 17,517 defect training wafers + 10,000 of 102,878 clean ones, so neighbours can "
                   "differ slightly from the full search (precision@5 0.867 was measured on the full index).")
    cols = st.columns(5)
    for col, s in zip(cols, out["similar_wafers"][:5]):
        col.pyplot(wafer_fig(S.get_wafer(s["wafer_id"])["map64"], f"{s['label']} ({s['cosine']:.2f})", 2))
    l, r = st.columns(2)
    l.image(str(FIG / "wm_confusion_cnn.png"), caption="CNN confusion matrix, lot-grouped test")
    r.image(str(FIG / "wm_cnn_operating_points.png"), caption="Missed defects vs extra reviews: default vs review mode")

# ============================================================ Edge
elif page == "Edge (on-device)":
    import json as _json
    st.title("Edge: the wafer CNN on CPUs and Qualcomm chips")
    st.caption("Same trained CNN everywhere. fp32 = the model as trained; INT8 = weights and activations quantized "
               "with 500 validation maps (never test maps). Accuracy uses the same post-hoc steps as the main model.")
    eb = TAB / "edge_benchmark.json"
    if eb.exists():
        e = _json.loads(eb.read_text())
        st.subheader(f"This Mac, CPU (4 threads, batch 1, all {e['test_wafers']:,} deduplicated test wafers)")
        st.dataframe(pd.DataFrame([{"engine": k, "macro-F1": round(v["macro_f1_9"], 4), "latency p50 (ms)": round(v["p50_ms"], 3),
                                    "maps/s (batch 64)": round(v["throughput_maps_per_s_batch64"]), "size (MB)": round(v["size_mb"], 2),
                                    "same prediction as PyTorch": f"{v['argmax_agreement_vs_pytorch']:.2%}"}
                                   for k, v in e["engines"].items()]), hide_index=True, use_container_width=True)
    qh = TAB / "edge_qai_hub.json"
    if qh.exists():
        q = _json.loads(qh.read_text())
        st.subheader(f"Real Qualcomm devices (Qualcomm AI Hub, {q['runtime'].upper()}, batch 1)")
        st.caption(f"Accuracy on a stratified test subset of {q['subset']['maps']} maps (up to {q['subset']['per_class']} per "
                   f"class); the Mac's ONNX fp32 scores macro-F1 {q['mac_onnx_fp32_macro_f1_on_subset']:.4f} on the same maps. "
                   "Latency and memory are AI Hub's on-device profile; memory is the whole process (mostly the runtime), not the model alone.")
        rows = []
        for dev, vs in q["devices"].items():
            for v, r in vs.items():
                if "error" in r:
                    rows.append({"device": dev, "model": v, "latency (ms)": None, "error": r["error"]}); continue
                rows.append({"device": dev, "model": v, "latency (ms)": r.get("latency_ms"),
                             "process peak memory (MB)": round(r["peak_memory_mb"], 1) if r.get("peak_memory_mb") else None,
                             "runs on": ", ".join(f"{u} {n}" for u, n in r.get("layers_by_compute_unit", {}).items()),
                             "macro-F1 (subset)": round(r["macro_f1_on_subset"], 4) if "macro_f1_on_subset" in r else None,
                             "same prediction as Mac": f"{r['argmax_agreement_vs_mac_fp32']:.1%}" if "argmax_agreement_vs_mac_fp32" in r else None,
                             "AI Hub jobs": r.get("profile_job")})
        st.dataframe(pd.DataFrame(rows), hide_index=True, use_container_width=True,
                     column_config={"AI Hub jobs": st.column_config.LinkColumn(display_text="profile job")})
    else:
        st.info("No on-device results yet: run `python -m edge.qai_hub_run` (needs a Qualcomm AI Hub token).")

# ============================================================ SPC
elif page == "SPC (process drift)":
    st.title("Statistical process control (SECOM)")
    st.caption("Phase I limits from the training period; Phase II = later runs. Charts are calibrated on held-out "
               "data (false alarms 0.32% vs 0.27% theory). Cpk/Ppk use PROXY spec limits (SECOM has no specs).")
    summ = pd.DataFrame(S.spc_alert_summary())
    pv = summ.pivot_table(index="sensor", columns="rule", values="alerts", aggfunc="sum", fill_value=0)
    pv["total"] = pv.sum(1)
    l, r = st.columns([2, 3])
    l.markdown("**Phase II alerts by sensor and rule**")
    l.dataframe(pv.sort_values("total", ascending=False), height=420)
    sens = pd.DataFrame(S.spc_sensors())
    s = r.selectbox("Sensor chart", sens.sensor, format_func=lambda x: f"{x} ({sens.set_index('sensor').role[x]})")
    r.image(str(FIG / f"spc_{s}.png"))
    lim = pd.read_csv(TAB / "spc_limits.csv").set_index("sensor").loc[s]
    r.write(f"Chart type: **{lim.chart_type}** | Phase II WE1 {lim.phaseII_rate_WE1:.2%}, WE4 {lim.phaseII_rate_WE4:.2%} "
            f"| expected WE1 {lim.perm_null_rate_WE1:.2%}, WE4 {lim.perm_null_rate_WE4:.2%}")
    cap = pd.read_parquet(TAB / "cpk_table.parquet")
    r.dataframe(cap[cap.sensor == s][["period", "cpk", "ppk", "frac_out_of_spec", "spec_type"]].round(3))
    st.info("Reading: WE4 (8 in a row on one side) fires ~5× more than expected after training, a sustained shift. "
            "Alerts do not single out failing runs (Fisher p = 0.54): SPC tells you the process moved, not which run fails.")

# ============================================================ Run risk
elif page == "Run risk":
    st.title("Failure risk per production run (SECOM)")
    split = st.radio("Period", ["test", "val", "train"], horizontal=True)
    show = st.radio("Show", ["all runs (riskiest first)", "runs in the review budget", "runs with SPC alerts"], horizontal=True)
    preds = pd.read_parquet(TAB / "secom_predictions.parquet")
    preds = preds[preds.split == split].sort_values("risk", ascending=False).reset_index(drop=True)
    preds["rank"] = np.arange(1, len(preds) + 1)
    preds = preds.merge(S.spc_alert_counts(split), on="run_id", how="left").fillna({"alerts": 0})
    view = preds if show.startswith("all") else preds[preds.flagged] if "budget" in show else preds[preds.alerts > 0]
    ctx = S.spc_context(split)
    st.caption(f"{ctx['runs_with_alert']} of {ctx['runs']} runs in this period ({ctx['share_with_alert']:.0%}) have at least "
               f"one SPC alert. Risk and SPC alerts are unrelated (Spearman −0.06, p = 0.19), so the riskiest runs often have none.")
    lab_ = {r.run_id: f"#{r.rank} {r.run_id} | risk {r.risk:.1%} | {int(r.alerts)} SPC alert{'s' if r.alerts != 1 else ''}"
            f"{' | FAILED' if r.fail else ''}" for r in view.itertuples()}
    rid = st.selectbox(f"Run ({len(view)} shown)", list(lab_), format_func=lab_.get)
    r = S.get_failure_risk(rid)
    rank = int(preds.set_index("run_id").loc[rid, "rank"])
    c = st.columns(3)
    c[0].metric("Risk rank in period", f"#{rank} of {len(preds)}",
                "in review budget" if r["flagged_for_review"] else "outside budget", delta_color="off")
    c[1].metric("Review budget", f"top {r['review_budget']:.0%} of runs", f"risk ≥ {r['risk_cutoff']:.1%}", delta_color="off")
    c[2].metric("Actual outcome", "FAIL" if r["actual_fail"] else "pass")
    st.caption(r["note"])
    l, rr = st.columns(2)
    top = pd.DataFrame(S.get_top_sensors(rid, 8))
    fig, ax = plt.subplots(figsize=(6, 3))
    ax.barh(top.sensor[::-1], top.shap[::-1], color=np.where(top.shap[::-1] > 0, "#c0392b", "#2e86c1"))
    ax.set(xlabel="SHAP (log-odds; red raises risk)", title="Top drivers for this run"); fig.tight_layout()
    l.pyplot(fig)
    al = S.get_spc_alerts(rid)
    rr.subheader(f"SPC alerts on this run: {len(al)}")
    if al:
        rr.dataframe(pd.DataFrame(al))
    else:
        rr.write(f"None. For context, {ctx['share_with_alert']:.0%} of runs in this period have at least one.")

# ============================================================ Copilot
elif page == "Copilot (8D draft)":
    import os
    from copilot import graph
    st.title("Yield copilot: 8D draft (D2-D5)")
    ex_dir = REPORTS / "copilot" / "groq"
    if ex_dir.exists():
        st.subheader("Example reports (from the evaluation, gpt-oss-120b)")
        import json as _j
        cases = {c["id"]: c for c in map(_j.loads, (ROOT / "copilot" / "evals" / "cases.jsonl").read_text().splitlines())}
        names = [f.stem for f in sorted(ex_dir.glob("*.md")) if f.stem in cases]
        pick = st.selectbox("Evaluation case", names, index=names.index("center_hi_alerts") if "center_hi_alerts" in names else 0,
                            format_func=lambda k: f"{cases[k]['intent']}  ({k})")
        if cases[pick].get("user_note"):
            st.caption(f"Engineer's note in this case: \"{cases[pick]['user_note']}\"")
        with st.expander("Show the report", expanded=True):
            st.markdown((ex_dir / f"{pick}.md").read_text())
        st.subheader("Draft a new report")
    st.info("Demo scenario: pick a wafer and a run. The two public datasets are not linked, so the pairing is for "
            "illustration only. The copilot reads tools only; it cannot change data, recipes or equipment. Engineers decide.")
    c = st.columns(3)
    cls = c[0].selectbox("Wafer defect class (test set)", DEFECTS + ["none"])
    wid = c[0].selectbox("Wafer", S.test_wafer_ids(cls, 30))
    show = c[1].radio("Runs", ["in review budget", "with SPC alerts", "all"], horizontal=False)
    pr = pd.read_parquet(TAB / "secom_predictions.parquet")
    pr = pr[pr.split == "test"].sort_values("risk", ascending=False)
    pr = pr.merge(S.spc_alert_counts("test"), on="run_id", how="left").fillna({"alerts": 0})
    pr = pr[pr.flagged] if show.startswith("in") else pr[pr.alerts > 0] if show.startswith("with") else pr
    rid = c[1].selectbox("Run", pr.run_id, format_func=lambda r: f"{r} | {int(pr.set_index('run_id').alerts[r])} SPC alerts")
    have_key = bool(os.environ.get("ANTHROPIC_API_KEY"))
    # FABSENSE_DRAFTERS limits the choices where a drafter cannot run (e.g. a hosted demo has no local Ollama)
    allowed = [d for d in os.environ.get("FABSENSE_DRAFTERS", "groq,template" if DEMO else "claude,ollama,groq,hf,template").split(",") if d]
    from copilot.drafters import _env_or_dotenv
    # Groq first: the default (best score, ~6 s per report); without its key the template comes first
    order = (["groq", "ollama", "claude", "hf", "template"] if _env_or_dotenv("GROQ_API_KEY")
             else ["template", "groq", "ollama", "claude", "hf"])
    kind = c[2].radio("Drafter", [d for d in order if d in allowed],
                      format_func=lambda k: {"claude": "Claude (LLM)", "ollama": "Local open model (Ollama)",
                                             "hf": "Hosted open model (Hugging Face)",
                                             "groq": "Hosted open model (Groq, gpt-oss-120b)",
                                             "template": "Template (no LLM)"}[k])
    c[2].caption(("Ollama: free, runs on this machine (needs `ollama serve`, about 1 min per draft). " if "ollama" in allowed else "")
                 + ("Groq: open-weight model on Groq's free tier (needs GROQ_API_KEY). " if "groq" in allowed else "")
                 + ("Hugging Face: open model hosted by HF Inference Providers (needs HF_TOKEN). " if "hf" in allowed else "")
                 + ("" if have_key or "claude" not in allowed else "Claude needs ANTHROPIC_API_KEY."))
    note = st.text_input("Question or context (optional)", "")
    l, r = st.columns([1, 3])
    l.pyplot(wafer_fig(S.get_wafer(wid)["map64"], wid))
    LIVE_CAP = int(os.environ.get("FABSENSE_LIVE_DRAFTS", 3 if DEMO else 1000))    # LLM drafts per visitor session
    used = st.session_state.setdefault("live_drafts", 0)
    if kind != "template" and used >= LIVE_CAP:
        r.warning(f"This demo allows {LIVE_CAP} LLM drafts per visit (the free model quota is shared). "
                  "The template drafter still works, and the example reports above show the model's output.")
    elif r.button("Generate draft", type="primary"):
        try:
            with st.spinner("Calling tools and drafting..."):
                if kind != "template":
                    st.session_state.live_drafts = used + 1
                out = graph.run(wid, rid, note or None, graph.get_drafter(kind))
                if out["draft"] is None and "daily token limit" in str(out.get("error")):
                    st.warning("The free model's daily quota is used up. Showing the template draft (no LLM) instead; "
                               "the example reports above show the model's output.")
                    out = graph.run(wid, rid, note or None, graph.get_drafter("template"))
            ck = out["check"] or {}
            m = st.columns(3)
            m[0].metric("Grounding self-check", "PASS" if ck.get("passed") else ("n.a." if out["route"] == "insufficient" else "FAIL"))
            m[1].metric("Numbers/IDs grounded", f"{ck.get('grounded', 0)}/{ck.get('tokens_checked', 0)}")
            m[2].metric("Draft attempts", out["attempts"])
            st.markdown(out["report_md"])
            with st.expander("Raw tool outputs (what the copilot saw)"):
                st.json(out["tool_calls"])
        except Exception as e:
            st.error(f"Copilot failed: {type(e).__name__}: {e}")
    st.subheader("Evaluation suite: 18 cases, every model it was run on")
    st.caption("Each cell: cases passed / cases where the check applies. Same prompt, schema, tools and grounding "
               "self-check for every model; only the drafter changes. The template is the no-LLM reference: it can "
               "only restate evidence, so it passes by construction and shows the harness works.")
    from copilot.evals.compare import build, METRICS
    cmp_ = build()
    show_cols = ["model", "where", *METRICS, "all_checks", "sec_per_draft_median", "sec_per_draft_max", "model_minutes", "wall_minutes"]
    st.dataframe(cmp_[show_cols], hide_index=True, use_container_width=True)
    st.caption("sec_per_draft: what an engineer waits for one report (generation time of a draft; a failed self-check "
               "adds one retry). model_minutes: time spent generating drafts (reported by Ollama and the hosted APIs). wall_minutes: the "
               "whole run, including restarts, rate-limit waits and timed-out calls (the qwen3.5:9b run spanned an "
               "Ollama restart; llama3.2 includes one 10-minute timeout).")
    with st.expander("Which cases failed, per model"):
        for _, r in cmp_.iterrows():
            st.markdown(f"**{r.model}** ({r['where']}): {r.failed or 'none'}")

# ============================================================ Data quality
elif page == "Data quality":
    st.title("Data quality")
    st.markdown((REPORTS / "data_quality.md").read_text())
