"""Offline Day28 numerical helpers. No data access on import or LiDAR image reads.

prepare reads the EXISTING sample without selecting a new sample. check reads
human exports and emits aggregate counts only. Neither command modifies inputs.
"""
from __future__ import annotations

import argparse
from collections import Counter
import csv
from decimal import Decimal, InvalidOperation
import hashlib
import html
import json
import math
from pathlib import Path
import re

import numpy as np

from evalkit import SEQS, build_episodes, load_seq, match_all
from run_t3 import validate_pair

CAUSES = ("MDL", "LBL", "SNS", "PRC")
OPS = {"delete_label": 2, "set_size": 3, "set_yaw": 2, "set_class": 1, "merge": 1, "split": 1}
HEADER = ["op", "seq", "track", "a1", "a2", "a3", "a4"]
EP = re.compile(r"(0[1-5])-(miss|fp|id|cls|yaw|size)-(L|P)(\d+)-(\d+)\Z")


def sample_ids(document):
    if not isinstance(document, dict):
        raise ValueError("sample_schema")
    if document.get("group_code") != "NHOM47" or document.get("version") != "v2":
        raise ValueError("sample_group_version")
    if document.get("iou") != 0.3:
        raise ValueError("sample_iou")
    ids = document.get("sample")
    if not isinstance(ids, list) or len(ids) != 40:
        raise ValueError("sample_count")
    if not all(isinstance(ep, str) and EP.fullmatch(ep) for ep in ids):
        raise ValueError("sample_id_format")
    if len(set(ids)) != 40:
        raise ValueError("sample_duplicate")
    return ids


def check_triage(document, sample):
    ids = sample_ids(sample)
    errors, warnings = Counter(), Counter()
    counts = Counter({cause: 0 for cause in CAUSES})
    if not isinstance(document, list):
        return dict(errors={"triage_schema": 1}, warnings={}, causes=dict(counts), valid=0, total=0, missing=40)
    seen, valid, numeric = set(), 0, 0
    for item in document:
        if not isinstance(item, dict):
            errors["row_schema"] += 1
            continue
        ep, cause, evidence = (item.get(k) for k in ("ep", "root_cause", "evidence"))
        if not isinstance(ep, str):
            errors["episode_schema"] += 1
            continue
        good = True
        if ep in seen:
            errors["duplicate_episode"] += 1
            good = False
        seen.add(ep)
        if ep not in ids:
            errors["outside_fixed_sample"] += 1
            good = False
        if not isinstance(cause, str) or cause not in CAUSES:
            errors["invalid_cause"] += 1
            good = False
        if not isinstance(evidence, str) or not evidence.strip():
            errors["missing_evidence"] += 1
            good = False
        elif not re.search(r"[0-9]", evidence):
            errors["evidence_without_number"] += 1
            good = False
        else:
            numeric += 1
            if len(evidence.strip()) < 25:
                warnings["short_evidence_manual_review"] += 1
            tentative = re.search(r"\btạm\b|chưa (?:rõ|đủ|xác)|giả thuyết", evidence, re.I)
            alternatives = len(set(re.findall(r"\b(?:MDL|LBL|SNS|PRC)\b", evidence))) > 1
            if (tentative or alternatives) and not re.search(r"đo|kiểm|đối chiếu|so sánh|xem", evidence, re.I):
                errors["ambiguous_without_discriminating_check"] += 1
                good = False
        if good:
            valid += 1
            counts[cause] += 1
    missing = len(set(ids) - seen)
    if missing:
        errors["missing_episode"] = missing
    if len(document) != 40:
        errors["wrong_row_count"] = 1
    return dict(errors=dict(errors), warnings=dict(warnings), causes=dict(counts), valid=valid,
                numeric=numeric, total=len(document), missing=missing)


def number(value, integer=False):
    text = str(value).strip()
    pattern = r"[+-]?\d+(?:\.0+)?" if integer else r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?"
    if not re.fullmatch(pattern, text):
        raise ValueError("number_syntax")
    try:
        result = Decimal(text)
    except InvalidOperation:
        raise ValueError("number_syntax") from None
    if not result.is_finite() or (integer and abs(result) > 2**53 - 1):
        raise ValueError("number_range")
    return int(result) if integer else float(result)


def check_fixes(rows, states):
    """Mirror error_triage.html fixErrors/checkFixRows, on COPIED track membership.

    states: {sequence: {n_frames: int, tracks: {label_id: set(frames)}}}.
    Extra guards: unused args must be empty; split ID collision fails closed.
    No annotation bytes, labels or predictions are ever changed.
    """
    copied = {s: {"n_frames": v["n_frames"], "tracks": {int(t): set(fs) for t, fs in v["tracks"].items()}}
              for s, v in states.items()}
    errors, counts = [], Counter()
    for index, row in enumerate(rows):
        try:
            if index >= 30:
                raise ValueError("over_30_operations")
            if set(row) != set(HEADER) or any(v is None for v in row.values()):
                raise ValueError("csv_row_schema")
            op, seq = row["op"].strip(), row["seq"].strip()
            if op not in OPS or seq not in copied:
                raise ValueError("operation_or_sequence")
            counts[op] += 1
            state = copied[seq]
            tracks, nframes = state["tracks"], state["n_frames"]
            tid = number(row["track"], integer=True)
            if tid not in tracks:
                raise ValueError("label_track_not_present_after_prior_operations")
            frames = tracks[tid]
            args = [row[f"a{i}"].strip() for i in range(1, 5)]
            if any(args[OPS[op]:]):
                raise ValueError("unused_parameters_not_empty")

            def frame(value):
                f = number(value, integer=True)
                if not 0 <= f < nframes:
                    raise ValueError("frame_range")
                return f

            if op == "delete_label":
                start, end = frame(args[0]), frame(args[1] or args[0])
                if end < start or not any(start <= f <= end for f in frames):
                    raise ValueError("delete_empty_or_reversed_range")
                remaining = {f for f in frames if not start <= f <= end}
                if remaining:
                    tracks[tid] = remaining
                else:
                    del tracks[tid]
            elif op == "set_size":
                values = [number(v) for v in args[:3]]
                if not all(0 < v <= 25 for v in values):
                    raise ValueError("size_range")
            elif op == "set_yaw":
                if frame(args[0]) not in frames:
                    raise ValueError("yaw_frame_not_on_track")
                if abs(number(args[1])) > 2 * math.pi:
                    raise ValueError("yaw_range")
            elif op == "set_class":
                if not 1 <= number(args[0], integer=True) <= 5:
                    raise ValueError("class_range")
            elif op == "merge":
                other = number(args[0], integer=True)
                if other == tid or other not in tracks:
                    raise ValueError("merge_id")
                if tracks[other] & frames:
                    raise ValueError("merge_overlapping_frames")
                tracks[tid] = frames | tracks[other]
                del tracks[other]
            elif op == "split":
                start = frame(args[0])
                before, after = {f for f in frames if f < start}, {f for f in frames if f >= start}
                if not before or not after:
                    raise ValueError("split_not_inside_track")
                new_id = 30000 + index + 1
                if new_id in tracks:
                    raise ValueError("split_generated_id_collision_manual_review")
                tracks[tid], tracks[new_id] = before, after
        except (ValueError, TypeError, KeyError, AttributeError) as error:
            # Keep only known validation codes, never input values or raw exception text.
            code = str(error) if isinstance(error, ValueError) and re.fullmatch(r"[a-z0-9_]+", str(error)) else "row_schema"
            errors.append({"row": index + 1, "code": code})
    return {"total": len(rows), "valid": len(rows) - len(errors), "errors": errors, "operations": dict(counts),
            "human_lidar_verification": "not_checked"}


def states_from_sequences(sequences):
    out = {}
    for seq in sequences:
        tracks = {}
        for frame, tid in zip(seq["labels"]["frame"], seq["labels"]["id"]):
            if int(frame) in tracks.setdefault(int(tid), set()):
                raise ValueError("duplicate_label_frame_id")
            tracks[int(tid)].add(int(frame))
        out[seq["name"]] = {"n_frames": seq["n_frames"], "tracks": tracks}
    return out


QUESTIONS = {
    "MDL": "So v1/v2 trên cùng GT, điểm và khoảng cách; kiểm nhãn ổn định và gap trước khi nghi mô hình.",
    "LBL": "Đối chiếu LiDAR/ảnh trực tiếp và các frame lân cận: nhãn có sai kích thước, yaw, class hay ID không?",
    "SNS": "Kiểm số điểm và mật độ n_points/(l*w*h), vùng xa/che khuất; ít điểm không tự chứng minh lỗi cảm biến.",
    "PRC": "So tỉ lệ lỗi nhiều track gần/xa gap, timestamps và frame tương ứng; tương quan chưa đủ kết luận lệch frame.",
}


def make_review_items(sample, catalog, sequences):
    """Internal offline queue; no root causes or evidence are prefilled."""
    ids = sample_ids(sample)
    if len({e["ep"] for e in catalog}) != len(catalog):
        raise ValueError("duplicate_catalog_episode")
    by_id = {e["ep"]: e for e in catalog}
    if any(ep not in by_id for ep in ids):
        raise ValueError("fixed_sample_not_in_current_catalog")
    items = []
    # Per-frame concurrency counts only episodes with a real event on that frame,
    # rather than every frame in the interval or overlapping-episode count.
    concurrency = {}
    for e in catalog:
        for f in e["frames"]:
            concurrency.setdefault((e["seq"], f), set()).add((e["side"], e["track"]))
    for position, ep in enumerate(ids):
        e = by_id[ep]
        seq = sequences[e["seq"]]
        table = seq["labels"] if e["side"] == "L" else seq["preds"]
        mask = (table["id"] == e["track"]) & (table["frame"] >= e["f0"]) & (table["frame"] <= e["f1"])
        source = "label" if e["side"] == "L" else seq["pred_src"]
        densities = []
        for i in np.flatnonzero(mask):
            value = seq["support"].get((source, int(table["frame"][i]), int(table["id"][i])))
            volume = float(np.prod(table["box"][i, 3:6]))
            if value is not None and value[0] >= 0 and volume > 0:
                densities.append(value[0] / volume)
        near2 = any(e["f0"] <= g + 2 and e["f1"] >= g - 3 for g in seq["gaps"])
        missing = e.get("pts_med") is None or e.get("dist") is None
        priorities = []
        if missing:
            priorities.append("thiếu support: cần kiểm nguồn")
        if near2:
            priorities.append("gần gap: cần phân biệt PRC với MDL/SNS/LBL")
        if e["type"] in ("id", "size", "yaw", "cls"):
            priorities.append("cần phân biệt mô hình với nhãn")
        item = {k: e.get(k) for k in ("ep", "seq", "type", "side", "n_frames", "pts_med", "pts_min", "dist",
                                     "lab_size_jump", "lab_yaw_jump", "other_ids", "iou", "co_eps")}
        paired = None
        if "_lab_hit_v1" in seq:
            if e["side"] == "L":
                shared = np.flatnonzero(mask)
            else:
                matched_gt = seq["_pred_to_gt"][np.flatnonzero(mask)]
                shared = np.unique(matched_gt[matched_gt >= 0])
            a, b = seq["_lab_hit_v1"][shared], seq["_lab_hit_v2"][shared]
            paired = dict(gt=int(len(shared)),tp_v1=int(a.sum()),tp_v2=int(b.sum()),
                          lost=int((a & ~b).sum()),gained=int((~a & b).sum()))
            if not len(shared):
                paired["note"] = "Không có GT đối ứng; không coi FP phía P là GT bị v2 bỏ sót. Kiểm v1 trực tiếp."
        active = [concurrency[(e["seq"], f)] for f in e["frames"]]
        item.update(owner=f"P{position % 4 + 1}", peer=f"P{(position % 4 + 3) % 4 + 1}",
                    position=position, near_gap_2=near2,
                    density_med=float(np.median(densities)) if densities else None,
                    simultaneous_max=max((len(concurrency[(e["seq"], f)]) for f in e["frames"]), default=0),
                    simultaneous_L=max((sum(side == "L" for side, _ in keys) for keys in active),default=0),
                    simultaneous_P=max((sum(side == "P" for side, _ in keys) for keys in active),default=0),
                    simultaneous_note="L/P đếm riêng; cùng vật có thể xuất hiện ở cả hai phía. Không cộng cực đại riêng.",
                    paired_same_gt=paired,
                    review_priority=len(priorities), review_reasons=priorities,
                    questions=QUESTIONS, root_cause="", evidence="")
        items.append(item)
    return sorted(items, key=lambda i: (-i["review_priority"], i["position"]))


def review_html(items, sample_hash):
    data = json.dumps(items, ensure_ascii=False, allow_nan=False).replace("<", "\\u003c")
    return """<!doctype html><html lang="vi"><meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; connect-src 'none'">
<title>NHOM47 — bàn kiểm chứng offline</title><style>
body{font:16px system-ui;max-width:1150px;margin:32px auto;background:#f5f7fa;color:#172b40}article{background:white;padding:20px;margin:18px 0;border:1px solid #ccd6e0;border-radius:10px}textarea{width:98%;min-height:95px}label,button,select{margin:8px;padding:6px}pre{white-space:pre-wrap}button{cursor:pointer}small{color:#43566a}.warn{color:#92400e}table{border-collapse:collapse;width:100%;background:white}th,td{border:1px solid #ccd6e0;padding:8px;text-align:left}[hidden]{display:none!important}summary{cursor:pointer}#filters{margin:20px 0;padding:12px;border:1px solid #ccd6e0}
</style><h1>NHOM47 · Kiểm chứng T4 tại máy nhóm</h1>
<p>Dữ liệu nội bộ: không tải trang này hoặc nội dung từng episode lên repo công khai. Chỉ kiểm bảng số trong phạm vi được cho phép; thành viên xem LiDAR trực tiếp, không tải ảnh lên dịch vụ bên ngoài. Mẫu gốc không thay đổi.
Không tự lưu trình duyệt: tải bản nháp thường xuyên và nhập lại khi tiếp tục.</p>
<p>SHA-256 mẫu gốc: HASH</p><p>DRAFT_STATUS Thứ tự ưu tiên chỉ để kiểm trước, không gợi ý đáp án.
MDL/LBL/SNS/PRC phải được phân biệt bằng số đo của từng episode. Dùng thẻ 3/4 của error_triage.html để xem trực tiếp; không bấm lấy mẫu mới.</p>
<button id="draft">Tải bản nháp nội bộ</button><input id="import" type="file" accept=".json">
<button id="export">Xuất triage.json sau kiểm chứng</button><p id="status" aria-live="polite"></p>
<table><caption>Tiến độ do thành viên tự xác nhận, chưa phải điểm độ đúng của coach</caption><thead><tr><th>Vai</th><th>Phụ trách (cần 10)</th><th>Phản biện (cần ≥5)</th><th>Còn thiếu</th></tr></thead><tbody id="progress"></tbody></table>
<div id="filters"><label>Vai <select id="role"><option value="">Tất cả</option><option>P1</option><option>P2</option><option>P3</option><option>P4</option></select></label>
<label>Phần việc <select id="work"><option value="owner">Phụ trách</option><option value="peer">Phản biện</option></select></label>
<label><input id="pending" type="checkbox">Chỉ mục chưa kiểm xong phần việc này</label><span id="visible" aria-live="polite"></span>
<p>Lọc chỉ đổi mục đang xem. Bản nháp luôn giữ đủ 40 mục; xuất triage vẫn kiểm toàn bộ mẫu. Khi đổi máy, tải và chuyển bản nháp qua kênh nội bộ của nhóm. Dùng một bản nhóm, lần lượt bàn giao để tránh ghi đè kết quả nhau.</p></div><div id="list"></div>
<script>const items=DATA;const escape=s=>String(s??'N/A').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
function draw(){document.querySelector('#list').innerHTML=items.map((e,i)=>`<article data-item="${i}"><h2>Mục ${e.position+1}/40 · ${escape(e.ep)} · ${e.owner} · phản biện ${e.peer}</h2>
<p class="warn">${escape(e.review_reasons.join('; ')||'Kiểm đầy đủ bốn giả thuyết')}</p>
<details><summary>Số đo và các phép kiểm phân biệt bốn giả thuyết</summary>
<pre>${escape(JSON.stringify(Object.fromEntries(Object.entries(e).filter(([k])=>!['questions','evidence','root_cause'].includes(k))),null,2))}</pre>
${Object.entries(e.questions).map(([c,q])=>`<p><b>${c}</b>: ${escape(q)}</p>`).join('')}</details>
<label>Mã do người kiểm chọn <select data-code="${i}"><option value="">Chưa chọn</option>${['MDL','LBL','SNS','PRC'].map(c=>`<option ${e.root_cause===c?'selected':''}>${c}</option>`).join('')}</select></label>
<p>Nếu chọn mã tạm: ghi giả thuyết còn lại và phép đo phân biệt. Số phải là số đã đối chiếu, không chỉ sao chép ID.</p>
<textarea data-ev="${i}" placeholder="Bằng chứng đã kiểm có số; giả thuyết còn lại; phép đo phân biệt">${escape(e.evidence)}</textarea>
<label><input type="checkbox" data-ok="${i}" ${e.checked?'checked':''}>Người phụ trách đã trực tiếp kiểm</label>
<label><input type="checkbox" data-peer="${i}" ${e.peer_checked?'checked':''}>Người phản biện đã kiểm</label></article>`).join('');
function resetCheck(i){items[i].checked=false;items[i].peer_checked=false;document.querySelector(`[data-ok="${i}"]`).checked=false;document.querySelector(`[data-peer="${i}"]`).checked=false}
document.querySelectorAll('[data-code]').forEach(x=>x.onchange=()=>{items[+x.dataset.code].root_cause=x.value;resetCheck(+x.dataset.code);status()});
document.querySelectorAll('[data-ev]').forEach(x=>x.oninput=()=>{items[+x.dataset.ev].evidence=x.value;resetCheck(+x.dataset.ev);status()});
document.querySelectorAll('[data-ok]').forEach(x=>x.onchange=()=>{items[+x.dataset.ok].checked=x.checked;status()});
document.querySelectorAll('[data-peer]').forEach(x=>x.onchange=()=>{items[+x.dataset.peer].peer_checked=x.checked;status()});status()}
function valid(e){return ['MDL','LBL','SNS','PRC'].includes(e.root_cause)&&/[0-9]/.test(e.evidence)&&e.checked===true}
function applyFilters(){const role=document.querySelector('#role').value,work=document.querySelector('#work').value,pending=document.querySelector('#pending').checked;let visible=0;
document.querySelectorAll('[data-item]').forEach(card=>{const e=items[+card.dataset.item],done=work==='owner'?valid(e):(valid(e)&&e.peer_checked===true);card.hidden=!!((role&&e[work]!==role)||(pending&&done));if(!card.hidden)visible++});document.querySelector('#visible').textContent=`Đang xem ${visible}/40 mục`}
function status(){const peerDone=e=>valid(e)&&e.peer_checked===true;document.querySelector('#status').textContent=`Đã kiểm có số: ${items.filter(valid).length}/40; phản biện trên mục đã kiểm: ${items.filter(peerDone).length}/40`;
document.querySelector('#progress').innerHTML=['P1','P2','P3','P4'].map(p=>{const own=items.filter(e=>e.owner===p),peer=items.filter(e=>e.peer===p),a=own.filter(valid).length,b=peer.filter(peerDone).length;return `<tr><th>${p}</th><td>${a}/${own.length}</td><td>${b}/${peer.length}</td><td>Phụ trách: ${Math.max(0,10-a)}; phản biện: ${Math.max(0,5-b)}</td></tr>`}).join('');applyFilters()}
for(const id of ['role','work','pending'])document.querySelector('#'+id).onchange=applyFilters;
function download(name,obj){const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([JSON.stringify(obj,null,2)],{type:'application/json'}));a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000)}
document.querySelector('#draft').onclick=()=>download('review_draft_INTERNAL.json',items.map(e=>({ep:e.ep,root_cause:e.root_cause,evidence:e.evidence,checked:!!e.checked,peer_checked:!!e.peer_checked})));
document.querySelector('#import').onchange=async ev=>{try{const incoming=JSON.parse(await ev.target.files[0].text());if(!Array.isArray(incoming)||new Set(incoming.map(e=>e.ep)).size!==incoming.length)throw Error();const byId=new Map(items.map(e=>[e.ep,e]));if(incoming.some(e=>!byId.has(e.ep)||typeof e.evidence!=='string'||!['','MDL','LBL','SNS','PRC'].includes(e.root_cause)))throw Error();if(items.some(e=>e.evidence||e.root_cause)&&!confirm('Nhập bản nháp sẽ thay các trường trùng. Đã tải bản hiện tại?'))return;for(const e of incoming){const dest=byId.get(e.ep);Object.assign(dest,{root_cause:e.root_cause,evidence:e.evidence,checked:e.checked===true,peer_checked:e.peer_checked===true})}draw()}catch(e){alert('Bản nhập không hợp lệ; giữ nguyên dữ liệu.')}};
document.querySelector('#export').onclick=()=>{if(!items.every(valid)){alert('Cần đủ 40 mục được người kiểm xác nhận, mã hợp lệ và bằng chứng có số.');return}if(['P1','P2','P3','P4'].some(p=>items.filter(e=>e.peer===p&&e.peer_checked).length<5)){alert('Mỗi người cần phản biện ít nhất 5 episode của người khác.');return}download('triage.json',items.slice().sort((a,b)=>a.position-b.position).map(e=>({ep:e.ep,root_cause:e.root_cause,evidence:e.evidence.trim()})))};draw();</script></html>""".replace("DRAFT_STATUS", "Đã nhập mã/evidence từ bản phân tích có sẵn; mọi xác nhận trực tiếp và phản biện được đặt lại về chưa kiểm." if any(item.get("root_cause") for item in items) else "Tất cả mã nguyên nhân và bằng chứng bắt đầu rỗng.").replace("HASH", html.escape(sample_hash)).replace("DATA", data)


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8-sig"))


def apply_draft(items, document, sample):
    """Reuse analyst text while requiring fresh human/peer verification."""
    validation = check_triage(document, sample)
    if validation["errors"]:
        raise ValueError("draft_does_not_match_fixed_sample")
    answers = {row["ep"]: row for row in document}
    if {item["ep"] for item in items} != set(answers):
        raise ValueError("draft_queue_mismatch")
    for item in items:
        answer = answers[item["ep"]]
        item.update(root_cause=answer["root_cause"], evidence=answer["evidence"],
                    checked=False, peer_checked=False)
    return items


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    prepare = sub.add_parser("prepare", help="Chỉ người dùng chạy offline; giữ nguyên mẫu đã có")
    prepare.add_argument("--pack")
    prepare.add_argument("--sample", type=Path, default=Path("ket-qua/sample40.json"))
    prepare.add_argument("--draft", type=Path, help="Bản phân tích có sẵn; nhập mã/evidence, không xác nhận thay người kiểm")
    prepare.add_argument("--out", type=Path, default=Path("local/day28_review.html"))
    check = sub.add_parser("check", help="Kiểm export thật offline, chỉ xuất thống kê tổng hợp")
    check.add_argument("--pack")
    check.add_argument("--only", choices=("all", "triage", "fixes"), default="all")
    check.add_argument("--sample", type=Path, default=Path("ket-qua/sample40.json"))
    check.add_argument("--triage", type=Path, default=Path("ket-qua/triage.json"))
    check.add_argument("--fixes", type=Path, default=Path("ket-qua/fixes.csv"))
    check.add_argument("--out", type=Path, default=Path("local/day28_checks.md"))
    args = parser.parse_args(argv)
    try:
        inputs = [args.sample]
        if args.command == "prepare" and args.draft is not None:
            inputs.append(args.draft)
        if args.command == "check":
            inputs += [args.triage, args.fixes]
        if args.out.resolve() in {path.resolve() for path in inputs}:
            raise ValueError("output_would_overwrite_input")
        sample_bytes = args.sample.read_bytes()
        sample = json.loads(sample_bytes.decode("utf-8-sig"))
        ids = sample_ids(sample)
        if args.command == "prepare":
            # Detailed output is forced into ignored local/, never submission paths.
            allowed = Path("local").resolve()
            if not args.out.resolve().is_relative_to(allowed):
                raise ValueError("detailed_output_must_be_local")
            sequences, catalog = {}, []
            for name in SEQS:
                seq = load_seq(name, pack=args.pack)
                v1 = load_seq(name, pack=args.pack, v1=True)
                validate_pair(v1, seq)
                matches = match_all(seq)
                seq["_lab_hit_v1"] = match_all(v1)["lab_match"] >= 0
                seq["_lab_hit_v2"] = matches["lab_match"] >= 0
                seq["_pred_to_gt"] = matches["pred_match"]
                sequences[name] = seq
                catalog.extend(build_episodes(seq, matches))
            items = make_review_items(sample, catalog, sequences)
            if args.draft is not None:
                items = apply_draft(items, read_json(args.draft), sample)
            output = review_html(items, hashlib.sha256(sample_bytes).hexdigest())
            code = 0
        else:
            triage = None
            fixes = None
            if args.only in ("all", "triage"):
                triage = check_triage(read_json(args.triage), sample)
            if args.only in ("all", "fixes"):
                with args.fixes.open(encoding="utf-8-sig", newline="") as file:
                    reader = csv.DictReader(file)
                    if reader.fieldnames != HEADER:
                        raise ValueError("fixes_header")
                    rows = list(reader)
                states = states_from_sequences(load_seq(s, pack=args.pack) for s in SEQS)
                fixes = check_fixes(rows, states)
            counts = Counter(EP.fullmatch(ep).group(2) for ep in ids)
            output = "# Kiểm tra offline NHOM47 — chỉ tổng hợp\n\n"
            output += f"Mẫu gốc: 40/40 ID duy nhất; mã NHOM47; v2; IoU 0.3. SHA-256: {hashlib.sha256(sample_bytes).hexdigest()}.\n\n"
            output += f"Loại episode trong mẫu (không phải nguyên nhân): {dict(sorted(counts.items()))}.\n\n"
            if triage is not None:
                output += f"T4: {triage['valid']}/40 mục hợp lệ định dạng. Nguyên nhân trong các mục hợp lệ: {triage['causes']}.\n\n"
                output += f"Lỗi T4: {triage['errors']}; cảnh báo: {triage['warnings']}.\n\n"
            else:
                output += "T4: chưa kiểm trong lượt này.\n\n"
            if fixes is not None:
                output += f"T5: {fixes['valid']}/{fixes['total']} thao tác hợp lệ; giới hạn 30. Loại thao tác: {fixes['operations']}.\n\n"
                output += f"Lỗi T5 (chỉ số dòng và loại lỗi, không chứa ID): {fixes['errors']}.\n\n"
            else:
                output += "T5: chưa kiểm trong lượt này.\n\n"
            output += "Đây là kiểm schema và tính áp dụng theo thứ tự; KHÔNG xác nhận nguyên nhân đúng, LiDAR đã kiểm, cải thiện nhãn, phản biện chéo hoặc đủ điều kiện nộp. Nhóm phải xác nhận riêng các phần đó. Không ước lượng suy giảm recall theo tỷ lệ mẫu ưu tiên.\n"
            code = int(bool((triage and triage["errors"]) or (fixes and fixes["errors"])))
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(output, encoding="utf-8")
        print("Đã ghi kết quả offline; đầu vào và mẫu gốc giữ nguyên. " + ("Có lỗi định dạng/thứ tự; chưa đạt." if code else "Kiểm kỹ thuật đạt; kiểm chứng con người vẫn bắt buộc."))
        return code
    except Exception as error:
        print(f"DỪNG ({type(error).__name__}); không in nội dung dữ liệu. Kiểm offline đường dẫn, schema và điều kiện mẫu NHOM47.")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
