# Kiểm BEV bổ sung theo ủy quyền — NHOM47

Sau khi nhóm cho phép xem LiDAR, đã đối chiếu 14/40 mục của mẫu cố định, gồm đủ 10/10 mục P4 và 4 mục còn vướng. Lượt kiểm bổ sung này được ghi riêng, không nhận là quan sát của Hùng/Hạ hoặc phản biện độc lập của một thành viên khác.

## Phạm vi và kết quả

| Nội dung | Số đã kiểm | Mẫu số/đơn vị |
| --- | --- | --- |
| Mục P4 | 10 | 10 mục được giao |
| Mục khác cần đối chiếu | 4 | 30 mục ngoài P4 |
| Tổng lượt bổ sung | 14 | 40 mục của mẫu cố định |
| Ngữ cảnh đã xem | 114 | panel theo frame, có thể lặp cùng frame giữa mục |
| So riêng v1/v2 và phạm vi hiển thị | 30 | panel bổ sung |
| Độ chắc của 14 nhận định | 2 cao, 5 vừa, 7 thấp | Không phải điểm độ đúng hoặc tỷ lệ nguyên nhân toàn tập |
| Bản triage hợp nhất | 40 | 40 ID đúng mẫu, evidence có số và phép kiểm phân biệt |

Đã xem 28 trang nội bộ, có trước/trong/sau lỗi và frame xen giữa. Các so ID dùng cùng tâm GT và tách lớp v1/v2 để tránh nhầm chuyển mục chọn với đổi đối ứng ID. Khung hộp, điểm và số support được đối chiếu cùng frame; v1 không phải gold.

Các trường hợp có cụm điểm đủ rõ hỗ trợ giả thuyết v2 co chiều dài hoặc mất dự đoán/association. Các trường hợp thưa/ngoài phạm vi được giữ mã tạm; không nhận dạng xe/class chỉ từ vài điểm. Bản triage hiện hành giữ phân bố MDL/LBL/SNS/PRC=18/8/12/2; không đổi mã chỉ để làm đẹp tỷ lệ.

## Giới hạn của điểm BEV hiển thị

Kiểm 5 tệp điểm, tổng 300 frame: mỗi frame có đúng 3000 cặp XY, tổng 900000 cặp; bán kính lớn nhất quan sát được khoảng 50,045 m tính từ xe thu. Đây là phạm vi của các tệp hiển thị đã kiểm, không kết luận giới hạn của cảm biến hoặc đám mây gốc. Điểm được lượng tử 0,1 m, chỉ có XY; support là số đếm riêng trong hộp 3D.

Trong 4 trường hợp xa đã đo, toàn bộ hộp GT nằm ngoài bán kính điểm của chính frame; khoảng cách gần nhất từ gốc tới hộp tối thiểu 53,136 m, lớn hơn bán kính điểm tối đa của các frame đó khoảng 50,009 m. Vì vậy vùng trống trong hộp không phủ nhận support và không chứng minh không có vật. Không dùng giới hạn hiển thị này làm nguyên nhân đã xác nhận của lỗi mô hình, IDSW hoặc size. Các lượt kiểm có thể dùng chung hộp/frame; không coi đây là 4 vật hoặc 4 nguồn lỗi độc lập.

Đã tái lập số đếm cửa sổ do thành viên báo, giữ kết quả chi tiết nội bộ. Khung quanh hộp dùng ±15/30/60 m; đây là nửa cạnh cửa sổ quanh hộp, khác khoảng cách hộp tới xe thu. Các cửa sổ lồng nhau không được cộng; điểm XY trong BEV không được gọi là support 3D.

## Hồ sơ và ghi nhận

`ket-qua/triage.json` nội bộ đã được hợp nhất từ master0230 và 14 evidence bổ sung. Master0230 và mẫu cố định giữ nguyên byte; nguồn số/điểm không đổi. Cờ con người của bản bàn giao vẫn là 29 phụ trách/24 phản biện, không tự tăng do lượt kiểm này và không suy chúng thành xác nhận bản evidence mới.

Biên nhận, mức chắc, frame đã xem và hash bản triage ở `local/lidar_review_20261216/visual_review_ledger_INTERNAL.json`; nhận xét riêng trong Markdown cùng thư mục. Ảnh/điểm chỉ phục vụ kiểm tại máy, không đưa vào repo hoặc gói nộp. Gói nội bộ có bản triage/biên nhận dạng văn bản; vẫn có ID nên chỉ chuyển qua kênh được lớp duyệt.

T5 giữ 0 thao tác, hai ứng viên chưa duyệt không áp dụng. Bản triage 40 mục đã có nội dung kiểm bổ sung; phần ghi nhận đóng góp cá nhân, phản biện đích danh, điểm coach, tag/kênh nộp và LMS vẫn tách riêng. Không ghi đã trình bày hoặc nộp thay thành viên.

Hàm kiểm phạm vi và giải mã có kiểm thử giả lập tại `src/tinh-nang/bev_display_coverage.py`; không sửa evalkit, matching hoặc giao diện gốc.
