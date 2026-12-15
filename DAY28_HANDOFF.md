# Bàn giao Day28 — NHOM47

## Bản đang dùng

Dùng **Dương0230**: `local/review_draft_INTERNAL.json` khớp nguyên byte `ban_nhom_moi_nhat_0230.json` trong Downloads. Biên nhận ở `local/ai_review/current_group_master_receipt_INTERNAL.json`. Không lấy `draft_Hai.json`, bản Hải trả 29/19 hoặc ZIP cũ đè bản này.

40 mục đúng mẫu/schema/evidence số; mã tạm MDL/LBL/SNS/PRC=18/8/12/2. Cờ phụ trách 29/40 (P1=9,P2=10,P3=10,P4=0), cờ phản biện 24/40. P1 đã giữ 10 quan sát và 5 lượt trực tiếp kiểm P2; 1 mục P1 chưa tích, 2 nhận xét P2 chưa chắc được giữ riêng. Không tự gán danh tính từ cờ. [Tổng hợp hiện hành](report/team/current_review_summary.md) là nguồn bảng số cho báo cáo/slide; [numeric_review.md](report/team/numeric_review.md) giữ mốc phân tích ban đầu 18/7/13/2.

## Phần đã chuẩn bị

- T1: TEAM có đúng 4 thành viên/MSSV, chia đều 10 mục/người; P3 kiêm điều phối.
- T2: đủ 6 lệnh đã chạy, tử/mẫu số, delta từ số đếm, theo sequence, matching/pooling/IDSW/Frag và độ nhạy. Không chạy lại.
- T3: 19 lát/5 phân hoạch đều khớp 6816 GT và 5683/5438 TP; audit tổng hợp, weighted và phân tích thời gian đã có. Không chạy lại dữ liệu thật.
- T4: giữ bản Dương0230 và nhận xét Hải; đã sao lưu trước mọi nhập. Không tạo lại mẫu hoặc tự tích thay người kiểm.
- T5: giữ fixes 0 thao tác; 2 ứng viên chưa duyệt nằm riêng, nguồn nhãn không đổi.
- T6: báo cáo, decision, PDF 5 slide chính + 1 bonus, lời dẫn 6 phút, dự thảo cá nhân và exit ticket. Chưa ghi nhận đã trình bày hoặc tự nộp.
- Bonus: Track Health đọc API chính thức, chỉ đọc; đã có số tổng hợp thật, chưa có precision/thời gian người kiểm tiết kiệm hoặc điểm bonus.

## Việc thực sự còn thiếu

Bàn giao mới của Dương xác nhận **P4 chưa có quan sát được chấp nhận**; bản tích hàng loạt cũ đã bị loại. Đã hoàn tất kiểm số/phiếu P4, còn Hùng xem 10 mục và Hạ phản biện ít nhất 5. Chỉ lấy phần chủ P4 theo mẫu gốc, giữ P1/P2/P3 và nhận xét riêng; các cờ phản biện ngoài phần chủ mục cần đối chiếu theo biên bản thay vì nhập đè toàn mẫu. Mã/evidence thay đổi cần người kiểm đọc lại; không gộp checkbox bằng phép OR khi nội dung đã đổi.

Giữ mục chưa chắc với số đo, giả thuyết cạnh tranh và phép kiểm phân biệt; không cần bịa nguyên nhân chắc chắn. Đối chiếu ≥5 lượt phản biện/người bằng phạm vi thực, không suy từ tổng 24 cờ. Chốt phần cá nhân và kênh/quyền nộp chi tiết; điểm coach, trình bày/chất vấn và LMS cần xác nhận riêng. [Kiểm điều kiện chốt](report/team/finalization_audit.md).

## Tệp nội bộ

Gói `local/NHOM47_DAY28_TIEP_NHAN_HOP_NHAT_INTERNAL.zip` chứa master0230, nhận xét, mẫu cố định, fixes và ứng viên chưa duyệt cùng biên nhận. Đây là gói tiếp nhận, chưa phải hồ sơ cuối. Các tệp có ID/evidence episode chỉ dùng trong kênh được lớp duyệt, không push lên repo công khai.

Mở bàn kiểm đã lưu, không dựng lại bằng prepare --draft vì sẽ đặt lại cờ:

```powershell
Start-Process .\local\day28_review.html
```

Trước khi dùng `ket-qua/triage.json` để nộp, phải đối chiếu nguồn: tệp đó thuộc mốc phân tích cũ, không phải export cuối của master0230. Bản xuất kỹ thuật hiện hành được chuẩn bị riêng trong `local/finalization_candidate/`, ghi rõ CHƯA NỘP. Không bypass điều kiện xuất của bàn kiểm, không coi checker định dạng là xác nhận con người.

Không setup, cài lại, chạy lại T2/T3 thật hoặc tạo lại sample40. Giữ evalkit/giao diện gốc/template/nguồn. Chỉ commit danh sách mã và hồ sơ tổng hợp đã kiểm; không dùng git add .; chưa tạo tag nộp khi thiếu hồ sơ/kênh chi tiết.
