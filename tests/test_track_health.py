import importlib.util
from pathlib import Path

import numpy as np

_p = Path(__file__).resolve().parents[1] / "src" / "tinh-nang" / "track_health.py"
_spec = importlib.util.spec_from_file_location("track_health", _p)
th = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(th)


def _seq(boxes, pts):
    n = len(boxes)
    return {
        "name": "sequence_99",
        "labels": {"frame": np.arange(n), "id": np.full(n, 7), "box": np.array(boxes, float)},
        "support": {("label", f, 7): (p, 10.0) for f, p in enumerate(pts)},
    }


def test_flags_size_yaw_and_empty():
    ok = [[0, 0, 0, 4, 2, 1.5, 0.0]] * 3
    bad = [ok[0], [0, 0, 0, 8, 2, 1.5, 3.0], ok[2]]
    assert th.track_health(_seq(ok, [30, 30, 30]))[0]["flags"] == []
    r = th.track_health(_seq(bad, [30, 0, 30]))[0]
    assert r["flags"] == ["size", "yaw", "empty"] and r["empty"] == 1
