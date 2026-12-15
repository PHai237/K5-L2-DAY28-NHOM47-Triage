# Tính năng CVAT cần có — Nhóm NHOM47 (nâng cao, tùy chọn)

Đề xuất dựa trên T2/T3 tổng hợp đã kiểm; không có dữ liệu từng track/episode thật trong tài liệu này. Các số không chứng minh nguyên nhân nhãn. Mục tiêu là hỗ trợ người kiểm xác nhận, không tự sửa hoặc gán mã.

| # | Vấn đề (sequence / track / episode, kèm số) | Hành vi mong muốn | Ưu tiên và lý do | Đo trước / sau bằng gì |
| --- | --- | --- | --- | --- |
| 1 | sequence_01: IDSW 18→25, Frag 57→62; cần tìm track bất thường thay vì chỉ xem số gộp | Track Health Monitor: chọn sequence, xem cờ size >1,3, yaw quấn >90°, thiếu frame và đổi pred ID; người kiểm mở track gốc để xác nhận | Cao; giúp ưu tiên kiểm kích thước/yaw/ID, không coi mọi cờ là lỗi | Số track/cờ phát hiện, số cờ được người kiểm xác nhận và thời gian duyệt so cùng tập trước/sau |
| 2 | sequence_03 giữa: v2 FN=139, FP=128, recall 166/305; max 33 GT track lỗi đồng thời trong sequence | Bản đồ lỗi có số track cùng lỗi, phân biệt FN và FP; bấm một ô để mở frame/track trong CVAT | Cao; phát hiện lỗi theo cụm thời gian mà số tổng che khuất | Thời gian tìm cụm, số cụm đúng so đếm tay, số lần chuyển frame |
| 3 | sequence_02 recall 987/1079→931/1079 (−5,1900 đpt), mức giảm lớn nhất theo sequence | Lớp phủ v1/v2 trên cùng GT và frame, đếm mất/mới có match, cho lọc class và khoảng cách | Cao; đối chiếu công bằng trước khi quy nguyên nhân | Số cặp cùng GT được đối chiếu đúng, thời gian kiểm và số kết luận đổi sau đối chiếu |
| 4 | sequence_04 IDSW 10→20, Frag 50→54 | Bảng sửa theo thứ tự: xem trước membership sau delete/merge/split; cảnh báo ID không còn tồn tại, frame chồng và ID mới của split | Cao; ngăn sai thứ tự khi đã có căn cứ sửa | Số chuỗi thao tác lỗi được phát hiện trước nộp, đối chiếu checker offline/UI; không dùng để chứng minh chất lượng nhãn |
| 5 | sequence_05 cuối: 206/312→205/312, cả hai recall ≈66%; IDSW toàn sequence 9→16 | Nhật ký bằng chứng bắt buộc số, nguồn số và phép đo phân biệt khi chọn mã tạm; lưu xác nhận người kiểm/phản biện riêng | Cao; số thấp ở cả hai bản không đủ gán nguyên nhân | Tỉ lệ evidence có số/nguồn, số nhận định được kiểm tay, số xung đột phát hiện khi nhập |
| 6 | sequence_01 v2 cuối FN=182/701, 20/20 frame có ≥2 GT track lỗi; gần gap toàn bộ recall 1274/1495 cao hơn ngoài gap 4164/5321 | Hiện gap và so tỉ lệ lỗi có mẫu số ở gần/xa gap, cùng class/khoảng cách; cảnh báo khác thành phần mẫu | Vừa; tránh quy mọi cụm lỗi cho quy trình | Số so sánh có tử/mẫu số, thời gian kiểm đồng bộ, kết luận còn đứng vững sau phân tầng |

## Tính năng đã làm

- Tên: Track Health Monitor, prototype Python độc lập trong `src/tinh-nang/`; không sửa `evalkit`, chưa tích hợp CVAT.
- Cách chạy tại gốc repo (≤5 dòng, chỉ người dùng chạy lệnh dữ liệu thật):

```powershell
& .\.venv\Scripts\python.exe -X utf8 .\src\tinh-nang\track_health.py --demo
& .\.venv\Scripts\python.exe -X utf8 .\src\tinh-nang\track_health.py
Start-Process .\local\track_health.html
```

- Kiểm giả lập: 3 track, 2 track có cờ; 1 size jump, 1 yaw jump, 1 khoảng thiếu frame, 1 IDSW; +179°→−179° không bị báo nhầm. Không phải số hiệu quả trên dữ liệu lab.
- Đã chạy trên bảng số thật sau khi người dùng xác nhận coach cho phép: 1763 track, 347 track có cờ; 398 chuyển tiếp size, 137 yaw, 2 khoảng thiếu và 94 IDSW. Một lượt đo: 2,2833 s, khoảng 772,14 track/s; chưa phải thời gian người kiểm tiết kiệm được hoặc số cờ đúng. Không xem ảnh LiDAR, không sửa nhãn.
- Chưa có đếm tay/precision, thời gian người kiểm trước–sau hoặc demo ≤2 phút trước lớp. Phần kỹ thuật đã chạy thật, chưa tuyên bố hoàn thành toàn bộ bonus B/+6; coach quyết định điểm.
- Slide 6 minh họa prototype và nêu các giới hạn này; không chứa ảnh LiDAR. Chưa có video demo, không ghi link giả.
