# Bàn giao Day28 — NHOM47

## Bản hiện hành sau kiểm BEV được ủy quyền

Dùng `ket-qua/triage.json` nội bộ hiện hành: đã hợp nhất40 mục từ Dương0230 và 14 evidence bổ sung, gồm đủ 10 mục P4. Mã tạm MDL/LBL/SNS/PRC=18/8/12/2; giữ mức chắc và giả thuyết/phép kiểm phân biệt. Không dùng triage phân tích cũ hoặc bản JSON nguồn để ghi đè kết quả mới.

`local/review_draft_INTERNAL.json` giữ nguyên bản nguồn 0230 và29/24 cờ của thành viên để đối chiếu, không coi các cờ đó là duyệt evidence mới. Ledger sau ủy quyền ở `local/lidar_review_20261216/visual_review_ledger_INTERNAL.json`; nhận xét trongMarkdown cùng thư mục. Lượt bổ sung không ghi thành quan sát Hùng/Hạ hoặc phản biện độc lập.

## Đã hoàn tất phần kỹ thuật

- T1–T3: phân công đúng4 thành viên; metrics6 lệnh; slices5 phân hoạch/19 lát, weighted và thời gian; không chạy lại.
- T4:40 ID/evidence số đúng mẫu;14 mục được xem bổ sung qua114 panel ngữ cảnh+30 panel so sánh; không thay matching hoặc tạo mẫu.
- Giới hạn mới đã đo: 300 frame BEV, mỗi frame 3000 điểm XY, bán kính quan sát≈50,045 m. Bốn trường hợp xa có toàn hộp ngoài miền điểm hiển thị, nên ảnh trống không chứng minh không có vật hoặc support=0.
- T5:giữ fixes 0 thao tác;2 ứng viên chưa duyệt không áp dụng; dữ liệu nguồn giữ nguyên.
- T6:báo cáo/decision/PDF5 slide chính+1 bonus, lời dẫn và dự thảo cá nhân đã có; không ghi thay trải nghiệm cá nhân hoặc việc trình bày.

[Kiểm BEV bổ sung](report/team/authorized_visual_review.md), [tổng hợp hiện hành](report/team/current_review_summary.md) và[điều kiện chốt](report/team/finalization_audit.md) thay các hướng dẫn chờP4 ở mốc trước. Các tệp handoffP2, phiếu số hoặcZIP cũ vẫn là lịch sử đúng thời điểm.

## Gói nội bộ và nộp

`local/NHOM47_DAY28_HO_SO_CHUAN_BI_INTERNAL.zip` (bản sao trongDownloads) chứa triage hiện hành, mẫu, fixes, báo cáo/PDF và biên nhận theo ủy quyền. Không có ảnh, điểm hoặcnhãn nguồn. Gói có ID/evidence chi tiết, chỉ dùng kênh được lớp duyệt; không push công khai.

Các phần cần đúng người: xác nhận đóng góp/exit ticket, ghi danh tính/phạm vi phản biện thực tế, trình bày/chất vấn vànộp LMS. Theo bàn giao có Hải 5 P2, Dương 10 P3, Hùng 9 P1; giữ xác nhận Hải về Hạ/Dương mỗi người 5 P1, không tự ánh xạID hoặc tíchP4 thayHạ. Cờ nguồn không tăng do lượt kiểm được ủy quyền.

Repo công khai chỉ có mã và số tổng hợp. Không tạo tag nộp trỏ tới một nhánh thiếu hồ sơ chi tiết; chốt kênh/quyền coach theo lớp. Điểm coach chưa có. Không setup, cài lại, chạy lạiT2/T3, đổi mẫu, evalkit, giao diện gốc hoặcnguồn.
