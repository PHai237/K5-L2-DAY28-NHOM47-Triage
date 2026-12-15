# Báo cáo cá nhân · Day 28

- MSSV: 2A202603332
- Họ và tên: Phạm Văn Dương
- Mã nhóm và vai trò: NHOM47 · P2 · Trưởng phân loại

## Phần việc được phân công

Em phụ trách điều phối phân loại và tổng hợp kết quả T4:

- Giữ nguyên mẫu 40 NHOM47; hướng dẫn cả nhóm đối chiếu MDL, LBL, SNS và PRC bằng số đo của từng mục, ghi phép đo phân biệt khi chưa rõ nguyên nhân.
- Kiểm bằng chứng có số, hợp nhất phần phân loại của bốn người, rà mục thiếu/trùng/xung đột và phối hợp chạy checker offline trước khi bàn giao thống kê cho Hùng.
- Phân loại 10 mục ở vị trí 2, 6, 10, 14, 18, 22, 26, 30, 34, 38 trong mẫu đã có; phản biện ít nhất 5 mục của Hạ.
- Ghi các vấn đề cần kiểm thủ công, phối hợp xây dựng yêu cầu tính năng hỗ trợ triage và tự hoàn thiện phần kiểm chứng trong báo cáo cá nhân.

## Việc đã thực hiện

- Phân tích số của 40/40 episode và bản mã tạm MDL/LBL/SNS/PRC=18/7/13/2 được AI hỗ trợ; đây chưa phải nhãn nguyên nhân đã được con người xác nhận. Checker 40/40 xác nhận định dạng, tính đủ mẫu và evidence số, không chứng minh mã đúng.
- Theo xác nhận của Hải, em và Hạ đã cùng thảo luận/đối chiếu các mục P1 trên lớp, thống nhất với các quan sát của Hải. Hải đính chính ngày 16/12/2026 là mỗi người 5 mục; danh sách mục cụ thể chưa được ghi, em cần tự xác nhận lại. Các lượt này không thay cho phần phụ trách P2.
- Em tự xem 10 mục phụ trách P2 trên trình xem của nhóm, ghi điều thấy vào evidence và tự tích xác nhận; sau khi xem, em đổi mục vị trí 26 từ SNS sang LBL. Phần này đã được hợp nhất vào bản nhóm nội bộ.
- Em phản biện 10/10 mục của Hạ (P3), đồng ý cả 10 mã và tự tích ô phản biện.
- Em hợp nhất bản nhóm (cập nhật 16/12/2026, khoảng 02:30): 29/40 mục đã được chủ mục xác nhận (P1 9/10 vì Hải mở lại 1 mục chưa chắc; P2 10/10; P3 10/10; P4 0/10 trong bản nhóm, đang chờ Hùng ghi quan sát), 24 mục đã có phản biện (9 mục của Hải do Hùng, 5 mục của em do Hải, 10 mục của Hạ do em); mã tạm 18/8/12/2. Hải còn 2 mục P2 ghi chưa chắc; em đã soạn phản hồi. Mỗi bản gộp chỉ lấy phần của đúng người làm; bản nháp tích hàng loạt nhưng evidence vẫn ghi chưa xem LiDAR thì không gộp.
- **Phần AI hỗ trợ:** Codex hỗ trợ đối chiếu số liệu, tạo mã/evidence tạm và chạy checker. Claude Code hỗ trợ đo thêm bằng API chính thức, soạn evidence từ lời em kể, tạo phiếu quan sát/phản biện và gộp các bản nháp. AI không xem ảnh LiDAR/BEV và không xác nhận thay thành viên.

## Kiểm chứng và điều đã học

Kết quả trong hồ sơ số để em đối chiếu: mẫu có 18 episode loại `id` tương ứng 22 lượt episode-frame, trong khi 5 episode loại `size` tương ứng 34 lượt episode-frame. Do đó, thứ tự phổ biến thay đổi tùy đơn vị đếm; lượt episode-frame cũng không phải số frame duy nhất vì các episode có thể chồng lấp. Các mã nguyên nhân 18/7/13/2 vẫn là giả thuyết tạm, không phải kết luận về nguyên nhân của toàn bộ mức giảm recall.

Cách kiểm: đối chiếu số episode và số lượt episode-frame trong `numeric_review.md`, rồi phân biệt kiểm định schema của checker với việc xác nhận nguyên nhân bằng chứng trực tiếp. PASS của checker chỉ xác nhận cấu trúc/evidence theo quy tắc, không xác nhận mã đúng.

**Điều em rút ra:** Không nên kết luận nguyên nhân chỉ từ tên loại episode hoặc từ checker PASS. Khi nhiều giả thuyết cùng phù hợp, cần nêu số đo hiện có và phép kiểm phân biệt tiếp theo; nếu chưa có quan sát trực tiếp thì giữ mã ở trạng thái tạm.

