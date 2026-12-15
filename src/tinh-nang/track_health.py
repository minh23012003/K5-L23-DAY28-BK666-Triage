"""Bảng sức khỏe track nhãn: đánh dấu track có kích thước/hướng nhảy bất thường hoặc hộp không có điểm LiDAR.

Chạy từ gốc repo (cần student_pack):
    python src/tinh-nang/track_health.py                  # cả 5 sequence, các track bị cờ
    python src/tinh-nang/track_health.py --seq sequence_04 --all
"""
from __future__ import annotations

import argparse
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from evalkit.core import SEQS, _track_rows, load_seq, wrap  # noqa: E402
from evalkit.episodes import SIZE_RATIO, YAW_DEG  # noqa: E402  (cùng ngưỡng với episode size/yaw)


def track_health(seq: dict) -> list[dict]:
    """Một dòng mỗi track nhãn: độ dài, bước nhảy kích thước/hướng lớn nhất, số frame hộp có 0 điểm."""
    L = seq["labels"]
    out = []
    for tid, rows in _track_rows(L).items():
        box = L["box"][rows]
        size_jump = (
            float(np.exp(np.abs(np.diff(np.log(np.maximum(box[:, 3:6], 1e-3)), axis=0)).max()))
            if len(rows) > 1 else 1.0
        )
        yaw_jump = (
            max(abs(math.degrees(float(wrap(b - a)))) for a, b in zip(box[:-1, 6], box[1:, 6]))
            if len(rows) > 1 else 0.0
        )
        pts = [seq["support"].get(("label", int(L["frame"][r]), tid)) for r in rows]
        pts = [p[0] for p in pts if p is not None]
        empty = sum(1 for p in pts if p == 0)
        flags = [name for name, bad in (
            ("size", size_jump > SIZE_RATIO), ("yaw", yaw_jump > YAW_DEG), ("empty", empty > 0)) if bad]
        out.append({"seq": seq["name"], "track": tid, "len": len(rows), "size_jump": round(size_jump, 2),
                    "yaw_jump": round(yaw_jump, 1), "empty": empty, "of": len(pts), "flags": flags})
    return sorted(out, key=lambda r: (-len(r["flags"]), -r["size_jump"], r["seq"], r["track"]))


def main(argv=None) -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--seq", choices=SEQS)
    ap.add_argument("--all", action="store_true", help="in cả track không bị cờ")
    ap.add_argument("--pack")
    a = ap.parse_args(argv)
    rows = [r for s in ([a.seq] if a.seq else SEQS) for r in track_health(load_seq(s, a.pack))]
    shown = rows if a.all else [r for r in rows if r["flags"]]
    print("seq          track    len  size_jump  yaw_jump  hộp_0_điểm  cờ")
    for r in shown:
        print(f"{r['seq']:<12} {r['track']:<8} {r['len']:<4} {r['size_jump']:<10} {r['yaw_jump']:<9} "
              f"{r['empty']}/{r['of']:<9} {','.join(r['flags'])}")
    print(f"\n{len(shown)}/{len(rows)} track bị cờ" if not a.all else f"\n{len(rows)} track")


if __name__ == "__main__":
    main()
