# Tổng hợp bản nhóm hiện hành — NHOM47

Mốc chốt 16/12/2026 lúc 18:34: `triage.json` được Dương xuất từ bàn kiểm sau khi đủ điều kiện quy trình. Bản nguồn, `triage.json` và biên nhận SHA-256 chỉ lưu nội bộ. Mã vẫn là giả thuyết có bằng chứng, chưa phải gold hay điểm coach.

Bản nguồn: Dương1834.

## Mã nguyên nhân tạm trong mẫu cố định

| Mã tạm | Số episode | Mẫu số | Tỉ lệ trong mẫu |
| --- | --- | --- | --- |
| MDL | 18 | 40 | 45,0% |
| LBL | 8 | 40 | 20,0% |
| SNS | 12 | 40 | 30,0% |
| PRC | 2 | 40 | 5,0% |

Đây là mã của cả 40 mục trong bản xuất chốt; mỗi mục đã có chủ mục tự xác nhận. Mẫu ưu tiên lỗi cấu trúc; tỷ lệ này không ước lượng phần suy giảm recall do từng nguyên nhân. Bản phân tích số ban đầu 18/7/13/2 được giữ làm lịch sử trong [numeric_review.md](numeric_review.md); báo cáo và slide hiện hành dùng bảng 18/8/12/2 trên.

## Cờ theo phần chủ mục

| Vai chủ mục | Đã tích phụ trách | Được giao | Có cờ phản biện | Số mục của vai |
| --- | --- | --- | --- | --- |
| P1 | 10 | 10 | 9 | 10 |
| P2 | 10 | 10 | 5 | 10 |
| P3 | 10 | 10 | 10 | 10 |
| P4 | 10 | 10 | 5 | 10 |

Tổng: **40/40 cờ phụ trách, 29/40 cờ phản biện**. Cột phản biện đếm cờ trên mục thuộc vai. Người phản biện theo vòng: Hùng kiểm 9 mục P1, Hải 5 mục P2, Dương 10 mục P3, Hạ 5 mục P4; mỗi vai đạt ≥5. Dấu phản biện nghĩa là đã kiểm; Hải ghi 2 mục P2 còn chưa chắc về nguyên nhân.

P1 mục 21: Hải chốt MDL lúc 17:29 sau khi đối chiếu giới hạn phạm vi BEV. P4: Hùng bổ sung câu quan sát cho 10 mục; mục 24 từng mô tả nhầm sự kiện của mục khác, Hùng đã tự xem lại, sửa và tích trước lần xuất 18:34. Checker offline: 40/40 hợp lệ, không lỗi/cảnh báo; `sample40.json` giữ nguyên byte. [Bàn giao P2](handoff_P2_T4.md).

## Kiểm hình ảnh bổ sung theo ủy quyền

| Lượt kiểm bổ sung | Số mục | Mẫu số |
| --- | --- | --- |
| BEV được ủy quyền | 14 | 40 |
| P4 trong lượt BEV | 10 | 10 |

Đã xem đủ 10 mục P4 và 4 mục còn vướng, soạn một bản triage phân tích riêng; bản này không phải `triage.json` xuất chốt và không làm tăng cờ con người. Không ghi lượt này thành Hùng đã xem hoặc Hạ đã phản biện. Độ chắc:2 cao,5 vừa,7 thấp; mã vẫn tạm với giả thuyết còn lại/phép kiểm phân biệt. [Kết quả và giới hạn phạm vi BEV](authorized_visual_review.md).

## Phương án T5 hiện tại

Giữ `fixes.csv` ở **0 thao tác**, không áp dụng 2 ứng viên chưa được duyệt. Chưa đủ căn cứ chọn vật/class/ID cần giữ và toàn bộ phạm vi frame; đúng cú pháp không chứng minh sửa đúng. Nhãn nguồn giữ nguyên; chưa có điểm chất lượng từ coach. Đây là lựa chọn giữ nguyên khi bằng chứng chưa đủ, không phải kết luận nhãn sạch.

Phần quan sát bổ sung và bản soạn T4 đã hoàn tất theo phạm vi được ủy quyền; không tiếp tục ghi chỉ thiếu lượt xem P4. Ghi nhận cá nhân/phản biện thực tế và nơi nộp vẫn cần đúng người, không tự tạo đóng góp hoặc điểm coach. Xem [điều kiện chốt](finalization_audit.md).
