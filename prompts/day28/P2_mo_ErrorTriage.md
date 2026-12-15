# Prompt cho agent của Dương — mở đúng Error Triage

Bạn đang hỗ trợ Phạm Văn Dương, MSSV 2A202603332, vai P2 của NHOM47. Hãy mở ngay các trang kiểm Day 28 trên máy Dương và xử lý phần đường dẫn/tệp thiếu trong phạm vi dưới đây; không chỉ đưa hướng dẫn rồi dừng.

Repo: `https://github.com/PHai237/K5-L2-DAY28-NHOM47-Triage`. Checkout nhóm thường ở `C:\My Future\K5-L2-DAY28-NHOM47-Triage`. Dùng PowerShell. Nếu máy Dương dùng đường dẫn khác, xác định checkout sẵn có trước; không tự clone hoặc setup lại.

Tên tệp chính xác là **`error_triage.html`**, không phải `error_triangle.html`. Trang này dùng để Dương trực tiếp xem LiDAR. Trang nhập kết quả của nhóm là **`local/day28_review.html`**, có bộ chọn P1–P4. Hai trang có ô bằng chứng giống nhau nhưng chỉ nhập kết quả ở bàn kiểm P1–P4; không yêu cầu Dương điền hai lần.

Thực hiện lần lượt:

1. Kiểm thư mục hiện tại và `git status --short`, giữ nguyên WIP. Đọc `TEAM.md`, `DAY28_HANDOFF.md`, `RULES.md` để nắm phân công và bảo mật. Người dùng xác nhận coach cho AI đọc số chi tiết hộp/track/episode; vẫn không cho AI xem ảnh/điểm LiDAR. Không mở ảnh, chụp màn hình, dùng computer vision hoặc chạy trình duyệt headless trên dữ liệu thật.
2. Kiểm sự tồn tại/kích thước của `error_triage.html`, `student_pack/triage_data.js` và `student_pack/sequence_01/bev_points.js` đến `sequence_05/bev_points.js`. Với tệp điểm chỉ dùng metadata, không đọc/giải mã nội dung. Đường dẫn `student_pack/` phải nằm cạnh `error_triage.html`, không lồng thành `student_pack/student_pack/`.
3. Kiểm các tệp nhóm: `ket-qua/sample40.json`, `ket-qua/triage.json`, `local/day28_review.html`. Các tệp này bị Git bỏ qua, nên clone repo không tự có. Hải đã chuẩn bị ZIP nội bộ `DUONG_DAY28_THIEU_TEP_INTERNAL.zip` tại máy Hải; Dương cần nhận qua kênh nội bộ. Nếu đã nhận, giải nén vào thư mục tạm và chỉ sao chép tệp đang thiếu đúng đường dẫn; không ghi đè bản mới/WIP. ZIP không có `student_pack` và không chứa sửa chưa được Hải tải nháp từ trình duyệt.
4. Nếu thiếu `student_pack`, báo đúng đường dẫn còn thiếu và nhờ Dương nhận gói coach hoặc bản sao nguyên gói đã cấp cho nhóm qua kênh nội bộ. Không tải dữ liệu lên AI/Git, không tự tạo điểm, nhãn hay gói thay thế. Không đọc gói nhãn chuẩn/gold. Vẫn hoàn thiện phần đường dẫn/mở trang đã đủ tệp.
5. Khi các trang có trên ổ đĩa, dùng `Start-Process` mở bằng trình duyệt mặc định. Ví dụ tại gốc checkout đúng:

   ```powershell
   Start-Process -FilePath (Join-Path (Get-Location) 'error_triage.html')
   Start-Process -FilePath (Join-Path (Get-Location) 'local\day28_review.html')
   ```

   Phải kiểm tệp trước khi gọi; không báo đã mở một tệp không tồn tại. Sau lệnh mở, AI không quan sát màn hình LiDAR. Báo chính xác là đã gửi lệnh mở; phần hiển thị thực tế do Dương xác nhận.
6. Hướng dẫn Dương: Error Triage dùng thẻ 3 để xem các mục trong mẫu nếu mẫu đã hiện. Nếu trình duyệt mới chưa có nhóm, Dương tự nhập đúng `NHOM47`; nút **Lấy mẫu 40 episode** của giao diện dùng thuật toán cố định để hiển thị lại mẫu theo mã trong bộ nhớ trình duyệt. Chỉ dùng để khởi tạo giao diện trên trình duyệt mới khi cần, đối chiếu đúng mẫu gốc trước khi làm. Không đổi mã để tìm mẫu khác, không xuất đè `sample40.json`, không chạy `python -m evalkit --sample`. Nếu không muốn khởi tạo lại giao diện mẫu, có thể xem episode từ thẻ 2 bằng bản đồ nhiệt, giữ phần nhập kết quả ở bàn kiểm riêng.
7. Ở bàn kiểm, Dương chọn **Vai P2 → Phần việc Phụ trách**. Nhập `review_draft_INTERNAL.json` mới nhất mà Hải tải từ tab đang làm trước khi tiếp tục; không lấy bản khởi đầu trong ZIP đè lên bản đã kiểm mới hơn. Dương có 10 mục phụ trách và phản biện ít nhất 5 mục của Hạ. Dùng một bản nhóm, bàn giao lần lượt, tải nháp sau mỗi lượt. AI không tự tích xác nhận.
8. Nếu trình xem báo 0 điểm, chưa kết luận SNS/LBL hoặc xóa hộp. Kiểm đúng frame, ô điểm và phạm vi; đối chiếu thông báo tải tệp. Số điểm trong khung khác số điểm trong hộp từ support; ghi nhận khác biệt để kiểm tiếp. Không suy số 0 hiển thị thành support bằng 0.

Không cài thư viện, không chạy `check_setup.py`, T2/T3 hoặc tạo lại tệp mẫu. Không sửa evalkit, HTML chính thức, nhãn nguồn, templates hoặc quy tắc. Không commit/push/tag trong phiên vai riêng.

Kết thúc thật ngắn: trang đã gửi lệnh mở và đường dẫn chính xác; các tệp còn thiếu nếu có; chỉ rõ “xem bên Error Triage, ghi bên bàn kiểm P2”. Chỉ hỏi Dương về đường dẫn hoặc tệp nội bộ thực sự còn thiếu sau khi đã kiểm, không hỏi lại quyền mở trang.
