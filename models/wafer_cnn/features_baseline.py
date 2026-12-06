"""Hand-crafted spatial features for the wafer-map baseline (the approach of the original WM-811K paper).

Feature groups and why each exists:
- density: overall fail fraction. Separates Near-full/Random (high) from the rest.
- rings (6) and sectors (8): fail density by radius and angle. Center = inner rings, Edge-Ring =
  outer ring everywhere, Edge-Loc = outer ring in ONE sector, Donut = middle rings.
- radon (2 x 20): Radon transform projections of the fail mask, mean/std per angle resampled to
  20 points. Lines (Scratch) create a sharp peak at one angle.
- geometry of the largest failed region: area, eccentricity, solidity, distance from centre,
  number of regions. Loc = one compact blob, Scratch = long thin region, Random = many tiny ones.
"""
import numpy as np
from scipy.ndimage import label
from skimage.measure import regionprops
from skimage.transform import radon

N = 64
yy, xx = np.mgrid[:N, :N]
cy = cx = (N - 1) / 2
R = np.hypot(yy - cy, xx - cx)
TH = (np.arctan2(yy - cy, xx - cx) + np.pi) / (2 * np.pi)          # 0..1
ANGLES = np.linspace(0, 180, 36, endpoint=False)


def _resample(v, n=20):
    return np.interp(np.linspace(0, len(v) - 1, n), np.arange(len(v)), v)


def features(m: np.ndarray) -> np.ndarray:
    die = m > 0
    fail = (m == 2).astype(float)
    nd = max(die.sum(), 1)
    rmax = R[die].max() if die.any() else 1
    rn = R / rmax
    f = [fail.sum() / nd]
    for k in range(6):                                              # radial rings
        msk = die & (rn >= k / 6) & (rn < (k + 1) / 6 + (k == 5) * 1e-6)
        f.append(fail[msk].mean() if msk.any() else 0.0)
    for k in range(8):                                              # angular sectors
        msk = die & (TH >= k / 8) & (TH < (k + 1) / 8)
        f.append(fail[msk].mean() if msk.any() else 0.0)
    sec = np.array(f[7:15])
    f += [sec.max() - sec.mean(), sec.std()]                        # localisation in angle
    sino = radon(fail, theta=ANGLES, circle=False)
    f += list(_resample(sino.mean(0))) + list(_resample(sino.std(0)))
    lab, nreg = label(fail, structure=np.ones((3, 3)))
    if nreg:
        props = max(regionprops(lab), key=lambda p: p.area)
        f += [props.area / nd, props.eccentricity, props.solidity,
              np.hypot(props.centroid[0] - cy, props.centroid[1] - cx) / rmax,
              props.major_axis_length / (2 * rmax), nreg / nd]
    else:
        f += [0, 0, 0, 0, 0, 0]
    return np.asarray(f, np.float32)


NAMES = (["density"] + [f"ring{k}" for k in range(6)] + [f"sector{k}" for k in range(8)] +
         ["sector_peak", "sector_std"] + [f"radon_mean{k}" for k in range(20)] +
         [f"radon_std{k}" for k in range(20)] +
         ["blob_area", "blob_ecc", "blob_solidity", "blob_dist", "blob_major", "n_regions"])
