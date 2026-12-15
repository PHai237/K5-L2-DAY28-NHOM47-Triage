"""Track Health Monitor: read-only offline prototype, not a CVAT integration.

--demo uses wholly synthetic tracks and never calls load_seq/find_pack.
Without --demo, only the user runs this locally on the coach-issued pack.
"""
import argparse
from collections import Counter
import html
from pathlib import Path
import sys
import time

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from evalkit import SEQS, load_seq, match_all


def monitor(seq, matching=None):
    labels = seq["labels"]
    if matching is None:
        matching = match_all(seq)
    findings = []
    for tid in sorted(set(map(int, labels["id"]))):
        rows = np.flatnonzero(labels["id"] == tid)
        rows = rows[np.argsort(labels["frame"][rows], kind="stable")]
        counters = Counter(size_jump=0, yaw_jump=0, missing_frame_interval=0, id_switch=0)
        max_size, max_yaw = 1.0, 0.0
        for a,b in zip(rows, rows[1:]):
            before,after = labels["box"][a],labels["box"][b]
            if not np.isfinite([before,after]).all() or (before[3:6]<=0).any() or (after[3:6]<=0).any():
                raise ValueError("invalid_box_dimensions")
            size = float(np.exp(np.abs(np.log(after[3:6]/before[3:6])).max()))
            yaw = abs(float(np.degrees((after[6]-before[6]+np.pi)%(2*np.pi)-np.pi)))
            max_size,max_yaw=max(max_size,size),max(max_yaw,yaw)
            counters["size_jump"] += int(size>1.3)
            counters["yaw_jump"] += int(yaw>90)
            counters["missing_frame_interval"] += int(labels["frame"][b]-labels["frame"][a]>1)
        previous=None
        for i in rows:
            j=matching["lab_match"][i]
            if j<0:
                continue
            pid=int(seq["preds"]["id"][j])
            if previous is not None and previous!=pid:
                counters["id_switch"]+=1
            previous=pid
        findings.append(dict(track=tid, **counters, max_size_ratio=max_size,max_wrapped_yaw=max_yaw))
    return findings


def synthetic():
    frames=np.array([0,1,0,1,0,3])
    ids=np.array([1,1,2,2,3,3])
    boxes=np.array([[x,0,0,4,2,1.5,0] for x in [0,0,20,20,40,40]],float)
    boxes[1,3]=8
    boxes[2,6],boxes[3,6]=np.radians(179),np.radians(-179)
    boxes[5,6]=np.pi
    labels=dict(frame=frames,id=ids,box=boxes,cls=np.ones(6,int))
    preds={k:v.copy() for k,v in labels.items()}
    preds["id"]=np.array([101,102,202,202,303,303])
    return dict(name="SYNTHETIC_ONLY",labels=labels,preds=preds,n_frames=4)


def report(items, demo):
    rows=[];counts=Counter();tracks=0;flagged=0
    for seq,findings in items:
        for f in findings:
            tracks+=1
            flagged+=any(f[k] for k in ("size_jump","yaw_jump","missing_frame_interval","id_switch"))
            for k in ("size_jump","yaw_jump","missing_frame_interval","id_switch"):
                counts[k]+=f[k]
            rows.append('<tr>'+''.join(f'<td>{html.escape(str(v))}</td>' for v in
                (seq,f["track"],f["size_jump"],f["yaw_jump"],f["missing_frame_interval"],f["id_switch"],
                 f'{f["max_size_ratio"]:.4f}',f'{f["max_wrapped_yaw"]:.4f}'))+'</tr>')
    title="DEMO GIẢ LẬP — KHÔNG PHẢI KẾT QUẢ LAB" if demo else "NỘI BỘ — CHỈ XEM OFFLINE TẠI MÁY NHÓM"
    body=f'''<!doctype html><html lang="vi"><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'">
<title>Track Health Monitor</title><style>body{{font:17px system-ui;margin:40px;color:#18324d}}table{{border-collapse:collapse}}td,th{{border:1px solid #aac;padding:10px}}h1{{color:#116466}}</style>
<h1>Track Health Monitor</h1><h2>{title}</h2><p>{flagged}/{tracks} track có cờ; tổng số chuyển tiếp: {html.escape(str(dict(counts)))}.</p>
<p>Cờ chỉ yêu cầu kiểm chứng: size giữa hai dòng liên tiếp của track &gt;1,3; yaw quấn &gt;90°; khoảng thiếu frame &gt;1; IDSW phía nhãn theo lần khớp gần nhất.
Khoảng thiếu frame và quay/kích thước thay đổi có thể hợp lệ. Không tự gán LBL/MDL/SNS/PRC; không sửa annotation.</p>
<table><tr><th>Sequence</th><th>Track (nội bộ)</th><th>Size</th><th>Yaw</th><th>Khoảng thiếu</th><th>IDSW</th><th>Max ratio</th><th>Max yaw °</th></tr>{''.join(rows)}</table>
<p>Kiểm frame lân cận bằng error_triage.html/CVAT và LiDAR trực tiếp; không đưa nội dung track thật lên dịch vụ bên ngoài. Prototype đọc gói Day28; chưa tích hợp CVAT SDK/UI.</p></html>'''
    return body,dict(tracks=tracks,flagged=flagged,**counts)


def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--demo',action='store_true')
    parser.add_argument('--pack')
    parser.add_argument('--out',type=Path,default=Path('local/track_health.html'))
    args=parser.parse_args(argv)
    if not args.out.resolve().is_relative_to(Path('local').resolve()):
        print('Dừng: đầu ra chi tiết phải ở local/.');return 2
    try:
        started=time.perf_counter()
        sequences=[synthetic()] if args.demo else (load_seq(s,pack=args.pack) for s in SEQS)
        body,counts=report([(s['name'],monitor(s)) for s in sequences],args.demo)
        args.out.parent.mkdir(parents=True,exist_ok=True)
        args.out.write_text(body,encoding='utf-8')
        elapsed=time.perf_counter()-started
        print(('SYNTHETIC ONLY: ' if args.demo else 'Offline tổng hợp: ')+str(counts))
        print(f'Elapsed {elapsed:.4f} s; {counts["tracks"]/elapsed:.2f} tracks/s. Processing throughput, not measured human time saved.')
        return 0
    except Exception as error:
        print(f'Dừng ({type(error).__name__}); không in dữ liệu nguồn.');return 2


if __name__=='__main__':
    raise SystemExit(main())
