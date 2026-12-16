# Bàn giao T4 của P2 (Dương) — NHOM47

Cập nhật 16/12/2026, khoảng 13:10 (thay bản 02:30). Tệp công khai: chỉ số tổng hợp và vị trí trong mẫu, không có ID episode/track. Bản nhóm chi tiết (`ban_nhom_moi_nhat.json`) chỉ gửi qua kênh nội bộ, không đưa lên Git.

## Trạng thái bản nhóm nội bộ

| Vai | Chủ mục đã xác nhận | Mục của vai đã được phản biện | Người phản biện |
| --- | --- | --- | --- |
| P1 · Hải | 9/10 (vị trí 21 chưa chắc) | 9 | Hùng |
| P2 · Dương | 10/10 | 5 (Hải ghi vị trí 6, 18 chưa chắc) | Hải |
| P3 · Hạ | 10/10 | 10 | Dương |
| P4 · Hùng | 8/10 (vị trí 36, 40 chưa xác nhận) | 0 | chờ Hạ |

Tổng: **37/40 chủ mục đã xác nhận, 24/40 mục có cờ phản biện.** Mã tạm MDL/LBL/SNS/PRC = 18/8/12/2 (bản phân tích ban đầu 18/7/13/2; khác biệt do Dương đổi vị trí 26 sang LBL sau khi tự xem). Đây chưa phải số cuối.

## Thay đổi so với bản 02:30

- Gộp evidence mới của Hùng cho 10 mục P4 (bản nháp 13:08); mã P4 không đổi. Giữ xác nhận 8 mục: 4, 8, 12, 16, 20, 24, 28, 32.
- Không giữ xác nhận vị trí 36: evidence ghi còn cần kiểm tra trực tiếp các frame. Vị trí 40 Hùng chưa tích.
- Vị trí 16, 28, 32 có xác nhận nhưng evidence chủ yếu là số; đề nghị Hùng thêm một câu điều tự thấy.
- Bản nháp 13:08 dựng trên tệp cũ, thiếu 10 cờ phản biện; chỉ lấy phần P4, giữ cờ phản biện của bản nhóm.
- Phiếu phản biện của Hùng: vị trí 21 để "Chưa chắc", không tích; mục của Hải vẫn có 9 phản biện.

## Cách đã hợp nhất

- Mỗi mục lấy mã, evidence và xác nhận từ bản của chính chủ mục; cờ phản biện lấy từ bản của đúng người phản biện.
- Khi chủ mục sửa evidence, cờ phản biện cũ trên mục đó bị bỏ (đúng quy tắc bàn kiểm); người phản biện xem lại evidence mới rồi tích lại.
- Không gộp xác nhận khi evidence của chính mục đó nói chưa xem, hoặc khi người không phải chủ mục tích ô chủ mục.

## Việc còn lại

1. **Hùng:** tự xem vị trí 36 và 40, ghi một câu điều thấy rồi tích; bổ sung câu tự thấy cho 16, 28, 32.
2. **Hạ:** phản biện ít nhất 5 mục P4 (đã có evidence ở 8 mục).
3. **Hải:** quyết định vị trí 21 (đối chiếu support 32 điểm trong hộp với BEV phóng sát hộp); đọc phản hồi của Dương về vị trí 6 và 18.
4. **Dương:** gộp các bản trên; khi đủ 40/40 chủ mục và mỗi vai được phản biện ≥5 mục thì xuất `triage.json` từ bàn kiểm, chạy checker, giữ `sample40.json` nguyên byte, gửi số cuối cho Hùng cập nhật báo cáo/slide.

Mọi bản nháp gửi về Dương phải nhập từ bản nhóm mới nhất do Dương gửi; đã có 4 lần bản dựng trên tệp cũ làm mất dấu của người khác. AI hỗ trợ đo số, soạn câu từ lời thành viên và gộp tệp; AI không xem LiDAR và không xác nhận thay ai.
