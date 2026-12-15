# Exit ticket — Nguyễn Nhật Hạ, nhóm NHOM47

MSSV: 2A202603325. Bản nháp lý thuyết/số tổng hợp do Codex hỗ trợ; thành viên tự đọc, sửa và xác nhận, chưa nộp exit ticket hoặc ghi nhận trải nghiệm cá nhân.

1. Một phép đo phân biệt lỗi do nhãn với lỗi do mô hình khi cả hai cùng cho ra một episode miss, và vì sao:

Em sẽ kiểm sự tồn tại vật và mức chồng nhãn bằng LiDAR/ảnh tại máy nhóm, rồi đối chiếu frame lân cận và matching hai bản. Không xóa hộp chỉ vì số điểm bằng 0 hoặc chỉnh nhãn theo v2; các dấu hiệu đó còn có thể do che khuất, thiếu dữ liệu hoặc lỗi mô hình.

2. Vì sao dùng episode thay cho từng frame lỗi làm đơn vị phân tích? Ví dụ trong dữ liệu của nhóm mà đếm theo frame cho kết luận khác với đếm theo episode:

Episode gom các frame cùng loại/cùng track thành một diễn biến lỗi, giúp tránh để một lỗi kéo dài lấn át các lỗi khác khi chỉ đếm frame. Trong mẫu nhóm: id có 18 episode/22 lượt episode-frame; size có 5 episode/34 lượt. Đếm episode thì id nhiều hơn, đếm lượt frame thì size nhiều hơn. Các lượt có thể chồng nhau, không coi là số frame duy nhất hoặc GT độc lập.

3. Một kết luận của nhóm mà bạn chưa chắc chắn, và phép đo nào sẽ làm nó chắc chắn hơn:

Hai ứng viên xóa nhãn chồng chưa đủ chắc để đưa vào sửa đã xác nhận. Cần xem trực tiếp một hay hai vật, class nào đúng và ID nào phải giữ; hiện fixes.csv có 0 thao tác, không đồng nghĩa bộ nhãn không có lỗi hoặc đã đo cải thiện bằng 0%.

Nguồn tổng hợp: [numeric_review.md](numeric_review.md), [báo cáo nhóm](group_report.md).
