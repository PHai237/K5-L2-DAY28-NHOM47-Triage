# Đối chiếu rubric và sản phẩm — NHOM47

| Tiêu chí | Sản phẩm / bằng chứng | Trạng thái thật |
| --- | --- | --- |
| Tái lập 12 điểm | `ket-qua/metrics_repro.md`: 6 cấu hình, 20 hàng sequence, pooling, tử/mẫu số, delta và độ nhạy | Đã kiểm số tổng hợp; không chạy lại T2 |
| Cắt lát/thời gian 15 điểm | `ket-qua/slices.md`, `audit_aggregates.py` | Người dùng chạy T3 PASS; đã kiểm số tổng hợp, có nhận xét class/khoảng cách/gap/thời gian; chưa xác nhận nguyên nhân |
| Nguyên nhân 30 điểm | `offline_day28.py prepare/check`, mẫu gốc hiện có | Đã chuẩn bị công cụ; chưa kiểm `triage.json` thật hoặc xác nhận độ đúng T4 |
| Sửa nhãn 15 điểm | Checker tuần tự và hướng dẫn P3 | Đã kiểm giả lập/parity UI; chưa kiểm `fixes.csv` thật, căn cứ LiDAR hay điểm coach |
| Weighted recall 8 điểm | `report/team/group_report.md`, slices | 7231/8658→6762/8658, −5,4170 đpt; có lý do trọng số, so recall thường và IDSW riêng |
| Báo cáo/quyết định 12 điểm | `group_report.md`, `decision.md` | Đã viết phần độc lập và đề nghị Hold; bảng nguyên nhân/căn cứ T5/điểm coach chờ bằng chứng, không dùng số 0 |
| Trình bày/exit ticket 8 điểm | `ket-qua/present.pdf`: 5 slide chính + 1 bonus | PDF đã dựng; chưa trình bày, chất vấn, exit ticket hoặc LMS |
| Bonus A tối đa +4 | `ket-qua/cvat_features.md`: 6 tính năng, mỗi dòng có sequence/số/hành vi/ưu tiên/cách đo | Đã chuẩn bị; điểm do coach quyết định |
| Bonus B tối đa +6 | `src/tinh-nang/track_health.py`, README, slide 6 | Mã/demo giả lập đã kiểm; chưa chạy thật, đo hiệu quả hoặc demo ≤2 phút; chưa đạt trọn điều kiện B |

Sản phẩm theo SUBMISSION: TEAM đã có nhận diện thật; 4 báo cáo cá nhân có phân công cân đối, phần việc thực tế/điều học chờ chính thành viên. Mẫu 40 hiện có giữ nguyên, không đọc/tạo lại trong AI; triage/fixes thật không được AI tạo. Ngày 15/12/2026, người dùng đồng ý phân công và cho phép push mã/hồ sơ tổng hợp. Đã kiểm repo PUBLIC và quyền ADMIN; bản xuất episode/track giữ ngoài Git. Hai tag nộp chờ T4/T5 và nơi nộp hồ sơ chi tiết được coach duyệt. Không thay xác nhận coach bằng đồng ý push hoặc checker PASS; không tự tính điểm dự kiến.
