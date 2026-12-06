"""SPC primitives: I-MR limits, Western Electric rules, capability. Pure functions, unit-tested.

Western Electric rules (z = (x - centre) / sigma), each flags the point that COMPLETES the pattern:
  WE1  1 point beyond 3 sigma
  WE2  2 of 3 consecutive beyond 2 sigma, same side
  WE3  4 of 5 consecutive beyond 1 sigma, same side
  WE4  8 consecutive on the same side of the centre line
Missing values are SKIPPED (rules run on the observed sequence), never imputed: an imputed
median would create fake in-control points and break runs artificially.
"""
import numpy as np

D2 = 1.128  # control-chart constant for moving ranges of size 2


def imr_limits(x):
    """Centre, sigma (from average moving range / d2) and 3-sigma limits from Phase-I data."""
    x = np.asarray(x, float)
    x = x[~np.isnan(x)]
    mr = np.abs(np.diff(x))
    sigma = mr.mean() / D2
    c = x.mean()
    return {"center": c, "sigma": sigma, "ucl": c + 3 * sigma, "lcl": c - 3 * sigma,
            "mr_bar": mr.mean(), "mr_ucl": 3.267 * mr.mean()}


def phase1_limits(x, max_iter=1):
    """Phase-I practice: drop points beyond 3 sigma and recompute.

    max_iter defaults to ONE pass. Verified on SECOM: repeated trimming on skewed data kept
    shrinking sigma (one sensor lost 45% of its Phase-I points), producing limits so tight that
    even shuffled in-control data alarmed ~10% of the time. One pass removes gross outliers only.
    """
    x = np.asarray(x, float)
    x = x[~np.isnan(x)]
    for _ in range(max_iter):
        lim = imr_limits(x)
        keep = (x <= lim["ucl"]) & (x >= lim["lcl"])
        if keep.all() or keep.sum() < 20:
            break
        x = x[keep]
    lim = imr_limits(x)
    lim["n_phase1_used"] = int(len(x))
    return lim


def _window_flags(cond, k, m):
    """True at i if >= k of the last m conditions (ending at i) are True AND cond[i] is True."""
    c = cond.astype(int)
    s = np.convolve(c, np.ones(m, int), mode="full")[: len(c)]
    return (s >= k) & cond


def western_electric(z):
    """Return dict rule -> boolean array (same length as z; False where z is NaN)."""
    z = np.asarray(z, float)
    ok = ~np.isnan(z)
    zz = z[ok]
    res = {}
    r = {
        "WE1": np.abs(zz) > 3,
        "WE2": _window_flags(zz > 2, 2, 3) | _window_flags(zz < -2, 2, 3),
        "WE3": _window_flags(zz > 1, 4, 5) | _window_flags(zz < -1, 4, 5),
        "WE4": _window_flags(zz > 0, 8, 8) | _window_flags(zz < 0, 8, 8),
    }
    for k, v in r.items():
        full = np.zeros(len(z), bool)
        full[ok] = v
        res[k] = full
    return res


def capability(x, lsl, usl, sigma_within):
    """Cpk uses short-term (within) sigma from moving ranges; Ppk uses overall sample std."""
    x = np.asarray(x, float)
    x = x[~np.isnan(x)]
    mu, s_all = x.mean(), x.std(ddof=1)
    cpk = min(usl - mu, mu - lsl) / (3 * sigma_within) if sigma_within > 0 else np.nan
    ppk = min(usl - mu, mu - lsl) / (3 * s_all) if s_all > 0 else np.nan
    out_of_spec = float(((x < lsl) | (x > usl)).mean())
    return {"mean": mu, "std_overall": s_all, "cpk": cpk, "ppk": ppk, "frac_out_of_spec": out_of_spec}
