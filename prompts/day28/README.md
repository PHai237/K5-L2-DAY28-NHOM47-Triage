# Prompt riêng cho bốn thành viên — NHOM47

Mỗi người mở đúng tệp của mình, sao chép **toàn bộ prompt** vào phiên AI có quyền đọc checkout Day 28 của nhóm. Bốn prompt độc lập, đã có bối cảnh, phạm vi được sửa, phép kiểm, 10 mục phụ trách, vòng phản biện và đầu ra bàn giao. Không cần dán lại gói dữ liệu hoặc ảnh vào chat.

Dương cần agent mở giao diện trước thì dùng [prompt mở Error Triage cho P2](P2_mo_ErrorTriage.md). Tên đúng là `error_triage.html`; prompt này chỉ xử lý đường dẫn/tệp và mở trình duyệt cho Dương xem, không cho AI xem LiDAR. Trên trình duyệt mới, hiển thị lại mẫu cố định bằng đúng mã NHOM47 khác với việc tạo/ghi đè tệp mẫu gốc; giữ nguyên `sample40.json` và đối chiếu mẫu trước khi làm.

| Người nhận | Prompt | Đầu việc chính | Vòng phản biện |
| --- | --- | --- | --- |
| Phạm Hải · P1 | [P1_PhamHai.md](P1_PhamHai.md) | Số liệu T2/T3, weighted và đối soát | Kiểm ≥5 mục của Dương |
| Phạm Văn Dương · P2 | [P2_PhamVanDuong.md](P2_PhamVanDuong.md) | Bằng chứng T4 và hợp nhất bản nhóm | Kiểm ≥5 mục của Hạ |
| Nguyễn Nhật Hạ · P3 | [P3_NguyenNhatHa.md](P3_NguyenNhatHa.md) | Căn cứ sửa T5, thứ tự fixes và điều phối | Kiểm ≥5 mục của Hùng |
| Lê Trần Phi Hùng · P4 | [P4_LeTranPhiHung.md](P4_LeTranPhiHung.md) | Báo cáo, quyết định và trình bày | Kiểm ≥5 mục của Hải |

Phần tính toán/soạn thảo có thể làm độc lập trên các tệp được giao. **T4 dùng một bản nhóm và bàn giao lần lượt**, vì mỗi bản nháp tải về chứa đủ 40 mục. Không nhập lần lượt bốn bản toàn mẫu đã tách từ cùng thời điểm: bản cũ có thể ghi đè kết quả mới. P2 giữ bản mới nhất và xử lý bất đồng với chủ mục/người phản biện. P3 giữ fixes; P4 nhận số tổng hợp từ P1–P3. Phiên điều phối mới hợp nhất/push mã và tổng hợp, không để bốn phiên đồng thời commit/tag.

Tại máy nhóm đã có `local/roles/P1/` đến `P4/`: danh sách mục phụ trách/phản biện và bản evidence số tạm để không phải nhập từ đầu. Các thư mục này được Git bỏ qua, không tự có khi đồng đội clone repo; chuyển qua kênh nội bộ được phép cùng bản nháp nhóm mới nhất. Không gửi ảnh hoặc point cloud cho AI. Nếu thiếu hồ sơ nội bộ, vẫn làm phần báo cáo tổng hợp và ghi đúng phần thiếu; không tạo lại mẫu 40.

Phần kỹ thuật trong bốn prompt đã được phiên điều phối thực hiện trên máy nhóm: đối soát số tổng hợp, kiểm T4/T5, chuẩn bị bảng kiểm từng người và [lời dẫn trình bày](../../report/team/presentation_notes.md). Kết quả cụ thể được ghi trong [biên bản kiểm chứng](../../report/team/verification.md). Không cần chạy lại phép kiểm nếu đầu vào không đổi và đã nhận biên bản; lệnh trong prompt dùng để xác minh bản bàn giao hoặc kiểm lại sau sửa.

AI chưa xem LiDAR, chưa phản biện hoặc xác nhận cá nhân thay các thành viên. Việc dùng prompt không tự chứng minh người nhận đã kiểm bài. Chỉ ghi việc đã thật sự làm; chưa có kiểm trực tiếp thì tiếp tục giữ mã tạm, fixes chưa xác nhận và quyết định Hold.

Mở bàn kiểm tại thư mục repo bằng PowerShell:

```powershell
Start-Process .\local\day28_review.html
```

Chọn vai → Phụ trách/Phản biện → Chỉ mục chưa kiểm xong. Tải nháp sau mỗi lượt; xem [bàn giao chung](../../DAY28_HANDOFF.md) cho trình tự cuối và nơi còn cần coach.
