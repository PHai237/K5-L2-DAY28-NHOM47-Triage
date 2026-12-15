# Kiểm chứng kỹ thuật và danh sách hồ sơ — NHOM47

Ngày 15/12/2026 (GMT+7). Chỉ dùng mã nguồn công khai, số tổng hợp đã được người dùng cung cấp/chạy offline và dữ liệu giả lập. Không đọc `student_pack`, `sample40.json`, `triage.json`, `fixes.csv` thật, ảnh LiDAR hoặc dữ liệu chi tiết trong AI. Không setup/cài thư viện/chạy lại T2/T3 thật/tạo lại mẫu 40. Lượt chuẩn bị trước chưa commit/push/tag; lượt tiếp tục đã được người dùng cho phép commit/push mã và hồ sơ tổng hợp, chưa tạo tag nộp.

## Kết quả đã chạy

| Phép kiểm | Kết quả | Giới hạn |
| --- | --- | --- |
| `python tests/test_run_t3.py -q` bằng `.venv` | 24/24 đạt | Dữ liệu giả lập; không xác nhận pack thật |
| `python tests/test_offline_day28.py -q` bằng `.venv` | 25/25 đạt | Dữ liệu giả lập; không xác nhận T4/T5 thật |
| JavaScript bàn kiểm, Node `--check` | Đạt trong bộ test offline | Kiểm cú pháp mã sinh, không phải mọi hành vi trình duyệt |
| Trình duyệt Chrome trên 40 mục giả lập | Đạt trong bộ test offline | Chặn thiếu xác nhận; xuất đúng schema; sửa nội dung làm mất xác nhận cũ |
| Parity checker fixes với `fixErrors/checkFixRows` giao diện gốc | Đạt trên chuỗi giả lập merge/split/yaw/ID không còn tồn tại | Không chứng minh mọi trường hợp hoặc chất lượng sửa nhãn; tham số thừa/va chạm ID được kiểm nghiêm hơn UI |
| `python audit_aggregates.py` | 5 phân hoạch, 130 tỉ lệ, 30 hàng thời gian khớp; weighted 7231/8658 và 6762/8658 | Chỉ đọc `slices.md`; không tái đánh giá nguồn |
| `py_compile` 7 tệp Python | Đạt | Cú pháp, không phải chạy dữ liệu thật |
| `track_health.py --demo` | 3 track, 2 có cờ; 1 size, 1 yaw, 1 khoảng thiếu, 1 IDSW | Hoàn toàn giả lập, không phải hiệu quả lab |
| `build_present.py --pdf` | PDF 6 trang, 163608 byte, 5 slide chính + 1 bonus; không ảnh raster | Không thay xác nhận trình bày/T4/T5 |
| Bố cục Chrome của 6 slide | Nội dung kết thúc trước footer, không tràn; đã xem ảnh slide 3 và 6 | Ảnh xem trước từ HTML số tổng hợp/giả lập, không phải ảnh LiDAR |
| Đọc lại UTF-8, tên/MSSV, placeholder kỹ thuật, khoảng trắng | Đạt | Các trường chờ T4/T5/cá nhân được ghi rõ, không coi là hoàn tất |
| Git diff/nguồn được bảo vệ, kiểm staged và chữ ký khóa/token trên các tệp tự tạo | Không thay evalkit/UI/template/quy tắc/requirements; không có tệp staged hoặc mẫu khóa/token trong phạm vi kiểm | Không suy ra quyền owner/coach hoặc hiệu lực tag từ kiểm này |

Tổng cộng **49/49 bài kiểm thử giả lập đạt**, đã chạy lại trước khi chuẩn bị push. Không chạy `tests/test_evalkit.py` vì có bài có thể tự đọc pack thật. Cảnh báo Git LF→CRLF ở Markdown chỉ là chuẩn hóa xuống dòng, không phải lỗi test. `local/` được kiểm là ignored. Tệp mẫu 40 đã có từ trước; không mở, stage hoặc sửa tệp này trong phiên, đã bổ sung ignore cho bản xuất chi tiết vì repo công khai.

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

## Việc bắt buộc cần con người

P2 kiểm 40 mục cố định, mã/bằng chứng thật và giả thuyết cạnh tranh; cả nhóm phản biện ít nhất 5 mục/người. P3 kiểm LiDAR/ảnh trực tiếp từng sửa, hoàn thiện ≤30 thao tác, chạy checker và nhận điểm coach. P4 cập nhật số nguyên nhân đã xác nhận, căn cứ T5, điều kiện quyết định và slide; từng thành viên xác nhận đóng góp/điều học. Key Coach xác nhận nơi nộp chi tiết và quyền truy cập, chốt hồ sơ cuối trước các tag nộp. Trình bày, chất vấn, exit ticket và LMS vẫn chưa xác nhận. Bonus B còn cần chạy thật, đo hiệu quả và demo ≤2 phút.

Các lệnh tiếp theo nằm trong [DAY28_HANDOFF.md](../../DAY28_HANDOFF.md); không yêu cầu chạy lại các bước đã hoàn thành.
