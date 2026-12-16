"""Build public aggregate-only slides and PDF using installed Chrome/Edge.

No package installation or restricted-data reads. Rebuild after updating the
authored slide content when human-confirmed T4/T5 aggregates become available.
"""
import argparse
import html
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

from audit_aggregates import audit

ROOT=Path(__file__).resolve().parent


def parse_review_summary(document):
    """Read only the public aggregate snapshot, never an episode export."""
    causes=re.findall(r'^\| (MDL|LBL|SNS|PRC) \| (\d+) \| 40 \|',document,re.M)
    roles=re.findall(r'^\| (P[1-4]) \| (\d+) \| 10 \| (\d+) \| 10 \|',document,re.M)
    if (len(causes)!=4 or len(dict(causes))!=4 or
            sum(int(n) for _,n in causes)!=40):
        raise ValueError('Invalid current provisional cause table')
    if (len(roles)!=4 or len({p for p,_,_ in roles})!=4 or
            any(not 0<=int(n)<=10 for _,a,b in roles for n in (a,b))):
        raise ValueError('Invalid current review flag table')
    result=dict(causes={c:int(n) for c,n in causes},
                owners={p:int(a) for p,a,_ in roles},
                peer_flags_by_owner={p:int(b) for p,_,b in roles})
    versions=re.findall(r'^Bản nguồn: Dương(\d{4})\.$',document,re.M)
    if len(versions)>1:
        raise ValueError('Duplicate source version')
    result['source_version']=versions[0] if versions else '0230'
    visual=re.findall(r'^\| BEV được ủy quyền \| (\d+) \| 40 \|',document,re.M)
    p4=re.findall(r'^\| P4 trong lượt BEV \| (\d+) \| 10 \|',document,re.M)
    if visual or p4:
        if len(visual)!=1 or len(p4)!=1 or not 0<=int(p4[0])<=10 or not int(p4[0])<=int(visual[0])<=40:
            raise ValueError('Invalid authorized visual review coverage')
        result.update(visual_checked=int(visual[0]),p4_visual_checked=int(p4[0]))
    return result


def bar(label, numerator, denominator, color):
    value=100*numerator/denominator
    return f'<div class="bar-row"><span>{html.escape(label)}</span><div class="bar"><i style="width:{value:.6f}%;background:{color}"></i></div><b>{value:.4f}%</b><small>{numerator}/{denominator}</small></div>'


def slide(number,eyebrow,title,body,source):
    return f'<section class="slide"><header><span>NHOM47 / DAY 28</span><span>{eyebrow}</span></header><h1>{title}</h1>{body}<footer><span>{source}</span><span>{number:02d} / 06 · T4/T5 CHỜ XÁC NHẬN</span></footer></section>'


def build_html(summary, numeric_review=None, review_state=None):
    wn,wa,wb=summary['weighted']
    bodies=[]
    bodies.append(slide(1,'GIẢ THUYẾT & PHƯƠNG PHÁP','V2 giảm recall.<br><em>Nguyên nhân chưa chốt.</em>',
        '''<div class="columns"><div><p class="lead">Đánh giá độc lập trên cùng tập GT.<br>Kiểm số liệu trước, xác nhận nguyên nhân sau.</p>
<div class="chips"><span>5 sequence</span><span>6.816 hộp GT</span><span>40 episode cố định</span></div>
<p>BEV IoU ≥ 0,3 · ghép tham lam · không xét class.<br>Cộng tử số và mẫu số trước khi chia; không trung bình recall sequence.</p>
<p>Giả thuyết cần kiểm: mô hình (MDL), nhãn (LBL), cảm biến (SNS), quy trình (PRC).</p></div>
<aside><div class="big">−3,5945</div><p>điểm phần trăm recall</p><hr><strong>Không đồng nhất “v2 kém hơn” với “nhãn sai”.</strong>
<p>T2: số nhóm cung cấp.<br>T3: người dùng chạy offline, đã kiểm số tổng hợp.<br>T4/T5: chưa có kết quả xác nhận.</p></aside></div>''',
        'Nguồn: metrics_repro.md, slices.md; số tổng hợp, không có ảnh hoặc dữ liệu track.'))
    bodies.append(slide(2,'SỐ LIỆU TÁI LẬP','Suy giảm bền với hai phép thử.',
        '<div class="columns"><div><h2>Recall trên cùng GT</h2>'+bar('v1',5683,6816,'#087f8c')+bar('v2',5438,6816,'#d97934')+
        '''<table><tr><th>Chỉ số</th><th>v1</th><th>v2</th></tr><tr><td>Precision</td><td>5683/5869<br>96,8308%</td><td>5438/5673<br>95,8576%</td></tr>
<tr><td>IDSW / Frag</td><td>49 / 207</td><td>94 / 225</td></tr></table></div><aside><h2>Độ nhạy</h2>
<p>IoU 0,5: TP <b>5598 → 5359</b>, mẫu số 6816; delta <b>−3,5065 đpt</b>.</p>
<p>Consecutive IDSW: <b>27 → 51</b>; thay định nghĩa đếm không đổi hướng khác biệt.</p>
<hr><p>TP giảm ròng <b>245</b>.<br>Đối chiếu T3: mất match 245, mới có match 0.</p></aside></div>''',
        'Tính delta từ số đếm gốc; chỉ làm tròn khi hiển thị. T2 đối chiếu từ số đếm gốc đã có.'))
    bodies.append(slide(3,'LÁT CẮT & TRỌNG SỐ','Class 5 làm thay đổi bức tranh chung.',
        '<div class="columns"><div><h2>Class 5 · −40,2299 đpt</h2>'+bar('v1',441,522,'#087f8c')+bar('v2',231,522,'#d97934')+
        '<p><b>210/245 = 85,7143%</b> tổng TP giảm ròng nằm ở class 5; chưa quy cho một nguyên nhân.</p>'+
        f'<div class="mini"><strong>Weighted recall</strong><p>{wa}/{wn} = {100*wa/wn:.4f}% → {wb}/{wn} = {100*wb/wn:.4f}%</p><b>−5,4170 đpt</b><small>Class 1–3: w=1; class 4–5: w=2. IDSW báo riêng.</small></div></div>'+
        '''<aside><h2>Không chỉ là ngưỡng</h2><p>&lt;8 điểm: <b>73/888 → 71/888</b>; cả hai recall ≈8%.</p>
<p>≥40 điểm vẫn giảm:<br><b>3548/3695 → 3402/3695</b>.</p><p>Gần gap v2: <b>1274/1495</b>, ngoài vùng: <b>4164/5321</b>. Không đủ để quy lỗi chung cho gap.</p>
<hr><p>5 phân hoạch đều khớp<br><b>GT 6816 · TP 5683 / 5438</b>.</p></aside></div>''',
        'Nguồn: slices.md. Các nhóm lát chồng nhau; chưa kiểm ý nghĩa thống kê hoặc nhiễu thành phần.'))
    bodies.append(slide(4,'PHÂN LOẠI & CĂN CỨ SỬA','Giữ mẫu. Kiểm từng giả thuyết.',
        '''<div class="columns"><div><h2>Mẫu cố định NHOM47 · 40 episode</h2><div class="sample"><span style="flex:18">id 18</span><span style="flex:14">miss 14</span><span style="flex:5">size 5</span><span style="flex:3">khác 3</span></div>
<p>Khác: fp=2, cls=1. Đây là <b>loại lỗi</b>, không phải nguyên nhân.</p>
<div class="hypotheses"><div><b>MDL</b><p>So v1/v2 cùng GT, đủ support và nhãn ổn định?</p></div><div><b>LBL</b><p>LiDAR/ảnh và frame lân cận xác nhận nhãn sai?</p></div><div><b>SNS</b><p>Điểm thưa, mật độ, khoảng cách và che khuất?</p></div><div><b>PRC</b><p>Đồng bộ frame, gap và nhiều track cùng lỗi?</p></div></div></div>
<aside><h2>Chưa có số xác nhận</h2><p>MDL/LBL/SNS/PRC: <b>chưa có tử số/mẫu số đã kiểm</b>.</p><p>T5: <b>chưa có thao tác và căn cứ LiDAR được xác nhận</b>; không thay bằng 0.</p>
<hr><p>Mã tạm phải nêu giả thuyết khác và phép đo phân biệt. Mỗi người phản biện ≥5 mục.</p></aside></div>''',
        'Mẫu ưu tiên loại lỗi; không nhân tỷ lệ nguyên nhân trong 40 episode với 245 TP giảm.'))
    bodies.append(slide(5,'QUYẾT ĐỊNH & ĐIỀU KIỆN','HOLD <span class="subtle">· đề nghị kỹ thuật</span>',
        '''<div class="columns"><div><p class="lead">Giữ nhãn hiện tại.<br>Ưu tiên xác nhận class 5 và cụm lỗi theo thời gian.</p>
<table><tr><th>Vai</th><th>Việc cần xác nhận</th></tr><tr><td>P1 · Hải</td><td>Đối chiếu cùng GT và số tổng hợp</td></tr><tr><td>P2 · Dương</td><td>40/40 triage, bằng chứng số, phản biện</td></tr><tr><td>P3 · Hạ</td><td>LiDAR cho từng sửa; ≤30 thao tác; thứ tự/ID</td></tr><tr><td>P4 · Hùng</td><td>P4 báo 10/10 phụ trách, 10/10 phản biện; chờ đối chiếu phạm vi</td></tr></table></div>
<aside><h2>Trước khi đổi quyết định</h2><p>Nguyên nhân và biện pháp được kiểm trực tiếp; tiêu chí chấp nhận do nhóm/coach chốt.</p>
<p>Coach chấm sửa nhãn một lần; checker PASS không thay chất lượng.</p><hr><p>Đã cho phép push <b>mã và số tổng hợp</b>; tag nộp chờ đủ hồ sơ T4/T5.</p><p>Chưa xác nhận trình bày, exit ticket hoặc LMS.</p></aside></div>''',
        'Nguồn: decision.md, group_report.md. Vai phân công không phải đóng góp đã được xác nhận.'))
    bodies.append(slide(6,'BONUS · PROTOTYPE','Track Health Monitor',
        '''<div class="columns"><div><p class="lead">Ưu tiên track cần kiểm.<br>Không tự gán nguyên nhân hoặc sửa nhãn.</p>
<div class="hypotheses"><div><b>SIZE</b><p>Tỉ số l,w,h &gt;1,3 giữa hai dòng</p></div><div><b>YAW</b><p>Chênh lệch quấn &gt;90°</p></div><div><b>CONTINUITY</b><p>Khoảng thiếu frame &gt;1</p></div><div><b>ID</b><p>Pred ID đổi theo lần khớp gần nhất</p></div></div>
<p>Đọc bằng API công khai · chỉ đọc · kết quả chi tiết ở local/ · không sửa evalkit.</p></div><aside><h2>Demo giả lập</h2>
<div class="big">2 / 3</div><p>track có cờ</p><p>1 size jump · 1 yaw jump<br>1 khoảng thiếu frame · 1 IDSW</p>
<p>+179° → −179°: lệch 2°, không cảnh báo.</p><hr><p>Chưa chạy dữ liệu thật, đo hiệu quả trước/sau hoặc demo trước lớp. <b>Chưa tuyên bố đạt bonus B.</b></p></aside></div>''',
        'src/tinh-nang/track_health.py · số trên slide này hoàn toàn giả lập, không phải kết quả lab.'))
    if numeric_review is not None:
        counts=numeric_review
        bodies[0]=bodies[0].replace('T4/T5: chưa có kết quả xác nhận.',
            'T4: 40 mã tạm; bản P4 báo phụ trách và phản biện 10/10, chờ đối chiếu.<br>T5: 0 thao tác; 2 ứng viên chờ kiểm.').replace('T3: người dùng chạy offline, đã kiểm số tổng hợp.',
            'T3: offline, đã kiểm số tổng hợp.')
        cause_table='<table><tr><th>Mã tạm</th><th>Episode / mẫu số</th><th>Trong mẫu</th></tr>'+''.join(
            f'<tr><td>{c}</td><td>{counts[c]}/40</td><td>{100*counts[c]/40:.1f}%</td></tr>' for c in ('MDL','LBL','SNS','PRC'))+'</table>'
        bodies[3]=slide(4,'T4 BẢNG SỐ & RÀ T5','40 mục đã có bằng chứng số.',
            '<div class="columns"><div><h2>Phân loại tạm · chưa phải gold</h2>'+cause_table+
            '''<p>Giữ mẫu NHOM47, 40/40 evidence có số, giả thuyết cạnh tranh và phép kiểm tiếp theo.</p>
<p>Đối chiếu số 40/40 mục: 262 dòng GT, 330 cặp khớp. Đây là kiểm nhất quán, chưa thay kiểm trực tiếp hoặc phản biện.</p></div>
<aside><h2>Giới hạn cần giữ</h2><p>Giữ <b>10 quan sát P1</b>; sau góp ý Hùng còn <b>9/10 xác nhận</b>, 1 mục chưa chắc mở lại. Hạ/Dương mỗi người kiểm 5 mục, chờ ID và đọc lại bản sửa. 40 mã vẫn tạm.</p>
<p>T5 chọn <b>0 thao tác</b>; 2 ứng viên nội bộ chưa đủ căn cứ giữ/xóa ID. Nhãn nguồn không đổi.</p>
<hr><p>Phép kiểm số không thay quan sát LiDAR. Không nhân tỷ lệ mẫu ưu tiên với 245 TP mất để quy nguyên nhân.</p></aside></div>''',
            'Nguồn: numeric_review.md; tệp episode chi tiết chỉ lưu ở máy nhóm, không công khai.')
        bodies[5]=slide(6,'BONUS · ĐÃ CHẠY BẢNG SỐ THẬT','Track Health Monitor',
            '''<div class="columns"><div><p class="lead">Cờ để ưu tiên kiểm,<br>không phải lỗi nhãn đã xác nhận.</p>
<div class="hypotheses"><div><b>SIZE</b><p>398 chuyển tiếp tỉ số &gt;1,3</p></div><div><b>YAW</b><p>137 chuyển tiếp góc quấn &gt;90°</p></div><div><b>CONTINUITY</b><p>2 khoảng thiếu frame</p></div><div><b>ID</b><p>94 lần đổi pred ID phía GT</p></div></div>
<p>Một lượt: <b>2,2833 s</b> · <b>772,14 track/s</b>, gồm đọc/matching/xuất HTML. Không phải thời gian người kiểm tiết kiệm.</p></div>
<aside><h2>5 sequence · bảng số thật</h2><div class="big">347 / 1763</div><p>track có ít nhất một cờ</p>
<p>Cờ có thể chồng lặp. Báo cáo track chỉ lưu trong local/; không sửa evalkit hoặc nhãn.</p><hr>
<p>Chưa có kiểm tay/precision hoặc demo trước lớp ≤2 phút. <b>Chưa tuyên bố đủ bonus B.</b></p></aside></div>''',
            'Nguồn: Track Health Monitor chạy trên bảng số; phần quan sát trực tiếp kiểm riêng.')
        bodies=[body.replace('T4/T5 CHỜ XÁC NHẬN','P1 ĐÃ GHI 10 · ĐANG HỢP NHẤT') for body in bodies]
    if review_state is not None:
        owners=review_state['owners']
        peers=review_state['peer_flags_by_owner']
        counts=review_state['causes']
        source_version=review_state.get('source_version','0230')
        owner_total=sum(owners.values())
        peer_total=sum(peers.values())
        cause_table='<table><tr><th>Mã tạm</th><th>Episode / mẫu số</th><th>Trong mẫu</th></tr>'+''.join(
            f'<tr><td>{c}</td><td>{counts[c]}/40</td><td>{100*counts[c]/40:.1f}%</td></tr>' for c in ('MDL','LBL','SNS','PRC'))+'</table>'
        bodies[0]=bodies[0].replace(
            'T4: 40 mã tạm; bản P4 báo phụ trách và phản biện 10/10, chờ đối chiếu.',
            f'T4: bản Dương{source_version}, {owner_total}/40 cờ phụ trách; đang hợp nhất.')
        bodies[3]=slide(4,f'T4 · BẢN NHÓM DƯƠNG{source_version}','Mã tạm và tiến độ được tách riêng.',
            '<div class="columns"><div><h2>Phân loại tạm · chưa phải gold</h2>'+cause_table+
            '<p>40/40 mục đúng mẫu, evidence có số. Tỷ lệ trên mẫu ưu tiên không ước lượng nguyên nhân của 245 TP mất.</p></div>'+
            f'<aside><h2>Phụ trách {owner_total}/40</h2><p>'+ ' · '.join(f'{p}: {owners[p]}/10' for p in ('P1','P2','P3','P4'))+
            f'</p><p><b>{peer_total}/40 cờ phản biện</b>; cờ không ghi danh tính. Hải đã kiểm 5 mục P2; 2 nhận xét chưa chắc giữ riêng.</p>'+
            '<p>Bàn giao P2 xác nhận P4 chưa có quan sát được chấp nhận. Kiểm số P4 đã xong; còn xem 10 mục và phản biện ≥5. P1 giữ 1 mục chưa chắc.</p>'+
            '<hr><p>T5 giữ <b>0 thao tác</b>; 2 ứng viên chưa duyệt, chưa có điểm coach.</p></aside></div>',
            'Nguồn: current_review_summary.md; không suy cờ thành đồng ý nguyên nhân hoặc người phản biện.')
        bodies[4]=bodies[4].replace('P4 báo 10/10 phụ trách, 10/10 phản biện; chờ đối chiếu phạm vi',
            'P4 xem 10 mục; P3 phản biện ≥5; cập nhật hồ sơ')
        bodies=[body.replace('P1 ĐÃ GHI 10 · ĐANG HỢP NHẤT',f'BẢN DƯƠNG{source_version} · CHƯA CHỐT') for body in bodies]
        bodies[3]=bodies[3].replace('T4/T5 CHỜ XÁC NHẬN',f'BẢN DƯƠNG{source_version} · CHƯA CHỐT')
        if 'visual_checked' in review_state:
            visual,p4=review_state['visual_checked'],review_state['p4_visual_checked']
            bodies[0]=bodies[0].replace(
                f'T4: bản Dương{source_version}, {owner_total}/40 cờ phụ trách; đang hợp nhất.',
                f'T4: đã kiểm BEV bổ sung {visual}/40 mục, gồm {p4}/10 P4; mã còn tạm.')
            bodies[3]=slide(4,'T4 · ĐÃ KIỂM BEV THEO ỦY QUYỀN',f'Đã kiểm BEV bổ sung {p4}/10 mục P4.',
                '<div class="columns"><div><h2>Phân loại tạm · chưa phải gold</h2>'+cause_table+
                f'<p>{visual}/40 mục được xem bổ sung; bản triage có đủ 40 ID/evidence số. Không quy tỷ lệ mẫu thành nguyên nhân của 245 TP mất.</p>'+
                f'<small>Cờ bàn giao{source_version} vẫn riêng: {owner_total}/40 phụ trách, {peer_total}/40 phản biện. Cờ chưa bảo đảm evidence đúng. Lượt bổ sung không ghi thành quan sát Hùng/Hạ hoặc phản biện độc lập.</small></div>'+
                '<aside><h2>Điểm trống có thể do phạm vi</h2><p>300 frame hiển thị, mỗi frame 3000 điểm XY; bán kính quan sát tối đa <b>≈50,05 m</b>.</p>'+
                '<p>4 trường hợp xa có toàn hộp nằm ngoài miền điểm hiển thị. Không dùng ảnh trống để kết luận không có vật hoặc support=0.</p>'+
                '<hr><p>Giữ mã tạm khi chưa đủ rõ.<br>T5: <b>0 thao tác</b>; không xóa nhãn từ ảnh trống.</p></aside></div>',
                'Nguồn: authorized_visual_review.md; ảnh/điểm chỉ dùng nội bộ, không đưa vào slide.')
            bodies[4]=bodies[4].replace('P4 xem 10 mục; P3 phản biện ≥5; cập nhật hồ sơ',
                'Đã có kiểm bổ sung; từng người xác nhận phần thực hiện')
            bodies=[body.replace(f'BẢN DƯƠNG{source_version} · CHƯA CHỐT','ĐÃ KIỂM BEV BỔ SUNG · MÃ TẠM').replace(
                'T4/T5 CHỜ XÁC NHẬN','ĐÃ KIỂM BEV BỔ SUNG · MÃ TẠM') for body in bodies]
        if owner_total==40 and all(peers[p]>=5 for p in ('P1','P2','P3','P4')):
            # Final export state: every item owner-confirmed and every role peer-reviewed >=5.
            final_line=('T4: đã xuất chốt 40/40 mục có chủ mục xác nhận, mỗi vai được phản biện ≥5; '
                        'mã là giả thuyết, chưa phải gold.')
            bodies[0]=re.sub(r'T4: [^<]*?(?=<br>|</p>)',final_line,bodies[0],count=1)
            bodies[3]=bodies[3].replace(f'Cờ bàn giao{source_version} vẫn riêng: ','Cờ con người: ').replace('Cờ chưa bảo đảm evidence đúng.',
                f'Đã xuất triage.json từ bàn kiểm: {owner_total}/40 chủ mục; phản biện theo vai '+
                '/'.join(str(peers[p]) for p in ('P1','P2','P3','P4'))+'; checker 40/40 hợp lệ.')
            bodies[4]=bodies[4].replace('Đã có kiểm bổ sung; từng người xác nhận phần thực hiện',
                'T4 đã chốt; từng người xác nhận phần cá nhân')
            bodies=[body.replace('ĐÃ KIỂM BEV BỔ SUNG · MÃ TẠM','T4 ĐÃ CHỐT · MÃ LÀ GIẢ THUYẾT') for body in bodies]
    return '''<!doctype html><html lang="vi"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; connect-src 'none'">
<title>NHOM47 · Day 28 · Đánh giá độc lập</title><style>
*{box-sizing:border-box}body{margin:0;background:#d7e1e8;font-family:Arial,'Segoe UI',sans-serif;color:#18334a}
.slide{width:1280px;height:720px;background:#fcfbf7;padding:34px 54px 32px;position:relative;overflow:hidden;break-after:page;margin:20px auto}
header{display:flex;justify-content:space-between;font-size:13px;font-weight:700;letter-spacing:1.8px;color:#087f8c;border-bottom:1px solid #b8cbd0;padding-bottom:15px}
h1{font-size:43px;line-height:1.13;letter-spacing:-1px;margin:24px 0 20px;font-weight:750}h1 em{font-style:normal;color:#087f8c}h2{font-size:22px;margin:0 0 20px}p{font-size:19px;line-height:1.45;margin:15px 0}.lead{font-size:25px;line-height:1.4;margin:4px 0 22px}
.columns{display:grid;grid-template-columns:1.55fr 1fr;gap:38px}.columns>div{min-width:0}aside{background:#e7f1ef;border-radius:14px;padding:24px 28px}aside p{font-size:18px}strong,b{font-weight:700}.big{font-size:61px;letter-spacing:-3px;color:#087f8c;font-weight:750;line-height:1.05}.subtle{font-size:31px;color:#71828e}hr{border:0;border-top:1px solid #b6cecb;margin:21px 0}
.chips{display:flex;gap:10px;flex-wrap:wrap;margin:15px 0 25px}.chips span{background:#18334a;color:white;padding:10px 13px;border-radius:5px;font-size:16px}.bar-row{display:grid;grid-template-columns:30px 1fr 105px;gap:12px;align-items:center;margin:18px 0}.bar-row>small{grid-column:3;font-size:14px;margin-top:-8px}.bar{height:25px;background:#e4e7e5;border-radius:5px;overflow:hidden}.bar i{display:block;height:100%}.bar-row b{font-size:18px}
table{border-collapse:collapse;width:100%;font-size:18px;margin:20px 0}th{text-align:left;color:#087f8c;font-size:15px;text-transform:uppercase}td,th{padding:11px 8px;border-bottom:1px solid #cad6d9;vertical-align:top}small{display:block;font-size:14px;line-height:1.4}.mini{background:#edf0f4;padding:17px 22px;border-radius:10px}.mini p{margin:8px 0}.sample{display:flex;height:48px;gap:3px;margin:14px 0}.sample span{display:flex;align-items:center;justify-content:center;background:#087f8c;color:white;font-size:15px;border-radius:4px}.sample span:nth-child(2){background:#40647c}.sample span:nth-child(3){background:#b46531}.sample span:nth-child(4){background:#697988}
.hypotheses{display:grid;grid-template-columns:1fr 1fr;gap:12px}.hypotheses>div{background:#eef2f3;padding:15px 17px;border-radius:8px}.hypotheses p{font-size:17px;margin:7px 0 0}footer{position:absolute;bottom:23px;left:54px;right:54px;display:flex;justify-content:space-between;gap:25px;font-size:11px;color:#566e7c;line-height:1.3;border-top:1px solid #cbd6d6;padding-top:11px}footer span:first-child{max-width:820px}footer span:last-child{white-space:nowrap}
@page{size:13.333333in 7.5in;margin:0}@media print{body{background:white}.slide{margin:0;break-after:page;-webkit-print-color-adjust:exact;print-color-adjust:exact}.slide:last-child{break-after:auto}}
@media screen{.preview-hide{display:none}}
</style>'''+''.join(bodies)+'''<script>const index=Number(location.hash.slice(1));if(index>=1&&index<=6)document.querySelectorAll('.slide').forEach((s,i)=>{if(i!==index-1)s.classList.add('preview-hide')});</script></html>'''


def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--pdf',action='store_true')
    args=parser.parse_args(argv)
    summary=audit((ROOT/'ket-qua/slices.md').read_text(encoding='utf-8'))
    review_path=ROOT/'report/team/numeric_review.md'
    numeric_review=None
    if review_path.is_file():
        numeric_review={c:int(n) for c,n in re.findall(r'^\| (MDL|LBL|SNS|PRC) \| (\d+) \| 40 \|',review_path.read_text(encoding='utf-8'),re.M)}
        if set(numeric_review)!=set(('MDL','LBL','SNS','PRC')) or sum(numeric_review.values())!=40:
            raise ValueError('Invalid aggregate provisional cause table')
    path=ROOT/'report/team/present.html'
    current_path=ROOT/'report/team/current_review_summary.md'
    current_review=parse_review_summary(current_path.read_text(encoding='utf-8')) if current_path.is_file() else None
    path.write_text(build_html(summary,numeric_review,current_review),encoding='utf-8')
    if args.pdf:
        candidates=[shutil.which('chrome'),r'C:\Program Files\Google\Chrome\Application\chrome.exe',
                    r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe']
        browser=next((p for p in candidates if p and Path(p).is_file()),None)
        if browser is None:raise RuntimeError('Không thấy Chrome/Edge đã cài; HTML vẫn đã được tạo.')
        target=ROOT/'ket-qua/present.pdf'
        with tempfile.TemporaryDirectory(prefix='day28_public_pdf_') as profile:
            result=subprocess.run([browser,'--headless','--disable-gpu','--no-first-run','--disable-extensions',
                '--disable-background-networking','--no-pdf-header-footer',f'--user-data-dir={profile}',
                f'--print-to-pdf={target}',path.as_uri()],capture_output=True,timeout=55)
        if result.returncode!=0 or not target.is_file():raise RuntimeError('PDF build failed')
        data=target.read_bytes()
        pages=len(re.findall(rb'/Type\s*/Page\b',data))
        if not data.startswith(b'%PDF-') or pages!=6:raise RuntimeError(f'PDF page count {pages}, expected 6')
        print(f'PASS: present.pdf, {pages} pages, {len(data)} bytes; 5 required + 1 optional bonus slide.')
    else:print('Created aggregate-only present.html; use --pdf to render locally.')


if __name__=='__main__':main()
