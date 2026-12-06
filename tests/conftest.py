"""Tests that need built data/artifacts skip cleanly in CI (data is gitignored)."""
import pytest
from config import TAB, MODELS

NEEDS_ARTIFACTS = [TAB / "secom_predictions.parquet", TAB / "wm_cnn_results.json",
                   MODELS / "wafer_cnn" / "artifacts" / "cnn.pt"]


def pytest_collection_modifyitems(config, items):
    if all(p.exists() for p in NEEDS_ARTIFACTS):
        return
    skip = pytest.mark.skip(reason="built artifacts missing (run `make all`)")
    for it in items:
        if "test_api" in it.nodeid:
            it.add_marker(skip)
