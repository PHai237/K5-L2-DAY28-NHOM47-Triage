# Tổng hợp bản nhóm hiện hành — NHOM47

Đối chiếu 16/12/2026 từ bản Dương bàn giao `ban_nhom_moi_nhat_1310.json`. Đây là trạng thái tệp đang giữ, chưa phải hồ sơ cuối, điểm coach hoặc xác nhận mọi nguyên nhân. Bản nguồn và biên nhận SHA-256 chỉ lưu nội bộ. Không thay đổi mã, evidence hay cờ của bản bàn giao.

Bản nguồn: Dương1310.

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
| P4 | 8 | 10 | 0 | 10 |

Tổng: **37/40 cờ phụ trách, 24/40 cờ phản biện**. Cột phản biện đếm cờ trên mục thuộc vai, không phải số lượt người đó thực hiện. JSON không ghi danh tính người phản biện; không suy các cờ thành bốn người đã đủ yêu cầu ≥5 mục/người.

P1 giữ 9 cờ phụ trách, mục 21 chưa chắc. P2/P3 mỗi vai 10/10; P4 có 8 cờ trong nguồn, còn 36/40. Giữ đủ 5 lượt Hải kiểm P2; P1 có 9 cờ Hùng, P3 có 10 cờ Dương; phản biệnP 4 chờ Hạ theo bàn giao. Các lượt thảo luận ngoài vòng trước đó không được tự gán lại ID.

**Cảnh báo bổ sung:** evidence mục 24 mô tả nhầm lỗi kích thước của mục khác, dù cờ nguồn đang bật. Số 37 là tổng cờ nhận được, không phải 37 nội dung đã qua hậu kiểm. Cần chủ mục sửa và tự kiểm lại; cờ nguồn chưa bị tự đổi. [Chi tiết hợp nhất 1310](integration_1310.md).

## Kiểm hình ảnh bổ sung theo ủy quyền

| Lượt kiểm bổ sung | Số mục | Mẫu số |
| --- | --- | --- |
| BEV được ủy quyền | 14 | 40 |
| P4 trong lượt BEV | 10 | 10 |

Đã xem đủ 10 mục P4 và 4 mục còn vướng, soạn bản triage hiện hành 40 mục; cờ con người không tăng. Không ghi lượt này thành Hùng đã xem hoặc Hạ đã phản biện. Độ chắc:2 cao,5 vừa,7 thấp; mã vẫn tạm với giả thuyết còn lại/phép kiểm phân biệt. [Kết quả và giới hạn phạm vi BEV](authorized_visual_review.md).

## Phương án T5 hiện tại

Giữ `fixes.csv` ở **0 thao tác**, không áp dụng 2 ứng viên chưa được duyệt. Chưa đủ căn cứ chọn vật/class/ID cần giữ và toàn bộ phạm vi frame; đúng cú pháp không chứng minh sửa đúng. Nhãn nguồn giữ nguyên; chưa có điểm chất lượng từ coach. Đây là lựa chọn giữ nguyên khi bằng chứng chưa đủ, không phải kết luận nhãn sạch.

Phần quan sát bổ sung và bản soạn T4 đã hoàn tất theo phạm vi được ủy quyền; không tiếp tục ghi chỉ thiếu lượt xem P4. Ghi nhận cá nhân/phản biện thực tế và nơi nộp vẫn cần đúng người, không tự tạo đóng góp hoặc điểm coach. Xem [điều kiện chốt](finalization_audit.md).
