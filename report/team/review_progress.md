# Tiến độ T4 và bàn giao P1 — NHOM47

Cập nhật 16/12/2026 theo đính chính mới nhất của Hải: **Hạ và Dương mỗi người phản biện 5 mục P1, không phải 10.** Hai bạn thống nhất với nhận xét, không có ý kiến bổ sung. Chưa nhận danh sách 5 ID của từng người; chưa biết hai tập trùng nhau hay khác nhau, nên chưa khẳng định cả 10 mục đã có kiểm chéo. Thông tin cũ ghi mỗi người 10 mục đã được rút lại.

| Vai | Phần phụ trách đã lưu/được báo | Phản biện thực tế được báo |
| --- | --- | --- |
| P1 · Phạm Hải | 10/10 ở bản Hải | Chưa nhận xác nhận Hải kiểm ít nhất 5 mục của người khác |
| P2 · Phạm Văn Dương | Được báo bản riêng P2 10/10, đang ở chỗ Hạ; chưa nhập vào bản Hải | 5 mục P1, đủ số lượng tối thiểu; chờ ánh xạ ID |
| P3 · Nguyễn Nhật Hạ | Chưa nhận bản riêng tại máy Hải; đang giữ bản của Dương theo thông tin chuyển lại | 5 mục P1, đủ số lượng tối thiểu; chờ ánh xạ ID |
| P4 · Lê Trần Phi Hùng | Báo cáo P4 trên repo ghi tự xác nhận 10/10 phụ trách và 10/10 phản biện; bản T4 riêng chưa hợp nhất | Chưa chốt: Hải từng báo 5 mục P2, bản P4 trên repo cũng ghi Hùng tự xác nhận 10/10; cần Hùng/Dương đối chiếu số lượng và chủ mục |

Các số trong bảng phân biệt trạng thái đã đọc tại máy Hải với thông tin thành viên chuyển lại. Không xem bản riêng của người khác trong lượt này, không ghi thành đã hợp nhất. 5 mục/người là 10 lượt người–mục P1 được xác nhận về số lượng; số episode duy nhất được kiểm chéo chưa xác định, có thể từ 5 đến 10. Không gán tùy ý các lượt này vào ID cụ thể.

## Bản Hải để bàn giao

Đã chuẩn bị `local/draft_Hai.json`, là bản sao byte của `local/review_draft_INTERNAL.json` sau đính chính. Tệp giữ đủ 40 dòng, riêng P1 có 10/10 xác nhận phụ trách. Chỉ lấy phần P1 làm nguồn cập nhật khi hợp nhất; 30 dòng khác là nội dung cũ trong bản Hải, không dùng đè lên bản riêng của Dương/Hạ/Hùng. Có SHA-256 và hướng dẫn trong `local/draft_Hai_HANDOFF_INTERNAL.json`, `local/draft_Hai_README_INTERNAL.md`.

Đã bỏ 10 cờ phản biện từng mục bị gán quá từ thông tin cũ. Không bỏ 10 xác nhận phụ trách P1, không sửa mã nguyên nhân/evidence. Hai lượt 5 mục được giữ trong biên bản nội bộ `local/ai_review/P1_inclass_peer_confirmation_INTERNAL.json`; Dương đối chiếu danh sách ID khi hợp nhất rồi mới đặt cờ đúng mục. Chưa gửi qua kênh nội bộ bằng công cụ; tệp đã sẵn sàng để Hải chuyển cho Dương.

**Dương giữ việc hợp nhất theo chủ mục và trả lại một bản nhóm duy nhất. Trong lúc chờ, không nhập bản khác vào bàn kiểm Hải.** Các ZIP nháp trước đây là lịch sử, đã cũ về số lượng/người kiểm; không dùng thay tệp bàn giao mới. Không chạy `prepare --draft` để mở lại vì đặt lại xác nhận.

## Phần kỹ thuật giữ nguyên

- Đã lưu 10 quan sát thực tế P1 do Hải cung cấp; các mã nguyên nhân vẫn tạm. AI không xem LiDAR.
- Đối chiếu số 40/40 episode: 262 dòng GT và 330 cặp khớp phù hợp hồ sơ; 25 tệp số nguồn và mẫu cố định giữ nguyên. Đây là kiểm nhất quán số, không thay phản biện con người.
- Không chạy lại T2/T3 hoặc tạo lại mẫu, không sửa nhãn nguồn. 40 mã tạm của bản Hải vẫn MDL=18, LBL=7, SNS=13, PRC=2; chưa phải thống kê của bản nhóm sau hợp nhất.
- Fixes vẫn 0 thao tác; hai ứng viên nội bộ chưa duyệt, chưa có điểm coach. Quan sát về hai nhãn cùng vật chưa xác định đủ phạm vi frame và class/ID cần giữ.

Còn chờ Dương hợp nhất các bản và đối chiếu người kiểm/ID, xác nhận phần phản biện của Hải, căn cứ sửa T5 và các bước trình bày/cá nhân/coach/LMS. Tiếp tục Hold v2; chưa tạo tag nộp. Mọi tệp chi tiết giữ nội bộ, không push.
