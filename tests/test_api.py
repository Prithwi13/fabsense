"""API contract tests (need built artifacts: run `make all` first)."""
import numpy as np
from fastapi.testclient import TestClient
from api.main import app
from api import service as S

c = TestClient(app)


def test_health():
    assert c.get("/health").json() == {"status": "ok"}


def test_run_risk_and_drivers():
    rid = S.list_runs("test")[0]
    r = c.get(f"/run/{rid}/risk").json()
    assert 0 <= r["risk"] <= 1 and r["run_id"] == rid
    assert r["review_budget"] == 0.10 and 0 < r["rank_pct_in_period"] <= 1
    assert r["flagged_for_review"] == (r["risk"] >= r["risk_cutoff"])
    d = c.get(f"/run/{rid}/drivers?k=3").json()
    assert len(d) == 3 and all(x["sensor"].startswith("s") for x in d)


def test_unknown_run_404():
    assert c.get("/run/NOPE/risk").status_code == 404


def test_classify_any_size_map():
    m = np.ones((40, 37), int)
    m[18:22, :] = 2
    r = c.post("/wafer/classify", json={"map": m.tolist(), "k_similar": 3}).json()
    assert r["defect_class"] in r["probabilities"] and len(r["similar_wafers"]) == 3
    assert abs(sum(r["probabilities"].values()) - 1) < 1e-3
    assert r["escape_averse_class"] in r["probabilities"]
    assert r["send_to_review"] == (r["probabilities"]["none"] < float(r["review_rule"].split(">= ")[1].split(" ")[0]))


def test_classify_rejects_bad_values():
    assert c.post("/wafer/classify", json={"map": [[0, 5], [1, 1]]}).status_code == 422


def test_wafer_by_id_excludes_itself():
    wid = S.test_wafer_ids("Center", 1)[0]
    r = c.get(f"/wafer/{wid}").json()
    assert r["true_label"] == "Center" and all(s["wafer_id"] != wid for s in r["similar_wafers"])


def test_metrics():
    m = c.get("/metrics").json()
    assert m["data_quality"]["fail"] == 0 and 0 < m["wafer"]["cnn_macro_f1"] <= 1


def test_copilot_endpoint():
    import json
    from copilot.evals.run_evals import CASES
    k = json.loads(CASES.read_text().splitlines()[0])
    r = c.post("/copilot/report", json={"wafer_id": k["wafer_id"], "run_id": k["run_id"], "drafter": "template"})
    assert r.status_code == 200
    j = r.json()
    assert j["check"]["passed"] and "Demo scenario" in j["report_md"] and j["drafter"].startswith("deterministic")
    assert c.post("/copilot/report", json={"wafer_id": "W999999999", "run_id": k["run_id"]}).status_code == 404
    assert c.post("/copilot/report", json={"wafer_id": k["wafer_id"], "run_id": k["run_id"], "drafter": "x"}).status_code == 422


def test_yield_and_lot_endpoints():
    s = c.get("/yield/summary").json()
    assert s["overall"]["wafers"] == 811457
    ex = c.get("/yield/excursions", params={"n": 5}).json()
    assert len(ex) == 5 and all(e["excursion"] for e in ex)
    gaps = [e["yield_gap"] for e in ex]
    assert gaps == sorted(gaps)
    lot = c.get(f"/lot/{ex[0]['lot']}").json()
    assert lot["lot"] == ex[0]["lot"] and len(lot["wafers"]) == ex[0]["wafers"]
    assert c.get("/lot/nolot").status_code == 404
