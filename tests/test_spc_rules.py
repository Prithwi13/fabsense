"""Unit tests: each Western Electric rule fires on a sequence built to trigger it and stays quiet otherwise."""
import numpy as np
from spc.rules import western_electric, imr_limits, phase1_limits, capability


def test_we1_single_point():
    z = np.zeros(20); z[10] = 3.5
    r = western_electric(z)
    assert r["WE1"].sum() == 1 and r["WE1"][10]


def test_we2_two_of_three():
    z = np.array([0, 2.5, 0.1, 2.4, 0, 0], float)
    r = western_electric(z)
    assert r["WE2"][3] and not r["WE2"][1]          # second point completes the pattern


def test_we2_needs_same_side():
    z = np.array([0, 2.5, -2.5, 0], float)
    assert not western_electric(z)["WE2"].any()


def test_we3_four_of_five():
    z = np.array([1.5, 1.2, 0.2, 1.1, 1.3, 0], float)
    assert western_electric(z)["WE3"][4]


def test_we4_eight_in_a_row():
    z = np.r_[np.full(7, 0.3), 0.3, -0.1]
    r = western_electric(z)
    assert r["WE4"][7] and not r["WE4"][6] and not r["WE4"][8]


def test_nan_skipped_not_breaking_runs():
    z = np.r_[np.full(4, 0.5), np.nan, np.full(4, 0.5)]
    r = western_electric(z)
    assert r["WE4"][-1] and not r["WE4"][4]          # 8 observed points in a row despite the gap


def test_in_control_noise_rarely_alarms():
    z = np.random.default_rng(0).normal(size=100_000)
    rate = western_electric(z)["WE1"].mean()
    assert 0.002 < rate < 0.0035                     # theory: 0.0027


def test_imr_sigma_matches_normal():
    x = np.random.default_rng(1).normal(10, 2, 50_000)
    lim = imr_limits(x)
    assert abs(lim["sigma"] - 2) < 0.05 and abs(lim["center"] - 10) < 0.05


def test_phase1_removes_outliers():
    x = np.r_[np.random.default_rng(2).normal(0, 1, 500), [50, 60]]
    assert phase1_limits(x)["n_phase1_used"] <= 500


def test_capability_centered():
    x = np.random.default_rng(3).normal(0, 1, 100_000)
    c = capability(x, -3, 3, 1.0)
    assert abs(c["cpk"] - 1) < 0.02 and abs(c["ppk"] - 1) < 0.02
