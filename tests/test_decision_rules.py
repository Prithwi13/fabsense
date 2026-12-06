"""Decision rules added after the audit: SECOM review budget and CNN escape-averse point."""
import numpy as np
import torch
from config import WM_CLASSES
from models.secom_xgb.budget import at_budget
from models.wafer_cnn.operating import NONE, decide, escape_stats


def test_budget_flags_exact_share_and_counts_hits():
    y = np.array([1, 0, 0, 0, 0, 0, 0, 0, 0, 1])
    p = np.array([.9, .8, .1, .1, .1, .1, .1, .1, .1, .05])
    r = at_budget(y, p, 0.2)                 # top 2 runs
    assert r["flagged"] == 2 and r["caught"] == 1 and r["recall"] == 0.5
    assert abs(r["lift"] - (0.5 / 0.2)) < 1e-9


def test_budget_random_scores_lift_near_one():
    rng = np.random.default_rng(0)
    y = (rng.random(20000) < 0.06).astype(int)
    assert abs(at_budget(y, rng.random(20000), 0.1)["lift"] - 1) < 0.15


def test_decide_none_only_when_confident():
    p = torch.zeros(3, len(WM_CLASSES))
    p[0, NONE], p[0, 1] = 0.95, 0.05          # confident none -> none
    p[1, NONE], p[1, 3] = 0.80, 0.20          # unsure none -> best defect (index 3)
    p[2, 5], p[2, NONE] = 0.70, 0.30          # defect argmax stays defect
    out = decide(p, 0.88).tolist()
    assert out == [NONE, 3, 5]


def test_decide_low_cutoff_equals_argmax_when_none_wins():
    p = torch.softmax(torch.randn(500, len(WM_CLASSES)), 1)
    am = p.argmax(1)
    d = decide(p, 0.0)
    assert torch.equal(d[am == NONE], am[am == NONE])


def test_escape_stats():
    s = escape_stats(["none", "none", "Loc", "Scratch"], ["Loc", "none", "none", "Scratch"])
    assert (s["escapes"], s["false_alarms"], s["escape_rate"], s["false_alarm_rate"]) == (1, 1, 0.5, 0.5)
