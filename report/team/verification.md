# Kiểm chứng kỹ thuật và danh sách hồ sơ — NHOM47

**Đính chính hiện hành 16/12:** Hạ và Dương mỗi người phản biện 5 mục P1, không phải 10. Chưa có ID của hai tập 5, nên không khẳng định cả 10 mục đều kiểm chéo. Thông tin Hùng 5 P2 và bản chuyển lại 10/10 cần đối chiếu. Các mốc cũ bên dưới đã bị đính chính về số lượng/người kiểm; trạng thái hiện tại ở [review_progress.md](review_progress.md).
Ngày 15/12/2026 (GMT+7). Lượt đầu chỉ dùng mã công khai/số tổng hợp/giả lập. Sau đó người dùng xác nhận coach cho AI đọc số chi tiết hộp/track/episode, vẫn không xem ảnh LiDAR: đã đọc bảng số bằng API, phân tích mẫu 40 và tạo triage mã tạm, fixes 0 thao tác. Không mở ảnh, tệp điểm BEV hoặc trình xem LiDAR. Không setup/cài thư viện/chạy lại T2/T3 thật/tạo lại mẫu. Người dùng đã cho phép push mã/hồ sơ tổng hợp; bản trước đã đẩy ở commit `efd6a22`, không có tag nộp.

## Kết quả đã chạy

| Phép kiểm | Kết quả | Giới hạn |
| --- | --- | --- |
| `python tests/test_run_t3.py -q` bằng `.venv` | 24/24 đạt | Dữ liệu giả lập; không xác nhận pack thật |
| `python tests/test_offline_day28.py -q` bằng `.venv` | 28/28 đạt | Giả lập; kiểm nhập draft, đặt lại xác nhận và bộ lọc/tiến độ của cả vai phụ trách lẫn phản biện |
| JavaScript bàn kiểm, Node `--check` | Đạt trong bộ test offline | Kiểm cú pháp mã sinh, không phải mọi hành vi trình duyệt |
| Trình duyệt Chrome trên 40 mục giả lập | Đạt trong bộ test offline | Chặn thiếu xác nhận; xuất đúng schema; sửa nội dung làm mất xác nhận cũ. Đảo thứ tự ưu tiên vẫn lọc đúng 10 mục/vai; mục sửa trở lại danh sách chưa xong; lưu nháp giữ cả 40 và xuất vẫn kiểm toàn mẫu |
| Parity checker fixes với `fixErrors/checkFixRows` giao diện gốc | Đạt trên chuỗi giả lập merge/split/yaw/ID không còn tồn tại | Không chứng minh mọi trường hợp hoặc chất lượng sửa nhãn; tham số thừa/va chạm ID được kiểm nghiêm hơn UI |
| `python audit_aggregates.py` | 5 phân hoạch, 130 tỉ lệ, 30 hàng thời gian khớp; weighted 7231/8658 và 6762/8658 | Chỉ đọc `slices.md`; không tái đánh giá nguồn |
| `py_compile` 7 tệp Python | Đạt | Cú pháp, không phải chạy dữ liệu thật |
| `track_health.py --demo` | 3 track, 2 có cờ; 1 size, 1 yaw, 1 khoảng thiếu, 1 IDSW | Hoàn toàn giả lập, không phải hiệu quả lab |
| `build_present.py --pdf` | PDF hiện tại 6 trang, 163114 byte, 5 slide chính + 1 bonus; không ảnh raster | Đã cập nhật 10 quan sát P1, T4 mã tạm và bonus bảng số thật; không thay trình bày/QC |
| Bố cục Chrome của 6 slide | Nội dung kết thúc trước footer, không tràn; lượt hiện tại đo vị trí nội dung cả 6 slide trong Chrome | Kiểm bố cục chỉ dùng HTML tổng hợp; không mở LiDAR |
| Đọc lại UTF-8, tên/MSSV, placeholder kỹ thuật, khoảng trắng | Đạt | Các trường chờ T4/T5/cá nhân được ghi rõ, không coi là hoàn tất |
| Git diff/nguồn được bảo vệ, kiểm staged và chữ ký khóa/token trên các tệp tự tạo | Không thay evalkit/UI/template/quy tắc/requirements; không có tệp staged hoặc mẫu khóa/token trong phạm vi kiểm | Không suy ra quyền owner/coach hoặc hiệu lực tag từ kiểm này |

Tổng cộng **52/52 bài kiểm thử giả lập đạt**. Lượt bổ sung bộ lọc đã chạy lại 28 kiểm offline, 24 kiểm T3 giả lập và audit số tổng hợp; không chạy T2/T3 trên dữ liệu thật. Không chạy toàn bộ `tests/test_evalkit.py`; chỉ chạy các phép đối chiếu cần cho T4/bonus trong phạm vi mới. Cảnh báo Git LF→CRLF ở Markdown là chuẩn hóa xuống dòng. `local/` và các bản xuất chi tiết đều ignored, không stage/push. Tệp mẫu gốc đã đọc trong phạm vi được phép, SHA-256 không đổi; nhãn nguồn giữ nguyên.

## Kiểm trên số liệu thật trong phạm vi mới

| Phép kiểm | Kết quả | Giới hạn |
| --- | --- | --- |
| `offline_day28.py prepare --draft ket-qua/triage.json` | Dựng bàn kiểm từ mẫu gốc và 40 mã/evidence số, đặt lại mọi xác nhận trực tiếp/phản biện | Không tạo mẫu mới, không xác nhận thay con người |
| `offline_day28.py check --only triage` và `check` | 40/40 mục đúng mẫu/schema/evidence số, không thiếu/trùng; fixes 0/0 thao tác hợp lệ | T4 đều mã tạm; không phải độ đúng coach hoặc chứng cứ đã kiểm LiDAR |
| Hai ứng viên sửa nội bộ | 2/2 qua checker thứ tự; không đưa vào fixes đã chọn | Cần xác định vật/class/ID giữ; không áp dụng vào nguồn |
| Track Health Monitor trên 5 sequence | 1763 track; 347 có cờ; size=398, yaw=137, thiếu frame=2, IDSW=94 | Cờ không đồng nghĩa lỗi nhãn; một track có thể nhiều cờ |
| Một lượt có đo thời gian | 2,2833 s, 772,14 track/s gồm đọc/matching/xuất HTML | Một lượt trên máy hiện tại, không phải precision hoặc thời gian người kiểm tiết kiệm |
| Phép thử PRC chẩn đoán | Cùng 92 dự đoán trong cửa sổ 7 frame: 6/92 khớp nhãn cùng frame, 92/92 khớp nhãn frame trước | Mẫu số phía dự đoán; chưa bù ego, không sửa matching/baseline hoặc kết luận chắc chắn lệch frame |
| SHA-256 nguồn số và mẫu | 25 tệp CSV/ego giữ nguyên; mẫu cố định giữ nguyên | Chỉ băm tệp số được phép, không đọc/băm ảnh hoặc điểm BEV |
| Gói nháp nội bộ | ZIP 6 mục, 8327 byte; `testzip` đạt và nội dung khớp byte với tệp cục bộ | Có ID nội bộ, không push; fixes ứng viên tách khỏi fixes 0 thao tác; không phải hồ sơ cuối |

Mọi tệp chi tiết và ánh xạ quyết định theo episode nằm tại máy nhóm. Công khai duy nhất thống kê trong [numeric_review.md](numeric_review.md). 40 mã tạm=18 MDL+7 LBL+13 SNS+2 PRC. Ở mốc phân tích số ban đầu chưa có xác nhận con người; hiện đã lưu 10 quan sát P1 do Hải trực tiếp cung cấp, ở mốc lưu đó phản biện chéo bằng 0; cập nhật sau đó đã ghi nhận Hạ/Hùng cùng đối chiếu 10 mục P1 theo xác nhận của Hải. Xem [tiến độ hiện tại](review_progress.md).

## Bổ sung bốn prompt và thực hiện phần kỹ thuật theo vai

Người dùng yêu cầu một prompt chi tiết cho mỗi thành viên và làm tiếp phần có thể thực hiện. Đã tạo `prompts/day28/README.md` cùng bốn prompt độc lập P1–P4, phân phạm vi tệp và vòng phản biện theo TEAM. Không chạy bốn phiên AI cùng ghi triage hoặc commit; kiểm kỹ thuật trong phiên điều phối, giữ phần kiểm con người chưa xác nhận.

| Vai | Công việc đã thực hiện trong lượt này | Kết quả/giới hạn |
| --- | --- | --- |
| P1 | Đối soát độc lập 4 bảng số lịch sử trong metrics bằng phân số; audit báo cáo slices | 24 hàng, 48 tỉ lệ và 4 phép cộng ALL đạt; T3 5 phân hoạch/130 tỉ lệ/30 hàng thời gian đạt. Không chạy lại T2/T3 trên pack. |
| P2 | Checker trên triage hiện có; tạo phiếu phân công từ mẫu cố định cho cả 4 vai | 40/40 đúng mẫu/schema. Mỗi vai 10 mục phụ trách + 10 mục được giao phản biện; cần kiểm ≥5 mục phản biện. Mã/evidence tạm được giữ, không tạo xác nhận. |
| P3 | Checker trên fixes hiện có và 2 ứng viên, trạng thái sao chép từ API chính thức | Fixes 0/0, ứng viên 2/2 hợp lệ kỹ thuật; nhãn gốc không sửa, ứng viên vẫn NOT_APPROVED và thiếu căn cứ trực tiếp. |
| P4 | Soạn lời dẫn slide, kiểm PDF hiện có và hồ sơ cá nhân | 5 slide chính 360 giây + Q&A 120 giây; demo bonus riêng ≤120 giây. Ở lượt soạn prompt: PDF 6 trang/163179 byte/không raster; 4 báo cáo đúng tên/MSSV/heading, 4 exit ticket có 3 câu. Không dựng lại PDF khi slide không đổi, không xác nhận trình bày thay người. |

Phiếu chi tiết và biên bản theo vai nằm ở `local/roles/`, bị Git bỏ qua. Đã đóng 4 gói ZIP nội bộ theo danh sách tệp cụ thể: prompt, phiếu kiểm và kết quả kỹ thuật của đúng vai; kiểm CRC và từng entry khớp byte với nguồn. Không có nhãn nguồn, ảnh hoặc tệp điểm trong ZIP. Các gói có ID/evidence theo episode nên không push/chia sẻ công khai. Prompt và lời dẫn công khai đã kiểm UTF-8, đường dẫn và không chứa ID episode thật trong mẫu.

Lượt này chỉ thêm tài liệu và hồ sơ cục bộ; không đổi mã đánh giá/công cụ, nên không chạy lại 52 kiểm thử giả lập đã đạt ở lượt trước. Các phép kiểm mới là đối soát tài liệu, schema/thứ tự trên bản hiện tại và kiểm gói bàn giao, không phải điểm coach hoặc kiểm trực tiếp của thành viên.

## Phạm vi phát hành đã được phép

Ngày 15/12/2026, người dùng xác nhận nhóm đồng ý và yêu cầu push. `gh repo view` xác nhận đúng repo NHOM47, visibility PUBLIC, viewerPermission ADMIN, nhánh mặc định main; remote main khớp HEAD ban đầu `38e15f3e0b464d27388055fb0954ebce2ce1908c`. Phát hành theo danh sách tệp cụ thể gồm mã, báo cáo tổng hợp, phân công và PDF; loại `student_pack/`, `local/`, sample/triage/fixes thật khỏi commit. `.gitignore` được cập nhật cho phạm vi repo công khai, không sửa giao thức evalkit. Đồng ý push không được ghi thành xác nhận đã phân loại hoặc xem LiDAR.

## File tạo/cập nhật và file kiểm thử giữ lại

- `.gitignore`, `README.md`: phạm vi công khai, trạng thái lab và bảo vệ bản xuất chi tiết.
- `TEAM.md`, `DAY28_HANDOFF.md`: nhận diện thật từ Day26/27, phân vai và checklist.
- `ket-qua/metrics_repro.md`, `ket-qua/slices.md`: đối soát T2/T3 và phân tích tổng hợp; sửa dấu `|` trong công thức gap để bảng Markdown không vỡ cột.
- `run_t3.py`: sửa biểu diễn công thức gap/escape dấu `|` khi xuất bảng; giữ nguyên giao thức. `tests/test_run_t3.py` được giữ và chạy lại trên giả lập.
- `offline_day28.py`, `tests/test_offline_day28.py`: bàn kiểm T4, xác nhận/nhập/xuất, kiểm triage và fixes theo thứ tự.
- `audit_aggregates.py`: đối soát chỉ trên báo cáo tổng hợp.
- `report/team/group_report.md`, `ket-qua/decision.md`: phần độc lập đã điền; nguyên nhân/T5/coach còn chờ.
- `report/team/2A202604047_PhamHai.md`.
- `report/team/2A202603332_PhamVanDuong.md`.
- `report/team/2A202603325_NguyenNhatHa.md`.
- `report/team/2A202603353_LeTranPhiHung.md`: bốn bản theo template, không xác nhận đóng góp cá nhân thay thành viên.
- `build_present.py`, `report/team/present.html`, `ket-qua/present.pdf`: nguồn và PDF 6 slide.
- `ket-qua/cvat_features.md`, `src/tinh-nang/track_health.py`, `src/tinh-nang/README.md`: 6 đề xuất và prototype bonus đã kiểm giả lập.
- `report/team/rubric_status.md`, `report/team/verification.md`: đối chiếu rubric, kết quả và tồn đọng.
- `report/team/numeric_review.md`: tổng hợp T4 tạm, rà T5 và benchmark bảng số thật; không chứa ID episode/track.
- Bốn `report/team/exit_ticket_<MSSV>_<HoTen>.md`: bản nháp lý thuyết/số tổng hợp, từng người đọc/sửa/xác nhận và tự nộp; không ghi nhận trải nghiệm hoặc nộp bài thay cá nhân.
- `prompts/day28/README.md`, bốn `prompts/day28/P1_...md` đến `P4_...md`: prompt độc lập và cách bàn giao không ghi đè.
- `report/team/presentation_notes.md`: lời dẫn, lịch nói và câu hỏi chuẩn bị, chưa ghi nhận hoạt động trình bày.

## Việc bắt buộc cần con người

P2 cùng nhóm rà lại 40 mã tạm, phản biện ít nhất 5 mục/người và chốt giả thuyết còn cạnh tranh. P3 kiểm trực tiếp hai ứng viên và các tình huống LBL, chỉ chuyển sửa đã có căn cứ vào fixes, nhận điểm coach. Cá nhân đọc/sửa/xác nhận báo cáo và bản nháp exit ticket, không nhận phần Codex làm thành quan sát của mình. Key Coach xác nhận nơi nộp chi tiết/quyền truy cập; chốt hồ sơ trước tag. Trình bày, chất vấn và LMS chưa xác nhận. Bonus đã chạy bảng số thật, còn kiểm tay/đo hiệu quả người kiểm và demo ≤2 phút.

Các lệnh tiếp theo nằm trong [DAY28_HANDOFF.md](../../DAY28_HANDOFF.md); không yêu cầu chạy lại các bước đã hoàn thành.

## Mốc hợp nhất quan sát P1 trước khi nhận xác nhận kiểm chéo

Đã đối chiếu lại 40/40 episode bằng API chính thức: 262 dòng ngữ cảnh GT và 330 cặp dự đoán khớp đều phù hợp hồ sơ; 25 tệp số nguồn không đổi trước/sau. Đây là kiểm số, không phải phản biện con người. Đã hợp nhất 10 quan sát Hải cung cấp với bản nháp đã tải, giữ nguyên 30 mục còn lại, mẫu và fixes; sao lưu bản trước hợp nhất. Bản nháp có 40 mục, 10 trạng thái P1 và 0 phản biện, các mã nguyên nhân vẫn tạm. AI không mở LiDAR. Hồ sơ chi tiết và nguồn ghi nhận ở local/, không push.

Sau hợp nhất đã chạy lại checker: T4 40/40 hợp lệ, T5 0/0; không coi đây là xác nhận chất lượng. Chrome mở bản kiểm đã lưu và xác nhận P1=10/10, ba vai còn lại=0 hồ sơ đã nhận, phản biện=0; bản nháp vẫn đủ 40. Dựng lại PDF 6 trang/162350 byte/không ảnh raster, đo bố cục cả sáu trang trong Chrome không chạm footer. Gói bàn giao mới có 23 entry/66195 byte, kiểm CRC và nội dung từng entry khớp byte nguồn; không chứa student_pack, ảnh hoặc tệp điểm, không push. Các ZIP cũ được giữ nguyên. Thay đổi lượt này là nội dung và tài liệu; không chạy lại bộ 52 kiểm thử công cụ vì không đổi logic công cụ.

## Ghi nhận thảo luận trên lớp

Hải xác nhận Hạ và Hùng cùng thảo luận cả10 mục P1, thống nhất và không có ý kiến bổ sung. Đã ghi nguồn là xác nhận của Hải, lưu20 lượt người–mục trên10 episode duy nhất; không bịa trích dẫn, thời lượng hoặc kết luận nguyên nhân cuối. Giao diện người phản biện chính ghi Hùng10 mục;10 lượt bổ sung của Hạ được giữ trong biên bản riêng và tiến độ tổng hợp, vẫn đáp ứng mức tối thiểu5 mục người khác theo yêu cầu bài. Không yêu cầu lặp lại lượt thực tế để khớp vòng phân công dự kiến; cần đối chiếu biên bản này khi kiểm xuất cuối. Chưa nhận xác nhận Hải phản biện mục của Dương hoặc phần phụ trách P2/P3/P4.

Chrome xác nhận bản nháp vẫn40 mục,10 phụ trách P1,10 cờ phản biện chính P4;30 mục khác và mọi mã/evidence giữ nguyên. Bố cục6 slide vẫn không chạm footer. PDF mới6 trang/162472 byte/không raster. Gói mới24 entry/67954 byte, CRC và từng entry khớp; gói trước giữ nguyên. Không đổi logic công cụ hoặc chạy lại T2/T3; nguồn số và mẫu không đổi, không xem LiDAR.

## Đính chính người kiểm theo xác nhận mới nhất

Hải sửa người kiểm P1 từ Hùng thành Dương; Hạ giữ nguyên. Biên bản hiện hành ghi Dương10 mục P1, Hạ10 mục P1, Hùng5 mục P2 chờ ID/chi tiết từ Dương. Lưu25 lượt người–mục được báo,20 lượt có đủ ID và5 lượt chưa có ID. Không chọn tùy ý5 mục, không đánh dấu hoàn tất phần phụ trách P2. Đã sao lưu biên bản/HTML trước sửa; nguyên nhân/evidence,40 mục mẫu và30 mục khác không đổi. Không chạy lại T2/T3 hoặc xem LiDAR.

Chrome xác nhận40 mục,10 phụ trách P1,10 cờ phản biện chính thuộc P2 Dương,0 cờ thuộc P4 Hùng và0 xác nhận phụ trách của ba vai còn lại.10 lượt Hạ và5 lượt Hùng được giữ riêng trong biên bản, không bị bỏ. PDF6 trang/162475 byte/không raster, bố cục6 trang không chạm footer. Gói mới24 entry/68488 byte, CRC và nội dung khớp; giữ gói trước làm lịch sử đã bị đính chính. Không đổi logic công cụ; không chạy lại52 kiểm thử giả lập đã đạt trước đây.

## Đính chính số lượng và bàn giao P1 — 16/12/2026

Hải sửa lại Hạ và Dương mỗi người phản biện5 mục P1, không phải10. Chưa nhận5 ID của từng người, không biết hai tập có trùng nhau hay không; rút lại khẳng định10 mục duy nhất đều được kiểm chéo. Bỏ10 cờ phản biện từng mục bị gán quá, giữ nguyên10 xác nhận phụ trách P1 và nguyên nhân/evidence. Biên bản giữ5 lượt/người theo số lượng; không coi cờ bằng0 là họ chưa thực hiện. Hùng5 P2 và thông tin Hùng ghi10/10 đang cần đối chiếu phạm vi, chưa chốt thay.

Đã chuẩn bị local/draft_Hai.json đúng byte bản Hải sau sửa:40 ID duy nhất, P1 checked10/10,30 dòng khác giữ nguyên. Kiểm JSON, mã/evidence có số, SHA-256 theo biên nhận và mẫu cố định không đổi đều đạt. Chỉ phần P1 dùng để hợp nhất theo chủ mục; không đọc/nhập các bản T4 riêng, không tự gộp hoặc gửi qua kênh nội bộ. Dương giữ việc hợp nhất và trả một bản nhóm duy nhất.

Trong lúc làm có2 commit công khai của P4 trên remote; đã cập nhật nhánh theo fast-forward, giữ báo cáo cá nhân P4 khớp byte nguồn remote và giữ thông tin P4 tự báo10/10 phụ trách/phản biện trong các báo cáo tổng hợp. Không dùng nguồn này để tự quyết định phạm vi khi có mâu thuẫn. Nguồn/phạm vi và các số của từng bản phải được Dương đối chiếu khi hợp nhất.

Chrome xác nhận bản Hải40 mục, P1 phụ trách10/10,0 cờ phản biện từng mục chưa được ánh xạ;6 slide không chạm footer. PDF6 trang/162369 byte/không raster. Không đổi logic công cụ hoặc evalkit/UI gốc; không chạy lại T2/T3, không xem LiDAR hoặc sửa nhãn nguồn. Các mốc kiểm chứng và ZIP cũ giữ làm lịch sử, không dùng làm trạng thái hiện tại.

## Sửa bằng chứng theo góp ý Hùng — 16/12/2026

Đã biên tập6 bằng chứng P1 từ quan sát thực tế của Hải; một đoạn frame thiếu mô tả được Hải xác nhận thêm trong hội thoại trước khi ghi. Không bịa quan sát cho các frame chưa được báo. Một mục còn chưa chắc giữa BEV và support được ghi rõ chưa chắc, bỏ tích xác nhận; giữ nguyên mã cũ như giả thuyết tạm, không thêm mã ngoài schema.9 xác nhận khác giữ theo quan sát đã ghi, không đặt cờ phản biện thay người đọc bản sửa. Có góp ý Hùng trên6 mục không đồng nghĩa đã chốt tổng phạm vi kiểm5 P2 hay10/10.

Đã kiểm so với bản sao trước sửa: bản nháp đủ40 ID, đúng6 dòng đổi,34 dòng khác và40 mã nguyên nhân giữ nguyên; chỉ1 cờ phụ trách mở lại, hiện P1=9/10. SHA-256 bản bàn giao khớp biên nhận và đúng byte bản Hải; mẫu cố định không đổi. Checker triage40/40 đạt schema/evidence, chưa xác nhận nguyên nhân hoặc đủ điều kiện nộp. Bản10/10 trước được sao lưu và thay bằng bản sau góp ý. Dương giữ hợp nhất theo chủ mục; không nhập các bản T4 riêng.

Chrome xác nhận40 mục, P1=9/10,0 cờ phản biện sau sửa; mục mở lại có trạng thái chưa chắc và chưa tích. Bố cục6 slide không chạm footer. PDF6 trang/163114 byte/không raster. Chỉ sửa nội dung, không đổi logic công cụ; không chạy lại52 kiểm thử giả lập, không setup hoặc chạy lại T2/T3, không xem LiDAR và không sửa nhãn nguồn.

## Nhận bản nhóm và ghi5 lượt P1 kiểm P2 — 16/12/2026

Đã kiểm bản nhóm Dương gửi đúng40 ID mẫu,29 cờ phụ trách,14 cờ phản biện, P2/P3 mỗi vai10/10;6 bằng chứng Hải sửa được giữ đúng text và mục mở lại vẫn chưa tích. Sao lưu bản trước nhập và giữ nguồn Downloads nguyên byte.

Hải trực tiếp mô tả5 mục P2; đã ghi nguồn quan sát và biên tập nhận xét riêng.2 mục còn chưa chắc, không khẳng định đồng ý mọi kết luận của P2. Không tự coi điểm ở mức khung là support trong hộp hoặc vị trí hộp giữ nguyên là không đổi ID. Đã lưu5 cờ phản biện theo nghĩa đã xem; JSON chính thức không chứa trường nhận xét nên có tệp Markdown bắt buộc gửi kèm để giữ các giới hạn này.

Đối chiếu bản trả với nguồn:40 ID giữ nguyên, chỉ5 peer_checked false→true;40 root_cause/evidence/checked không đổi, mọi14 cờ phản biện cũ giữ nguyên. Tổng29 cờ phụ trách/19 phản biện, P1 phụ trách9/10 và kiểm chéo5 mục, P2/P3 phụ trách10/10. SHA-256 nguồn/đầu ra/nhận xét khớp biên nhận; nguồn không đổi. Chrome kiểm bộ lọc P1/phản biện, tiến độ5,2 trạng thái chưa chắc, xuất vẫn đủ40 dòng khớp nội dung hiện tại. Không sửa logic công cụ, không chạy lại52 kiểm thử giả lập hoặc T2/T3, không xem LiDAR. Các đầu ra chi tiết chỉ ở local/ và Downloads, không push.

Lượt này chỉ cập nhật hồ sơ tiến độ/cá nhân/điều phối; PDF vẫn là mốc trước, không dựng lại vì chưa có kết quả T4/T5 cuối. Không chấm điểm, tạo tag hoặc suy các nhánh đã hợp nhất hoàn toàn.
