# NHOM47 · Điều phối và bàn giao Day 28

Trạng thái 15/12/2026 (GMT+7). Không clone/setup/cài requirements hoặc chạy lại T2/T3/tạo mẫu 40. T3 được người dùng chạy offline. Sau đó người dùng xác nhận coach cho AI đọc số chi tiết hộp/track/episode, vẫn không xem ảnh LiDAR; Codex đã phân tích số 40 mục, tạo mã tạm và giữ nguyên mẫu gốc/nhãn nguồn. Không mở ảnh, điểm BEV hoặc trình xem LiDAR.

Người dùng đã đồng ý phân công và cho phép commit/push bản tiến độ. Đã kiểm repo `PHai237/K5-L2-DAY28-NHOM47-Triage` là PUBLIC, tài khoản hiện tại có quyền ADMIN. Bản push chỉ gồm mã, hồ sơ tổng hợp và PDF; `.gitignore` giữ các bản xuất episode/track ngoài Git. Đây chưa phải hoàn tất lab hoặc nộp hai tag; nơi nộp hồ sơ chi tiết cần coach duyệt.

## Nhóm chỉ cần làm tiếp các bước này

1. Bản nhóm hiện tại ở `local/review_draft_INTERNAL.json`; đã lưu 10 quan sát thực tế P1 do Hải cung cấp, không cần dán/tích lại. Mở `local/day28_review_P1_saved.html` để kiểm bản P1, hoặc `local/day28_review.html`, chọn vai P2–P4 và phần **Phụ trách** để làm tiếp. Ba vai còn lại kiểm 10 mục bằng dữ liệu trực tiếp trên máy nhóm; sửa mã/evidence khi cần rồi tự đánh dấu xác nhận. Có thể bật **Chỉ mục chưa kiểm xong**; mở phần số đo khi đối chiếu. Không cần chạy lại T2/T3 hoặc tạo mẫu.
2. Hạ và Dương đã cùng đối chiếu 10 mục P1 trên lớp, thống nhất theo xác nhận của Hải; đã ghi nhận, không yêu cầu làm lại. P1 chọn phần **Phản biện** của vai mình và kiểm ít nhất 5 mục người khác nếu chưa thực hiện. Bảng tiến độ hiện phần còn thiếu của cả 4 vai. Bộ lọc chỉ đổi mục đang xem; bản nháp và kiểm xuất vẫn dùng toàn bộ 40 mục. Dùng một bản nhóm và bàn giao lần lượt, tải bản nháp sau mỗi lượt để tránh mất hoặc ghi đè phần người khác.
3. P3 cùng người phản biện kiểm trực tiếp 2 ứng viên trong `local/fixes_candidates.csv`, quyết định giữ hay loại từng ứng viên; chỉ đưa sửa đã có căn cứ vào `ket-qua/fixes.csv`. Chưa xác nhận thì giữ nguyên nhãn, không tích hoặc ghi thay là đã kiểm.
4. Mỗi người đọc/sửa phần cá nhân và exit ticket của mình; nhóm trình bày/chất vấn. Coach xác nhận nơi nộp hồ sơ chi tiết, thang điểm sửa và quyền đọc; từng người nộp LMS bằng tài khoản của mình. Sau khi có kết quả thật, cập nhật tổng hợp và chốt hai tag theo hướng dẫn dưới.

Vai: P1 Phạm Hải; P2 Phạm Văn Dương; P3 Nguyễn Nhật Hạ; P4 Lê Trần Phi Hùng. Mọi mã nguyên nhân vẫn tạm; evidence P1 đã thêm quan sát thực tế do Hải cung cấp, 30 mục khác giữ phân tích số ban đầu; không tự biến ô xác nhận thành bằng chứng đã xem LiDAR. Phần tự xác nhận trong bàn kiểm không phải xác thực danh tính hoặc điểm độ đúng của coach.

Mỗi người có [một prompt đầy đủ](prompts/day28/README.md) để dùng trong phiên AI riêng. Các prompt chia phạm vi tệp, ghi đúng 10 mục/chu kỳ phản biện, lệnh kiểm và đầu ra bàn giao. Phần số/soạn thảo có thể làm độc lập; phần T4 dùng một bản nhóm theo lượt, không nhập đè nhiều bản toàn mẫu cũ.

Phiên điều phối đã làm phần kỹ thuật của cả bốn prompt: kiểm 24 hàng số T2/48 tỉ lệ và 4 phép cộng ALL; audit T3; checker T4 40/40, fixes hiện 0/0 và ứng viên 2/2; kiểm PDF 6 trang và định danh/heading của 4 báo cáo, 4 exit ticket. Không chạy lại T2/T3 thật, không xem ảnh/điểm. Phiếu `local/roles/P1/` đến `P4/` có 10 mục phụ trách và 10 mục được giao phản biện mỗi người, evidence tạm và chỗ ghi quan sát ở mốc giao ban đầu; các quan sát P1 mới nằm trong bản nhóm và hồ sơ observation riêng; kèm biên bản kỹ thuật theo vai. Bốn ZIP `<vai>_DAY28_INTERNAL.zip` tại từng thư mục vai chứa prompt và hồ sơ nội bộ tương ứng, đã kiểm nội dung; không push hoặc chia sẻ công khai.

Đã soạn [lời dẫn trình bày](report/team/presentation_notes.md) 360 giây cho 5 slide chính, Q&A 120 giây và kế hoạch demo bonus riêng ≤120 giây. Đây là bản nháp chuẩn bị, không ghi nhận thành viên đã trình bày hoặc kiểm trực tiếp.

## P1 — Evaluation

T2: số đếm tổng hợp khớp, recall −3,5945 đpt, precision −0,9732 đpt; IoU 0,5 và consecutive IDSW giữ hướng suy giảm. T3: 19 lát trong 5 phân hoạch, mỗi nhóm GT=6816, TP v1=5683, TP v2=5438. Weighted 7231/8658→6762/8658, −5,4170 đpt. Class 5 mất ròng 210/245 TP giảm; không phải “85,7143% suy giảm do một nguyên nhân”. Kiểm lại các phép tính bằng `audit_aggregates.py`, không đọc pack.

## P2 — Triage và kiểm chứng

`offline_day28.py prepare` dùng `load_seq`, `match_all`, `build_episodes`, giữ mẫu hiện có và kiểm NHOM47/v2/IoU0,3/40 ID/membership; không đổi giao thức hoặc gọi lấy mẫu lại. Đã chạy trong phạm vi số chi tiết được người dùng xác nhận coach cho phép. SHA-256 mẫu được giữ để đối chiếu. Bàn kiểm chi tiết ở `local/day28_review.html`, không đưa lên repo công khai; không mở ảnh LiDAR trong AI.

Mặc định mã/evidence bắt đầu rỗng; `--draft` nạp phân tích có sẵn nhưng luôn đặt lại xác nhận người kiểm/phản biện. Đây là hành vi khi dựng ban đầu; không chạy lại `prepare --draft` trên bản đã có xác nhận. Bản hiện tại đã hợp nhất 10 quan sát thực tế P1 và giữ nguyên 30 mục khác của bản đã lưu. Có 40 mã tạm để nhóm rà lại: MDL/LBL/SNS/PRC=18/7/13/2, checker 40/40 đạt. Số đo gồm support, mật độ, khoảng cách, size/yaw, ID, IoU và track cùng lỗi; `co_eps` khác số track thực sự có sự kiện trong frame. Ít điểm hoặc mật độ thấp chưa tự phân biệt SNS với hộp nhãn sai.

Bàn kiểm còn đối chiếu số match/mất/mới có trên cùng GT giữa v1/v2 trong cửa sổ episode, sau khi kiểm GT giống nhau. Episode phía P chỉ dùng GT thật sự được khớp với dự đoán trong cửa sổ; FP không có GT đối ứng thì ghi rõ không có mẫu số, không biến FP thành FN. Track đồng thời có số L/P riêng; tổng hai phía không phải số vật lý duy nhất. Sửa mã/evidence sẽ xóa xác nhận cũ để người kiểm và phản biện kiểm lại.

| Giả thuyết | Cần đối chiếu trực tiếp offline | Phép đo phân biệt khi còn nhiều khả năng |
| --- | --- | --- |
| MDL | v1/v2 cùng GT/frame, support đủ, nhãn ổn định, lỗi class/ID theo track | Giữ GT, so mất/mới có match; kiểm class/khoảng cách tương đương và gap |
| LBL | LiDAR/ảnh và frame lân cận: size, yaw, class, ID nhãn | Kiểm hộp có bám vật thật; không lấy v2 làm chuẩn; ghi số đo trước/sau |
| SNS | Mật độ/điểm theo thời gian, khoảng cách và vùng che | So hộp lân cận cùng vùng và hai bản; kiểm liệu thiếu điểm đi cùng sai hộp |
| PRC | Timeline, timestamps, gap, nhiều track lỗi đồng thời | So tỉ lệ có mẫu số gần/ngoài gap cùng điều kiện; đối chiếu đồng bộ frame |

Chia 10 mục/người theo vị trí mẫu gốc, vòng phản biện như TEAM.md. Bàn kiểm có xác nhận thủ công, xuất bản nháp và nhập lại; không tự ghi localStorage, cần tải nháp thường xuyên. Xuất `triage.json` chính thức chỉ khi 40 mục có mã/evidence số/xác nhận và mỗi vai đã phản biện ≥5 mục người khác. Đặt bản xuất vào `ket-qua/` bằng người dùng; giữ mẫu 40 hiện có. Có thể nhập triage hợp lệ vào thẻ 3 của `error_triage.html`; giữ mã NHOM47, không chọn mẫu mới. Không sao chép số mà chưa đối chiếu. Với mã tạm, ghi giả thuyết còn lại và phép đo phân biệt.

`check --only triage` đã chạy thật trên tệp nội bộ: 40/40 đúng schema/mẫu, có số và phép đo phân biệt, không trùng/thiếu. Tất cả mã vẫn tạm; đã ghi nhận kiểm chéo theo xác nhận của Hải, chưa có điểm độ đúng từ coach. Không tự đánh dấu ô kiểm. Tổng hợp công khai và giới hạn nằm ở [numeric_review.md](report/team/numeric_review.md).

## P3 — Sửa nhãn và hai mốc nộp

T1: TEAM.md điền đúng bốn thành viên từ Day26/27; P3 kiêm Điều phối. T5: ưu tiên chỉ các trường hợp đã có bằng chứng LBL trực tiếp và được phản biện; cân nhắc phạm vi ảnh hưởng/độ chắc chắn/chi phí thao tác, không ưu tiên chỉ vì giúp v2 tăng TP. Không tự điền fixes từ loại episode hoặc từ nút đề xuất của giao diện.

Đã rà số T5: 2 ứng viên xóa nhãn ngắn gần trùng với track khác nằm riêng trong `local/fixes_candidates.csv`, checker 2/2 đạt. Chưa xác nhận vật/class/ID cần giữ qua dữ liệu trực tiếp nên không áp dụng hoặc đưa vào sửa đã xác nhận. `ket-qua/fixes.csv` hiện chỉ có header, 0 thao tác; không có điểm cải thiện hoặc điểm coach. Nhóm kiểm hai ứng viên trước khi chốt, không coi 0 thao tác là không có lỗi nhãn.

Checker mô phỏng membership trên bản sao: delete theo khoảng; merge hai track nhãn không chung frame; split sinh ID `30000 + số thứ tự dòng` (bắt đầu 1), các dòng sau dùng trạng thái đã thay. Đổi thứ tự dòng làm đổi ID split, phải kiểm lại. Size (0,25]m; yaw ±2π rad; class 1–5; frame phải thuộc timeline và track khi thao tác yêu cầu. Tối đa 30 dòng, header chính xác `op,seq,track,a1,a2,a3,a4`. Kiểm thêm tham số thừa và va chạm ID mới (nghiêm hơn UI, cần xử lý thủ công); không sửa dữ liệu nguồn. File chỉ header có thể hợp lệ kỹ thuật nhưng không chứng minh đã làm T5 hoặc không có lỗi nhãn.

Checklist `fixes-d28` (chưa thực hiện):

- [ ] Owner, quyền coach đọc và kênh nộp được Key Coach xác nhận.
- [ ] Mọi thao tác có căn cứ LiDAR/ảnh offline, số thứ tự và người kiểm/phản biện; ≤30 thao tác.
- [ ] Kiểm offline và bảng sửa trong UI không lỗi sau mọi thay đổi thứ tự; review mọi ID split.
- [x] Người dùng cho phép commit/push mã và hồ sơ tổng hợp; dùng danh sách đường dẫn cụ thể, không dùng `git add .`.
- [ ] Hồ sơ nộp cuối đủ T4/T5 và được chốt; nộp qua nơi nội bộ/private được coach duyệt.
- [ ] Chốt thời điểm tạo tag nộp sau khi đủ điều kiện; kiểm tag trên GitHub, không tự sửa lại mốc đã nộp.

## P4 — Báo cáo và phần con người còn thiếu

`group_report.md`, `decision.md` và 5 slide chính có baseline, lát, weighted, phân bố 40 mã tạm và Hold. Slide 4 tách phân tích số khỏi xác nhận trực tiếp. Slide 6 dùng kết quả chạy thật: 347/1763 track có cờ, 2,2833 s; chưa phải số lỗi đúng hoặc thời gian người kiểm tiết kiệm. Bốn báo cáo cá nhân ghi rõ phần kỹ thuật AI hỗ trợ; bốn bản nháp exit ticket có lý thuyết/số tổng hợp, cần từng người đọc, sửa, xác nhận và tự nộp. Không ghi nhận thay quan sát hay trải nghiệm cá nhân.

Trước `nop-d28`: bổ sung thống kê MDL/LBL/SNS/PRC đã kiểm (chỉ tổng hợp), căn cứ sửa và điểm coach; cập nhật báo cáo/decision/slide, chốt cá nhân và nơi nộp hồ sơ chi tiết. Người dùng đã cho phép push bản tiến độ, không coi việc đó là bằng chứng T4/T5 đã xong. Repo/tag hoàn tất khác với trình bày, exit ticket và LMS; chưa xác nhận các phần này.

## Lệnh còn lại (người dùng chạy offline)

Đã có bản nhóm lưu 10 quan sát P1. Mở bản đã lưu; không chạy `prepare --draft` vì lệnh đó đặt lại xác nhận:

```powershell
Start-Process .\local\day28_review.html
```

Nếu tab cũ còn mở từ trước hợp nhất, mở tệp mới `local/day28_review_P1_saved.html` để tránh nhầm với nội dung chưa lưu trong tab cũ. Bản hiện tại và lịch sử hợp nhất được mô tả tại [tiến độ kiểm T4](report/team/review_progress.md). Gói mới là `local/NHOM47_DAY28_PEER_CORRECTED_INTERNAL.zip`; các ZIP nháp cũ là ảnh chụp tiến độ trước khi nhận đủ quan sát P1.

Sau khi xuất T4/T5 vào đúng đường dẫn, kiểm tổng hợp và chạy prototype bonus nếu muốn:

```powershell
& .\.venv\Scripts\python.exe -X utf8 .\offline_day28.py check --only triage
& .\.venv\Scripts\python.exe -X utf8 .\offline_day28.py check
& .\.venv\Scripts\python.exe -X utf8 .\src\tinh-nang\track_health.py
```

`check` đã chạy trên triage 40 mục và fixes 0 thao tác, đạt kiểm kỹ thuật. Sau khi nhóm sửa/xác nhận, chạy lại để kiểm bản cuối. Chỉ chia sẻ số tổng hợp được coach cho phép, không đẩy bàn kiểm/track thật lên repo công khai. Phạm vi AI hiện cho số chi tiết theo xác nhận người dùng, vẫn không có ảnh LiDAR. Push mã/tổng hợp được phép; tag nộp chờ phản biện T4, căn cứ T5 và nơi nộp chi tiết.

Gói cục bộ `local/NHOM47_Day28_numeric_DRAFT_INTERNAL.zip` đã được chuẩn bị để nhóm kiểm nội bộ: mẫu gốc, triage 40 mã tạm, fixes 0 thao tác, 2 ứng viên đánh dấu NOT_APPROVED, nhật ký xác nhận còn trống và README. ZIP không có CSV nhãn nguồn/điểm/ảnh, không phải hồ sơ nộp cuối và không được push công khai. Đã kiểm 6 mục ZIP khớp đúng các tệp cục bộ.

Cập nhật kiểm chéo đã đính chính: Hạ và Dương mỗi người đã thảo luận/đối chiếu đủ 10 mục P1, đồng ý và không bổ sung theo xác nhận của Hải. Hùng kiểm 5 mục của Dương; chờ Dương cập nhật chi tiết, chưa biết 5 ID cụ thể và không tự chọn mục để tích. UI sửa người phản biện chính P1 thành Dương; biên bản bổ sung lưu 10 lượt của Hạ và tổng số 5 lượt của Hùng. Cần đối chiếu biên bản này khi kiểm xuất cuối. Phần phụ trách P2/P3/P4 và Hải phản biện mục người khác chưa được xác nhận hoàn tất. Các gói cũ giữ làm lịch sử, thông tin Hùng kiểm P1 đã được rút lại.
