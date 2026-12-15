# Kiểm điều kiện chốt Day28 — NHOM47

Cập nhật theo nhánh Dương `p2-duong-ban-giao-t4`, commit `0ebf068`, và master0230 tại máy nhóm. [Bàn giao P2](handoff_P2_T4.md) bác bỏ bản tích hàng loạt P4; không coi việc chỉ tìm một tệp P4 là đủ. Giữ nguyên master29/40 cờ phụ trách và24/40 cờ phản biện.

| Phần | Đã làm/kiểm | Còn thực sự cần |
| --- | --- | --- |
| T1–T3 | Đúng phân công; metrics/slices/weighted có tử và mẫu số; audit5 phân hoạch/130 tỷ lệ/30 hàng thời gian đạt | Không setup hoặc chạy lại |
| P2 bàn giao | Đã nhận báo cáo và bàn giao trên nhánh; P2/P3 mỗi vai10/10, dữ liệu chi tiết ở master0230 nội bộ | Giữ nhận xét còn chưa chắc, không nhập đè từ bản cũ |
| P1 | Giữ10 quan sát;9/10 cờ phụ trách; Hải đã trực tiếp kiểm5 mục P2 | Chốt cách ghi nhận mục chưa chắc và đọc phản hồi P2 ở2 nhận xét |
| P4 kiểm số/soạn thảo | Hoàn tất10/10 theo API chính thức; cùng GT, source/cache support/matching khớp; phiếu từng mục đã soạn | Phần này không thay quan sát trực tiếp |
| P4 quan sát | Chưa có quan sát được P2 chấp nhận; bản tích10/10 trước bị loại | Hùng xem10 mục P4; Hạ phản biện≥5 sau khi có evidence thực tế |
| Phản biện hiện hành | P2 ghi Hùng9 mục P1, Hải5 mục P2, Dương10 mục P3; giữ riêng xác nhận thảo luận ngoài vòng trước đó | Không suy danh tính từ boolean; không gán lượt của người khác |
| T5 | Giữ fixes0 thao tác;2 ứng viên chưa duyệt, nhãn nguồn không đổi | Không đưa ứng viên vào sửa khi thiếu căn cứ vật/class/ID; chưa có điểm coach |
| T6 | Báo cáo/decision/PDF/lời dẫn theo18/8/12/2;5 slide chính+1 bonus | Cá nhân đọc/xác nhận; trình bày/chất vấn/exit ticket chưa ghi nhận |
| Mốc nộp | Push mã/tổng hợp được phép; chưa có tag nộp | Chốt hồ sơ/kênh chi tiết/quyền coach trước tag; LMS cần tự nộp |

Guide cho phép mã tạm kèm số đo, giả thuyết còn lại và phép đo phân biệt khi thiếu chứng cứ; không ép kết luận chắc chắn. Cờ đã kiểm không đồng nghĩa đồng ý nguyên nhân. Giữ Hold v2 và không sửa nhãn theo dự đoán để tăng TP.

## Hồ sơ nội bộ đã chuẩn bị

`local/finalization_candidate/` và `local/NHOM47_DAY28_HO_SO_CHUAN_BI_INTERNAL.zip` chứa bản xuất kỹ thuật từ0230, mẫu cố định, fixes0, báo cáo/PDF và biên nhận. Có thêm phiếu/biên nhận số P4 trong roles/P4 cùng bàn kiểm lọc P4. Gói có ID/evidence chi tiết nên chỉ dùng nội bộ, không push lên repo công khai.

Bản xuất kỹ thuật ghi rõ CHƯA NỘP và final_ready=false: không thêm cờ hoặc bypass cổng xuất của bàn kiểm. Các gói/bản P1 trước vẫn là lịch sử, không dùng đè master. Đã làm phần số và soạn thảo để nhóm chỉ còn phần quan sát/xác nhận thực tế; không yêu cầu Dương đo hoặc viết lại phần đã xong.
