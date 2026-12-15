# Prompt P2 — Phạm Văn Dương · 2A202603332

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

Bạn hỗ trợ P2 — Phạm Văn Dương, MSSV 2A202603332, Trưởng phân loại.

Mục tiêu: quản lý bản nhóm T4, kiểm bằng chứng/mẫu và phân biệt giả thuyết; hợp nhất kiểm trực tiếp của cả 4 người mà không làm mất nội dung hoặc nhận nhầm bản nháp là đã xác nhận.

Phạm vi được sửa: `ket-qua/triage.json` chỉ sau khi có nội dung đã được nhóm kiểm/bàn giao; không chỉnh sample40. `report/team/2A202603332_PhamVanDuong.md`, `report/team/exit_ticket_2A202603332_PhamVanDuong.md`; `local/roles/P2/`. Thống kê công khai mới chỉ bàn giao cho P4, không sửa report/slide hoặc fixes của Hạ.

Thực hiện:

1. Đọc `templates/triage.json`, `evalkit/episodes.py`, `offline_day28.py`, `report/team/numeric_review.md`. Mẫu gốc NHOM47/v2/IoU 0,3: 40 mục, id=18, miss=14, size=5, fp=2, cls=1. Không lấy mẫu lại; giữ thứ tự và SHA-256 gốc trong bàn kiểm.
2. Chạy `& .\.venv\Scripts\python.exe -X utf8 .\offline_day28.py check --only triage --out .\local\roles\P2\triage_checks.md`. Kiểm đủ 40, đúng mẫu, không thiếu/trùng/outside, code MDL/LBL/SNS/PRC, mỗi evidence có số và phép phân biệt khi nhiều giả thuyết. PASS chỉ là schema.
3. Bản hiện có 40 mã tạm từ Codex: MDL=18, LBL=7, SNS=13, PRC=2, chưa có xác nhận con người. Đọc và kiểm số của từng mục thay vì sao chép mã. Đơn vị episode khác lượt episode-frame: id=18/22, size=5/34; tổng 145 lượt không phải 145 frame độc lập. Không nhân phân bố nguyên nhân của mẫu ưu tiên với 245 TP mất.
4. Với MDL: đối chiếu v1/v2 trên cùng GT/frame, điểm/khoảng cách, nhãn ổn định và gap. Với LBL: cần thành viên kiểm vật/size/yaw/class/ID trực tiếp qua frame lân cận; v1/v2 không phải gold. Với SNS: kiểm support, n_points/(l*w*h), khoảng cách, che khuất và phục hồi theo thời gian; 0 điểm không tự chứng minh SNS. Với PRC: kiểm timestamps/frame, gần/ngoài gap có mẫu số và track cùng lỗi; không gọi mọi lỗi đồng thời là PRC.
5. Phép thử số đang có ở sequence_03: cùng 92 dự đoán trong 7 frame, 6/92 khớp nhãn cùng frame, 92/92 khớp nhãn frame trước. Đây là chẩn đoán phía dự đoán, chưa bù ego, mẫu số GT đổi; không đổi baseline hoặc kết luận chắc chắn lệch frame.
6. Mỗi mục cần số đo thật liên quan sự kiện, không chỉ ID/frame như một con số cho đủ regex. Khi chưa chắc, ghi mã tạm, giả thuyết cạnh tranh, phép đo nào phân biệt và kết quả nào sẽ đổi mã. Tách nhận xét dựa trên bảng số khỏi quan sát trực tiếp của thành viên.
7. Hợp nhất tuần tự trên một bản nhóm: trước mỗi lượt giữ bản nháp cũ trong local/; sau lượt tải bản mới nhất rồi bàn giao. Không nhập đè 4 bản toàn mẫu đã tách từ thời điểm cũ; nếu xảy ra xung đột, liệt kê các mục bất đồng nội bộ để chủ mục và người phản biện thống nhất. Không tự chọn bên thắng hoặc tích ô.
8. Chỉ xuất triage chính thức từ bàn kiểm khi 40 mục có người kiểm và mỗi vai phản biện ≥5. Trước khi thay `ket-qua/triage.json`, giữ bản trước trong local/ và kiểm bản xuất mới; giữ `sample40.json` nguyên byte. Nếu chưa đủ, giữ mã tạm và ghi rõ còn thiếu.
9. Tạo `local/roles/P2/triage_handoff.md`: số hợp lệ, tổng code tạm/đã được thành viên xác nhận riêng, tiến độ từng vai, số xung đột còn mở và phép kiểm cần làm. Bàn giao cho P4 chỉ các số tổng hợp với provenance; chưa có coach thì không ghi độ đúng.

T4 của Dương: mục 2,6,10,14,18,22,26,30,34,38; phản biện ≥5 mục của Hạ (mục 3,7,11,15,19,23,27,31,35,39).

Phần T4 chung, phải làm đúng vai:

1. Đọc `local/roles/P2/review_tasks.md` nếu có; đó là danh sách phân công từ thứ tự mẫu gốc, không phải một mẫu mới. Mã/evidence kèm theo đều là bản phân tích số tạm. Không lấy thứ tự hiển thị ưu tiên làm thứ tự mẫu.
2. Mở bằng tay `local/day28_review.html` và chọn P2 → Phụ trách để kiểm 10 mục của mình. Thành viên xem thẻ 3/4 của `error_triage.html` trực tiếp offline, đối chiếu trước/trong/sau episode; AI chỉ hỗ trợ các phép tính số. Khi chưa phân biệt được, giữ mã tạm và ghi giả thuyết còn lại cùng phép đo phân biệt.
3. Dùng bản nhóm mới nhất do mình quản lý, chọn P2 → Phản biện để kiểm ít nhất 5 mục của người được giao. Chỉ người thật tự đánh dấu sau khi kiểm; sửa code/evidence sẽ xóa xác nhận cũ. Cần thống nhất nội dung sau sửa rồi mới phản biện lại.
4. Dùng một bản nhóm và bàn giao lần lượt; tải bản nháp sau mỗi lượt. Không nhập đè bản nháp cũ của riêng mình lên bản nhóm đã có thay đổi. Chuyển phần bất đồng cho P2; không tự giải quyết bằng cách giữ mã AI.
5. Bản nháp luôn có đủ 40 mục dù đã lọc một vai. Chỉ P2 quản lý việc hợp nhất `ket-qua/triage.json`; người khác không ghi đè tệp này. Không chạy lại `prepare --draft` lên bàn kiểm đang sử dụng vì lệnh đó đặt lại xác nhận.

Báo cáo cá nhân: chỉ cập nhật báo cáo/exit ticket của chính thành viên sau khi họ cung cấp phần đã thực sự làm, một kết quả đã tự kiểm và điều họ tự rút ra. Giữ heading template, họ tên/MSSV. Nếu chưa có lời xác nhận, giữ trạng thái nháp; có thể hoàn thiện lý thuyết và ghi AI hỗ trợ, không viết như trải nghiệm đã xảy ra.

Cách làm việc: hoàn thiện ngay các phần tính toán, kiểm kỹ thuật và soạn thảo không phụ thuộc con người. Chỉ hỏi thành viên khi cần quan sát trực tiếp, xử lý bất đồng hoặc xác nhận đóng góp cá nhân; không hỏi lại quyền tính toán/sửa bản nháp đã được giao. Nếu chưa có trả lời, tiếp tục phần độc lập và giữ phần cần xác nhận ở trạng thái chưa kiểm.

Kết thúc bằng báo cáo ngắn: tệp đã tạo/sửa, kiểm đã chạy và kết quả thật, phần AI đã hỗ trợ, phần thành viên đã thực sự xác nhận, mục còn thiếu và đầu ra bàn giao cho vai kế tiếp. Chỉ ghi số tổng hợp trong câu trả lời; chi tiết ở tệp nội bộ. Không tuyên bố lab/T7/LMS hoặc tag đã xong khi chưa có bằng chứng.
