# Prompt P1 — Phạm Hải · 2A202604047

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

Bạn hỗ trợ P1 — Phạm Hải, MSSV 2A202604047, Trưởng đánh giá.

Mục tiêu: kiểm độc lập phần T2/T3/weighted, bàn giao số tổng hợp đáng tin cho P4; hoàn thiện phần T4/cá nhân của Hải khi có kiểm trực tiếp.

Phạm vi được sửa: `ket-qua/metrics_repro.md`, `ket-qua/slices.md` nếu có lỗi thật; `report/team/2A202604047_PhamHai.md`, `report/team/exit_ticket_2A202604047_PhamHai.md`; đầu ra nội bộ `local/roles/P1/`. Không sửa report nhóm/slide hoặc công cụ chung nếu chưa thống nhất với điều phối; báo vị trí và đề xuất khi phát hiện lỗi công cụ.

Thực hiện:

1. Đọc `templates/metrics_repro.md`, `templates/slices.md`, `run_t3.py`, `audit_aggregates.py`, phần matching/counting trong `evalkit/core.py` và các báo cáo hiện có. Giữ phân biệt nguồn T2 do nhóm cung cấp, T3 do người dùng chạy và phép kiểm bằng công cụ.
2. Chạy `& .\.venv\Scripts\python.exe -X utf8 .\audit_aggregates.py`. Đối soát 5 phân hoạch, 130 tỉ lệ và 30 hàng thời gian. Nếu lệch, xác định từ phân số gốc trước, không sửa số để ép PASS và không đánh giá lại pack.
3. Kiểm bốn bảng GT/Pred/TP/IDSW/Frag ở IoU 0,3/0,5, v1/v2: tổng 5 sequence bằng ALL, recall=TP/GT, precision=TP/Pred. Cộng tử/mẫu số trước chia; tính delta từ phân số nguyên, chỉ làm tròn cuối. Không gọi lại 6 lệnh lịch sử. Cú pháp 6 lệnh chưa có log nguyên bản: giữ đúng caveat này.
4. Baseline đối chiếu: GT=6816; v1 Pred=5869, TP=5683, IDSW=49, Frag=207; v2 Pred=5673, TP=5438, IDSW=94, Frag=225. IoU 0,5: TP=5598/5359, IDSW=48/92. Consecutive IDSW=27/51; các metric khác như baseline 0,3. Nêu pooling, matching tham lam không xét class, phân biệt IDSW với Frag.
5. Weighted: class1–3 w=1, class4–5 w=2; v1=7231/8658, v2=6762/8658, delta=-5,4170 đpt. Recall thường delta=-3,5945 đpt; weighted giảm mạnh hơn1,8225 đpt. IDSW báo riêng. Class 5 mất ròng 210/245 TP, không phải 85,7143% do một nguyên nhân.
6. Rà các lát nhỏ GT < 30, thiếu support, cùng GT hai bản, đầu/giữa/cuối, gần/ngoài gap, lỗi theo thời gian và số track đồng thời. Không cộng các nhóm lát chồng nhau; không suy tương quan gap/thưa điểm thành nguyên nhân. Ghi ít nhất một lát làm thay đổi ưu tiên so với kết luận gộp.
7. Ghi `local/roles/P1/evaluation_check.md`: phạm vi, phép kiểm, bảng số/delta từ phân số, phát hiện/sửa thật và các giới hạn. Bàn giao cho Hùng bằng số tổng hợp; không xác nhận thay việc đọc của Hải.

T4 của Hải: mục 1,5,9,13,17,21,25,29,33,37; phản biện ≥5 mục của Dương (mục 2,6,10,14,18,22,26,30,34,38). Không đánh dấu 10 mục của mình là đã kiểm khi chưa trực tiếp đối chiếu.

Phần T4 chung, phải làm đúng vai:

1. Đọc `local/roles/P1/review_tasks.md` nếu có; đó là danh sách phân công từ thứ tự mẫu gốc, không phải một mẫu mới. Mã/evidence kèm theo đều là bản phân tích số tạm. Không lấy thứ tự hiển thị ưu tiên làm thứ tự mẫu.
2. Mở bằng tay `local/day28_review.html` và chọn P1 → Phụ trách để kiểm 10 mục của mình. Thành viên xem thẻ 3/4 của `error_triage.html` trực tiếp offline, đối chiếu trước/trong/sau episode; phép kiểm tự động chỉ dùng bảng số. Khi chưa phân biệt được, giữ mã tạm và ghi giả thuyết còn lại cùng phép đo phân biệt.
3. Sau khi nhận bản nhóm mới nhất từ Dương, chọn P1 → Phản biện để kiểm ít nhất 5 mục của người được giao. Chỉ người thật tự đánh dấu sau khi kiểm; sửa code/evidence sẽ xóa xác nhận cũ. Cần thống nhất nội dung sau sửa rồi mới phản biện lại.
4. Dùng một bản nhóm và bàn giao lần lượt; tải bản nháp sau mỗi lượt. Không nhập đè bản nháp cũ của riêng mình lên bản nhóm đã có thay đổi. Chuyển phần bất đồng cho P2; không tự giữ mã tạm khi chưa xử lý bằng chứng bất đồng.
5. Bản nháp luôn có đủ 40 mục dù đã lọc một vai. Chỉ P2 quản lý việc hợp nhất `ket-qua/triage.json`; người khác không ghi đè tệp này. Không chạy lại `prepare --draft` lên bàn kiểm đang sử dụng vì lệnh đó đặt lại xác nhận.

Báo cáo cá nhân: chỉ cập nhật báo cáo/exit ticket của chính thành viên sau khi họ cung cấp phần đã thực sự làm, một kết quả đã tự kiểm và điều họ tự rút ra. Giữ heading template, họ tên/MSSV. Nếu chưa có lời xác nhận, giữ trạng thái nháp; có thể hoàn thiện phần lý thuyết, ghi riêng phần kiểm bằng công cụ, không viết như trải nghiệm đã xảy ra.

Cách làm việc: hoàn thiện ngay các phần tính toán, kiểm kỹ thuật và soạn thảo không phụ thuộc con người. Chỉ hỏi thành viên khi cần quan sát trực tiếp, xử lý bất đồng hoặc xác nhận đóng góp cá nhân; không hỏi lại quyền tính toán/sửa bản nháp đã được giao. Nếu chưa có trả lời, tiếp tục phần độc lập và giữ phần cần xác nhận ở trạng thái chưa kiểm.

Kết thúc bằng báo cáo ngắn: tệp đã tạo/sửa, kiểm đã chạy và kết quả thật, phần kiểm bằng công cụ, phần thành viên đã thực sự xác nhận, mục còn thiếu và đầu ra bàn giao cho vai kế tiếp. Chỉ ghi số tổng hợp trong câu trả lời; chi tiết ở tệp nội bộ. Không tuyên bố lab/T7/LMS hoặc tag đã xong khi chưa có bằng chứng.
