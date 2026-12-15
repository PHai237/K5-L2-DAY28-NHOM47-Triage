# Quyết định — Nhóm NHOM47

Release = đủ tốt để dùng tiếp; Hold = chưa đủ bằng chứng, nêu phép đo cần làm; Rework = lỗi đã xác nhận, nêu phần phải làm lại và ai làm.

| Đối tượng (bản mô hình / sequence) | Quyết định | Lý do (kèm số liệu) | Điều kiện / việc cần làm |
| --- | --- | --- | --- |
| Mô hình v2 | Hold, đề nghị kỹ thuật chờ nhóm chốt | Recall 5683/6816 → 5438/6816 (−3,5945 đpt); IDSW 49 → 94; weighted 7231/8658 → 6762/8658 (−5,4170 đpt) | P1/P2 kiểm đủ mẫu cố định và giả thuyết cạnh tranh; nhóm/coach chốt tiêu chí chấp nhận trước khi thay quyết định |
| Bộ nhãn 5 sequence, ưu tiên class 5 | Hold việc sửa hàng loạt | Class 5 mất ròng 210 TP trên 522 GT, nhưng chưa có bằng chứng trực tiếp cho lỗi nhãn | P3 đối chiếu LiDAR/ảnh offline từng thao tác, phản biện và kiểm thứ tự ≤30 thao tác; không sửa cho khớp v2 |
| Kết luận “nhãn gây suy giảm” | Hold | Chưa có mẫu số phân loại nguyên nhân T4 được xác nhận; mẫu 40 ưu tiên loại lỗi | P2 bổ sung thống kê đã kiểm; nếu quy phần suy giảm cần cùng GT/frame, phương pháp chọn mẫu và giả định |
| Push bản tiến độ / tag nộp fixes-d28, nop-d28 | Đã cho phép push mã và số tổng hợp; chưa tạo tag nộp | Người dùng đồng ý ngày 15/12/2026; repo công khai, tài khoản có quyền Admin; T4/T5 và đóng góp cá nhân chưa có bằng chứng hoàn tất | Chỉ push danh sách tệp mã/tổng hợp đã kiểm; giữ bản xuất episode/track ở máy nhóm, chốt nơi nộp nội bộ với coach; tag nộp chờ đủ hồ sơ |

Đây là đề xuất dựa trên số tổng hợp, chưa phải quyết định đã được cả nhóm/coach ký. Không xem v1 là đã được phê duyệt Release chỉ vì tốt hơn v2. Chưa đặt ngưỡng chất lượng tùy ý hoặc tuyên bố Rework cho một nguyên nhân chưa xác nhận.

Điều kiện còn thiếu: 40/40 triage có bằng chứng số và phép đo phân biệt khi mã tạm; phản biện ≥5 episode/người; căn cứ LiDAR cho mọi sửa; kiểm offline không lỗi; điểm chất lượng nhãn do coach; đóng góp cá nhân và hồ sơ cuối được người thực hiện xác nhận; phương án nộp chi tiết được coach duyệt. Không coi đồng ý push hoặc checker PASS là xác nhận các hoạt động kiểm chứng đã diễn ra.
