import numpy as np
import torch
from pipeline.ingest_wm811k import resize_nearest
from models.wafer_cnn.cnn import WaferCNN, one_hot, dihedral
from models.wafer_cnn.features_baseline import features, NAMES


def test_resize_keeps_categories():
    m = np.random.default_rng(0).integers(0, 3, (37, 29)).astype(np.uint8)
    r = resize_nearest(m)
    assert r.shape == (64, 64) and set(np.unique(r)) <= {0, 1, 2}


def test_one_hot_channels_sum_to_one():
    x = torch.randint(0, 3, (4, 64, 64), dtype=torch.uint8)
    oh = one_hot(x)
    assert oh.shape == (4, 3, 64, 64) and torch.all(oh.sum(1) == 1)


def test_dihedral_preserves_pixel_counts():
    x = one_hot(torch.randint(0, 3, (16, 64, 64), dtype=torch.uint8))
    d = dihedral(x)
    assert torch.equal(x.sum((2, 3)), d.sum((2, 3)))      # rotation/flip only moves pixels


def test_cnn_shapes():
    m = WaferCNN().eval()
    x = one_hot(torch.randint(0, 3, (2, 64, 64), dtype=torch.uint8))
    assert m(x).shape == (2, 9) and m.embed(x).shape == (2, 128)
    assert sum(p.numel() for p in m.parameters()) < 1_000_000


def test_features_length_and_finite():
    m = np.zeros((64, 64), np.uint8)
    yy, xx = np.mgrid[:64, :64]
    m[(yy - 31.5) ** 2 + (xx - 31.5) ** 2 < 30 ** 2] = 1
    m[30:34, 10:54] = 2                                   # a horizontal scratch
    f = features(m)
    assert len(f) == len(NAMES) and np.isfinite(f).all()
