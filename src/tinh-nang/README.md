# Track Health Monitor

Prototype chạy độc lập, chỉ đọc gói Day28 bằng API công khai. Không sửa `evalkit`, annotation hoặc tích hợp CVAT. Đầu ra chi tiết bị giới hạn trong `local/` đã được Git bỏ qua. Import module không đọc dữ liệu.

Chạy từ gốc repo (không cài thêm thư viện):

```powershell
& .\.venv\Scripts\python.exe -X utf8 .\src\tinh-nang\track_health.py --demo
& .\.venv\Scripts\python.exe -X utf8 .\src\tinh-nang\track_health.py
Start-Process .\local\track_health.html
```

Lệnh thứ nhất là demo giả lập; lệnh thứ hai chỉ người dùng chạy trên máy nhóm khi kiểm dữ liệu thật. Lệnh thứ hai thay báo cáo demo bằng báo cáo thật trong `local/`. Không đưa báo cáo track thật lên dịch vụ bên ngoài.

Ngưỡng: tỉ số bất kỳ kích thước `l,w,h` giữa hai dòng liên tiếp >1,3; yaw lấy chênh lệch quấn vào [-π,π), trị tuyệt đối >90°; khoảng frame >1; IDSW phía track nhãn so lần khớp gần nhất. Cờ không xác định nguyên nhân và không tự sửa nhãn. Các biến động qua nhiều frame có thể là chuyển động hợp lệ; người kiểm phải đối chiếu trực tiếp.

Demo có 3 track: 2 track có cờ; đúng 1 size jump, 1 yaw jump, 1 khoảng thiếu frame và 1 IDSW. Chuyển yaw +179° → −179° chỉ lệch 2°, không cảnh báo. Đây là số đo kiểm thử, không phải hiệu quả trên dữ liệu lab.

Đã chạy trên bảng số thật sau khi người dùng xác nhận coach cho phép: 1763 track, 347 có cờ; size=398, yaw=137, khoảng thiếu=2, IDSW=94. Lượt có ghi thời gian: 2,2833 s, 772,14 track/s gồm đọc/matching/xuất báo cáo; không phải thời gian người kiểm tiết kiệm hoặc precision. Báo cáo chi tiết vẫn ở local/, không đưa lên repo công khai.

Đối chiếu bonus B: mã, demo giả lập và chạy bảng số thật đã có; chưa có đối chiếu đếm tay, thời gian người kiểm trước/sau hoặc demo ≤2 phút trước lớp. Chưa tuyên bố đủ điều kiện +6 điểm; chỉ bổ sung số tổng hợp được coach duyệt sau kiểm trực tiếp.
