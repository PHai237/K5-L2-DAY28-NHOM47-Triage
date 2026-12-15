# Phân tích T4 bằng bảng số và rà T5 — NHOM47

Cập nhật bàn giao: đã nhập nguyên trạng bản nhóm Dương gửi, giữ P2/P3 mỗi vai 10/10. Hải đã trực tiếp kiểm 5 mục P2 và cung cấp quan sát; đã lưu 5 lượt phản biện, trong đó 2 mục còn chưa chắc. Bản trả đủ 40 mục, chỉ thêm 5 cờ phản biện; P1 phụ trách vẫn 9/10, 1 mục mở lại. Dương tiếp tục hợp nhất và đọc nhận xét riêng, chưa chốt nguyên nhân hoặc hồ sơ cuối.
Trạng thái bản Hải trước hợp nhất: các số 40 mã tạm dưới đây thuộc bản Hải. Dương giữ việc gộp theo chủ mục; chưa nhập các bản T4 riêng và chưa chốt thống kê nguyên nhân của bản nhóm cuối.
Ngày 15/12/2026, người dùng xác nhận coach đã cho AI đọc số liệu chi tiết hộp/track/episode, vẫn không xem ảnh LiDAR. Codex đã dùng quyền này để đọc các bảng số qua API chính thức, giữ nguyên mẫu NHOM47 và không mở ảnh, điểm BEV hoặc trình xem LiDAR. Quyền mở rộng được ghi theo xác nhận của người dùng, không phải xác nhận độc lập từ coach.

## T4: 40 mục đã được phân tích số

Đã tạo `ket-qua/triage.json` tại máy nhóm: đúng 40 ID của mẫu gốc, không trùng/thiếu; 40/40 evidence có số đo, lập luận, giả thuyết cạnh tranh và phép kiểm tiếp theo. Mọi mã đều ghi rõ là **mã tạm từ phân tích số**, đã ghi nhận Hạ/Dương mỗi người đối chiếu 5 mục P1 theo xác nhận của Hải, chưa có chấm độ đúng từ coach. Tệp chi tiết bị Git bỏ qua; chỉ bảng tổng hợp dưới đây được công khai.

| Mã tạm | Số episode | Mẫu số | Tỉ lệ trong mẫu |
| --- | --- | --- | --- |
| MDL | 18 | 40 | 45,0% |
| LBL | 7 | 40 | 17,5% |
| SNS | 13 | 40 | 32,5% |
| PRC | 2 | 40 | 5,0% |

Phân loại này không phải nhãn chuẩn, độ chính xác, số nguyên nhân đã được con người xác nhận hoặc tỉ lệ nguyên nhân trên toàn bộ dữ liệu. Mẫu ưu tiên lỗi cấu trúc; không nhân các tỉ lệ trên với 245 TP mất để quy phần suy giảm recall.

| Loại episode | MDL tạm | LBL tạm | SNS tạm | PRC tạm | Tổng |
| --- | --- | --- | --- | --- | --- |
| id | 8 | 5 | 5 | 0 | 18 |
| size | 5 | 0 | 0 | 0 | 5 |
| cls | 0 | 1 | 0 | 0 | 1 |
| miss | 5 | 1 | 8 | 0 | 14 |
| fp | 0 | 0 | 0 | 2 | 2 |
| ALL | 18 | 7 | 13 | 2 | 40 |

## Căn cứ và phép đo phân biệt

- MDL: các mục size cho thấy chiều dài v2 khoảng 0,62 lần v1 trong khi rộng/cao tương ứng không đổi; so cả hai bản trên cùng GT và support. Các mục ID được đối chiếu quỹ đạo và thời điểm đổi ID, không lấy bước yaw bất thường ở frame khác để giải thích sự kiện hiện tại. V1 không được coi là gold.
- LBL: 6/7 mã tạm liên quan các GT chồng gần trùng nhưng khác ID/class; 1/7 là nhãn có support bằng 0 xuyên đoạn sống, độ chắc thấp vì SNS/che khuất vẫn phù hợp. Hộp chồng nhau hoặc không có điểm chưa tự xác định nhãn nào cần xóa, class nào đúng hoặc vật có tồn tại.
- SNS: đối chiếu điểm trước/trong/sau đoạn lỗi và hai bản cùng mất khớp; có trường hợp support phục hồi cùng lúc matching trở lại. Những frame có điểm trong một episode vẫn có thể là lỗi mô hình phục hồi chậm; không gán mọi frame ít điểm cho cùng nguyên nhân.
- PRC: trong một cửa sổ 7 frame của sequence_03, cùng 92 hộp dự đoán có 6/92 khớp nhãn cùng frame, nhưng 92/92 khớp nhãn của frame trước trong phép thử chẩn đoán. Đây là tỉ lệ phía dự đoán, không phải recall GT: mẫu số GT đổi khi dịch frame. Phép thử chưa bù ego, không sửa frame, nhãn, API hoặc baseline; cần kiểm đồng bộ dữ liệu gốc trước khi kết luận.

Đếm theo episode và theo lượt episode-frame có thể đổi thứ tự ưu tiên: 18 episode id có 22 lượt episode-frame, trong khi 5 episode size có 34 lượt. Toàn mẫu có 145 lượt episode-frame: id=22, size=34, cls=1, miss=81, fp=7; không phải 145 frame duy nhất hoặc 145 GT độc lập, vì các episode/loại có thể chồng nhau.

## T5: giữ nhãn gốc, tách ứng viên khỏi thao tác được chọn

Đã rà căn cứ số và lập 2 ứng viên delete_label nội bộ cho các nhãn ngắn chồng rất cao với track khác. Checker xác nhận 2/2 ứng viên áp dụng được theo thứ tự, nhưng chưa xác nhận một hay hai vật thật, class/ID nào phải giữ hoặc chất lượng nhãn sau sửa. Vì không xem ảnh/điểm LiDAR trực tiếp, chưa chuyển các ứng viên này thành sửa nhãn đã được xác nhận.

- Thao tác trong `ket-qua/fixes.csv`: **0**; tệp chỉ có header chính thức.
- Ứng viên nội bộ: **2**, trong `local/fixes_candidates.csv`; chưa nộp hoặc áp dụng.
- Thay đổi nhãn đầu vào: **0**. Không tạo tag `fixes-d28`/`nop-d28`.
- Chất lượng nhãn, điểm coach và cải thiện sau sửa: **chưa đo**; không suy thành 0% cải thiện hoặc “không có lỗi nhãn”.

Việc chọn 0 thao tác là quyết định giữ nguyên nhãn sau rà số trong phạm vi hiện tại, không phải tuyên bố T5 đã đạt tiêu chí chất lượng. Nhóm cần kiểm trực tiếp hai ứng viên và các trường hợp LBL khác trước khi chốt hồ sơ nộp.

## Bonus đã chạy trên bảng số thật

Track Health Monitor đã xử lý 1.763 track nhãn của 5 sequence: 347 track có ít nhất một cờ, 398 chuyển tiếp size, 137 chuyển tiếp yaw, 2 khoảng thiếu frame và 94 IDSW phía nhãn. Một track có thể có nhiều cờ; đây không phải số lỗi nhãn đã xác nhận. IDSW=94 khớp số gộp v2.

Lượt đo có ghi thời gian: 2,2833 giây, khoảng 772,14 track/giây, gồm đọc bảng, matching và xuất báo cáo HTML nội bộ trên máy hiện tại. Đây là tốc độ xử lý một lượt, chưa phải thời gian người gán nhãn tiết kiệm được hoặc độ chính xác phát hiện. Chưa có kiểm đếm thủ công/điểm precision hoặc demo trước lớp ≤2 phút.

## Việc chưa được xác nhận

Đã nhận và lưu đủ 10 quan sát trực tiếp P1 do Hải cung cấp trong hội thoại, theo yêu cầu lưu hộ; không cần nhập lại. Đã nhập nguyên trạng bản nhóm Dương gửi theo yêu cầu mới; chưa tự gộp các nhánh riêng khác. Báo cáo P4 trên repo ghi Hùng tự xác nhận 10/10 phụ trách và 10/10 phản biện theo bản nháp Hùng tải; giữ nguyên nguồn này, chưa quyết định thay Hùng/Dương về phạm vi phản biện; Hải xác nhận Hạ và Dương mỗi người đã thảo luận 5 mục P1 trên lớp và thống nhất: 10 lượt người–mục P1 theo số lượng được báo; chưa biết số mục duy nhất vì thiếu ID của hai tập 5. Mỗi người đã đạt mức tối thiểu 5 mục phản biện của người khác. Hải đã kiểm 5 mục P2 và cung cấp quan sát, đã lưu riêng nhận xét; 2 mục còn chưa chắc. Hùng đang cần đối chiếu: Hải từng báo 5 mục P2, nhưng thông tin chuyển lại Hùng ghi 10/10; chưa chốt số lượng/chủ mục hoặc chọn ID thay. Dương giữ hợp nhất; chỉ dùng bản nhóm đã nhận và bản trả kèm nhận xét, không dùng bản P1 cũ đè các vai khác. T4 vẫn có 40 mã tạm, chưa có độ đúng coach. AI đã đối chiếu nhất quán số 40/40 mục, 262 dòng GT và 330 cặp khớp, không thay phản biện con người. T5, điểm coach, trình bày, exit ticket và LMS vẫn cần hoạt động thật. Bản nhóm hiện tại giữ các xác nhận đã có; xem [tiến độ và bản bàn giao](review_progress.md).
