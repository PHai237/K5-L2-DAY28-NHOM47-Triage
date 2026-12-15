# Track Health Monitor

Prototype chạy độc lập, chỉ đọc gói Day28 bằng API công khai. Không sửa `evalkit`, annotation hoặc tích hợp CVAT. Đầu ra chi tiết bị giới hạn trong `local/` đã được Git bỏ qua. Import module không đọc dữ liệu.

Chạy từ gốc repo (không cài thêm thư viện):

```powershell
& .\.venv\Scripts\python.exe -X utf8 .\src\tinh-nang\track_health.py --demo
& .\.venv\Scripts\python.exe -X utf8 .\src\tinh-nang\track_health.py
Start-Process .\local\track_health.html
```

Lệnh thứ nhất là demo giả lập; lệnh thứ hai chỉ người dùng chạy trên máy nhóm khi kiểm dữ liệu thật. Lệnh thứ hai thay báo cáo demo bằng báo cáo thật trong `local/`. Không gửi báo cáo track thật cho AI.

Ngưỡng: tỉ số bất kỳ kích thước `l,w,h` giữa hai dòng liên tiếp >1,3; yaw lấy chênh lệch quấn vào [-π,π), trị tuyệt đối >90°; khoảng frame >1; IDSW phía track nhãn so lần khớp gần nhất. Cờ không xác định nguyên nhân và không tự sửa nhãn. Các biến động qua nhiều frame có thể là chuyển động hợp lệ; người kiểm phải đối chiếu trực tiếp.

Demo có 3 track: 2 track có cờ; đúng 1 size jump, 1 yaw jump, 1 khoảng thiếu frame và 1 IDSW. Chuyển yaw +179° → −179° chỉ lệch 2°, không cảnh báo. Đây là số đo kiểm thử, không phải hiệu quả trên dữ liệu lab.

Đối chiếu bonus B: đã có mã và demo giả lập; **chưa** chạy trên dữ liệu thật, chưa đo trước/sau hoặc đối chiếu đếm tay, chưa demo ≤2 phút trước lớp. Chưa tuyên bố đạt +6 điểm. Khi chạy thật, nhóm ghi tổng track/cờ, số cờ đúng qua kiểm tay và thời gian kiểm; chỉ chia sẻ số tổng hợp được coach duyệt.
