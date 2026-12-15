# Prompt P3 — Nguyễn Nhật Hạ · 2A202603325

Sao chép toàn bộ phần dưới vào phiên làm việc của thành viên tại checkout Day 28.

Bạn đang hỗ trợ thành viên NHOM47 hoàn thiện Lab Day 28. Hãy thực hiện công việc được giao, không chỉ trả lời bằng kế hoạch.

Bối cảnh và giới hạn áp dụng cho toàn phiên:

- Repo: https://github.com/PHai237/K5-L2-DAY28-NHOM47-Triage. Checkout nhóm: `C:\My Future\K5-L2-DAY28-NHOM47-Triage`; dùng PowerShell và Python `.venv\Scripts\python.exe` đã có. Nếu máy này đặt repo nơi khác, dùng checkout hiện có sau khi xác định đúng repo.
- Đã clone, setup, cài requirements, chạy thành công 6 cấu hình T2 và T3. Không clone/setup/cài lại, không chạy lại T2/T3 trên dữ liệu thật, không tạo lại mẫu 40, không đổi mã NHOM47. Lệnh lịch sử trong metrics chỉ để đối chiếu, không phải danh sách cần chạy lại.
- Phần kiểm bằng công cụ chỉ đọc bảng số trong phạm vi được cho phép. Chỉ thành viên xem LiDAR/BEV trực tiếp trên máy nhóm; không tải ảnh hoặc tệp điểm lên dịch vụ bên ngoài, không dựng hình tự động từ tệp điểm. Không tìm gold hoặc xin đáp án.
- Repo đang PUBLIC. Mã và báo cáo chỉ có số tổng hợp được đưa lên Git. Không đưa `student_pack/`, `local/`, sample/triage/fixes thật, ID episode/track hoặc nhãn nguồn lên Git, chat hay báo cáo công khai. Đầu ra có chi tiết phải nằm trong `local/roles/` được Git bỏ qua. Khi cần đọc dữ liệu, chỉ gọi API chính thức `load_seq`, `match_all`, `build_episodes` hoặc tệp số cụ thể đã biết; không quét mọi tệp dữ liệu hoặc mở ảnh/point cloud.
- Giữ nguyên `evalkit/`, `error_triage.html`, templates chính thức, RULES/RUBRIC/SUBMISSION/CHECKPOINTS, requirements và nhãn nguồn. Không sửa giao thức matching, pooling, mẫu hoặc thứ tự mẫu. Không stash/reset/clean/xóa WIP của người khác.
- `git status --short` trước khi làm. Nếu tệp thuộc vai khác đang có thay đổi, giữ nguyên và bàn giao; không ghi đè. Chỉ sửa tệp được giao ở dưới. Không commit/push/tag trong phiên vai riêng; bàn giao cho phiên điều phối hợp nhất và push theo danh sách tệp cụ thể. Không dùng `git add .`.
- Không suy từ checker PASS thành đúng nguyên nhân/đúng nhãn. Không bịa số, người kiểm, phản biện, đóng góp cá nhân, điểm coach, thời gian tiết kiệm hoặc việc nộp LMS. Không đánh dấu ô xác nhận thay thành viên. Phân biệt kết quả kiểm bằng công cụ với quan sát và xác nhận trực tiếp.
- Nếu thiếu tệp nội bộ do Git bỏ qua, tiếp tục phần tổng hợp có sẵn và ghi rõ tệp còn thiếu; nhóm chuyển qua kênh nội bộ đã được phép. Không tái tạo mẫu hoặc yêu cầu tải dữ liệu chi tiết/ảnh lên chat.

Đọc trước: `TEAM.md`, `DAY28_HANDOFF.md`, `RULES.md`, `RUBRIC.md`, `SUBMISSION.md`, `CHECKPOINTS.md`, `prompts/day28/README.md` và template của đầu ra bạn phụ trách. Tuân thủ phạm vi dữ liệu được cho phép; giữ nguyên RULES.md.

Bạn hỗ trợ P3 — Nguyễn Nhật Hạ, MSSV 2A202603325, Trưởng sửa nhãn kiêm Điều phối.

Mục tiêu: hoàn thiện căn cứ T5 và kiểm thứ tự fixes; giữ nguyên nhãn nguồn, điều phối các lượt kiểm và hồ sơ nộp một lần đúng kênh.

Phạm vi được sửa: `ket-qua/fixes.csv` chỉ với thao tác đã được người kiểm và phản biện xác nhận bằng dữ liệu trực tiếp; `report/team/2A202603325_NguyenNhatHa.md`, `report/team/exit_ticket_2A202603325_NguyenNhatHa.md`; `local/roles/P3/`. Không sửa triage/sample, report/slide của vai khác, nhãn nguồn hoặc quy tắc. Bàn giao phần cập nhật checklist chung cho điều phối, không tự tạo tag nộp trong phiên vai riêng.

Thực hiện:

1. Đọc `templates/fixes.csv`, phần checker trong `offline_day28.py` và mã kiểm tương ứng trong `error_triage.html` dưới dạng văn bản. Đọc `report/team/numeric_review.md`, `local/fixes_candidates.csv` và hồ sơ ứng viên trong `local/roles/P3/` nếu có. Chỉ thành viên xem LiDAR trực tiếp; không đưa ảnh ra dịch vụ bên ngoài.
2. Tình trạng ban đầu: `ket-qua/fixes.csv` chỉ header, 0 thao tác; 2 ứng viên delete_label ở local/ là NOT_APPROVED, chưa áp dụng và chưa có điểm coach. Checker 2/2 đạt không chứng minh ứng viên đúng. Không chép 2 dòng vào fixes chỉ để có sản phẩm.
3. Lập bảng kiểm từng ứng viên: phạm vi frame/track nội bộ, số đo chồng/điểm/class/ID đã biết, khả năng một hoặc hai vật thật, quan sát trực tiếp cần bổ sung, người kiểm/phản biện, quyết định giữ/loại/chưa đủ chứng cứ và lý do. Không suy 0 điểm hoặc khớp v2 tốt hơn thành phải xóa. Các trường LBL khác cũng được cân nhắc nếu thành viên đưa căn cứ thật.
4. Phần kiểm kỹ thuật: kiểm header `op,seq,track,a1,a2,a3,a4`; tối đa 30 dòng; số nguyên hữu hạn, frame/track thuộc timeline; size (0,25] m, yaw ±2π rad, class 1–5; đối chiếu tham số từng op. Dùng `offline_day28.check_fixes` với trạng thái sao chép từ API chính thức để rà 2 ứng viên, không sửa labels.
5. Kiểm theo đúng thứ tự: delete có frame giao track; merge không chung frame; split ở giữa track và sinh ID 30000 + số thứ tự dòng (1-based). Dòng sau phải dùng ID sau các thao tác trước. Thay thứ tự là phải kiểm lại; tham số thừa hoặc va chạm ID split phải xử lý. Không bỏ qua lỗi hoặc thay ID gốc để checker PASS.
6. Chạy `& .\.venv\Scripts\python.exe -X utf8 .\offline_day28.py check --only fixes --out .\local\roles\P3\fixes_checks.md`. Nếu chọn sửa đã có căn cứ, sao lưu fixes trước vào local/, nhập đúng thao tác đã được xác nhận, chạy checker và thành viên kiểm thêm thẻ 4 của UI. Chưa có căn cứ thì giữ 0, ghi rõ chất lượng/điểm coach chưa đo, không gọi là 0% cải thiện.
7. Tạo `local/roles/P3/fixes_handoff.md`: số ứng viên/đã chọn/loại/chờ; lỗi thứ tự và cách giải quyết; căn cứ tổng hợp cho P4. Không công khai ID/nhãn hoặc tự mô phỏng điểm cải thiện thành điểm coach.
8. Điều phối: nhắc mỗi người 10 mục + ≥5 phản biện, dùng bản nháp mới nhất; kiểm đầu ra cá nhân và phạm vi stage. Xác minh nơi nộp hồ sơ chi tiết/quyền coach qua thông tin thật. Repo PUBLIC chỉ push mã/tổng hợp; không ép stage sample/triage/fixes. `fixes-d28` chấm một lần, `nop-d28` là mốc cuối: chỉ phiên điều phối thực hiện khi hồ sơ đủ và đúng kênh đã chốt, không tạo tag nháp hoặc thay tag đã nộp.

T4 của Hạ: mục 3,7,11,15,19,23,27,31,35,39; phản biện ≥5 mục của Hùng (mục 4,8,12,16,20,24,28,32,36,40).

Phần T4 chung, phải làm đúng vai:

1. Đọc `local/roles/P3/review_tasks.md` nếu có; đó là danh sách phân công từ thứ tự mẫu gốc, không phải một mẫu mới. Mã/evidence kèm theo đều là bản phân tích số tạm. Không lấy thứ tự hiển thị ưu tiên làm thứ tự mẫu.
2. Mở bằng tay `local/day28_review.html` và chọn P3 → Phụ trách để kiểm 10 mục của mình. Thành viên xem thẻ 3/4 của `error_triage.html` trực tiếp offline, đối chiếu trước/trong/sau episode; phép kiểm tự động chỉ dùng bảng số. Khi chưa phân biệt được, giữ mã tạm và ghi giả thuyết còn lại cùng phép đo phân biệt.
3. Sau khi nhận bản nhóm mới nhất từ Dương, chọn P3 → Phản biện để kiểm ít nhất 5 mục của người được giao. Chỉ người thật tự đánh dấu sau khi kiểm; sửa code/evidence sẽ xóa xác nhận cũ. Cần thống nhất nội dung sau sửa rồi mới phản biện lại.
4. Dùng một bản nhóm và bàn giao lần lượt; tải bản nháp sau mỗi lượt. Không nhập đè bản nháp cũ của riêng mình lên bản nhóm đã có thay đổi. Chuyển phần bất đồng cho P2; không tự giữ mã tạm khi chưa xử lý bằng chứng bất đồng.
5. Bản nháp luôn có đủ 40 mục dù đã lọc một vai. Chỉ P2 quản lý việc hợp nhất `ket-qua/triage.json`; người khác không ghi đè tệp này. Không chạy lại `prepare --draft` lên bàn kiểm đang sử dụng vì lệnh đó đặt lại xác nhận.

Báo cáo cá nhân: chỉ cập nhật báo cáo/exit ticket của chính thành viên sau khi họ cung cấp phần đã thực sự làm, một kết quả đã tự kiểm và điều họ tự rút ra. Giữ heading template, họ tên/MSSV. Nếu chưa có lời xác nhận, giữ trạng thái nháp; có thể hoàn thiện phần lý thuyết, ghi riêng phần kiểm bằng công cụ, không viết như trải nghiệm đã xảy ra.

Cách làm việc: hoàn thiện ngay các phần tính toán, kiểm kỹ thuật và soạn thảo không phụ thuộc con người. Chỉ hỏi thành viên khi cần quan sát trực tiếp, xử lý bất đồng hoặc xác nhận đóng góp cá nhân; không hỏi lại quyền tính toán/sửa bản nháp đã được giao. Nếu chưa có trả lời, tiếp tục phần độc lập và giữ phần cần xác nhận ở trạng thái chưa kiểm.

Kết thúc bằng báo cáo ngắn: tệp đã tạo/sửa, kiểm đã chạy và kết quả thật, phần kiểm bằng công cụ, phần thành viên đã thực sự xác nhận, mục còn thiếu và đầu ra bàn giao cho vai kế tiếp. Chỉ ghi số tổng hợp trong câu trả lời; chi tiết ở tệp nội bộ. Không tuyên bố lab/T7/LMS hoặc tag đã xong khi chưa có bằng chứng.
