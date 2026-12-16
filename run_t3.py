"""T3 offline: official matching, shared GT slices, aggregate Markdown only.

Importing this module never discovers or reads a pack. Only main() loads data.
Run tests/test_run_t3.py separately with synthetic data; run main only in the authorized offline environment.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
import math
from pathlib import Path

import numpy as np

from evalkit import SEQS, load_seq, match_all
from evalkit.episodes import SIZE_RATIO, YAW_DEG


BASELINE = (6816, 5683, 5438)  # GT, TP v1, TP v2, IoU 0.3
GROUPS = {
    "Khoảng cách BEV": ("< 10 m", "10–20 m", "20–30 m", "≥ 30 m"),
    "Class nhãn": tuple(f"Class {c}" for c in range(1, 6)),
    "Điểm LiDAR": ("< 8 điểm", "8–19 điểm", "20–39 điểm", "≥ 40 điểm", "Thiếu/không hợp lệ"),
    "Vị trí sequence": ("Đầu", "Giữa", "Cuối"),
    "Khoảng đứt": ("Gần khoảng đứt", "Ngoài vùng gần khoảng đứt"),
}
DEFINITIONS = {
    "Khoảng cách BEV": "hypot(x, y) của tâm GT; [0,10), [10,20), [20,30), [30,+∞) m",
    "Class nhãn": "cls của GT, lần lượt 1, 2, 3, 4, 5; matching vẫn không xét class",
    "Điểm LiDAR": "support[(label, frame, track_id)].n_points; thiếu, âm hoặc không nguyên vào nhóm riêng",
    "Vị trí sequence": "floor(3 × frame / n_frames): 0=đầu, 1=giữa, 2=cuối; dùng chỉ số frame, không chia theo số GT",
    "Khoảng đứt": "gap g nằm giữa g−1 và g; gần nếu min(abs(f−(g−1)), abs(f−g)) ≤ 2, tức [g−3,g+2] cắt theo sequence",
}


def ratio(a, b):
    return f"{100 * a / b:.4f}% ({a}/{b})" if b else "N/A (0/0; không có GT)"


def delta(a, b, denominator):
    return f"{float(Fraction(100 * (b - a), denominator)):+.4f}" if denominator else "N/A"


def validate_pair(v1, v2):
    """Require identical GT in identical order so every mask means the same thing."""
    if v1["name"] != v2["name"] or v1["n_frames"] != v2["n_frames"]:
        raise ValueError("Hai phiên bản không cùng sequence/timeline.")
    if v1["n_frames"] <= 0 or list(v1["ts"]) != list(v2["ts"]) or list(v1["gaps"]) != list(v2["gaps"]):
        raise ValueError("Timeline hoặc khoảng đứt không khớp.")
    for key in ("frame", "ts", "id", "box", "cls"):
        if not np.array_equal(v1["labels"][key], v2["labels"][key]):
            raise ValueError(f"GT giữa v1/v2 khác nhau ở trường {key}; không ghi báo cáo.")
    labels = v1["labels"]
    n = len(labels["id"])
    if any(len(labels[k]) != n for k in ("frame", "ts", "box", "cls")):
        raise ValueError("Các cột GT không cùng độ dài.")
    if not np.isfinite(labels["box"]).all() or not np.isin(labels["cls"], range(1, 6)).all():
        raise ValueError("GT có hộp không hữu hạn hoặc class ngoài 1–5.")
    for seq in (v1, v2):
        for table in (seq["labels"], seq["preds"]):
            keys = list(zip(table["frame"].tolist(), table["id"].tolist()))
            if len(set(keys)) != len(keys):
                raise ValueError("Trùng (frame, ID) trong cùng một bảng.")
            if ((table["frame"] < 0) | (table["frame"] >= seq["n_frames"])).any():
                raise ValueError("Frame nằm ngoài timeline.")
    for f, tid in zip(labels["frame"], labels["id"]):
        key = ("label", int(f), int(tid))
        a, b = v1["support"].get(key), v2["support"].get(key)
        # Only label n_points defines a slice, not prediction support or support.dist.
        pa = None if a is None else a[0]
        pb = None if b is None else b[0]
        if pa != pb and not (pa is not None and pb is not None and np.isnan(pa) and np.isnan(pb)):
            raise ValueError("Support nhãn dùng cắt lát khác nhau giữa hai bản.")


def slice_masks(seq):
    labels = seq["labels"]
    frame = labels["frame"]
    distance = np.hypot(labels["box"][:, 0], labels["box"][:, 1])
    db = np.searchsorted([10, 20, 30], distance, side="right")
    points = np.full(len(frame), np.nan)
    for i, (f, tid) in enumerate(zip(frame, labels["id"])):
        support = seq["support"].get(("label", int(f), int(tid)))
        if support is not None and support[0] is not None:
            points[i] = support[0]
    valid = np.isfinite(points) & (points >= 0) & (points == np.floor(points))
    pb = np.searchsorted([8, 20, 40], points, side="right")
    pb[~valid] = 4
    third = 3 * frame // seq["n_frames"]
    near = np.zeros(len(frame), dtype=bool)
    for g in seq["gaps"]:
        near |= (frame >= g - 3) & (frame <= g + 2)
    return {
        "Khoảng cách BEV": [db == i for i in range(4)],
        "Class nhãn": [labels["cls"] == c for c in range(1, 6)],
        "Điểm LiDAR": [pb == i for i in range(5)],
        "Vị trí sequence": [third == i for i in range(3)],
        "Khoảng đứt": [near, ~near],
    }


def slice_counts(masks, hit1, hit2):
    """Prove coverage, exclusivity and numerator conservation per sequence/group."""
    expected = (len(hit1), int(hit1.sum()), int(hit2.sum()))
    out = {}
    for group, members in masks.items():
        if not np.all(np.sum(np.stack(members), axis=0) == 1):
            raise ValueError(f"Nhóm lát {group} không phải phân hoạch GT.")
        rows = [(int(m.sum()), int((m & hit1).sum()), int((m & hit2).sum())) for m in members]
        if tuple(sum(row[k] for row in rows) for k in range(3)) != expected:
            raise ValueError(f"Tổng tử/mẫu số nhóm {group} không khớp.")
        out[group] = rows
    return out


def temporal_errors(seq, matches):
    """Frame counters and distinct erroneous tracks, without building/exporting episodes.

    Event thresholds follow evalkit.episodes. ID is counted separately on both
    sides, as in _events, unlike metric IDSW (label side only). A matched pred
    ID event maps to its GT track. Unmatched pred tracks stay on the P side.
    """
    labels, preds = seq["labels"], seq["preds"]
    lab, pred = matches["lab_match"], matches["pred_match"]
    events = {k: np.zeros(seq["n_frames"], int) for k in ("miss", "fp", "id_L", "id_P", "cls", "yaw", "size")}
    tracks_l = [set() for _ in range(seq["n_frames"])]
    tracks_p = [set() for _ in range(seq["n_frames"])]

    def mark(typ, f, tid, side="L"):
        events[typ][f] += 1
        (tracks_l if side == "L" else tracks_p)[f].add(int(tid))

    for i in np.flatnonzero(lab < 0):
        mark("miss", int(labels["frame"][i]), labels["id"][i])
    for j in np.flatnonzero(pred < 0):
        mark("fp", int(preds["frame"][j]), preds["id"][j], "P")
    for i in np.flatnonzero(lab >= 0):
        j = lab[i]
        lb, pb = labels["box"][i], preds["box"][j]
        f, tid = int(labels["frame"][i]), labels["id"][i]
        if labels["cls"][i] != preds["cls"][j]:
            mark("cls", f, tid)
        yaw = (pb[6] - lb[6] + math.pi) % (2 * math.pi) - math.pi
        if abs(math.degrees(yaw)) > YAW_DEG:
            mark("yaw", f, tid)
        size = np.abs(np.log(np.maximum(pb[3:6], 1e-3) / np.maximum(lb[3:6], 1e-3)))
        if size.max() > math.log(SIZE_RATIO):
            mark("size", f, tid)
    for side, table, other, matching in (("L", labels, preds, lab), ("P", preds, labels, pred)):
        last = {}
        for i in np.lexsort((table["frame"], table["id"])):
            j = matching[i]
            if j < 0:
                continue
            tid, oid = int(table["id"][i]), int(other["id"][j])
            if tid in last and last[tid] != oid:
                mark("id_" + side, int(table["frame"][i]), tid if side == "L" else oid)
            last[tid] = oid
    return events, np.array([len(t) for t in tracks_l]), np.array([len(t) for t in tracks_p])


def analyze_pairs(pairs, expected=BASELINE):
    """No I/O. pairs may be wholly synthetic; expected is mandatory in production."""
    totals = {g: [[0, 0, 0] for _ in names] for g, names in GROUPS.items()}
    sequences, time, hist, concentration = [], [], [], []
    weighted = [0, 0, 0]
    names_seen = set()
    for v1, v2 in pairs:
        validate_pair(v1, v2)
        if v1["name"] in names_seen:
            raise ValueError("Sequence bị lặp.")
        names_seen.add(v1["name"])
        m1, m2 = match_all(v1, iou=0.3), match_all(v2, iou=0.3)
        hit1, hit2 = m1["lab_match"] >= 0, m2["lab_match"] >= 0
        masks = slice_masks(v1)
        counts = slice_counts(masks, hit1, hit2)
        for group, rows in counts.items():
            for accumulator, row in zip(totals[group], rows):
                for k in range(3):
                    accumulator[k] += row[k]
        n, a, b = len(hit1), int(hit1.sum()), int(hit2.sum())
        sequences.append((v1["name"], n, a, b))
        weights = np.where(v1["labels"]["cls"] >= 4, 2, 1)
        for k, val in enumerate((weights.sum(), weights[hit1].sum(), weights[hit2].sum())):
            weighted[k] += int(val)
        gained = int((~hit1 & hit2).sum())
        lost = int((hit1 & ~hit2).sum())
        if b - a != gained - lost:
            raise ValueError("Đối chiếu TP trên cùng GT không khớp.")
        for version, seq, matches, hits in (("v1", v1, m1, hit1), ("v2", v2, m2, hit2)):
            events, errors_l, errors_p = temporal_errors(seq, matches)
            if int(events["miss"].sum()) != n - int(hits.sum()):
                raise ValueError("Tổng miss theo thời gian không khớp FN.")
            fthird = 3 * np.arange(seq["n_frames"]) // seq["n_frames"]
            for t, mask in enumerate(masks["Vị trí sequence"]):
                fm = fthird == t
                time.append((seq["name"], version, GROUPS["Vị trí sequence"][t],
                             int(mask.sum()), int((hits & mask).sum()),
                             *(int(events[k][fm].sum()) for k in events),
                             int(errors_l[fm].sum()), int(errors_p[fm].sum()),
                             int((errors_l[fm] >= 2).sum()), int(fm.sum())))
            bins = (errors_l == 0, errors_l == 1, errors_l == 2,
                    (errors_l >= 3) & (errors_l <= 4), errors_l >= 5)
            hist.append((seq["name"], version, *(int(x.sum()) for x in bins),
                         int(errors_l.max()), int(errors_p.max()), int((errors_l + errors_p).max()), seq["n_frames"]))
            top_n = max(1, math.ceil(0.1 * seq["n_frames"]))
            fn = events["miss"]
            all_errors = errors_l + errors_p
            # Each measure chooses its own top frames; no frame indices leave memory.
            top_fn = int(np.sort(fn)[-top_n:].sum())
            top_errors = int(np.sort(all_errors)[-top_n:].sum())
            width = min(5, seq["n_frames"])
            peak_fn = int(np.convolve(fn, np.ones(width, int), mode="valid").max())
            concentration.append((seq["name"], version, top_n, seq["n_frames"],
                                  top_fn, int(fn.sum()), top_errors, int(all_errors.sum()), width, peak_fn))
        sequences[-1] += (lost, gained)
    baseline = tuple(sum(row[k] for row in sequences) for k in (1, 2, 3))
    if baseline != tuple(expected):
        raise ValueError(f"Baseline tổng hợp không khớp: GT/TP v1/TP v2={baseline}, cần {tuple(expected)}. Không ghi báo cáo.")
    for group, rows in totals.items():
        if tuple(sum(r[k] for r in rows) for k in range(3)) != baseline:
            raise ValueError(f"Tổng nhóm {group} không khớp baseline.")
    class_rows = totals["Class nhãn"]
    if tuple(sum(r[k] * (1 if c < 3 else 2) for c, r in enumerate(class_rows)) for k in range(3)) != tuple(weighted):
        raise ValueError("Weighted recall không khớp tổng theo class.")
    return dict(totals=totals, baseline=baseline, weighted=weighted, sequences=sequences,
                time=time, hist=hist, concentration=concentration)


def table(headers, rows):
    return ["| " + " | ".join(headers) + " |", "| " + " | ".join("---" for _ in headers) + " |",
            *("| " + " | ".join(str(value).replace("|", "\\|") for value in row) + " |" for row in rows), ""]


def render_report(result):
    """Keep templates/slices.md title, table columns and two question headings."""
    n, a, b = result["baseline"]
    lines = ["# Cắt lát — Nhóm NHOM47", "",
             "Kết quả tổng hợp T3 offline, IoU BEV ≥ 0,3; API `load_seq`, `match_all`. "
             "Ghép tham lam trên toàn bộ hộp trong từng frame trước khi lọc lát, không xét class. "
             "Mỗi hộp GT khớp khi `lab_match >= 0`. Không lọc score, không rematch riêng từng lát.", "",
             "Mỗi recall ghi TP/GT; delta = 100 × (TP v2 − TP v1) / GT, tính trước khi làm tròn. "
             "GT < 30 được cảnh báo ít mẫu; GT = 0 ghi N/A. Các nhóm lát khác nhau chồng lặp, "
             "chỉ cộng các lát trong cùng một nhóm.", ""]
    rows = []
    for group, names in GROUPS.items():
        for name, (gt, tp1, tp2) in zip(names, result["totals"][group]):
            note = f"Δ {delta(tp1, tp2, gt)} đpt"
            if gt < 30:
                note += "; ÍT MẪU (GT < 30)"
            rows.append((f"{group}: {name}", DEFINITIONS[group], ratio(tp1, gt), ratio(tp2, gt), note))
    lines += table(("Lát", "Định nghĩa", "Recall v1 (a/b)", "Recall v2 (a/b)", "Nhận xét"), rows)
    lines += ["## Kiểm tổng các phân hoạch", ""]
    checks = []
    for group, members in result["totals"].items():
        sums = tuple(sum(r[k] for r in members) for k in range(3))
        checks.append((group, *sums, "PASS"))
    lines += table(("Nhóm", "GT", "TP v1", "TP v2", "Đối chiếu baseline"), checks)
    lines += [f"Baseline: v1 {ratio(a, n)}, v2 {ratio(b, n)}; Δ {delta(a, b, n)} đpt. "
              "Chỉ ghi tệp sau khi mọi kiểm tra GT, tử số và mẫu số đạt.", "",
              "## Lát nào suy giảm nhiều nhất từ v1 sang v2?", ""]
    eligible = [(Fraction(100 * (t2 - t1), gt), group, name, gt, t1, t2)
                for group, names in GROUPS.items()
                for name, (gt, t1, t2) in zip(names, result["totals"][group]) if gt >= 30]
    if eligible:
        worst = min(x[0] for x in eligible)
        selected = [x for x in eligible if x[0] == worst]
        prefix = "Suy giảm lớn nhất trong các lát GT ≥ 30" if worst < 0 else "Không có lát GT ≥ 30 suy giảm; delta nhỏ nhất"
        lines += [prefix + ": " + "; ".join(f"{g} / {s}: {ratio(t1, gt)} → {ratio(t2, gt)}, Δ {float(d):+.4f} đpt"
                                               for d, g, s, gt, t1, t2 in selected) + ".", ""]
    else:
        lines += ["Không có lát GT ≥ 30 để xếp hạng ổn định.", ""]
    lines += ["Các lát ít mẫu vẫn được giữ trong bảng, không dùng để xếp hạng chính. "
              "Chênh lệch giữa lát có thể phản ánh thành phần mẫu; đây là mô tả, chưa kiểm định ý nghĩa thống kê.", "",
              "## Lát nào có recall thấp ở cả hai bản (khả năng không phải do mô hình)?", "",
              "Quy ước mô tả: thấp nếu cả hai recall < 80% và GT ≥ 30; ngưỡng này không phải tiêu chí gán nguyên nhân.", ""]
    low = [(g, s, gt, t1, t2) for _, g, s, gt, t1, t2 in eligible if 5 * t1 < 4 * gt and 5 * t2 < 4 * gt]
    lines += ["; ".join(f"{g} / {s}: {ratio(t1, gt)} và {ratio(t2, gt)}" for g, s, gt, t1, t2 in low) + "." if low
              else "Không có lát GT ≥ 30 thỏa quy ước trên.", "",
              "Recall thấp ở cả hai bản không đủ để loại trừ lỗi mô hình hoặc kết luận lỗi nhãn/cảm biến/quy trình. "
              "Cần T4 và bằng chứng do nhóm kiểm tra trực tiếp trước khi gán nguyên nhân gốc.", "",
              "## Theo sequence và đối chiếu trên cùng GT", ""]
    lines += table(("Sequence", "GT", "Recall v1", "Recall v2", "Δ đpt", "TP v1 mất ở v2", "TP v2 mới có"),
                   [(s, gt, ratio(t1, gt), ratio(t2, gt), delta(t1, t2, gt), lost, gained)
                    for s, gt, t1, t2, lost, gained in result["sequences"]])
    lines += ["Mất = khớp v1 nhưng không khớp v2; mới có = không khớp v1 nhưng khớp v2. "
              "TP v2 − TP v1 = mới có − mất. Đây là trạng thái matching, không phải kết luận nguồn lỗi.", "",
              "## Recall theo sequence và đoạn thời gian", ""]
    paired_time = {}
    for row in result["time"]:
        s, v, part, gt, tp = row[:5]
        paired_time.setdefault((s, part), {})[v] = (gt, tp)
    paired_rows = []
    for (s, part), versions in paired_time.items():
        gt, t1 = versions["v1"]
        gt2, t2 = versions["v2"]
        if gt != gt2:
            raise ValueError("Mẫu số lát thời gian khác nhau giữa hai bản.")
        paired_rows.append((s, part, ratio(t1, gt), ratio(t2, gt), delta(t1, t2, gt),
                            "ÍT MẪU (GT < 30)" if gt < 30 else ""))
    lines += table(("Sequence", "Đoạn", "Recall v1 TP/GT", "Recall v2 TP/GT", "Δ đpt", "Lưu ý"), paired_rows)
    lines += [
              "## Lỗi theo thời gian", "",
              "Các bảng sau chỉ tổng hợp theo sequence và ba đoạn thời gian, không chứa dòng hộp, ID track, "
              "frame cụ thể hay episode. Với 60 frame: đầu 0–19, giữa 20–39, cuối 40–59. "
              "Khoảng đứt dùng `gaps` chính thức, không coi `ego[0] = None` là gap. "
              "Vùng ±2 frame được tính từ cả hai bờ của gap; khác quy ước `near_gap` ±1 trong `episodes.py`.", "",
              "Lỗi: miss=GT không khớp; FP=dự đoán không khớp; cls=class khác; yaw=lệch góc quấn >90°; "
              "size=tỉ số kích thước bất kỳ vượt 1,3 theo kiểm tra log của evalkit; id_L/id_P=đổi ID đối ứng "
              "so với lần khớp gần nhất trên từng phía. id_P không cộng vào metric IDSW. "
              "Các loại lỗi có thể chồng lặp trên cùng hộp.", ""]
    time_rows = []
    for s, v, part, gt, tp, miss, fp, il, ip, cls, yaw, size, el, ep, multi, frames in result["time"]:
        time_rows.append((s, v, part, ratio(tp, gt), miss, fp, il, ip, cls, yaw, size, el, ep, f"{multi}/{frames}"))
    lines += table(("Sequence", "Bản", "Đoạn", "Recall TP/GT", "FN", "FP", "id_L", "id_P", "cls", "yaw", "size",
                    "GT track-frame lỗi", "FP track-frame", "Frame ≥2 GT track lỗi / frame đoạn"), time_rows)
    lines += ["GT track-frame lỗi đếm mỗi track nhãn tối đa một lần mỗi frame, gộp miss/cls/yaw/size/id_L/id_P; "
              "id_P khớp được quy về track GT hiện tại. FP track-frame đếm track dự đoán chưa khớp riêng. "
              "Không gộp ID số của hai phía thành cùng một track.", "",
              "## Số track đồng thời bị lỗi", ""]
    lines += table(("Sequence", "Bản", "0 GT track", "1 GT track", "2 GT track", "3–4 GT track", "≥5 GT track",
                    "Max GT track", "Max FP track", "Max tổng hai phía", "Tổng frame"), result["hist"])
    lines += ["Năm cột phân bố là số frame, cộng lại bằng tổng frame (kể cả frame không có GT). "
              "Cực đại tổng tính trực tiếp từng frame, không cộng hai cực đại riêng.", "",
              "## Mức tập trung lỗi", ""]
    conc_rows = []
    for s, v, k, frames, topfn, fn, tope, err, width, peak in result["concentration"]:
        share = lambda x, y: f"{100*x/y:.4f}% ({x}/{y})" if y else "N/A (0/0; không có lỗi)"
        conc_rows.append((s, v, f"{k}/{frames}", share(topfn, fn), share(tope, err), f"{peak}/{fn}", width))
    lines += table(("Sequence", "Bản", "Top frame / tất cả frame", "FN trong top / tổng FN",
                    "Track-frame lỗi trong top / tổng", "FN trong cửa sổ liên tục lớn nhất / tổng FN", "Độ rộng cửa sổ"), conc_rows)
    lines += ["Top = ceil(10% số frame), xếp riêng theo FN hoặc tổng track-frame lỗi; hai tập top có thể khác nhau "
              "và có thể rời nhau theo thời gian. Cửa sổ liên tục rộng min(5, n_frames), không vượt ranh giới sequence; "
              "không tính thời gian mất giữa các frame ở gap. Bảng ba đoạn ở trên cho biết vị trí tập trung. "
              "Nhiều track lỗi đồng thời hoặc lỗi gần gap là tương quan, chưa chứng minh nguyên nhân.", "",
              "## Recall có trọng số phục vụ T6", ""]
    wn, wa, wb = result["weighted"]
    lines += table(("Cách tính", "v1", "v2", "Δ đpt"),
                   [("Recall thường", ratio(a, n), ratio(b, n), delta(a, b, n)),
                    ("Class 1–3: w=1; class 4–5: w=2", ratio(wa, wn), ratio(wb, wn), delta(wa, wb, wn))])
    lines += ["Weighted recall = Σ(w × matched) / Σw trên cùng GT; tử/mẫu số có trọng số không phải số hộp. "
              "Không lấy trung bình recall các class. IDSW là số đếm riêng, không nhân trọng số. "
              "T3 chỉ bổ sung số liệu tổng hợp; T4 và kết luận T6 chưa được xác nhận.", ""]
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pack", help="Đường dẫn pack offline; bỏ trống dùng cơ chế chính thức/D28_PACK")
    parser.add_argument("--out", type=Path, default=Path(__file__).resolve().parent / "ket-qua" / "slices.md")
    args = parser.parse_args(argv)
    # Loader exceptions can contain input values; expose only a generic error.
    try:
        pairs = ((load_seq(s, pack=args.pack, v1=True), load_seq(s, pack=args.pack, v1=False)) for s in SEQS)
        result = analyze_pairs(pairs)
        report = render_report(result)
    except Exception as error:
        print(f"T3 DỪNG ({type(error).__name__}); chưa ghi báo cáo. Kiểm tra offline schema/API, GT hai bản và baseline GT=6816, TP v1=5683, TP v2=5438.")
        return 1
    args.out.parent.mkdir(parents=True, exist_ok=True)
    temporary = args.out.with_suffix(args.out.suffix + ".tmp")
    temporary.write_text(report, encoding="utf-8")
    temporary.replace(args.out)
    print("T3 PASS: mọi phân hoạch GT=6816, TP v1=5683, TP v2=5438. Đã ghi báo cáo tổng hợp slices.md.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
