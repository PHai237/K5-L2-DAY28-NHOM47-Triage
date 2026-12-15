# Kiểm điều kiện chốt Day28 — NHOM47

Đối chiếu16/12/2026 từ main đã đồng bộ và bản Dương bàn giao `ban_nhom_moi_nhat_0230.json` tại máy Hải. Không suy trạng thái đang làm trên máy thành viên từ việc chưa có tệp tại đây.

| Phần | Bằng chứng hiện có | Còn cần để chốt |
| --- | --- | --- |
| T1–T3 | Phân công,metrics,slices;5 nhóm lát cộng đúng6816 GT,5683/5438 TP; số tổng hợp đã kiểm | Không setup hoặc chạy lại |
| Phần Dương | Bản0230 có P2=10/10,P3=10/10;40 mục/mã/bằng chứng có số,giữ5 lượt Hải kiểm P2 | Nhận đúng bản P4 mới nhất; 5 lượt Hải kiểm chéo đã có trong0230 |
| Phản biện Hải | Đã trực tiếp kiểm5 mục P2; bản trả đủ40, chỉ5 cờ phản biện tăng | Dương/người hợp nhất đọc tệp nhận xét riêng;2 mục còn chưa chắc |
| T4 bản đang có | 29/40 xác nhận phụ trách,24 cờ phản biện;P1=9,P2=10,P3=10,P4=0 trong tệp này | Nhận10 mục P4 từ đúng bản Hùng;1 mục P1 chưa chắc cần chốt cách ghi nhận cùng chủ mục/người phản biện |
| Phản biện các vai khác | Có xác nhận Hạ/Dương mỗi người5 mục P1; có báo cáo/góp ý P4 | Đối chiếu phạm vi,ID và nhận xét khi gộp; không yêu cầu làm lại chỉ để khớp vòng giao diện |
| T5 | Fixes0 thao tác hợp lệ;2 ứng viên kỹ thuật chưa duyệt | Giữ0 thao tác theo phương án hiện tại; không đưa2 ứng viên chưa duyệt vào sửa; chưa có điểm coach |
| T6 | Báo cáo,quyết định Hold,PDF5 slide chính+1 bonus,các bản cá nhân | Đã cập nhật theo0230; cập nhật tiếp khi có P4 và từng người xác nhận phần cá nhân |
| Tag/nộp | Chưa có fixes-d28 hoặc nop-d28 trên remote tại lượt kiểm | Chốt hồ sơ và nơi nộp chi tiết được lớp duyệt trước khi tạo mốc nộp; chưa xác nhận LMS/trình bày |

**Có thể giữ Hold và giữ các kết luận chưa chắc có căn cứ. Chưa đủ để coi bản nhóm cuối đã hợp nhất xong.** Hướng dẫn T4 cho phép chọn mã tạm khi chưa đủ chứng cứ, nhưng phải có số đo, giả thuyết còn lại và phép kiểm phân biệt. Không cần ép một nguyên nhân chắc chắn để làm đẹp tiến độ.

Bản hiện có không bao gồm10 mục P4 đã được Hùng báo hoàn thành trong bản riêng. Không tự gán cờ dựa trên tổng10/10 mà thiếu đúng tệp; các nội dung/mã hoặc phản biện ở hai nhánh có thể khác nhau. Nút thắt đầu tiên là lấy bản P4 mới nhất, không phải chạy lại đánh giá.

## Bàn giao để người khác tiếp tục hợp nhất

Gói nội bộ `local/NHOM47_DAY28_TIEP_NHAN_HOP_NHAT_INTERNAL.zip` gom bản bàn giao0230,nhận xét Hải,biên nhận,mẫu cố định,fixes hiện tại,ứng viên chưa duyệt và danh sách việc còn lại. Gói không có student_pack,ảnh,điểm hoặc nhãn nguồn; vẫn có ID episode nên chỉ chuyển nội bộ. Dương giữ vai chủ T4; khi cần người khác tiếp nhận, Hạ đang có vai điều phối theo TEAM có thể dùng cùng gói, không cần làm lại phần đã ghi nhận.

Sau khi có bản P4: lấy riêng10 mục chủ P4 từ bản đó; giữ P1/P2/P3 và toàn bộ nhận xét hiện có; xử lý xung đột nội dung/cờ theo bằng chứng. Kiểm lại40 ID/schema/evidence có số,phạm vi phản biện,fixes theo thứ tự và cập nhật báo cáo/PDF. Các phần trình bày,cá nhân,coach,LMS cần xác nhận riêng, không gộp vào kiểm kỹ thuật.

Bản0230 chỉ khác bản Hải trả ở5 cờ phản biện P1 được bổ sung; không mất nội dung hoặc lượt kiểm của Hải. Bản bàn giao đã đủ để người khác tiếp nhận công việc, nhưng10 mục P4 còn ở nhánh riêng cần đúng tệp trước khi hoàn tất hợp nhất.

## Hồ sơ đã chuẩn bị để chốt sau hợp nhất

Đã đồng bộ báo cáo,decision,lời dẫn và PDF theo [bảng hiện hành](current_review_summary.md), không còn dùng18/7/13/2 làm phân bố nhóm hiện tại. Chọn giữ fixes0 thao tác vì hai ứng viên chưa duyệt. Bản xuất kỹ thuật theo0230 cùng báo cáo/PDF ở local/finalization_candidate và local/NHOM47_DAY28_HO_SO_CHUAN_BI_INTERNAL.zip; có hash/biên nhận, ghi rõ CHƯA NỘP và final_ready=false. Không thêm cờ để qua cổng xuất của bàn kiểm.

Người tiếp nhận có thể làm phần hợp nhất/đóng gói tiếp để Dương nghỉ. Phần cần lấy thêm là chính tệp P4 đã làm, thay vì yêu cầu Hùng làm lại; vẫn giữ quan sát chưa chắc và đối chiếu người/phạm vi phản biện. Trình bày,phần cá nhân,coach và LMS không được ghi nhận thay.
