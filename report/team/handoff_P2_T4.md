# Bàn giao T4 của P2 (Dương) — NHOM47

Cập nhật 16/12/2026, khoảng 18:40 (thay bản 13:10); bổ sung lúc 18:34 sau khi sửa vị trí 24. Tệp công khai: chỉ số tổng hợp và vị trí trong mẫu, không có ID episode/track. Bản nhóm chi tiết và `triage.json` chỉ gửi qua kênh nội bộ, không đưa lên Git.

## Trạng thái

| Vai | Chủ mục đã xác nhận | Mục của vai đã được phản biện | Người phản biện |
| --- | --- | --- | --- |
| P1 · Hải | 10/10 (vị trí 21 Hải chốt MDL lúc 17:29) | 9 | Hùng |
| P2 · Dương | 10/10 | 5 (Hải ghi vị trí 6, 18 chưa chắc) | Hải |
| P3 · Hạ | 10/10 | 10 | Dương |
| P4 · Hùng | 10/10 | 5 (vị trí 4, 8, 12, 20, 28) | Hạ |

Mã MDL/LBL/SNS/PRC = 18/8/12/2 (bản phân tích ban đầu 18/7/13/2; khác do vị trí 26 đổi SNS sang LBL sau khi Dương tự xem).

## Xuất triage.json (18:24)

- Dương nhập bản nhóm cuối vào bàn kiểm và bấm "Xuất triage.json sau kiểm chứng". Bản xuất khớp bản nhóm 40/40 mã, đúng thứ tự mẫu; trang xuất chỉ cắt khoảng trắng cuối câu.
- Checker `offline_day28.py check --only triage`: exit 0; 40/40 hợp lệ; lỗi {}, cảnh báo {}. `sample40.json` giữ nguyên byte.
- Checker chỉ kiểm định dạng, không xác nhận mã hoặc nội dung evidence đúng.

## Lỗi vị trí 24: đã sửa và xuất lại (18:34)

- Sau lần xuất 18:24, Hải phát hiện evidence vị trí 24 (P4) mô tả lỗi kích thước ở frame 0 (số liệu của một mục khác), trong khi mục này là lỗi đổi ID quanh frame 16. Dương bỏ sót khi gộp vì mã cùng là MDL và checker không bắt được.
- Hùng tự xem lại frame 14–18 tại máy Dương: hai xe đứng gần nhau nhưng tách rời, trong hộp mỗi xe có cụm điểm, hộp dự đoán không nhảy chỗ hay đổi xe, không có vật che. AI soạn lại evidence từ lời Hùng; Hùng nhập, đọc lại và tự tích chủ mục. Mã giữ MDL.
- Xuất lại `triage.json`: so với bản 18:24 chỉ vị trí 24 đổi evidence. Checker chạy lại: exit 0; 40/40 hợp lệ; MDL/LBL/SNS/PRC = 18/8/12/2; lỗi {}, cảnh báo {}. `sample40.json` giữ nguyên byte.
- Kiểm bổ sung: với mọi evidence có nêu sequence hoặc track, tên đó khớp đúng mục (0 lệch). Vị trí 24 vẫn chưa có cờ phản biện; P4 giữ 5 mục được phản biện.

## Cách đã hợp nhất

- Mỗi mục lấy mã, evidence và xác nhận từ bản của chính chủ mục; cờ phản biện lấy từ bản của đúng người phản biện.
- Khi chủ mục sửa evidence, cờ phản biện cũ trên mục đó bị bỏ (đúng quy tắc bàn kiểm).
- Không gộp xác nhận khi evidence của chính mục đó nói chưa xem, khi người không phải chủ mục tích ô chủ mục, hoặc khi đoạn quan sát bị dán vào nhầm mục (đã xảy ra một lần ở vị trí 36/40 và đã chuyển lại đúng chỗ).

## Bài học khi gộp

Ngoài mã và cờ, cần đối chiếu evidence với loại episode, sequence và khung frame của chính mục đó. Đã có 5 lần bản nháp dựng trên tệp cũ và 2 lần đoạn quan sát nằm sai mục. AI hỗ trợ đo số, soạn câu từ lời thành viên và gộp tệp; AI không xem LiDAR và không xác nhận thay ai.
