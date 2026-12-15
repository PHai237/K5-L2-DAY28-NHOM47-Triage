# Thành viên và phân công · Day 28

- Tên nhóm: NHOM47.
- Mã nhóm dùng cho evalkit và giao diện: `NHOM47` (giữ nguyên).
- Trưởng nhóm: Phạm Hải. Repo: `PHai237/K5-L2-DAY28-NHOM47-Triage`.
- Họ tên, MSSV và thứ tự lấy từ TEAM.md Day 26, đối chiếu TEAM.md Day 27 theo yêu cầu người dùng. Vai dưới đây là phân công Day 28, chưa xác nhận đóng góp đã thực hiện.

| Họ và tên | MSSV | Vai trò | Phần việc |
| --- | --- | --- | --- |
| Phạm Hải | 2A202604047 | P1 · Trưởng đánh giá | Kiểm T2/T3, weighted recall và số liệu bonus; phân loại 10 mục, phản biện ≥5 mục của Dương |
| Phạm Văn Dương | 2A202603332 | P2 · Trưởng phân loại | Điều phối T4, kiểm bằng chứng và hợp nhất triage; phân loại 10 mục; đã phản biện 10 mục của Hải theo xác nhận của Hải |
| Nguyễn Nhật Hạ | 2A202603325 | P3 · Trưởng sửa nhãn kiêm Điều phối | Kiểm căn cứ T5, thứ tự fixes và checklist nộp; phân loại 10 mục; đã phản biện 10 mục của Hải theo xác nhận của Hải |
| Lê Trần Phi Hùng | 2A202603353 | P4 · Trưởng báo cáo | Tổng hợp báo cáo, quyết định, slide và đối chiếu rubric; phân loại 10 mục; đã kiểm 5 mục của Dương, chờ Dương cập nhật chi tiết |

| Mã | Vai trò | Dẫn chặng | Việc chính |
| --- | --- | --- | --- |
| P1 | Trưởng đánh giá | T2–T3 (10–45′) | Chạy `evalkit`, giữ `metrics_repro.md` và `slices.md`; mọi số đều có tử số và mẫu số |
| P2 | Trưởng phân loại | T4 (45–90′) | Giữ `triage.json`; mỗi nguyên nhân gốc có bằng chứng bằng số |
| P3 | Trưởng sửa nhãn | T5 (90–110′) | Giữ `fixes.csv`; mỗi thao tác sửa có bằng chứng LiDAR ghi kèm |
| P4 | Trưởng báo cáo | T6 (110–135′) | Giữ `report/team/group_report.md`, `decision.md`, `present.pdf` |
| P5 | Điều phối | cả buổi | Giữ giờ, kiểm mốc nộp và tag, giữ quy tắc bảo mật dữ liệu |

Trưởng đánh giá dẫn cả T2 và T3. Nhóm 5 người có Điều phối riêng. Nhóm 4 người giao Trưởng sửa nhãn kiêm Điều phối. Ở T4, chia 40 episode cho cả nhóm và phản biện chéo ít nhất 5 episode của người khác mỗi người.

Điền tệp này trước phút 10. Dùng mã nhóm 2–24 ký tự gồm chữ in hoa không dấu, số, dấu - hoặc _. Giữ nguyên mã đến lúc nộp. Từng thành viên ghi phần đóng góp và điều đã học vào [mẫu báo cáo cá nhân](templates/individual_report.md).

## Điều phối và ghi nhận trung thực

Phân công cân đối: mỗi người có một đầu việc chính, 10/40 mục T4, ít nhất 5 mục phản biện của người khác và một báo cáo cá nhân. Cả nhóm cùng kiểm hồ sơ trước khi nộp. P2 hợp nhất hồ sơ nhưng không làm thay phần phân loại của ba người còn lại; P3 điều phối mốc nộp, P4 tổng hợp nội dung.

| Thành viên | Đầu ra chính cần kiểm và bàn giao | Vị trí 10 mục trong mẫu gốc | Phản biện chéo |
| --- | --- | --- | --- |
| Hải | `metrics_repro.md`, `slices.md`; đối soát tử/mẫu số, delta, độ nhạy, weighted và số đo kiểm thử bonus | 1, 5, 9, 13, 17, 21, 25, 29, 33, 37 | Ít nhất 5 mục của Dương |
| Dương | Phần T4: kiểm bốn giả thuyết, bằng chứng số/phép đo phân biệt; hợp nhất bản xuất và xử lý xung đột | 2, 6, 10, 14, 18, 22, 26, 30, 34, 38 | Đã kiểm 10 mục của Hải theo xác nhận của Hải |
| Hạ | Phần T5: kiểm căn cứ sửa, thứ tự/ID của ≤30 thao tác; phối hợp các chủ mục, theo dõi checklist và mốc nộp | 3, 7, 11, 15, 19, 23, 27, 31, 35, 39 | Đã kiểm 10 mục của Hải theo xác nhận của Hải |
| Hùng | `group_report.md`, `decision.md`, `present.pdf`; đối chiếu rubric, rà tính nhất quán và phần còn chờ xác nhận | 4, 8, 12, 16, 20, 24, 28, 32, 36, 40 | Đã kiểm 5 mục của Dương; chờ ID/chi tiết từ Dương |

Các vị trí trên chỉ là thứ tự trong mẫu NHOM47 hiện có, không tạo mẫu mới. Mỗi chủ mục tự cung cấp căn cứ cho đề xuất sửa từ phần mình kiểm; Hạ kiểm và tổng hợp, không mặc định phải tìm toàn bộ lỗi nhãn một mình. Ngày 15/12/2026, người dùng đồng ý phân công và cho phép commit/push mã cùng hồ sơ tổng hợp. Các tag nộp chờ đủ hồ sơ và điều kiện của coach.

Người dùng xác nhận đã setup, chạy 6 cấu hình T2, chạy T3 PASS và tạo mẫu 40 NHOM47. Không mặc định gán các thao tác đó cho người có vai tương ứng. Lượt đầu Codex chỉ dùng mã/số tổng hợp; lượt tiếp tục 15/12/2026, người dùng xác nhận coach cho đọc số chi tiết hộp/track/episode, vẫn không xem ảnh LiDAR. Codex đã phân tích số 40 mục, tạo mã tạm/bằng chứng và chạy checker/Track Health; không ghi các việc này thành kiểm LiDAR hoặc phản biện của bốn thành viên. Từng người đọc, tự đối chiếu và xác nhận phần đã trực tiếp làm trước nộp.

T4: chia theo vị trí trong mẫu gốc, vị trí 1/5/9… cho P1, 2/6/10… cho P2, 3/7/11… cho P3, 4/8/12… cho P4; mỗi người 10 mục. Vòng phản biện: P1 kiểm P2, P2 kiểm P3, P3 kiểm P4, P4 kiểm P1, ít nhất 5 mục/người. Đây là kế hoạch ban đầu. Theo Hải xác nhận, Hạ và Dương đã cùng đối chiếu cả 10 mục P1 trên lớp, thống nhất và không có ý kiến bổ sung; mỗi người đã đạt mức tối thiểu phản biện 5 mục của người khác. Lượt thực tế của Hạ được ghi nhận ngoài vòng dự kiến, không buộc lặp lại để khớp kế hoạch. Hải đã đính chính người kiểm P1 là Dương, không phải Hùng. Hùng kiểm 5 mục của Dương, chờ Dương cập nhật chi tiết; chưa xác định 5 ID cụ thể. Phần P1 phản biện mục của người khác chưa nhận xác nhận. Script offline chỉ đổi thứ tự xem theo mức cần kiểm, không thay mẫu hoặc chủ sở hữu.

Đã có `triage.json` nội bộ 40/40 mục, tất cả mã tạm; bàn kiểm được nạp sẵn để các vai rà lại, đã lưu 10 quan sát P1 và xác nhận Hạ/Dương cùng đối chiếu 10 mục đó. UI đã sửa Dương là người phản biện chính, biên bản bổ sung ghi đủ 10 lượt của Hạ và tổng số 5 lượt Hùng kiểm mục P2 (chưa có ID); chưa suy thành hoàn tất phần phụ trách P2/P3/P4. Xem [tiến độ hiện tại](report/team/review_progress.md). `fixes.csv` có 0 thao tác; 2 ứng viên chưa được xác nhận giữ riêng trong local/. Bốn báo cáo và bản nháp exit ticket đã được cập nhật phần AI hỗ trợ/lý thuyết, chưa nhận thay đóng góp hoặc trải nghiệm cá nhân.

Hướng dẫn và checklist: [DAY28_HANDOFF.md](DAY28_HANDOFF.md). Đã kiểm tài khoản có quyền Admin với repo công khai. Phương án nộp hồ sơ chi tiết/quyền coach, kết quả T4/T5, đóng góp cá nhân, trình bày và LMS vẫn cần xác nhận theo từng phần.
