# Bàn giao T4 của P2 (Dương) — NHOM47

Cập nhật 16/12/2026, khoảng 02:30. Tệp công khai: chỉ số tổng hợp và vị trí trong mẫu, không có ID episode/track. Bản nhóm chi tiết (`ban_nhom_moi_nhat.json`) chỉ gửi qua kênh nội bộ, không đưa lên Git.

## Trạng thái bản nhóm nội bộ

| Vai | Chủ mục đã xác nhận | Mục của vai đã được phản biện | Người phản biện |
| --- | --- | --- | --- |
| P1 · Hải | 9/10 (vị trí 21 mở lại, chưa chắc) | 9 | Hùng |
| P2 · Dương | 10/10 | 5 (2 mục Hải ghi chưa chắc: vị trí 6, 18) | Hải |
| P3 · Hạ | 10/10 | 10 | Dương |
| P4 · Hùng | 0/10 | 0 | chờ Hạ |

Mã tạm MDL/LBL/SNS/PRC = 18/8/12/2 (bản phân tích ban đầu 18/7/13/2; khác biệt do Dương đổi vị trí 26 sang LBL sau khi tự xem). Đây chưa phải số cuối.

## Cách đã hợp nhất

- Mỗi mục lấy mã, evidence và xác nhận từ bản của chính chủ mục; cờ phản biện lấy từ bản của đúng người phản biện.
- Khi chủ mục sửa evidence, cờ phản biện cũ trên mục đó bị bỏ (đúng quy tắc bàn kiểm); người phản biện xem lại evidence mới rồi tích lại.
- Không gộp: bản nháp có 10 mục P4 được tích trong 2 phút nhưng evidence vẫn ghi "chưa xem ảnh LiDAR"; dấu chủ mục vị trí 21 do người không phải chủ mục tích.

## Việc còn lại

1. **Hùng:** tự xem 10 mục P4 (vị trí 4, 8, …, 40), ghi phiếu quan sát và gửi Dương; Dương soạn evidence theo lời Hùng, Hùng tự tích. Không tích ô chủ mục của người khác.
2. **Hạ:** phản biện ít nhất 5 mục P4 sau bước 1.
3. **Hải:** quyết định vị trí 21; đọc phản hồi của Dương về vị trí 6 và 18.
4. **Dương:** gộp các bản trên; khi đủ 40/40 chủ mục và mỗi vai phản biện ≥5 thì xuất `triage.json` từ bàn kiểm, chạy checker, giữ `sample40.json` nguyên byte, gửi số cuối cho Hùng cập nhật báo cáo/slide.

Mọi bản nháp gửi về Dương phải dựng trên bản nhóm mới nhất do Dương gửi; bản dựng trên tệp cũ sẽ làm mất dấu của người khác. AI hỗ trợ đo số, soạn câu từ lời thành viên và gộp tệp; AI không xem LiDAR và không xác nhận thay ai.
