# Kiểm chứng kỹ thuật — NHOM47

**Cập nhật sau ủy quyền xem LiDAR:** đã kiểm BEV bổ sung 14 mục,gồm 10/10 P4;triage40/40 đạt checker. 73 kiểm thử giả lập đạt. Các dòng “không xem LiDAR/còn xem P4” ở mốc cũ bên dưới là lịch sử trước ủy quyền; xem [kết quả hiện hành](authorized_visual_review.md).


Cập nhật16/12/2026. Giữ kết quả setup/T2/T3 và mẫu cố định đã có; không chạy lại để làm mới báo cáo. Dữ liệu nguồn, evalkit, giao diện gốc và template giữ nguyên. Quan sát trực tiếp được ghi theo thành viên thực hiện; kiểm số tự động không thay việc xem LiDAR, phản biện hoặc sửa nhãn.

## Các phép kiểm đã thực hiện

| Phép kiểm | Kết quả | Phạm vi |
| --- | --- | --- |
| `tests/test_run_t3.py -q` | 24/24 đạt | Giả lập; không tái đánh giá pack thật |
| `tests/test_offline_day28.py -q` | 28/28 đạt | Giả lập; kiểm schema, thao tác fixes, bộ lọc vai, nhập/xuất và giữ40 mục |
| `audit_aggregates.py` | 5 phân hoạch,130 tỉ lệ,30 hàng thời gian khớp | Chỉ đọc báo cáo slices; weighted7231/8658 và6762/8658 |
| Đối chiếu số T4 | 40/40 episode,262 dòng GT và330 cặp dự đoán khớp phù hợp hồ sơ | Dùng API chính thức; không thay quan sát trực tiếp |
| Nguồn số/mẫu | 25 tệp số và mẫu cố định không đổi ở lượt đối chiếu | Không đọc ảnh hoặc tệp điểm để kiểm số |
| Checker triage | 40/40 đúng mẫu/schema/evidence có số | Không phải độ đúng nguyên nhân do coach chấm |
| Checker fixes | Tệp chọn0/0 hợp lệ;2 ứng viên2/2 hợp lệ kỹ thuật | Ứng viên chưa duyệt, không áp dụng vào nguồn |
| Track Health | 347/1763 track có cờ; một lượt2,2833s | Cờ không đồng nghĩa lỗi nhãn; chưa đo hiệu quả người kiểm |
| Bản nhóm Dương gửi | 40 ID,29 cờ phụ trách,14 cờ phản biện | P2/P3 mỗi vai10/10; P1=9/10; P4 nằm ở bản riêng |
| Bản trả sau Hải phản biện | Đúng5 peer_checked đổi false→true; tổng29/19 | Giữ40 mã/evidence/dấu phụ trách và14 cờ phản biện cũ |
| Giao diện Chrome | P1 đã kiểm5 mục P2,2 nhận xét chưa chắc; xuất đủ40 dòng | Không gán đã kiểm thành đồng ý mọi nguyên nhân |

Đã kiểm SHA-256 nguồn, bản trả và tệp nhận xét kèm theo; nguồn Downloads giữ nguyên. Tệp trả và biên nhận nằm trong `local/` và Downloads, không đưa lên repo công khai. Mục P1 chưa chắc vẫn chưa tích; 6 bằng chứng P1 sửa theo góp ý đã được Dương giữ đúng nội dung.

## Cách kiểm lại các nhận định

Đối chiếu số đếm với tử/mẫu số, giữ phân biệt số gộp và số từng sequence; so cùng GT giữa v1/v2. Khi kết luận từ hình học hoặc điểm thưa chưa đủ, ghi mã tạm, giả thuyết cạnh tranh và phép đo tiếp theo. Với nhận xét quan sát, lưu lời thành viên, phạm vi frame được xác nhận và những phần chưa rõ; không suy thêm vật, class hoặc ID cần giữ.

Với nhập/gộp bản nháp, đối chiếu40 ID theo mẫu, sao lưu trước thay đổi, giữ phần chủ mục của từng người và nhận xét phản biện riêng. Trường boolean không ghi danh tính hoặc mức đồng ý; lượt kiểm ngoài vòng phân công cần biên bản để tránh gán nhầm. Bản P4 riêng chưa có ở máy này không được xem là chưa làm hoặc tự đổi cờ cho đủ số.

## Điều kiện chưa hoàn tất

Cần nhận đúng bản P4 mới nhất, hợp nhất theo chủ mục và đọc các nhận xét còn chưa chắc. Guide cho phép mã tạm kèm bằng chứng số, giả thuyết còn lại và phép đo phân biệt; không ép kết luận chắc chắn. Fixes hiện0 thao tác; không chuyển ứng viên thành sửa khi chưa có căn cứ vật/class/ID.

Báo cáo cá nhân và exit ticket còn phần từng người đọc/xác nhận. Điểm coach, trình bày/chất vấn, nơi nộp chi tiết và LMS chưa được xác nhận. Chưa có tag nộp; repo công khai chỉ giữ mã và số tổng hợp. Xem [kiểm điều kiện chốt](finalization_audit.md) và [tiến độ T4](review_progress.md).

## Kiểm lượt biên tập và gói tiếp nhận

Đã chạy lại24 kiểm T3 giả lập và28 kiểm offline:52/52 đạt. Audit số tổng hợp 5 phân hoạch/130 tỉ lệ/30 hàng thời gian đạt. PDF dựng lại6 trang/163095 byte/không raster; đo bố cục Chrome cả 6 trang không chạm footer.

Đối chiếu chốt:40 mục hợp lệ schema,29 cờ phụ trách,19 cờ phản biện;10 mục P4 đang ở nhánh chưa nhận và1 mục P1 chưa chắc. Không tự gán cờ theo báo cáo tổng. Gói tiếp nhận nội bộ10 entry/17993 byte, CRC và từng entry khớp nguồn; không có dữ liệu điểm/ảnh/nhãn nguồn. Bản nhóm và các quan sát không bị sửa khi biên tập văn bản; mẫu cố định giữ nguyên. Chưa đủ dữ liệu để coi nhánh P4 đã hợp nhất, chưa tạo tag hoặc xác nhận nộp bài.

## Nhận bản bàn giao Dương0230

Đã nhập đúng byte bản mới0230 từ Downloads.40 ID/mã/evidence/dấu phụ trách không đổi so với bản Hải trả; chỉ5 cờ phản biện P1 tăng, giữ nguyên5 lượt Hải kiểm P2. Tổng hiện29 cờ phụ trách/24 phản biện, P1=9,P2=10,P3=10,P4=0 trong tệp. Mục chưa chắc vẫn chưa tích;10 mục P4 vẫn cần bản riêng, không đổi thành đã làm chỉ dựa vào tổng báo cáo. Nguồn Downloads giữ nguyên; bản19 cờ và biên nhận cũ giữ làm lịch sử.

Đã cập nhật gói tiếp nhận10 entry/18297 byte dùng master0230; kiểm CRC/từng entry và bản master khớp byte nguồn. Đây là bản tiếp nhận để hợp nhất nốt, chưa phải hồ sơ nộp cuối.

## Đồng bộ báo cáo và đóng gói từ0230

Báo cáo nhóm,decision,lời dẫn và PDF hiện dùng cùng mã tạm18/8/12/2,29 cờ phụ trách và24 cờ phản biện. Thêm nguồn [tổng hợp hiện hành](current_review_summary.md); trình dựng slide đọc bảng tổng hợp này, không dùng bảng lịch sử18/7/13/2 khi đã có bản nhóm mới.

Kiểm lại ba bộ giả lập:24 T3+28 offline+6 dựng slide=58/58 đạt. Sáu kiểm mới dùng số tổng hợp giả, phát hiện bảng thiếu/trùng vai hoặc nguyên nhân, tổng sai, cờ vượt giới hạn và hồi quy dùng nhầm thống kê cũ. Audit tổng hợp 5 phân hoạch/130 tỷ lệ/30 hàng thời gian đạt. PDF 6 trang/161654 byte, không có đối tượng ảnh raster; đo Chrome cả 6 trang không chạm footer,khoảng cách nhỏ nhất 89,94px.

Lệnh unittest discover toàn thư mục đã gặp1 lỗi nạp test_evalkit vì môi trường chưa có pytest; không cài thêm hoặc thay đổi setup. Kết quả58/58 ở trên là ba bộ giả lập đã chạy riêng, không phải tuyên bố toàn bộ test gốc đều đã chạy.

Đã tạo local/finalization_candidate và ZIP nội bộ:triage chuyển đúng3 trường từ master0230,40/40 đạt checker định dạng; fixes0 thao tác; master/mẫu/nguồn Downloads giữ nguyên byte. Bản xuất kỹ thuật này chưa phải export sau xác nhận40 người kiểm:không bypass cổng xuất,không thêm cờ và final_ready=false. SHA-256/CRC/từng entry kiểm riêng trong gói; không có student_pack,ảnh,điểm LiDAR hoặc nhãn nguồn. Cần gộp đúng bản P4 và xử lý phạm vi phản biện/nhận xét trước chốt. Không tạo tag hoặc xác nhận coach/LMS.

## Nhận nhánh P2 và hoàn tất kiểm số P4

Đã fetch nhánh p2-duong-ban-giao-t4 (0ebf068), nhận báo cáo cá nhân Dương và bàn giao T4. Nguồn này xác nhận P4 chưa có quan sát được chấp nhận; đã sửa lại báo cáo P4/trạng thái nhóm, không tiếp tục suy rằng chỉ thiếu tệp riêng.

Kiểm P4 bằng API chính thức đạt10/10 membership/cùng GT/support/matching so cache, chỉ đọc25 tệp thuộc5 loại số/metadata cho phép; các mở tệp khác bị chặn. Không đọc ảnh/điểm LiDAR, không chạy lệnh T2/T3 hoặc tạo mẫu. Một mục ID ở phía dự đoán được kiểm theo GT thật sự đã ghép trong cửa sổ, tránh nhầm ID dự đoán thành GT; tổng49 lượt episode-frame và50 lượt GT liên quan được báo riêng. Nguồn master và mẫu giữ nguyên byte, không thêm cờ người kiểm/phản biện.

PDF dựng lại6 trang/161705 byte sau đính chính P4; kiểm hồi quy trình bày6/6 đạt. Hồ sơ nội bộ thêm phiếu số P4 và bàn kiểm lọc sẵn vai, chưa phải xác nhận quan sát Hùng hoặc phản biện Hạ. Các mốc PDF/gói cũ phía trên là lịch sử.

## Kiểm hình ảnh sau ủy quyền

Đã xem 28 trang nội bộ:114 panel ngữ cảnh và30 panel so v1/v2 hoặc phạm vi. Các so ID dùng cùng tâm GT và tách lớp dự đoán; không lấy khung chạy theo pred ID làm bằng chứng không tráo ID. Giải mã một frame thật được đối chiếu SHA-256 giữa NumPy và DataView/Float32Array của trình xem:khớp byte. Phép đo khoảng phủ dùng cả cạnh hộp,không chỉ khoảng cách tâm hoặc góc.

Đối chiếu300 frame/900000 cặp XY hiển thị:bán kính quan sát lớn nhất 50,045m. Bốn hộp xa đã đo nằm hoàn toàn ngoài miền điểm của frame; không nhận vùng trống là support 0 hoặc nhãn sai. Mã tạm 14 mục có 2 độ chắc cao,5 vừa,7 thấp;không tự tăng cờ con người hoặc gán lượt bổ sung cho Hùng/Hạ.

Bốn bộ giả lập chạy riêng đạt24 T3+28 offline+9 trình bày+12 phạm vi BEV=73/73. Kiểm mới bao gồm little-endian/Float32,base64/scale sai,hộp quay,khoảng cách tới cạnh,vùng rỗng vàbiên; không đọc pack thật trong kiểm thử. Audit tổng hợp 5 phân hoạch/130 tỷ lệ/30 hàng thời gian đạt;triage40/40 đúng mẫu/evidence số. PDF 6 trang/165205 byte, không raster; cả 6 bố cục không chạm footer,khoảng cách nhỏ nhất 89,94px.

Mẫu cố định,master0230 và30 tệp đầu vào số/điểm giữ nguyên hash;ket-qua/triage.json được cập nhật 14 evidence có ledger riêng. Ảnh/HTML chứa điểm ởlocal chỉ phục vụ kiểm,không đưa vàoGit hoặcZIP hồ sơ. Fixes giữ 0 thao tác;điểm coach,phản biện đích danh,trình bày vàLMS chưa được ghi nhận thay.

## Hợp nhất bàn giao1310

Đã nhận nhánh p2-duong-ban-giao-t4-1310 tại5bae3d3, giữ nguyên báo cáo cá nhân Hạ/Hùng mới cập nhật. Master và bản Downloads khớp byte; bốn bàn kiểm giữ nguyên cả40 mục theo ID,37 cờ phụ trách/24 phản biện, đủ5 cờ Hải kiểm P2. Chưa tích21/36/40. Evidence24 sai sự kiện được cảnh báo riêng, không âm thầm sửa cờ hoặc nhận là nội dung đã kiểm đúng. Các mốc0230 phía trên là lịch sử.

Bốn bộ giả lập chạy riêng đạt24 T3+28 offline+11 trình bày+12 phạm vi BEV=75/75. Sau chỉnh lời chú thích slide, chạy lại11 kiểm trình bày vẫn đạt. Audit số tổng hợp đạt5 phân hoạch/130 tỷ lệ/30 hàng thời gian; không chạy lại T2/T3 thật hoặc setup. Trình duyệt kiểm tải bản nháp không đổi các trường và nút xuất cuối vẫn chặn khi chưa đủ điều kiện.

PDF dựng lại6 trang/165232 byte, không raster; đo cả6 bố cục không chạm footer, khoảng cách nhỏ nhất89,94px. Mẫu và triage phân tích14 evidence bổ sung giữ nguyên SHA-256. Bản triage phân tích không phải export cuối từ1310. Gói tiếp nhận được làm mới với nguồn1310 và phần phân tích đặt riêng; không có ảnh/điểm/nhãn nguồn. Chưa tạo tag hoặc xác nhận coach/LMS.
