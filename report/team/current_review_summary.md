# Tổng hợp bản nhóm hiện hành — NHOM47

Đối chiếu 16/12/2026 từ bản Dương bàn giao `ban_nhom_moi_nhat_0230.json`. Đây là trạng thái tệp đang giữ, chưa phải hồ sơ cuối, điểm coach hoặc xác nhận mọi nguyên nhân. Bản nguồn và biên nhận SHA-256 chỉ lưu nội bộ. Không thay đổi mã, evidence hay cờ của bản bàn giao.

## Mã nguyên nhân tạm trong mẫu cố định

| Mã tạm | Số episode | Mẫu số | Tỉ lệ trong mẫu |
| --- | --- | --- | --- |
| MDL | 18 | 40 | 45,0% |
| LBL | 8 | 40 | 20,0% |
| SNS | 12 | 40 | 30,0% |
| PRC | 2 | 40 | 5,0% |

Đây là mã tạm của cả 40 mục, gồm cả mục chưa xác nhận. Mẫu ưu tiên lỗi cấu trúc; tỷ lệ này không ước lượng phần suy giảm recall do từng nguyên nhân. Bản phân tích số ban đầu 18/7/13/2 được giữ làm lịch sử trong [numeric_review.md](numeric_review.md); báo cáo và slide hiện hành dùng bảng 18/8/12/2 trên.

## Cờ theo phần chủ mục

| Vai chủ mục | Đã tích phụ trách | Được giao | Có cờ phản biện | Số mục của vai |
| --- | --- | --- | --- | --- |
| P1 | 9 | 10 | 9 | 10 |
| P2 | 10 | 10 | 5 | 10 |
| P3 | 10 | 10 | 10 | 10 |
| P4 | 0 | 10 | 0 | 10 |

Tổng: **29/40 cờ phụ trách, 24/40 cờ phản biện**. Cột phản biện đếm cờ trên mục thuộc vai, không phải số lượt người đó thực hiện. JSON không ghi danh tính người phản biện; không suy các cờ thành bốn người đã đủ yêu cầu ≥5 mục/người.

P1 giữ đủ 10 quan sát do Hải cung cấp, 1 mục chưa chắc vẫn chưa tích. Hải đã trực tiếp kiểm 5 mục P2; 2 nhận xét chưa chắc được giữ trong ghi chú nội bộ. Hạ/Dương mỗi người kiểm 5 mục P1 theo xác nhận của Hải; không tự gán lại ID khi chưa có biên bản phạm vi. Bàn giao P2 mới xác nhận P4 chưa có quan sát được chấp nhận, bản tích hàng loạt trước bị loại. Phần kỹ thuật P4 đã kiểm xong, chưa thay lượt xem của Hùng và phản biện của Hạ.

## Phương án T5 hiện tại

Giữ `fixes.csv` ở **0 thao tác**, không áp dụng 2 ứng viên chưa được duyệt. Chưa đủ căn cứ chọn vật/class/ID cần giữ và toàn bộ phạm vi frame; đúng cú pháp không chứng minh sửa đúng. Nhãn nguồn giữ nguyên; chưa có điểm chất lượng từ coach. Đây là lựa chọn giữ nguyên khi bằng chứng chưa đủ, không phải kết luận nhãn sạch.

Cần quan sát trực tiếp 10 mục P4 và ít nhất 5 phản biện P4 theo bàn giao P2; phần kiểm số/soạn thảo đã hoàn tất. Giữ nhận xét chưa chắc và phạm vi người kiểm thực tế. Mã tạm có số đo, giả thuyết còn lại và phép đo phân biệt là cách ghi hợp lệ khi chưa đủ chứng cứ; không cần ép chắc chắn hoặc tự tích cho đủ tiến độ. Xem [điều kiện chốt](finalization_audit.md).
