# Báo cáo gửi đội mô hình — Nhóm NHOM47

## Kết luận ngắn (2 câu)

V2 giảm recall 3,5945 điểm phần trăm, IDSW tăng 49 → 94; lát class 5 đóng góp 210/245 TP giảm ròng, nên cần ưu tiên kiểm lát này. Đề nghị **Hold** v2 và giữ nhãn hiện tại đến khi nhóm xác nhận T4/T5; số liệu tổng hợp chưa chứng minh nguyên nhân là nhãn.

## Suy giảm recall và phân loại nguyên nhân

IoU BEV ≥0,3, tham lam theo IoU, không xét class, cộng tử/mẫu số 5 sequence trước khi chia. Recall v1=5683/6816=83,3773%, v2=5438/6816=79,7829%; delta=100×(5438−5683)/6816=−3,5945 đpt. Precision 5683/5869=96,8308% → 5438/5673=95,8576% (−0,9732 đpt); Frag 207 → 225. IoU 0,5 vẫn giảm recall 5598/6816 → 5359/6816 (−3,5065 đpt); consecutive IDSW 27 → 51. Xem [T2](../../ket-qua/metrics_repro.md).

T3 offline đã được người dùng chạy và báo PASS; năm nhóm lát đều cộng đúng GT=6816, TP v1=5683, TP v2=5438. Kiểm lại trên [báo cáo tổng hợp](../../ket-qua/slices.md): 130 tỉ lệ hiển thị khớp phân số; 30 hàng thời gian khớp GT/TP/FN/IDSW. Đối chiếu cùng GT: mất match 245, mới có match 0; đây là trạng thái khớp, chưa phải nguyên nhân.

| Nguyên nhân | Số episode trong mẫu v2 | Số đã phân loại dùng làm mẫu số |
| --- | --- | --- |
| MDL | Chưa có thống kê đã được nhóm xác nhận | Chưa xác nhận |
| LBL | Chưa có thống kê đã được nhóm xác nhận | Chưa xác nhận |
| SNS | Chưa có thống kê đã được nhóm xác nhận | Chưa xác nhận |
| PRC | Chưa có thống kê đã được nhóm xác nhận | Chưa xác nhận |

Mẫu cố định có 40 episode: id=18, miss=14, size=5, fp=2, cls=1 (người dùng cung cấp); loại lỗi không phải mã nguyên nhân. **Chưa đủ chứng cứ để quy phần chênh lệch recall**. Mẫu ưu tiên lỗi cấu trúc, không phải mẫu ngẫu nhiên của GT; không nhân tỉ lệ nguyên nhân trong mẫu với 245 TP mất, không ngoại suy sang toàn bộ dữ liệu. Cần đối chiếu cùng hộp/frame offline và giải thích xác suất chọn mẫu trước mọi quy kết định lượng.

## Căn cứ sửa nhãn

Chưa có thao tác T5 hoặc số đo LiDAR được xác nhận trong phiên này. Không tạo `fixes.csv` thay nhóm và không coi việc chưa kiểm là 0 thao tác. P3 ghi số thứ tự thao tác, loại sửa, số đo LiDAR đã kiểm và người phản biện tại máy nhóm; chỉ chia sẻ số tổng hợp. Mức cải thiện nhãn chờ coach chấm một lần; checker cú pháp không đo chất lượng nhãn.

## Phát hiện

| # | Nguyên nhân gốc | Bằng chứng (số tổng hợp) | Khuyến nghị | Ưu tiên |
| --- | --- | --- | --- | --- |
| 1 | Chưa xác định | Class 5: 441/522 → 231/522, −40,2299 đpt; mất ròng 210/245=85,7143% tổng giảm TP | So v1/v2 và nhãn/LiDAR cùng GT; phân biệt MDL và LBL, kiểm thêm SNS/PRC | Cao |
| 2 | Chưa xác định | <8 điểm: 73/888 → 71/888; cả hai recall ≈8%; ≥40 điểm vẫn giảm 3548/3695 → 3402/3695 | Kiểm mật độ/che khuất, không gán mọi ít điểm cho SNS hoặc mọi đủ điểm cho MDL | Cao |
| 3 | Chưa xác định | sequence_03 giữa: 181/305 → 166/305; v2 tối đa 33 GT track lỗi cùng frame. Gần gap recall 1274/1495=85,2174% cao hơn ngoài gap 4164/5321=78,2560% | Kiểm đồng thời nhiều track và đồng bộ; số gộp không hỗ trợ quy mọi lỗi cho gap, cần kiểm nhiễu thành phần mẫu | Cao |

## Recall có trọng số theo class

Chọn w=1 cho class 1–3, w=2 cho class 4–5 để kiểm độ nhạy khi tăng ưu tiên hai class này; đây là lựa chọn phân tích, chưa khẳng định ý nghĩa an toàn của từng class. Cùng GT, cùng matching và trọng số cho cả hai bản; không lấy trung bình recall class.

| Phiên bản | Tổng trọng số hộp nhãn đã khớp | Tổng trọng số mọi hộp nhãn | Recall có trọng số |
| --- | --- | --- | --- |
| v1 | 3808+202+125+2×1107+2×441=7231 | 4597+222+155+2×1320+2×522=8658 | 7231/8658=83,5181% |
| v2 | 3787+202+125+2×1093+2×231=6762 | 8658 | 6762/8658=78,1012% |

Delta có trọng số =100×(6762−7231)/8658=−5,4170 đpt; giảm mạnh hơn recall thường 1,8225 đpt, tính từ phân số trước khi làm tròn. IDSW báo riêng: 49 → 94, không nhân trọng số class.

## Quyết định: Hold — điều kiện kiểm chứng

Ưu tiên hoàn thành 40 mục T4, phản biện ít nhất 5 mục/người; chỉ sửa T5 có bằng chứng trực tiếp, ≤30 thao tác, rồi nhận điểm coach. Chỉ đổi quyết định khi có nguyên nhân và biện pháp đã kiểm, tiêu chí chất lượng do nhóm/coach chốt trước. Người dùng đã cho phép push mã/hồ sơ tổng hợp; bản xuất chi tiết và tag nộp chờ đủ điều kiện. Chi tiết: [decision.md](../../ket-qua/decision.md).

Giới hạn: T2 lấy số nhóm cung cấp; T3 chỉ kiểm tổng hợp, không đọc lại dữ liệu gốc; chưa kiểm ý nghĩa thống kê hoặc kiểm soát nhiễu giữa class/khoảng cách/số điểm. Codex hỗ trợ tính toán, mã và soạn hồ sơ; đóng góp và quan sát cá nhân chưa được xác nhận. Bảng nguyên nhân, căn cứ T5 và điểm coach là các phần còn thiếu có chủ đích, không phải kết quả bằng 0.
