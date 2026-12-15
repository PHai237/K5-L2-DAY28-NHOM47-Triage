# Exit ticket — Phạm Hải, nhóm NHOM47

MSSV: 2A202604047. Bản nháp lý thuyết/số tổng hợp do Codex hỗ trợ; thành viên tự đọc, sửa và xác nhận, chưa nộp exit ticket hoặc ghi nhận trải nghiệm cá nhân.

1. Một phép đo phân biệt lỗi do nhãn với lỗi do mô hình khi cả hai cùng cho ra một episode miss, và vì sao:

Em sẽ giữ cùng GT/frame, đối chiếu matching v1/v2, số điểm và độ ổn định hộp nhãn ở các frame lân cận. Nếu v1 vẫn khớp khi v2 mất khớp với support đủ và nhãn ổn định thì nghi mô hình hơn, nhưng chưa coi v1 là gold; nếu cả hai cùng mất khi support về 0 thì cần kiểm thêm vùng điểm và nhãn.

2. Vì sao dùng episode thay cho từng frame lỗi làm đơn vị phân tích? Ví dụ trong dữ liệu của nhóm mà đếm theo frame cho kết luận khác với đếm theo episode:

Episode gom các frame cùng loại/cùng track thành một diễn biến lỗi, giúp tránh để một lỗi kéo dài lấn át các lỗi khác khi chỉ đếm frame. Trong mẫu nhóm: id có 18 episode/22 lượt episode-frame; size có 5 episode/34 lượt. Đếm episode thì id nhiều hơn, đếm lượt frame thì size nhiều hơn. Các lượt có thể chồng nhau, không coi là số frame duy nhất hoặc GT độc lập.

3. Một kết luận của nhóm mà bạn chưa chắc chắn, và phép đo nào sẽ làm nó chắc chắn hơn:

Kết luận chưa chắc là phần giảm recall class 5 xuất phát chủ yếu từ mô hình. Class 5 mất ròng 210/245 TP nhưng đó là lát dữ liệu, không phải mã nguyên nhân; cần kiểm cùng GT, support và nhãn trên các mục mất match, đồng thời xử lý thiên lệch mẫu T4.

Nguồn tổng hợp: [numeric_review.md](numeric_review.md), [báo cáo nhóm](group_report.md).
