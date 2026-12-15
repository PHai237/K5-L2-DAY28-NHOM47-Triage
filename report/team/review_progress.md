# Tiến độ kiểm T4 và bàn giao — NHOM47

Cập nhật 15/12/2026. Hải đã trực tiếp xem LiDAR và cung cấp quan sát cho đủ 10 mục P1 trong hội thoại. Theo yêu cầu lưu hộ của Hải, đã hợp nhất các quan sát vào bằng chứng và lưu trạng thái P1; đây là ghi nhận quan sát đã thực hiện, chưa phải xác nhận nguyên nhân cuối. Hải xác nhận Hạ và Dương đã cùng thảo luận cả 10 mục trên lớp, thống nhất và không có ý kiến bổ sung; đã ghi nhận phản biện chéo theo lời xác nhận này. AI chỉ đọc số, không xem LiDAR và không nhận vai thành viên để xác nhận thay.

| Vai | Quan sát trực tiếp đã nhận và lưu | Mục được giao | Phản biện chéo đã nhận |
| --- | --- | --- | --- |
| P1 · Phạm Hải | 10 | 10 | 0; cần ít nhất 5 mục của P2 |
| P2 · Phạm Văn Dương | 0; chờ Dương cập nhật nội dung | 10 | 10 mục P1; đạt mức tối thiểu 5 mục người khác |
| P3 · Nguyễn Nhật Hạ | 0 mục phụ trách được xác nhận tại máy này | 10 | 10 mục P1, đã đáp ứng mức tối thiểu 5 mục của người khác |
| P4 · Lê Trần Phi Hùng | 0 mục phụ trách được xác nhận tại máy này | 10 | 5 mục P2; đạt số lượng tối thiểu theo xác nhận của Hải, chờ ID/chi tiết từ Dương |

Số 0 ở đây là số hồ sơ đã nhận, không kết luận thành viên chưa làm trên máy riêng. Không gán tên thành viên cho phần kiểm bằng AI.

## Phần đã làm và kiểm lại

- Hợp nhất 10 bản ghi P1 từ quan sát thực tế; giữ nguyên mã tạm và toàn bộ 30 mục khác của bản nháp đã lưu. Bản nháp đầy đủ 40 mục, có 10 trạng thái phụ trách P1. Hạ và Dương mỗi người đã thảo luận/đối chiếu 10 mục P1: 20 lượt người–mục trên 10 mục duy nhất, không phải 20 mục khác nhau. Thông tin Hùng kiểm P1 đã được Hải đính chính: người đó là Dương. UI sửa người phản biện chính thành Dương (P2); 10 lượt bổ sung của Hạ được lưu riêng và vẫn được ghi nhận theo yêu cầu bài. Hùng kiểm 5 mục P2, chờ Dương cập nhật ID và chi tiết; không chọn tùy ý 5 mục hoặc đánh dấu nội dung P2 đã xong. Tổng số được báo là 25 lượt người–mục: 20 lượt có đủ 10 ID P1 và 5 lượt P2 đang chờ ánh xạ ID. Không buộc kiểm lại chỉ để khớp vòng phân công dự kiến.
- AI đối chiếu số của 40/40 episode bằng API chính thức: 262 dòng ngữ cảnh GT và 330 cặp dự đoán đã khớp đều phù hợp hồ sơ phân tích. Đây là kiểm nhất quán số, không phải 40 lượt kiểm LiDAR hoặc phản biện thành viên.
- Băm lại 25 tệp số trước/sau đối chiếu; mẫu cố định và nguồn số giữ nguyên. Không chạy lại T2/T3, không tạo lại mẫu và không sửa nhãn nguồn.
- 40 mã nguyên nhân vẫn tạm: MDL=18, LBL=7, SNS=13, PRC=2. Không dùng 10 quan sát P1 làm mẫu số để tuyên bố độ đúng của các mã.
- Fixes vẫn 0 thao tác. Hai ứng viên nội bộ qua checker kỹ thuật; một ứng viên có thêm quan sát P1 về hai nhãn cùng một vật thật, nhưng phạm vi frame và class/ID cần giữ chưa được phản biện xác nhận.

Quan sát P1 phân biệt các tình huống: điểm biến mất rồi xuất hiện trở lại; hai nhãn trên một vật; dự đoán thiếu đầu/đuôi; vật thật trong hộp không được nhận diện là xe. Không coi “không giống xe” là nhãn sai khi chưa xác định class, hoặc coi vùng BEV trống là hỏng cảm biến. Số support và số điểm nhìn trong cửa sổ BEV có thể khác nhau; nguyên nhân khác biệt chưa được xác định.

## Bản đang dùng và việc còn lại

Bản nhóm hiện tại là `local/review_draft_INTERNAL.json`; mở `local/day28_review_P1_saved.html` để thấy P1 đã lưu 10 mục, hoặc `local/day28_review.html` để làm tiếp theo vai. Trong Error Triage chỉ xem dữ liệu; ghi bằng chứng và xác nhận trong bàn kiểm nhóm. Không cần dán lại 10 mục P1. Không chạy `prepare --draft` để mở lại vì lệnh đó đặt lại xác nhận.

Đã giữ bản sao trước hợp nhất trong `local/reconcile_backups/` và ghi nguồn từng quan sát trong `local/ai_review/reconciliation_provenance_INTERNAL.json`; xác nhận thảo luận trên lớp ở `local/ai_review/P1_inclass_peer_confirmation_INTERNAL.json`. Bản tải cũ trong Downloads và các ZIP cũ không bị ghi đè. Gói `local/NHOM47_DAY28_PEER_CORRECTED_INTERNAL.zip` là bản bàn giao mới, chứa dữ liệu chi tiết nội bộ, không công khai và chưa phải hồ sơ nộp cuối.

10 mục phụ trách của Hải đã có quan sát và được Hạ/Dương cùng đối chiếu. Vai P1 còn ít nhất 5 mục phản biện của người khác (dự kiến của Dương), chưa được Hải xác nhận đã thực hiện. Còn nhận phần quan sát phụ trách P2/P3/P4, riêng P2 chờ Dương cập nhật; không suy việc Hạ/Dương đồng ý P1 thành hoàn tất 10 mục phụ trách riêng của họ. Cần chốt căn cứ sửa T5 và đối chiếu biên bản bổ sung của Hạ khi kiểm xuất cuối vì UI hiện chỉ có một người phản biện chính/mục. Báo cáo cá nhân, trình bày, exit ticket, điểm coach, nơi nộp chi tiết và LMS cần người thực hiện xác nhận. Tiếp tục Hold v2; chưa tạo tag nộp.
