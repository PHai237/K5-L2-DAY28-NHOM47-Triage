# Báo cáo cá nhân · Day 28

- MSSV: 2A202603325
- Họ và tên: Nguyễn Nhật Hạ
- Mã nhóm và vai trò: NHOM47 · P3 · Trưởng sửa nhãn kiêm Điều phối

## Phần việc được phân công

Em phụ trách kiểm tra sửa nhãn T5 và điều phối mốc nộp:

- Cùng người phụ trách từng mục đối chiếu LiDAR/ảnh trực tiếp, rà căn cứ của các đề xuất sửa; chỉ tổng hợp thao tác đã được kiểm, tối đa 30 thao tác.
- Kiểm tham số, thứ tự delete/merge/split và ID liên quan trong `fixes.csv` bằng checker offline và giao diện; giữ checklist hồ sơ, mốc nộp và phần cần coach xác nhận.
- Phân loại 10 mục ở vị trí 3, 7, 11, 15, 19, 23, 27, 31, 35, 39 trong mẫu NHOM47 đã có; phản biện ít nhất 5 mục của Hùng (P4).
- Bàn giao căn cứ sửa và tình trạng kiểm tra cho nhóm, phối hợp rà hồ sơ và tự hoàn thiện báo cáo cá nhân. Tag nộp `fixes-d28` và `nop-d28` chỉ tạo khi đủ điều kiện T4/T5 và được coach duyệt nơi nộp chi tiết.

## Việc đã thực hiện

- **Phân loại T4 (10/10 mục phụ trách P3):** Em đã dựng bàn kiểm offline (`offline_day28.py prepare`), nhập bản nhóm mới nhất từ Dương, rồi trực tiếp mở `error_triage.html` xem điểm LiDAR, hộp nhãn và hộp dự đoán cho đủ **10/10 mục phụ trách** (vị trí 3, 7, 11, 15, 19, 23, 27, 31, 35, 39). Em tự cập nhật quan sát trực tiếp vào bằng chứng, tự tích xác nhận 10/10 và bàn giao bản nháp cho Dương hợp nhất. Phân bố 10 mục P3 là **MDL/LBL/SNS/PRC = 4/1/3/2**; Dương (P2) đã phản biện và đồng ý **10/10** mục này trong bản nhóm cập nhật ngày 16/12/2026 (`report/team/handoff_P2_T4.md`).
- **Các điểm đã đối chiếu trực tiếp đáng chú ý:**
  - Vị trí 19: xác nhận trực quan hai hộp nhãn chồng khít nhau đúng 1 frame, còn hai frame liền kề chỉ có một hộp nhãn — thống nhất cùng nguồn lỗi `LBL` với vị trí 6 và 14 của Dương.
  - Vị trí 31: tách riêng diễn biến từng frame trong cùng episode — 2 frame đầu trống điểm hoàn toàn (`SNS`), còn frame cuối có điểm LiDAR quay lại trong hộp nhãn nhưng không có hộp dự đoán khớp (thành phần `MDL` phục hồi chậm/lệch vị trí).
  - Vị trí 35 và 39: cùng nghi `PRC` lệch 1 frame theo bảng số, nhưng quan sát trực tiếp cho thấy vị trí 35 có cụm điểm nằm gọn trong hộp dự đoán còn hộp nhãn lệch nhịp rõ, trong khi vị trí 39 ở xa (~51 m) không thấy rõ điểm hay hộp nhãn lệch nhịp trên BEV nên giữ mã `PRC` tạm kèm phép đo phân biệt.
- **Phản biện chéo T4:** Lượt phản biện chính thức ≥5 mục của Hùng (P4) hiện đang chờ Hùng hoàn tất quan sát trực tiếp 10 mục P4 và Dương gửi bản nhóm mới. *(Ngoài ra, Hải có ghi nhận lượt cùng thảo luận/đối chiếu 5 mục P1 trước đó trong `report/team/review_progress.md`, nhưng phần này không thay thế vòng phản biện ≥5 mục P4).*
- **Sửa nhãn T5 và mốc nộp:** Phần kỹ thuật trước đó do Codex hỗ trợ đã rà số liệu nhãn, lập 2 ứng viên xóa nhãn chồng trong `local/` và kiểm thứ tự 2/2 đạt. Hiện `ket-qua/fixes.csv` vẫn giữ **0 thao tác** và nhãn nguồn giữ nguyên; chờ nhóm chốt căn cứ chọn track/class giữ lại sau khi hoàn tất vòng T4. Chưa tạo tag `fixes-d28`/`nop-d28` và chưa có điểm coach.
- **Phần AI hỗ trợ:** Codex hỗ trợ phân tích bảng số ban đầu, lập 2 ứng viên T5 và chạy checker. AI trong phiên cá nhân hỗ trợ giải thích thông số bảng số, tạo phiếu hướng dẫn nội bộ trong `local/roles/P3/` và biên tập câu chữ bằng chứng từ đúng quan sát trực tiếp em báo lại. AI không xem ảnh LiDAR/BEV và không tích xác nhận thay thành viên.

## Kiểm chứng và điều đã học

- **Kết quả đã tự kiểm và cách kiểm:** Em đối chiếu song song bảng số trong `local/day28_review.html` với hình BEV trên `error_triage.html` (kéo thanh frame trước/trong/sau từng episode, phóng to `±15 m` và bật/tắt lớp nhãn–dự đoán) cho đủ 10/10 mục P3. Kết quả cho thấy:
  1. Ở hai mục xa (~51–60 m, vị trí 19 và 39), bảng support vẫn ghi hàng chục điểm nhưng trình xem BEV không hiển thị rõ chấm trắng trong hộp; vì vậy không thể chỉ nhìn trống điểm trên BEV mà kết luận vội `SNS` hay xóa nhãn `LBL`.
  2. Trong cùng một episode nhiều frame (vị trí 31), nguyên nhân có thể đổi giữa các frame (`SNS` mất điểm ở 2 frame đầu, sang frame cuối có điểm lại nhưng dự đoán lệch `MDL`), nên cần kiểm từng frame trước/trong/sau thay vì gộp chung.
  3. Đối với T5, kết quả `PASS` của checker `offline_day28.py check --only fixes` chỉ xác nhận đúng cú pháp và tính áp dụng theo thứ tự dòng; không chứng minh thao tác sửa là đúng.
- **Điều em rút ra:** Không gán nguyên nhân hàng loạt theo loại lỗi hay chỉ tin bảng số/checker; khi quan sát trực tiếp còn khác biệt với bảng số (như vật ở xa không thấy điểm trên BEV), cần ghi trung thực cả hai nguồn, giữ mã tạm và nêu phép đo phân biệt thay vì suy diễn. Với sửa nhãn, số điểm bằng 0 hoặc việc sửa giúp v2 khớp tốt hơn chưa bao giờ là đủ căn cứ để xóa hay chỉnh nhãn.
