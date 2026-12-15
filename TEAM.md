# Thành viên và phân công · Day 28

- Tên nhóm: NHOM47.
- Mã nhóm dùng cho evalkit và giao diện: `NHOM47` (giữ nguyên).
- Trưởng nhóm: Phạm Hải. Repo: `PHai237/K5-L2-DAY28-NHOM47-Triage`.
- Họ tên, MSSV và thứ tự lấy từ TEAM.md Day 26, đối chiếu TEAM.md Day 27 theo yêu cầu người dùng. Vai dưới đây là phân công Day 28, chưa xác nhận đóng góp đã thực hiện.

| Họ và tên | MSSV | Vai trò | Phần việc |
| --- | --- | --- | --- |
| Phạm Hải | 2A202604047 | P1 · Trưởng đánh giá | Kiểm T2/T3, weighted recall và số liệu bonus; phân loại 10 mục, phản biện ≥5 mục của Dương |
| Phạm Văn Dương | 2A202603332 | P2 · Trưởng phân loại | Điều phối T4, kiểm bằng chứng và hợp nhất triage; phân loại 10 mục; đã phản biện 5 mục của Hải theo xác nhận của Hải |
| Nguyễn Nhật Hạ | 2A202603325 | P3 · Trưởng sửa nhãn kiêm Điều phối | Kiểm căn cứ T5, thứ tự fixes và checklist nộp; phân loại 10 mục; đã phản biện 5 mục của Hải theo xác nhận của Hải |
| Lê Trần Phi Hùng | 2A202603353 | P4 · Trưởng báo cáo | Tổng hợp báo cáo, quyết định, slide và đối chiếu rubric; phân loại 10 mục; kiểm chéo đang cần đối chiếu: Hải báo 5 mục P2, thông tin Hùng ghi 10/10 |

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
| Dương | Phần T4: kiểm bốn giả thuyết, bằng chứng số/phép đo phân biệt; hợp nhất bản xuất và xử lý xung đột | 2, 6, 10, 14, 18, 22, 26, 30, 34, 38 | Đã kiểm 5 mục của Hải theo xác nhận của Hải |
| Hạ | Phần T5: kiểm căn cứ sửa, thứ tự/ID của ≤30 thao tác; phối hợp các chủ mục, theo dõi checklist và mốc nộp | 3, 7, 11, 15, 19, 23, 27, 31, 35, 39 | Đã kiểm 5 mục của Hải theo xác nhận của Hải |
| Hùng | `group_report.md`, `decision.md`, `present.pdf`; đối chiếu rubric, rà tính nhất quán và phần còn chờ xác nhận | 4, 8, 12, 16, 20, 24, 28, 32, 36, 40 | Chờ đối chiếu số lượng/chủ mục: Hải báo 5 P2, thông tin Hùng ghi 10/10 |

Các vị trí trên chỉ là thứ tự trong mẫu NHOM47 hiện có, không tạo mẫu mới. Mỗi chủ mục tự cung cấp căn cứ cho đề xuất sửa từ phần mình kiểm; Hạ kiểm và tổng hợp, không mặc định phải tìm toàn bộ lỗi nhãn một mình. Ngày 15/12/2026, người dùng đồng ý phân công và cho phép commit/push mã cùng hồ sơ tổng hợp. Các tag nộp chờ đủ hồ sơ và điều kiện của coach.

Đã có xác nhận setup, 6 cấu hình T2, T3 PASS và mẫu 40 NHOM47. Các công cụ đã kiểm bảng số, triage và Track Health; kết quả kiểm tự động được ghi riêng với việc thành viên trực tiếp xem LiDAR, phản biện hoặc sửa nhãn. Từng người đọc, đối chiếu và xác nhận phần đã thực sự làm trước khi nộp.

T4: chia theo vị trí mẫu gốc P1=1/5/9…, P2=2/6/10…, P3=3/7/11…, P4=4/8/12…, mỗi người 10 mục. Vòng phản biện ban đầu là kế hoạch, lượt thực tế được ghi theo người kiểm. Đính chính 16/12/2026: Hạ và Dương mỗi người kiểm 5 mục P1, không phải 10; chưa có danh sách ID của từng người. Hùng đang cần đối chiếu thông tin 5 mục P2 và bản chuyển lại ghi 10/10. Không tự chọn ID hoặc gán lượt kiểm của một người cho người khác. Hải đã trực tiếp kiểm 5 mục P2, cung cấp quan sát và được lưu 5 lượt phản biện; 2 mục còn chưa chắc, chưa đồng ý nguyên nhân cuối.

P1 giữ đủ 10 quan sát nhưng sau góp ý Hùng hiện còn 9/10 xác nhận phụ trách, 1 mục mở lại vì chưa chắc. Đã biên tập bằng chứng 6 mục từ quan sát có thật và xác nhận thêm của Hải, chưa thay người phản biện duyệt bản sửa. Sau đó đã nhập đúng bản nhóm Dương gửi theo yêu cầu Hải; giữ P2/P3 mỗi vai10/10 và chỉ thêm5 cờ phản biện P1 trên P2. Bản trả đủ 40 mục là `ban_nhom_sau_Hai_phan_bien.json`, phải gửi kèm nhận xét riêng để không hiểu cờ đã kiểm thành đồng ý nguyên nhân. Không sửa40 evidence/mã/người phụ trách hoặc gộp thêm nhánh khác. Fixes 0 thao tác, 2 ứng viên chưa duyệt; không suy kiểm chéo thành chốt nguyên nhân hay hoàn tất toàn bộ hồ sơ. Xem [tiến độ hiện tại](report/team/review_progress.md).

Hướng dẫn và checklist: [DAY28_HANDOFF.md](DAY28_HANDOFF.md). Đã kiểm tài khoản có quyền Admin với repo công khai. Phương án nộp hồ sơ chi tiết/quyền coach, kết quả T4/T5, đóng góp cá nhân, trình bày và LMS vẫn cần xác nhận theo từng phần.


## Bàn giao P2 mới nhất — thay trạng thái P4 cũ

Theo [bàn giao Dương](report/team/handoff_P2_T4.md): Hùng đã phản biện 9 mục P1; Hải 5 mục P2; Dương 10 mục P3. P4 chưa có quan sát được chấp nhận, bản tích hàng loạt cũ bị loại. Phần kiểm số và soạn phiếu 10/10 P4 đã được điều phối hoàn tất, không ghi thành quan sát Hùng. Hùng còn xem 10 mục P4, Hạ phản biện ít nhất 5; giữ riêng xác nhận thảo luận 5 mục P1/người trước đây, không gán lại ID. Thông tin 10/10 P4 và tranh luận Hùng 5 P2/10/10 ở các mốc cũ không dùng để xác nhận tiến độ hiện hành.


## Kiểm BEV bổ sung được ủy quyền

Sau khi nhóm cho phép xem LiDAR, phiên điều phối đã kiểm số và hình ảnh14 mục gồm 10/10 P4, soạn bản triage 40 mục và cập nhật báo cáo/PDF. Không ghi phần này thành quan sát của Hùng hoặc phản biện của Hạ; nguồn 0230/cờ con người giữ nguyên. Phân công cá nhân và lượt phản biện thực tế cần đúng người, không suy từphần hỗ trợ đã chuẩn bị. [Kết quả](report/team/authorized_visual_review.md).
