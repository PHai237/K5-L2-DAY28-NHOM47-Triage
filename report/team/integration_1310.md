# Hợp nhất bàn giao T4 bản 1310 — NHOM47

Đã nhận nhánh `p2-duong-ban-giao-t4-1310` tại commit `5bae3d3` và tệp nội bộ `ban_nhom_moi_nhat_1310.json`. Giữ nguyên các cập nhật báo cáo cá nhân Hạ/Hùng đã có trên main; không ghi đè phần thành viên mới gửi.

## Trạng thái nguồn 1310

| Vai chủ mục | Đã tích phụ trách | Mục có cờ phản biện |
| --- | --- | --- |
| P1 | 9/10 | 9/10 |
| P2 | 10/10 | 5/10 |
| P3 | 10/10 | 10/10 |
| P4 | 8/10 | 0/10 |
| Tổng | 37/40 | 24/40 |

Đủ 40 ID đúng mẫu; mã tạm MDL/LBL/SNS/PRC=18/8/12/2, evidence có số. Giữ đủ 5 cờ Hải kiểm P2; mục 21/36/40 chưa tích. Đây là trạng thái cờ của nguồn, không phải khẳng định 37 evidence đều đúng nội dung.

## Cảnh báo phát hiện khi nhập

**Mục 24 có evidence sai sự kiện:** nội dung đang mô tả lỗi kích thước của mục khác, trong khi mục 24 là lỗi đổi ID. Cờ chủ mục của nguồn đang bật; đã giữ nguyên để đối chiếu, không tự sửa lời Hùng hoặc coi cảnh báo đã giải quyết. Đề nghị Hùng sửa đúng mục và tự kiểm lại; Hạ tránh dùng evidence này để phản biện trước khi sửa.

Các việc Dương giao vẫn giữ: Hùng kiểm 36/40 và bổ sung câu quan sát cho 16/28/32; Hạ phản biện≥5 mục P4; Hải chốt cách ghi nhận 21 và đọc phản hồi P2. Mã tạm/chưa chắc có số đo, giả thuyết khác và phép kiểm phân biệt là hợp lệ, không ép kết luận chắc chắn.

## Cách giữ các bản

Master và các bàn kiểm tại máy đã nhập nguyên trạng 1310, không đặt lại cờ. Bản 0230 và các bàn kiểm trước được sao lưu. Nhận xét Hải về 5 mục P2 và mọi kết quả kiểm BEV được ủy quyền giữ riêng, không lấy bản cũ đè nguồn 1310.

`ket-qua/triage.json` tại máy hiện là bản phân tích có kiểm BEV bổ sung, không phải export cuối được chủ mục/phản biện xác nhận từ 1310. Không thay bằng evidence sai mục 24. Khi bản nhóm được xử lý xong, xuất bản cuối từ nguồn 1310 đã cập nhật, kiểm schema/mẫu và đối chiếu nguồn của từng nhận xét.

Phạm vi BEV khoảng 50 m đã được đo trong [kiểm bổ sung](authorized_visual_review.md). Hộp xa nằm ngoài miền điểm không trở nên có điểm chỉ bằng phóng sát; phân biệt điểm hiển thị và support. Dòng về phạm vi công cụ trong bàn giao P2 được giữ theo nguyên bản; lượt kiểm bổ sung của phiên điều phối có ủy quyền riêng và không ghi thành Hùng/Hạ thực hiện.

Tệp chi tiết/biên nhận ở local, không push lên repo công khai. Fixes vẫn 0 thao tác; không tạo tag hoặc coi việc gộp nhánh là đã nộp LMS.
