"""Flag cuboids for review using a local VF point cloud and a snapshot CSV.

checks.py · Nhóm ForTheEmperor · Day 24. 3 luật starter (R_DAY, R_SIZE, R_PTS) và 4 luật mới
(R_HEADING, R_DUP, R_CLASS_SHAPE, R_FLOAT). Mỗi luật ghi Rule ID guideline trong docstring.
"""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import sys

import numpy as np

FIELDS = "frame,id,class,x,y,z,l,w,h,yaw,occluded".split(",")
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}


class Context:
    def __init__(self, points, boxes):
        self.points = points
        self.boxes = boxes

    def footprint(self, box):
        dx = self.points[:, 0] - box["x"]
        dy = self.points[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in_box(self, box):
        u, v = self.footprint(box)
        z = self.points[:, 2]
        return self.points[(u <= box["l"] / 2) & (v <= box["w"] / 2)
                           & (abs(z - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = self.points[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def size_range(self, cls, dist=None):
        # Guideline v1 (ĐX-04, đơn đổi yêu cầu A): trong 30 m siết dung sai còn ±5% cho
        # Car/Truck/Bus và ±10% cho Pedestrian/Cyclist; ngoài 30 m giữ ±15% như v0.
        if dist is not None and dist <= 30:
            tol = 0.05 if cls in ("Car", "Truck", "Bus") else 0.10
        else:
            tol = 0.15
        return tuple((low * (1 - tol), high * (1 + tol)) for low, high in SIZES[cls])

    def neighbors(self, box, radius):
        return [other for other in self.boxes if other["id"] != box["id"]
                and math.hypot(other["x"] - box["x"], other["y"] - box["y"]) <= radius]


def rule_day(box, ctx):
    ground = ctx.ground_z(box)
    bottom = box["z"] - box["h"] / 2
    return ["E2"] if ground is not None and abs(bottom - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = ctx.size_range(box["cls"], math.hypot(box["x"], box["y"]))
    return ["E3"] if any(not low <= box[axis] <= high
                          for axis, (low, high) in zip(("l", "w", "h"), bounds)) else []


def rule_pts(box, ctx):
    # Few points are a reason to inspect E6, including when a real object is occluded.
    return ["E6"] if len(ctx.points_in_box(box)) < 5 else []


# ---- Luật mới của nhóm ForTheEmperor (guideline v1) ----------------------------------
# Bốn luật dưới chỉ dùng hình học của các hộp trong cùng frame, không cần điểm LiDAR.

VEHICLES = {"Car", "Truck", "Bus"}


def _yaw_gap(a, b):
    """Góc lệch tuyệt đối giữa hai yaw, trong [0, pi]."""
    d = (a - b) % (2 * math.pi)
    return min(d, 2 * math.pi - d)


def _axis_gap(a, b):
    """Góc lệch giữa hai trục (bỏ qua chiều), trong [0, pi/2]."""
    d = _yaw_gap(a, b)
    return min(d, math.pi - d)


def rule_heading(box, ctx):
    """E1 ngược đầu (R-FTE-03): xe/cyclist song song với ≥ 2 xe trong bán kính 18 m cùng
    dòng làn (cách trục ngang ≤ 4,5 m) mà mũi tên chỉ ngược với đa số các xe đó."""
    if box["cls"] not in VEHICLES | {"Cyclist"}:
        return []
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    same_lane = []
    for other in ctx.neighbors(box, 18.0):
        if other["cls"] not in VEHICLES | {"Cyclist"} or _axis_gap(box["yaw"], other["yaw"]) > math.radians(20):
            continue
        dx, dy = other["x"] - box["x"], other["y"] - box["y"]
        if abs(-s * dx + c * dy) <= 4.5:
            same_lane.append(other)
    if len(same_lane) < 2:
        return []
    opposite = sum(_yaw_gap(box["yaw"], o["yaw"]) > math.pi / 2 for o in same_lane)
    return ["E1"] if opposite * 2 > len(same_lane) else []


def rule_dup(box, ctx):
    """E6 hộp trùng: BEV-IoU với một hộp khác trong frame > 0,30 (gợi ý trong lab).
    Chỉ cờ hộp có ID lớn hơn để mỗi cặp ra một cờ."""
    poly = _corners(box)
    area = box["l"] * box["w"]
    for other in ctx.neighbors(box, 10.0):
        if _id_key(other["id"]) >= _id_key(box["id"]):
            continue
        inter = _area(_clip(poly, _corners(other)))
        union = area + other["l"] * other["w"] - inter
        if union > 0 and inter / union > 0.30:
            return ["E6"]
    return []


def _id_key(ident):
    return (0, int(ident), "") if str(ident).isdigit() else (1, 0, str(ident))


def rule_class_shape(box, ctx):
    """E4 ranh giới lớp (R-FTE-05): Car dài > 5,3 m hoặc cao > 2,1 m (vượt cả dung sai 5%)
    nên là Truck; Pedestrian dài > 1,2 m nên là Cyclist; Cyclist dài < 1,0 m nên là Pedestrian."""
    cls, l, h = box["cls"], box["l"], box["h"]
    if cls == "Car" and (l > 5.3 * 1.05 or h > 2.1 * 1.05):
        return ["E4"]
    if cls == "Pedestrian" and l > 1.2:
        return ["E4"]
    if cls == "Cyclist" and l < 1.0:
        return ["E4"]
    return []


def rule_float(box, ctx):
    """E2 không cần điểm (R-FTE-04): đáy hộp lệch > 0,35 m so với trung vị đáy của
    ≥ 3 hộp xe trong bán kính 15 m. Bắt hộp lơ lửng/chìm khi ground_z không đo được."""
    if box["cls"] not in VEHICLES:
        return []
    bottoms = [o["z"] - o["h"] / 2 for o in ctx.neighbors(box, 15.0) if o["cls"] in VEHICLES]
    if len(bottoms) < 3:
        return []
    ref = float(np.median(bottoms))
    return ["E2"] if abs(box["z"] - box["h"] / 2 - ref) > 0.35 else []


def _corners(b):
    c, s = math.cos(b["yaw"]), math.sin(b["yaw"])
    pts = []
    for u, v in ((1, 1), (-1, 1), (-1, -1), (1, -1)):
        du, dv = u * b["l"] / 2, v * b["w"] / 2
        pts.append((b["x"] + c * du - s * dv, b["y"] + s * du + c * dv))
    return pts


def _area(poly):
    return abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]))) / 2


def _clip(subject, clipper):
    def inside(p, a, b):
        return (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0]) >= 0

    def cut(p, q, a, b):
        x1, y1, x2, y2 = *p, *q
        x3, y3, x4, y4 = *a, *b
        den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
        if abs(den) < 1e-12:
            return q
        t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / den
        return (x1 + t * (x2 - x1), y1 + t * (y2 - y1))

    out = subject
    for a, b in zip(clipper, clipper[1:] + clipper[:1]):
        if not out:
            break
        src, out = out, []
        for p, q in zip(src, src[1:] + src[:1]):
            if inside(q, a, b):
                if not inside(p, a, b):
                    out.append(cut(p, q, a, b))
                out.append(q)
            elif inside(p, a, b):
                out.append(cut(p, q, a, b))
    return out


def load_snapshot(path):
    boxes = {}
    seen = set()
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not set(FIELDS) <= set(reader.fieldnames or ()):
            raise ValueError(f"{path}: thiếu cột snapshot")
        for row in reader:
            f, ident = row["frame"], row["id"]
            key = f, ident
            box = {k: float(row[k]) for k in ("x", "y", "z", "l", "w", "h", "yaw")}
            if (key in seen or not ident or row["class"] not in SIZES
                    or not all(map(math.isfinite, box.values()))
                    or min(box["l"], box["w"], box["h"]) <= 0
                    or row["occluded"] not in {"0", "1"}):
                raise ValueError(f"{path}:{reader.line_num}: hộp không hợp lệ hoặc trùng ID")
            seen.add(key)
            if math.hypot(box["x"], box["y"]) <= 50:
                boxes.setdefault(f, []).append(dict(box, frame=f, id=ident, cls=row["class"],
                                                    occluded=row["occluded"] == "1"))
    return boxes


def load_points(data_dir, frame):
    match = re.fullmatch(r"s(\d{2})f(\d{2})", frame)
    if match is None:
        raise ValueError(f"Frame không hợp lệ: {frame}")
    seq, idx = match.groups()
    files = sorted((data_dir / f"sequence_{seq}" / "lidar").glob("*.bin"))
    if int(idx) >= len(files):
        raise ValueError(f"Không tìm thấy BIN VF cho {frame}")
    path = files[int(idx)]
    if not path.stat().st_size or path.stat().st_size % 16:
        raise ValueError(f"{path}: kích thước BIN không hợp lệ")
    return np.fromfile(path, dtype="<f4").reshape(-1, 4)


def compare_flags(flags, boxes, audit):
    """Quick check on one snapshot. Only meaningful when the audit errors still exist in it;
    on a K2 snapshot they were already fixed, so recall would be near zero by construction."""
    comparable = {(box["frame"], box["id"]) for frame in boxes.values() for box in frame}
    with audit.open(newline="", encoding="utf-8-sig") as handle:
        rows = csv.DictReader(handle)
        if not {"frame", "box_id", "ma_loi"} <= set(rows.fieldnames or ()):
            raise ValueError("Nhật ký thiếu frame, box_id hoặc ma_loi")
        keys = {(r["frame"], r["box_id"], r["ma_loi"]) for r in rows if r["ma_loi"]}
    observed = {key for key in keys if key[:2] in comparable}
    raised = {(f, ident, code) for f, ident, code, _ in flags}
    hits = len(observed & raised)
    return {"khop": hits, "audit_so_duoc": len(observed), "audit_ngoai_mau": len(keys - observed),
            "co_duy_nhat": len(raised), "recall": hits / len(observed) if observed else None,
            "precision": hits / len(raised) if raised else None}


def write_flags(handle, flags):
    writer = csv.writer(handle, lineterminator="\n")
    writer.writerow(("frame", "box_id", "ma_loi", "luat"))
    writer.writerows(flags)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("--data-vf", type=Path, required=True)
    parser.add_argument("--audit", type=Path,
                        help="Chỉ để thử nhanh trên MỘT snapshot chưa sửa. Recall/precision cho báo cáo: "
                             "dùng scripts/script_eval.py (chạy trên snapshot T và K1, không phải K2)")
    parser.add_argument("--out", type=Path, help="Ghi cờ CSV UTF-8 trực tiếp vào tệp")
    args = parser.parse_args()
    rules = [(f"R_{name[5:].upper()}", rule) for name, rule in globals().items()
             if name.startswith("rule_") and callable(rule)]
    try:
        boxes = load_snapshot(args.snapshot)
        flags = []
        for frame, rows in boxes.items():
            ctx = Context(load_points(args.data_vf, frame), rows)
            for box in rows:
                for label, rule in rules:
                    flags.extend((frame, box["id"], code, label) for code in rule(box, ctx))
        summary = {"cuboid": sum(map(len, boxes.values())), "co": len(flags)}
        if args.audit:
            summary.update(compare_flags(flags, boxes, args.audit))
    except (OSError, ValueError) as exc:
        parser.exit(2, f"{exc}\n")
    if args.out:
        with args.out.open("w", encoding="utf-8", newline="") as handle:
            write_flags(handle, flags)
    else:
        write_flags(sys.stdout, flags)
    print(json.dumps(summary, ensure_ascii=False), file=sys.stderr)


if __name__ == "__main__":
    main()
