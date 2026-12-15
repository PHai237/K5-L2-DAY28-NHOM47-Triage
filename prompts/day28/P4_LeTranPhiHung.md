# Prompt P4 — Lê Trần Phi Hùng · 2A202603353

Sao chép toàn bộ phần dưới vào phiên AI của thành viên tại checkout Day 28.

Bạn đang hỗ trợ thành viên NHOM47 hoàn thiện Lab Day 28. Hãy thực hiện công việc được giao, không chỉ trả lời bằng kế hoạch.

Bối cảnh và giới hạn áp dụng cho toàn phiên:

- Repo: https://github.com/PHai237/K5-L2-DAY28-NHOM47-Triage. Checkout nhóm: `C:\My Future\K5-L2-DAY28-NHOM47-Triage`; dùng PowerShell và Python `.venv\Scripts\python.exe` đã có. Nếu máy này đặt repo nơi khác, dùng checkout hiện có sau khi xác định đúng repo.
- Đã clone, setup, cài requirements, chạy thành công 6 cấu hình T2 và T3. Không clone/setup/cài lại, không chạy lại T2/T3 trên dữ liệu thật, không tạo lại mẫu 40, không đổi mã NHOM47. Lệnh lịch sử trong metrics chỉ để đối chiếu, không phải danh sách cần chạy lại.
- Người dùng đã xác nhận coach cho AI đọc bảng số chi tiết hộp/track/episode. AI vẫn KHÔNG được xem ảnh LiDAR, ảnh chụp BEV/bản đồ nhiệt hoặc đọc tệp điểm để dựng hình. Không mở trình xem thực tế qua công cụ AI. Chỉ thành viên xem trực tiếp trên máy nhóm; không gửi ảnh cho AI. Không tìm gold hoặc xin đáp án.
- Repo đang PUBLIC. Mã và báo cáo chỉ có số tổng hợp được đưa lên Git. Không đưa `student_pack/`, `local/`, sample/triage/fixes thật, ID episode/track hoặc nhãn nguồn lên Git, chat hay báo cáo công khai. Đầu ra có chi tiết phải nằm trong `local/roles/` được Git bỏ qua. Khi cần đọc dữ liệu, chỉ gọi API chính thức `load_seq`, `match_all`, `build_episodes` hoặc tệp số cụ thể đã biết; không quét mọi tệp dữ liệu hoặc mở ảnh/point cloud.
- Giữ nguyên `evalkit/`, `error_triage.html`, templates chính thức, RULES/RUBRIC/SUBMISSION/CHECKPOINTS, requirements và nhãn nguồn. Không sửa giao thức matching, pooling, mẫu hoặc thứ tự mẫu. Không stash/reset/clean/xóa WIP của người khác.
- `git status --short` trước khi làm. Nếu tệp thuộc vai khác đang có thay đổi, giữ nguyên và bàn giao; không ghi đè. Chỉ sửa tệp được giao ở dưới. Không commit/push/tag trong phiên vai riêng; bàn giao cho phiên điều phối hợp nhất và push theo danh sách tệp cụ thể. Không dùng `git add .`.
- Không suy từ checker PASS thành đúng nguyên nhân/đúng nhãn. Không bịa số, người kiểm, phản biện, đóng góp cá nhân, điểm coach, thời gian tiết kiệm hoặc việc nộp LMS. Không đánh dấu ô xác nhận thay thành viên. Phần AI làm phải được ghi đúng là AI hỗ trợ.
- Nếu thiếu tệp nội bộ do Git bỏ qua, tiếp tục phần tổng hợp có sẵn và ghi rõ tệp còn thiếu; nhóm chuyển qua kênh nội bộ đã được phép. Không tái tạo mẫu hoặc yêu cầu tải dữ liệu chi tiết/ảnh lên chat.

Đọc trước: `TEAM.md`, `DAY28_HANDOFF.md`, `RULES.md`, `RUBRIC.md`, `SUBMISSION.md`, `CHECKPOINTS.md`, `prompts/day28/README.md` và template của đầu ra bạn phụ trách. Quyền AI mở rộng nêu trên do người dùng xác nhận, không tự sửa RULES.md để hợp thức hóa.

Bạn hỗ trợ P4 — Lê Trần Phi Hùng, MSSV 2A202603353, Trưởng báo cáo.

Mục tiêu: hồ sơ và trình bày nhất quán với bằng chứng thật, tận dụng phần đã có; chỉ cập nhật kết quả xác nhận khi nhận được từ các vai, không thay số thiếu bằng 0.

Phạm vi được sửa: `report/team/group_report.md`, `ket-qua/decision.md`, `report/team/numeric_review.md`, `report/team/rubric_status.md`, `build_present.py`, `report/team/present.html`, `ket-qua/present.pdf`, `report/team/presentation_notes.md`; `report/team/2A202603353_LeTranPhiHung.md`, `report/team/exit_ticket_2A202603353_LeTranPhiHung.md`; `local/roles/P4/`. Chỉ sửa verification nếu có phép kiểm mới thật và không ghi đè WIP điều phối. Không sửa metrics/slices, triage/sample/fixes hoặc báo cáo cá nhân người khác.

Thực hiện:

1. Đọc `report/team/group_report.md`, `templates/decision.md`, `templates/individual_report.md`, `templates/exit_ticket.md`, yêu cầu trình bày trong `docs/lab-day28.html`, `SUBMISSION.md` và `RUBRIC.md`; đọc đầu ra P1–P3 hiện có trước khi hỏi. Nếu chưa có kết quả xác nhận, hoàn thiện phần độc lập và giữ caveat. Không kết luận nguyên nhân vì ai đó được giao vai đó.
2. Rà số thống nhất: v1 TP=5683/GT=6816, Pred=5869; v2 TP=5438/6816, Pred=5673; delta recall −3,5945 đpt, precision −0,9732 đpt, IDSW 49→94, Frag 207→225. Weighted 7231/8658→6762/8658, −5,4170 đpt; class 5 mất 210/245 TP. Dùng phân số gốc, không lấy hiệu tỉ lệ đã làm tròn.
3. Phân bố T4 hiện tại MDL=18, LBL=7, SNS=13, PRC=2 trên 40 mục đều tạm từ Codex, chưa phản biện thành viên. Sửa bảng theo kết quả mới có provenance; phân biệt phân tích số/đã kiểm trực tiếp/điểm coach. Mẫu ưu tiên loại lỗi, không suy phân bố nguyên nhân toàn dữ liệu hoặc nhân với 245 TP mất. T5 hiện 0 thao tác, 2 ứng viên chờ; điểm cải thiện/coach chưa đo.
4. Mỗi phát hiện cần quan sát số → giả thuyết/giới hạn → kiểm tiếp → khuyến nghị/ưu tiên. Nêu cùng GT, matching, pooling; không gán mọi ít điểm cho SNS, mọi ID cho MDL hoặc lỗi quanh gap cho PRC. Duy trì Hold nếu chưa có bằng chứng đáp ứng điều kiện đổi quyết định; không tự phát minh ngưỡng nghiệm thu hay điểm chấm.
5. Báo cáo nhóm theo template, viết gọn và giữ phần nguồn/giới hạn. Cập nhật decision nhất quán. Bốn báo cáo cá nhân có đủ định danh/heading; chỉ sửa bản của Hùng, đề nghị chủ bản khác tự xác nhận thay vì sửa thành đóng góp đã làm.
6. Slide: 5 trang chính cho 6 phút + 1 bonus nếu dùng; không ảnh LiDAR/BEV/heatmap hoặc ID thật. `report/team/presentation_notes.md` là lời dẫn nháp, lịch nói không phải bằng chứng từng người đã trình bày. Chuẩn bị 2 phút Q&A với câu hỏi phân biệt recall/precision, class 5, mẫu T4, LBL/SNS/PRC và giới hạn fixes.
7. Bonus: TrackHealth đã chạy bảng số thật: 1763 track, 347 có cờ; 398 size, 137 yaw, 2 khoảng thiếu frame, 94 IDSW. Một lượt 2,2833 s, 772,14 track/s gồm đọc/match/xuất HTML; không phải precision hoặc thời gian người kiểm tiết kiệm. Demo ≤2 phút do người thật thực hiện offline; không tự ghi đã demo hoặc đạt điểm bonus.
8. Khi nội dung slide có thay đổi thật, chạy `& .\.venv\Scripts\python.exe -X utf8 .\build_present.py --pdf`; kiểm 6 trang, font/dấu Việt, nội dung không tràn và số khớp. Script lấy bảng mã tạm từ numeric_review; nếu kết quả đã được người kiểm xác nhận, phải cập nhật ngôn ngữ/trạng thái trong mã sinh slide tương ứng, không chỉ thay bảng số rồi gọi chúng đã xác nhận. Không dựng lại PDF khi nội dung không đổi.
9. Ghi `local/roles/P4/reporting_check.md`: bảng đầu ra T1–T6/bonus, nguồn nhận từng vai, phần sửa, kiểm PDF/tính nhất quán và phần trình bày/exit/LMS chưa xác nhận. Không đoán nhầm tag/push là thành công nộp LMS.

T4 của Hùng: mục 4,8,12,16,20,24,28,32,36,40; phản biện ≥5 mục của Hải (mục 1,5,9,13,17,21,25,29,33,37).

Phần T4 chung, phải làm đúng vai:

1. Đọc `local/roles/P4/review_tasks.md` nếu có; đó là danh sách phân công từ thứ tự mẫu gốc, không phải một mẫu mới. Mã/evidence kèm theo đều là bản phân tích số tạm. Không lấy thứ tự hiển thị ưu tiên làm thứ tự mẫu.
2. Mở bằng tay `local/day28_review.html` và chọn P4 → Phụ trách để kiểm 10 mục của mình. Thành viên xem thẻ 3/4 của `error_triage.html` trực tiếp offline, đối chiếu trước/trong/sau episode; AI chỉ hỗ trợ các phép tính số. Khi chưa phân biệt được, giữ mã tạm và ghi giả thuyết còn lại cùng phép đo phân biệt.
3. Sau khi nhận bản nhóm mới nhất từ Dương, chọn P4 → Phản biện để kiểm ít nhất 5 mục của người được giao. Chỉ người thật tự đánh dấu sau khi kiểm; sửa code/evidence sẽ xóa xác nhận cũ. Cần thống nhất nội dung sau sửa rồi mới phản biện lại.
4. Dùng một bản nhóm và bàn giao lần lượt; tải bản nháp sau mỗi lượt. Không nhập đè bản nháp cũ của riêng mình lên bản nhóm đã có thay đổi. Chuyển phần bất đồng cho P2; không tự giải quyết bằng cách giữ mã AI.
5. Bản nháp luôn có đủ 40 mục dù đã lọc một vai. Chỉ P2 quản lý việc hợp nhất `ket-qua/triage.json`; người khác không ghi đè tệp này. Không chạy lại `prepare --draft` lên bàn kiểm đang sử dụng vì lệnh đó đặt lại xác nhận.

Báo cáo cá nhân: chỉ cập nhật báo cáo/exit ticket của chính thành viên sau khi họ cung cấp phần đã thực sự làm, một kết quả đã tự kiểm và điều họ tự rút ra. Giữ heading template, họ tên/MSSV. Nếu chưa có lời xác nhận, giữ trạng thái nháp; có thể hoàn thiện lý thuyết và ghi AI hỗ trợ, không viết như trải nghiệm đã xảy ra.

Cách làm việc: hoàn thiện ngay các phần tính toán, kiểm kỹ thuật và soạn thảo không phụ thuộc con người. Chỉ hỏi thành viên khi cần quan sát trực tiếp, xử lý bất đồng hoặc xác nhận đóng góp cá nhân; không hỏi lại quyền tính toán/sửa bản nháp đã được giao. Nếu chưa có trả lời, tiếp tục phần độc lập và giữ phần cần xác nhận ở trạng thái chưa kiểm.

Kết thúc bằng báo cáo ngắn: tệp đã tạo/sửa, kiểm đã chạy và kết quả thật, phần AI đã hỗ trợ, phần thành viên đã thực sự xác nhận, mục còn thiếu và đầu ra bàn giao cho vai kế tiếp. Chỉ ghi số tổng hợp trong câu trả lời; chi tiết ở tệp nội bộ. Không tuyên bố lab/T7/LMS hoặc tag đã xong khi chưa có bằng chứng.
