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

P1 giữ đủ 10 quan sát do Hải cung cấp, 1 mục chưa chắc trong bản nguồn vẫn chưa tích. Hải đã trực tiếp kiểm 5 mục P2; Dương bàn giao 10 phản biện P3 và 9 mục P1 do Hùng; Hạ/Dương mỗi người thảo luận 5 mục P1 theo xác nhận của Hải, chưa ánh xạ lại ID. Các cờ là trạng thái bản 0230, không tự coi là xác nhận bản evidence được bổ sung sau đó.

## Kiểm hình ảnh bổ sung theo ủy quyền

| Lượt kiểm bổ sung | Số mục | Mẫu số |
| --- | --- | --- |
| BEV được ủy quyền | 14 | 40 |
| P4 trong lượt BEV | 10 | 10 |

Đã xem đủ 10 mục P4 và4 mục còn vướng, soạn bản triage hiện hành 40 mục; cờ con người không tăng. Không ghi lượt này thành Hùng đã xem hoặc Hạ đã phản biện. Độ chắc:2 cao,5 vừa,7 thấp; mã vẫn tạm với giả thuyết còn lại/phép kiểm phân biệt. [Kết quả và giới hạn phạm vi BEV](authorized_visual_review.md).

## Phương án T5 hiện tại

Giữ `fixes.csv` ở **0 thao tác**, không áp dụng 2 ứng viên chưa được duyệt. Chưa đủ căn cứ chọn vật/class/ID cần giữ và toàn bộ phạm vi frame; đúng cú pháp không chứng minh sửa đúng. Nhãn nguồn giữ nguyên; chưa có điểm chất lượng từ coach. Đây là lựa chọn giữ nguyên khi bằng chứng chưa đủ, không phải kết luận nhãn sạch.

Phần quan sát bổ sung và bản soạn T4 đã hoàn tất theo phạm vi được ủy quyền; không tiếp tục ghi chỉ thiếu lượt xem P4. Ghi nhận cá nhân/phản biện thực tế và nơi nộp vẫn cần đúng người, không tự tạo đóng góp hoặc điểm coach. Xem [điều kiện chốt](finalization_audit.md).
