# Đối chiếu rubric và sản phẩm — NHOM47

Cập nhật bàn giao: đã nhập nguyên trạng bản nhóm Dương gửi, giữ P2/P3 mỗi vai 10/10. Hải đã trực tiếp kiểm 5 mục P2 và cung cấp quan sát; đã lưu 5 lượt phản biện, trong đó 2 mục còn chưa chắc. Bản trả đủ 40 mục, chỉ thêm 5 cờ phản biện; P1 phụ trách vẫn 9/10, 1 mục mở lại. Dương tiếp tục hợp nhất và đọc nhận xét riêng, chưa chốt nguyên nhân hoặc hồ sơ cuối.
| Tiêu chí | Sản phẩm / bằng chứng | Trạng thái thật |
| --- | --- | --- |
| Tái lập 12 điểm | `ket-qua/metrics_repro.md`: 6 cấu hình, 20 hàng sequence, pooling, tử/mẫu số, delta và độ nhạy | Đã kiểm số tổng hợp; không chạy lại T2 |
| Cắt lát/thời gian 15 điểm | `ket-qua/slices.md`, `audit_aggregates.py` | Người dùng chạy T3 PASS; đã kiểm số tổng hợp, có nhận xét class/khoảng cách/gap/thời gian; chưa xác nhận nguyên nhân |
| Nguyên nhân 30 điểm | `triage.json` nội bộ và `numeric_review.md` tổng hợp | Đã phân tích số 40/40 mục, MDL/LBL/SNS/PRC tạm=18/7/13/2; checker đạt; đã lưu 10 quan sát thực tế P1, đã ghi nhận Hạ/Dương mỗi người đối chiếu 5 mục P1 theo xác nhận của Hải; bản P4 báo 10/10 phụ trách và 10/10 phản biện, cần đối chiếu phạm vi; P1 đã kiểm đủ 5 mục P2, 2 mục còn chưa chắc; độ đúng coach còn chờ |
| Sửa nhãn 15 điểm | `fixes.csv` nội bộ, 2 ứng viên local/ | Đã rà số, chọn 0 thao tác; 2/2 ứng viên qua checker nhưng chưa đủ căn cứ vật/class/ID; nhãn gốc giữ nguyên, điểm coach chưa có |
| Weighted recall 8 điểm | `report/team/group_report.md`, slices | 7231/8658→6762/8658, −5,4170 đpt; có lý do trọng số, so recall thường và IDSW riêng |
| Báo cáo/quyết định 12 điểm | `group_report.md`, `decision.md` | Đã viết phần độc lập và đề nghị Hold; bảng nguyên nhân/căn cứ T5/điểm coach chờ bằng chứng, không dùng số 0 |
| Trình bày/exit ticket 8 điểm | PDF 5 slide chính + 1 bonus; 4 bản nháp exit ticket | Đã cập nhật T4 tạm/bonus thật và soạn lý thuyết; thành viên cần đọc/xác nhận, chưa trình bày/chất vấn/nộp exit ticket/LMS |
| Bonus A tối đa +4 | `ket-qua/cvat_features.md`: 6 tính năng, mỗi dòng có sequence/số/hành vi/ưu tiên/cách đo | Đã chuẩn bị; điểm do coach quyết định |
| Bonus B tối đa +6 | Track Health Monitor và slide 6 | Đã chạy bảng số thật: 347/1763 track có cờ, 2,2833 s; chưa đo precision/thời gian người kiểm trước–sau hoặc demo lớp ≤2 phút |

Sản phẩm theo SUBMISSION: TEAM có nhận diện/phân công; 4 báo cáo và bản nháp exit ticket có phần kỹ thuật/lý thuyết do AI hỗ trợ, phần tự kiểm/xác nhận chờ thành viên. Mẫu 40 giữ nguyên; sau khi người dùng xác nhận coach cho phép số chi tiết, AI đã tạo triage mã tạm và fixes 0 thao tác tại máy nhóm, không xem ảnh LiDAR. Người dùng cho phép push, repo PUBLIC và quyền ADMIN đã kiểm; các bản xuất chi tiết nằm ngoài Git. Tag nộp và nơi nộp chi tiết cần chốt theo coach. Không tự tính điểm hoặc coi checker là xác nhận độ đúng.
