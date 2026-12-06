"""Exact cosine k-nearest-neighbour search in NumPy.

Replaces faiss.IndexFlatIP (also an exact brute-force search). Reason: faiss-cpu and torch each ship
their own libomp on macOS; loading both in one process aborts (OMP Error #15) or segfaults (exit 139).
121K x 128 embeddings is small enough that chunked matrix products are fast.
"""
import numpy as np


def l2_normalize(x):
    x = np.asarray(x, dtype=np.float32)
    return x / np.maximum(np.linalg.norm(x, axis=1, keepdims=True), 1e-12)


def knn(base_normed, queries, k=5, chunk=2048):
    """Return (similarities, indices), each (n_queries, k), sorted by descending cosine."""
    q = l2_normalize(queries)
    sims, idx = np.empty((len(q), k), np.float32), np.empty((len(q), k), np.int64)
    for i in range(0, len(q), chunk):
        s = q[i:i + chunk] @ base_normed.T
        part = np.argpartition(-s, k - 1, axis=1)[:, :k]
        ps = np.take_along_axis(s, part, 1)
        o = np.argsort(-ps, axis=1)
        idx[i:i + chunk], sims[i:i + chunk] = np.take_along_axis(part, o, 1), np.take_along_axis(ps, o, 1)
    return sims, idx
