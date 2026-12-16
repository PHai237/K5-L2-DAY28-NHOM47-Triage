# Báo cáo gửi đội mô hình — Nhóm NHOM47

## Kết luận ngắn

V2 giảm recall 3,5945 điểm phần trăm và IDSW tăng 49 → 94; class 5 đóng góp 210/245 TP giảm ròng, cần ưu tiên điều tra. Đề nghị **Hold v2**, giữ nhãn hiện tại; T4 đã chốt 40/40 mục có chủ mục xác nhận và mỗi vai được phản biện ≥5; mẫu ưu tiên chưa đủ căn cứ quy suy giảm chung cho nhãn hoặc mô hình.

## Giao thức, tái lập và độ nhạy

Đánh giá độc lập trên cùng 6816 GT thuộc 5 sequence, matching BEV IoU ≥0,3 tham lam theo IoU và không xét class. Cộng tử số/mẫu số trước khi chia, không trung bình recall các sequence. Recall v1=5683/6816=83,3773%, v2=5438/6816=79,7829%; delta=100×(5438−5683)/6816=−3,5945 đpt. Precision 5683/5869=96,8308% → 5438/5673=95,8576%, delta=−0,9732 đpt. IDSW 49 → 94; Frag 207 → 225.

IoU 0,5: TP 5598 → 5359 trên cùng 6816 GT, delta recall=−3,5065 đpt. Consecutive IDSW 27 → 51; hai phép thử giữ hướng suy giảm. Cả 5 sequence giảm recall; sequence_02 giảm mạnh nhất theo đpt, sequence_01 mất ròng TP nhiều nhất. Các tỷ lệ và hiệu tính từ số đếm gốc rồi mới làm tròn. Giao thức IDSW/Frag, pooling và 6 lệnh đã chạy nằm trong [T2](../../ket-qua/metrics_repro.md); không chạy lại T2.

## Lát cắt và tập trung lỗi

[T3 offline](../../ket-qua/slices.md) có 19 lát trong 5 phân hoạch. Mỗi phân hoạch cộng đúng GT=6816, TP v1=5683, TP v2=5438; cùng tập GT cho cả hai bản. Kiểm số tổng hợp đạt 130 tỷ lệ hiển thị và 30 hàng thời gian. Mất match 245, mới có match 0; đây là trạng thái khớp, chưa phải nguyên nhân.

| Phát hiện | Số liệu và mẫu số | Khuyến nghị |
| --- | --- | --- |
| Class 5 giảm mạnh | 441/522 → 231/522, −40,2299 đpt; mất ròng 210/245=85,7143% tổng TP giảm | Ưu tiên phân biệt MDL/LBL, kiểm SNS/PRC; không gọi tỷ lệ này là tỷ lệ nguyên nhân |
| Ít điểm chưa giải thích hết | <8 điểm: 73/888 → 71/888; ≥40 điểm: 3548/3695 → 3402/3695 | Kiểm mật độ, che khuất và hộp nhãn; không gán mọi ít điểm cho SNS |
| Lỗi tập trung theo thời gian | sequence_03 giữa: 181/305 → 166/305; v2 tối đa 33 GT track lỗi đồng thời | Kiểm timeline và đồng bộ; phân biệt số track với số vật độc lập |
| Số gộp gần gap không thấp hơn | v2 gần gap: 1274/1495=85,2174%; ngoài: 4164/5321=78,2560% | Kiểm nhiễu thành phần; không quy mọi lỗi cho khoảng đứt |

## T4: bản nhóm đã chốt

Bản xuất chốt (Dương, 18:34) có đủ 40 ID đúng mẫu, không trùng/thiếu, 40 evidence có số; checker định dạng 40/40 hợp lệ, không lỗi/cảnh báo. Phân bố:

| Mã tạm | Số episode | Mẫu số | Tỷ lệ |
| --- | --- | --- | --- |
| MDL | 18 | 40 | 45,0% |
| LBL | 8 | 40 | 20,0% |
| SNS | 12 | 40 | 30,0% |
| PRC | 2 | 40 | 5,0% |

Cờ chủ mục 40/40 (P1=10, P2=10, P3=10, P4=10); số mục mỗi vai được phản biện: P1 9 (Hùng), P2 5 (Hải), P3 10 (Dương), P4 5 (Hạ). Hải chốt mục 21; Hùng sửa evidence mục 24 (trước đó mô tả nhầm sự kiện của mục khác) và tự tích trước khi xuất. Dấu phản biện nghĩa là đã kiểm, không bảo đảm đồng ý mọi nguyên nhân; 2 mục P2 Hải ghi chưa chắc. [Bàn giao P2](handoff_P2_T4.md).

Bản phân tích kiểm BEV bổ sung 14/40 mục (gồm 10 P4) được giữ riêng làm tham khảo, không phải `triage.json` xuất chốt và không ghi thành quan sát hay phản biện của thành viên.

Lượt bổ sung có 114 panel ngữ cảnh và30 panel so mô hình/phạm vi, độ chắc2 cao/5 vừa/7 thấp. So ID tại cùng tâm GT phân biệt đổi đối ứng với khung hiển thị chạy theo pred ID. Điểm BEV của300 frame đều có 3000 cặp XY, bán kính quan sát lớn nhất≈50,045 m;4 lượt kiểm mục xa đã kiểm nằm hoàn toàn ngoài miền điểm frame. Vùng trống hiển thị không chứng minh vật không tồn tại hoặc support=0. Xem [kiểm BEV bổ sung](authorized_visual_review.md).

Mã tạm phải giữ số đo, giả thuyết cạnh tranh và phép đo phân biệt. Loại episode (18 id, 14 miss, 5 size, 2 fp, 1 cls) không phải nguyên nhân. Mẫu ưu tiên cấu trúc không đại diện toàn bộ hộp GT: không nhân tỷ lệ mã trên với 245 TP giảm. Bảng số ban đầu 18/7/13/2 là mốc lịch sử, không dùng thay bảng hiện hành. Xem [tổng hợp hiện tại](current_review_summary.md), [phân tích ban đầu](numeric_review.md) và [tiến độ](review_progress.md).

## T5: giữ nguyên nhãn

Chọn giữ `fixes.csv` ở **0 thao tác**. Hai ứng viên xóa nhãn chồng ngắn chỉ lưu nội bộ, chưa áp dụng/nộp. Checker 2/2 ứng viên đúng kỹ thuật không chứng minh vật/class/ID nào cần giữ hoặc toàn bộ phạm vi frame. Quan sát hai nhãn cùng một vật hỗ trợ giả thuyết nhãn trùng nhưng chưa đủ chọn thao tác cụ thể. Không sửa cho khớp v2; chưa có điểm cải thiện hoặc điểm coach, không ghi thành 0 điểm.

## Recall có trọng số theo class

Chọn w=1 cho class 1–3, w=2 cho class 4–5 để kiểm độ nhạy; chưa khẳng định ý nghĩa an toàn của từng mã class. Cùng GT, matching và trọng số cho v1/v2; không lấy trung bình recall class.

| Phiên bản | Tử số trọng số TP | Mẫu số trọng số GT | Weighted recall |
| --- | --- | --- | --- |
| v1 | 3808+202+125+2×1107+2×441=7231 | 4597+222+155+2×1320+2×522=8658 | 7231/8658=83,5181% |
| v2 | 3787+202+125+2×1093+2×231=6762 | 8658 | 6762/8658=78,1012% |

Delta=100×(6762−7231)/8658=−5,4170 đpt, lớn hơn mức giảm recall thường 1,8225 đpt, tính từ phân số gốc. IDSW báo riêng 49 → 94, không nhân trọng số.

## Quyết định và giới hạn

[Hold](../../ket-qua/decision.md): ưu tiên class 5, association và đồng bộ; chỉ đổi quyết định khi nguyên nhân, biện pháp và tiêu chí chấp nhận đã được kiểm chứng. Giữ nguyên nguồn, evalkit và mẫu cố định. T2/T3 giữ kết quả đã có; quan sát trực tiếp do thành viên thực hiện, tách khỏi kiểm số tự động. Chưa kiểm ý nghĩa thống kê/nhiễu thành phần và chưa có gold nguyên nhân.

Đã chuẩn bị báo cáo, 5 slide chính + 1 bonus và lời dẫn. T4 đã xuất chốt từ bàn kiểm lúc 18:34 sau khi đủ 40/40 chủ mục và phản biện ≥5 mỗi vai; các mục chưa chắc giữ giả thuyết/phép kiểm tiếp. Lượt bổ sung không thay ghi nhận cá nhân hoặc phản biện độc lập. Phần cá nhân/exit ticket cần từng người đọc, xác nhận và tự nộp; điểm coach, trình bày/chất vấn, quyền/kênh nộp chi tiết và LMS chưa xác nhận. Repo công khai chỉ giữ mã và số tổng hợp; hồ sơ chi tiết giữ nội bộ. [Danh sách điều kiện chốt](finalization_audit.md).
