# Báo cáo gửi đội mô hình — Nhóm NHOM47

Cập nhật bàn giao: đã nhập nguyên trạng bản nhóm Dương gửi, giữ P2/P3 mỗi vai 10/10. Hải đã trực tiếp kiểm 5 mục P2 và cung cấp quan sát; đã lưu 5 lượt phản biện, trong đó 2 mục còn chưa chắc. Bản trả đủ 40 mục, chỉ thêm 5 cờ phản biện; P1 phụ trách vẫn 9/10, 1 mục mở lại. Dương tiếp tục hợp nhất và đọc nhận xét riêng, chưa chốt nguyên nhân hoặc hồ sơ cuối.
Trạng thái bản Hải trước hợp nhất: các số 40 mã tạm dưới đây thuộc bản Hải. Dương giữ việc gộp theo chủ mục; chưa nhập các bản T4 riêng và chưa chốt thống kê nguyên nhân của bản nhóm cuối.
## Kết luận ngắn (2 câu)

V2 giảm recall 3,5945 điểm phần trăm, IDSW tăng 49 → 94; lát class 5 đóng góp 210/245 TP giảm ròng, nên cần ưu tiên kiểm lát này. T4 đã có 40 mã tạm từ phân tích số; đề nghị **Hold** v2 và giữ nhãn gốc đến khi kiểm trực tiếp T4/T5, chưa kết luận nhãn là nguyên nhân chung.

## Suy giảm recall và phân loại nguyên nhân

IoU BEV ≥0,3, tham lam theo IoU, không xét class, cộng tử/mẫu số 5 sequence trước khi chia. Recall v1=5683/6816=83,3773%, v2=5438/6816=79,7829%; delta=100×(5438−5683)/6816=−3,5945 đpt. Precision 5683/5869=96,8308% → 5438/5673=95,8576% (−0,9732 đpt); Frag 207 → 225. IoU 0,5 vẫn giảm recall 5598/6816 → 5359/6816 (−3,5065 đpt); consecutive IDSW 27 → 51. Xem [T2](../../ket-qua/metrics_repro.md).

T3 offline đã được người dùng chạy và báo PASS; năm nhóm lát đều cộng đúng GT=6816, TP v1=5683, TP v2=5438. Kiểm lại trên [báo cáo tổng hợp](../../ket-qua/slices.md): 130 tỉ lệ hiển thị khớp phân số; 30 hàng thời gian khớp GT/TP/FN/IDSW. Đối chiếu cùng GT: mất match 245, mới có match 0; đây là trạng thái khớp, chưa phải nguyên nhân.

| Nguyên nhân | Số episode trong mẫu v2 | Số đã phân loại dùng làm mẫu số |
| --- | --- | --- |
| MDL tạm | 18 | 40 mục được phân tích số |
| LBL tạm | 7 | 40 mục được phân tích số |
| SNS tạm | 13 | 40 mục được phân tích số |
| PRC tạm | 2 | 40 mục được phân tích số |

Mẫu cố định có id=18, miss=14, size=5, fp=2, cls=1; loại lỗi không phải mã nguyên nhân. 40/40 mục có mã/evidence số và giả thuyết cạnh tranh; đã lưu 10 quan sát trực tiếp P1 do Hải cung cấp, nhưng mọi mã đều tạm, đã nhận xác nhận từ Hải về việc Hạ/Dương mỗi người đối chiếu 5 mục P1 và thống nhất, chưa có chấm độ đúng. Bản P4 trên repo ghi Hùng tự xác nhận 10/10 phụ trách và 10/10 phản biện; giữ riêng nguồn này, chưa suy ra phạm vi 10 mục phản biện trong khi Hải từng báo 5 mục P2. Đã nhập đúng bản nhóm Dương gửi; chỉ thêm 5 lượt P1 kiểm P2, không tự gộp nhánh khác. Hải đã cung cấp quan sát trực tiếp và hoàn thành 5 lượt phản biện P2; 2 mục còn chưa chắc về nguyên nhân, không coi đã kiểm là đã đồng ý kết luận. Đã đối chiếu nhất quán số 40/40 mục, 262 dòng GT và 330 cặp khớp; đây không phải kiểm trực tiếp thay thành viên. **Chưa đủ chứng cứ để quy phần chênh lệch recall**: mẫu ưu tiên cấu trúc, không nhân tỉ lệ trên với 245 TP mất. Chi tiết phương pháp/giới hạn: [phân tích số T4/T5](numeric_review.md).

## Căn cứ sửa nhãn

Sau rà bảng số, chọn giữ nguyên nhãn: `fixes.csv` có 0 thao tác; 2 ứng viên xóa nhãn chồng ngắn chỉ nằm trong hồ sơ nội bộ, chưa áp dụng/nộp. Checker xác nhận 2/2 ứng viên đúng thứ tự, nhưng chưa chứng minh vật/class/ID nào phải giữ. Hải đã quan sát hai nhãn cùng một vật ở một ứng viên; phạm vi frame và class/ID giữ lại vẫn cần kiểm và phản biện. Phép kiểm số không thay quan sát LiDAR. Chưa chuyển ứng viên thành sửa đã xác nhận; mức cải thiện và điểm coach chưa đo.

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

Giới hạn: T2/T3 từ số tổng hợp; T4 đọc bảng chi tiết sau khi người dùng xác nhận coach cho phép, không xem ảnh LiDAR. Chưa kiểm ý nghĩa thống kê/nhiễu thành phần; mã tạm không phải nguyên nhân chuẩn. Phần phân tích số được lưu riêng với quan sát trực tiếp; đã ghi lại 10 quan sát thực tế của Hải theo yêu cầu, không ghi nhận thay phản biện hoặc trải nghiệm cá nhân. Trạng thái hiện tại: [tiến độ kiểm T4](review_progress.md). Điểm coach chưa có, không suy thành 0.
