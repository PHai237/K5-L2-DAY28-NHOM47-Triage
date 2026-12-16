# Phần kỹ thuật P4 đã hoàn tất — NHOM47

**Cập nhật mới sau ủy quyền:** đã [kiểm BEV bổ sung14 mục, gồm 10/10 P4](authorized_visual_review.md) và soạn bản triage 40 mục. Lượt này không ghi thành Hùng/Hạ thực hiện; cờ nguồn giữ riêng. Các hướng dẫn “còn xemP4” bên dưới là mốc trước khi được ủy quyền.


Đã kiểm lại 10/10 mục P4 theo mẫu cố định bằng API chính thức `load_seq`, `match_all`, `build_episodes`. Không chạy lệnh T2/T3 hoặc tạo mẫu mới. Lượt đọc chỉ cho phép 25 tệp thuộc 5 loại bảng số/metadata đã biết; mọi mở tệp khác bị chặn. Không đọc ảnh, tệp điểm LiDAR hay giao diện BEV.

| Nội dung | Kết quả |
| --- | --- |
| Đúng membership của mẫu và frame lỗi | 10/10 mục |
| Cùng GT giữa v1/v2, support và trạng thái matching so với cache | 10/10 mục |
| Loại lỗi của phần P4 | 3 size, 3 id, 4 miss |
| Mã tạm hiện có | MDL 7/10, LBL 1/10, SNS 2/10, PRC 0/10 |
| Đơn vị kiểm | 49 lượt episode-frame; 50 lượt GT liên quan |
| Detection trên các lượt GT liên quan | v1 38/50; v2 36/50 |
| Support bằng 0 trong các lượt GT liên quan | 5/50 |
| Hình học 3 mục size | 32 cặp cùng GT; chiều dài v2/v1 từ 0,619938 đến 0,620041; rộng/cao bằng 1 |
| Thay đổi cờ người kiểm/phản biện | 0/0 |

50 lượt GT trên gồm các GT thực sự được khớp với một dự đoán đổi đối ứng ở cửa sổ sự kiện phía P. Đây là số lượt có thể trùng giữa các episode, không phải 50 GT độc lập, recall toàn tập hoặc mẫu số baseline 6816. ID/size có lỗi vẫn có thể detection TP. Tỷ số hình học tính từ bảng gốc rồi mới làm tròn lúc hiển thị, không lấy v1 làm gold.

Đã soạn phiếu nội bộ cho từng mục: số đo, evidence đang có, giả thuyết còn lại và một câu hỏi cần nhìn để phân biệt. Tệp ở `local/roles/P4/P4_numeric_completed_INTERNAL.md` và biên nhận JSON cùng tên; không công khai ID/box/track. Bàn kiểm lọc sẵn P4 ở `local/day28_P4_can_xem_INTERNAL.html`, giữ đủ 40 mục của master và không đổi cờ.

## Phần còn thực sự cần người

[Bàn giao P2](handoff_P2_T4.md) xác nhận P4 chưa có quan sát được chấp nhận; bản tích hàng loạt trước đó không được hợp nhất. Vì vậy không còn coi việc thiếu tệp là nút thắt duy nhất. Phần kiểm số/soạn thảo P4 đã làm xong; Hùng cần cung cấp quan sát thực tế 10 mục và Hạ phản biện ít nhất 5 mục P4 theo bàn giao. Không tự nhận vai người xem hoặc xác nhận thay họ.

Mục còn chưa chắc được giữ với số đo, giả thuyết cạnh tranh và phép kiểm tiếp theo; không cần bịa chắc chắn. Fixes vẫn 0 thao tác, không xóa nhãn chỉ vì ít/không có điểm. Độ đúng nguyên nhân, điểm coach và hoạt động trình bày/LMS chưa được xác nhận.
