# Exit ticket — Phạm Văn Dương, nhóm NHOM47

MSSV: 2A202603332. Bản nháp lý thuyết/số tổng hợp do Codex hỗ trợ; thành viên tự đọc, sửa và xác nhận, chưa nộp exit ticket hoặc ghi nhận trải nghiệm cá nhân.

1. Một phép đo phân biệt lỗi do nhãn với lỗi do mô hình khi cả hai cùng cho ra một episode miss, và vì sao:

Em sẽ so cùng hộp giữa hai bản, kiểm support, kích thước/yaw/class nhãn và gap. Một episode miss có thể đồng thời phù hợp MDL và LBL; phép đo phân biệt là kiểm hộp có bám vật thật và chuỗi nhãn có ổn định không, thay vì chọn nguyên nhân chỉ từ loại miss.

2. Vì sao dùng episode thay cho từng frame lỗi làm đơn vị phân tích? Ví dụ trong dữ liệu của nhóm mà đếm theo frame cho kết luận khác với đếm theo episode:

Episode gom các frame cùng loại/cùng track thành một diễn biến lỗi, giúp tránh để một lỗi kéo dài lấn át các lỗi khác khi chỉ đếm frame. Trong mẫu nhóm: id có 18 episode/22 lượt episode-frame; size có 5 episode/34 lượt. Đếm episode thì id nhiều hơn, đếm lượt frame thì size nhiều hơn. Các lượt có thể chồng nhau, không coi là số frame duy nhất hoặc GT độc lập.

3. Một kết luận của nhóm mà bạn chưa chắc chắn, và phép đo nào sẽ làm nó chắc chắn hơn:

Các mã tạm 18 MDL, 7 LBL, 13 SNS, 2 PRC cần kiểm lại, nhất là khi nhiều giả thuyết cùng phù hợp. Em đề xuất phản biện ít nhất 5 mục/người, xác nhận số đo và phép đo phân biệt, rồi mới chốt mã; chưa có độ đúng do coach chấm.

Nguồn tổng hợp: [numeric_review.md](numeric_review.md), [báo cáo nhóm](group_report.md).
