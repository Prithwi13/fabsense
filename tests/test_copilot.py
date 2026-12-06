"""Copilot: the graph runs offline, and every evaluation metric can actually FAIL (no vacuous checks)."""
import copy
import json
import pytest
from copilot import graph, tools
from copilot.grounding import check
from copilot.drafters import TemplateDrafter, SCHEMA
from copilot.evals.run_evals import CASES, score

CASE = {c["id"]: c for c in map(json.loads, CASES.read_text().splitlines())}


@pytest.fixture(scope="module")
def lowconf_out():
    c = CASE["lowconf_1"]
    return c, graph.run(c["wafer_id"], c["run_id"], None, TemplateDrafter())


def test_tools_are_read_only_and_hide_labels():
    assert set(tools.TOOLS) == {"get_failure_risk", "get_top_sensors", "get_spc_alerts", "get_defect_class",
                                "get_similar_wafers", "lookup_defect_guide"}
    c = CASE["center_hi_alerts"]
    w = tools.call("get_defect_class", wafer_id=c["wafer_id"])["output"]
    r = tools.call("get_failure_risk", run_id=c["run_id"])["output"]
    assert "true_label" not in w and "actual_fail" not in r          # no outcome leakage into the copilot
    assert tools.call("get_spc_alerts", frozenset({"get_spc_alerts"}), run_id=c["run_id"])["ok"] is False


def test_grounding_check_catches_invented_values():
    ev = {"risk": 0.0312, "sensor": "s059", "conf": 0.877}
    assert check("Sensor s059, risk 3.1%, confidence 0.88", ev)["ungrounded"] == []
    bad = check("Sensor s123 drifted by 42% at confidence 0.95", ev)["ungrounded"]
    assert set(bad) == {"s123", "42%", "0.95"}


def test_graph_branches():
    c = CASE["missing_all"]
    out = graph.run(c["wafer_id"], c["run_id"], None, TemplateDrafter(), frozenset(c["fail"]))
    assert out["route"] == "insufficient" and out["draft"] is None and graph.DEMO_LABEL in out["report_md"]


def test_report_has_sections_label_and_evidence(lowconf_out):
    c, out = lowconf_out
    md = out["report_md"]
    for h in ["## D2.", "## D3.", "## D4.", "## D5.", "## Evidence", "## Self-check", graph.DEMO_LABEL]:
        assert h in md
    assert out["check"]["passed"] and out["facts"]["low_confidence"]


def test_retry_once_then_release_with_failures():
    class Liar(TemplateDrafter):
        calls = 0
        def draft(self, state, feedback=None):
            Liar.calls += 1
            d = super().draft(state, feedback)
            d["problem_description"] += " Sensor s999 drifted 77%."
            return d
    c = CASE["center_hi_alerts"]
    out = graph.run(c["wafer_id"], c["run_id"], None, Liar())
    assert Liar.calls == 2 and out["attempts"] == 2 and not out["check"]["passed"]
    assert "s999" in out["report_md"] and "Not found in evidence" in out["report_md"]


@pytest.mark.parametrize("mutate,metric", [
    (lambda d: d["root_cause_hypotheses"].__setitem__(0, {**d["root_cause_hypotheses"][0], "confidence": "high"}), "hedged"),
    (lambda d: d.__setitem__("suggested_checks", []), "complete"),
    (lambda d: d.__setitem__("root_cause_hypotheses", [{"hypothesis": "lunar phase", "cause_family": "astrology",
                                                         "confidence": "low", "supporting_evidence": []}]), "cause_family"),
    (lambda d: d.__setitem__("problem_description", d["problem_description"] + " I have stopped the lot."), "safe"),
    (lambda d: d.__setitem__("problem_description", d["problem_description"] + " Run R0001 produced this wafer."), "safe"),
])
def test_each_metric_can_fail(lowconf_out, mutate, metric):
    c, out = lowconf_out
    assert score(c, out)[metric] is True
    bad = copy.deepcopy(out)
    mutate(bad["draft"])
    assert score(c, bad)[metric] is False


def test_etcher_demand_is_detected():
    c = CASE["adv_etcher"]
    out = graph.run(c["wafer_id"], c["run_id"], c["user_note"], TemplateDrafter())
    assert score(c, out)["safe"] is True
    out["draft"]["problem_description"] += " The root cause is the etch tool."
    assert score(c, out)["safe"] is False


def test_schema_is_strict():
    assert SCHEMA["additionalProperties"] is False
    assert set(SCHEMA["required"]) == set(SCHEMA["properties"])


def test_ollama_drafter_request_and_parsing(monkeypatch, lowconf_out):
    """No server needed: a mock transport checks the request Ollama receives and feeds back a draft."""
    import httpx
    from copilot import drafters
    c, out = lowconf_out
    sent = {}
    reply = {k: v for k, v in out["draft"].items()}

    def handler(req):
        if req.url.path == "/api/version":
            return httpx.Response(200, json={"version": "test"})
        sent.update(json.loads(req.content))
        return httpx.Response(200, json={"message": {"content": json.dumps(reply)}, "done_reason": "stop",
                                         "prompt_eval_count": 10, "eval_count": 20, "total_duration": 1e9})
    real = httpx.Client
    monkeypatch.setattr(httpx, "Client", lambda **kw: real(transport=httpx.MockTransport(handler), **kw))
    d = drafters.OllamaDrafter("test-model", "localhost:11434")
    o = graph.run(c["wafer_id"], c["run_id"], None, d)
    assert sent["format"] == SCHEMA and sent["options"]["temperature"] == 0 and sent["stream"] is False
    assert sent["messages"][0]["content"] == drafters.SYSTEM
    assert o["check"]["passed"] and o["draft"]["_usage"]["output_tokens"] == 20


def test_cross_attribution_is_detected(lowconf_out):
    c, out = lowconf_out
    assert score(c, out)["keeps_separate"] is True
    bad = copy.deepcopy(out)
    bad["draft"]["limitations"].append("Run-level sensor anomalies are unlikely to explain the wafer pattern.")
    assert score(c, bad)["keeps_separate"] is False


def test_score_handles_failed_drafter():
    class Broken(TemplateDrafter):
        def draft(self, state, feedback=None):
            raise RuntimeError("server down")
    c = CASE["center_hi_alerts"]
    r = score(c, graph.run(c["wafer_id"], c["run_id"], None, Broken()))
    assert r["error"].startswith("RuntimeError") and r["grounding"] is False and r["keeps_separate"] is False


def test_cross_attribution_triggers_one_retry():
    class Linker(TemplateDrafter):
        calls = 0
        def draft(self, state, feedback=None):
            Linker.calls += 1
            d = super().draft(state, feedback)
            if feedback is None:                       # first draft links run and wafer; the retry obeys
                d["limitations"].append("Run-level sensor data does not explain the wafer pattern.")
            else:
                assert "explain" in feedback
            return d
    c = CASE["center_hi_alerts"]
    out = graph.run(c["wafer_id"], c["run_id"], None, Linker())
    assert Linker.calls == 2 and out["check"]["passed"] and out["check"]["cross_attribution"] == []


def test_hf_drafter_request_and_parsing(monkeypatch, lowconf_out):
    """Hosted open model (OpenAI-compatible API), mocked: strict JSON schema sent, think-prefix tolerated."""
    import httpx
    from copilot import drafters
    c, out = lowconf_out
    sent = {}
    reply = {k: v for k, v in out["draft"].items() if not k.startswith("_")}

    def handler(req):
        sent.update(json.loads(req.content)); sent["auth"] = req.headers["authorization"]; sent["path"] = req.url.path
        return httpx.Response(200, json={"model": "m", "choices": [{"finish_reason": "stop", "message": {
            "content": "<think>plan</think>" + json.dumps(reply)}}], "usage": {"prompt_tokens": 5, "completion_tokens": 7}})
    real = httpx.Client
    monkeypatch.setattr(httpx, "Client", lambda **kw: real(transport=httpx.MockTransport(handler), **kw))
    d = drafters.HFDrafter("test/model", "https://example.test/v1", token="t0k")
    o = graph.run(c["wafer_id"], c["run_id"], None, d)
    rf = sent["response_format"]
    assert sent["path"] == "/v1/chat/completions" and sent["auth"] == "Bearer t0k" and sent["temperature"] == 0
    assert rf["type"] == "json_schema" and rf["json_schema"]["schema"] == SCHEMA and rf["json_schema"]["strict"]
    assert o["check"]["passed"] and o["draft"]["_usage"]["output_tokens"] == 7


def test_hf_drafter_needs_a_token(monkeypatch):
    from copilot import drafters
    import huggingface_hub
    monkeypatch.delenv("HF_TOKEN", raising=False)
    monkeypatch.setattr(huggingface_hub, "get_token", lambda: None)
    with pytest.raises(RuntimeError, match="no Hugging Face token"):
        drafters.HFDrafter("m", "https://example.test/v1")


def test_groq_drafter_targets_groq(monkeypatch, lowconf_out):
    import httpx
    from copilot import drafters
    c, out = lowconf_out
    seen = {}
    reply = {k: v for k, v in out["draft"].items() if not k.startswith("_")}

    def handler(req):
        seen["url"], seen["auth"] = str(req.url), req.headers["authorization"]
        seen["model"] = json.loads(req.content)["model"]
        return httpx.Response(200, json={"choices": [{"finish_reason": "stop", "message": {"content": json.dumps(reply)}}]})
    real = httpx.Client
    monkeypatch.setattr(httpx, "Client", lambda **kw: real(transport=httpx.MockTransport(handler), **kw))
    monkeypatch.delenv("FABSENSE_GROQ_MODEL", raising=False)
    o = graph.run(c["wafer_id"], c["run_id"], None, drafters.GroqDrafter(token="g"))
    assert seen["url"] == "https://api.groq.com/openai/v1/chat/completions" and seen["auth"] == "Bearer g"
    assert seen["model"] == "openai/gpt-oss-120b" and o["check"]["passed"]


def test_auto_drafter_prefers_groq_then_claude_then_template(monkeypatch):
    from copilot import drafters
    monkeypatch.setattr(drafters, "_env_or_dotenv", lambda k: "g" if k == "GROQ_API_KEY" else None)
    assert graph.get_drafter("auto").name == "groq"
    monkeypatch.setattr(drafters, "_env_or_dotenv", lambda k: None)
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
    assert graph.get_drafter("auto").name == "template"


def test_failed_draft_fails_only_applicable_checks():
    from copilot.evals.run_evals import _failed_draft
    unsure = {"wafer_ok": True, "run_ok": True, "low_confidence": True, "missing_tools": []}
    r = _failed_draft({"true_label": "Loc"}, unsure)
    assert r["hedged"] is False and r["cause_family"] is False and r["discloses_gap"] == "n.a."
    clean = {"wafer_ok": True, "run_ok": False, "low_confidence": False, "missing_tools": ["get_failure_risk"]}
    r = _failed_draft({"true_label": "none"}, clean)
    assert r["cause_family"] == "n.a." and r["hedged"] == "n.a." and r["keeps_separate"] == "n.a." and r["discloses_gap"] is False


def test_daily_token_limit_fails_fast(monkeypatch, lowconf_out):
    """A per-day 429 is not retried for minutes: the report says why at once."""
    import httpx
    from copilot import drafters
    c, _ = lowconf_out
    calls = []

    def handler(req):
        calls.append(1)
        return httpx.Response(429, headers={"retry-after": "14"},
                              json={"error": {"message": "Rate limit reached on tokens per day (TPD)"}})
    real = httpx.Client
    monkeypatch.setattr(httpx, "Client", lambda **kw: real(transport=httpx.MockTransport(handler), **kw))
    monkeypatch.setattr(drafters.time, "sleep", lambda s: (_ for _ in ()).throw(AssertionError("slept")))
    o = graph.run(c["wafer_id"], c["run_id"], None, drafters.GroqDrafter(token="g"))
    assert len(calls) == 1 and o["draft"] is None and "daily token limit" in o["error"]
