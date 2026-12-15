# Tái lập số liệu — Nhóm NHOM47

Nguồn: số đếm tổng hợp của 6 lượt T2 do nhóm cung cấp; đối chiếu số công bố trong template và `docs/lab-day28.html` mục 1. Phiên Codex này chỉ tính trên số tổng hợp, không đọc gói dữ liệu và không chạy lại T2. T3 đã được người dùng chạy offline và kiểm lại báo cáo tổng hợp trong phiên tiếp tục; T4 chưa xác nhận. Chưa kết luận nguyên nhân gốc.

Lệnh đã chạy (6 cấu hình T2 nhóm xác nhận đã hoàn tất):

Danh sách dưới đây ghi cú pháp tương ứng với các cấu hình đã cung cấp. Chưa có log câu lệnh gốc để xác nhận nguyên văn thứ tự các cờ.

```
python -m evalkit --metrics all --v1
python -m evalkit --metrics all
python -m evalkit --metrics all --v1 --iou 0.5
python -m evalkit --metrics all --iou 0.5
python -m evalkit --metrics all --v1 --consecutive-idsw
python -m evalkit --metrics all --consecutive-idsw
```

## Gộp 5 sequence

| Chỉ số | Bản | Đội mô hình công bố | Nhóm đo | Chênh lệch | Tử số / mẫu số | Giải thích chênh lệch |
| --- | --- | --- | --- | --- | --- | --- |
| Recall | v1 | 83.4% | 83.3773% | -0.0227 đpt | 5683/6816 | Khớp khi làm tròn 1 chữ số; sai khác do làm tròn. |
| Recall | v2 | 79.8% | 79.7829% | -0.0171 đpt | 5438/6816 | Khớp khi làm tròn 1 chữ số; sai khác do làm tròn. |
| Precision | v1 | 96.8% | 96.8308% | +0.0308 đpt | 5683/5869 | Khớp khi làm tròn 1 chữ số; sai khác do làm tròn. |
| Precision | v2 | 95.9% | 95.8576% | -0.0424 đpt | 5438/5673 | Khớp khi làm tròn 1 chữ số; sai khác do làm tròn. |
| IDSW | v1 | 49 | 49 | 0 | 49 lần đổi pred ID phía track nhãn; không có mẫu số | Khớp số công bố. |
| IDSW | v2 | 94 | 94 | 0 | 94 lần đổi pred ID phía track nhãn; không có mẫu số | Khớp số công bố. |
| Frag | v1 | 207 | 207 | 0 | 207 = tổng max(0, số đoạn khớp − 1); không có mẫu số | Khớp số công bố. |
| Frag | v2 | 225 | 225 | 0 | 225 = tổng max(0, số đoạn khớp − 1); không có mẫu số | Khớp số công bố. |

Recall = TP / số hộp nhãn. Precision = TP / số hộp dự đoán. IDSW và Frag là số đếm sự kiện, ghi số đếm và cách đếm vào cột bằng chứng.

## Theo sequence (v1)

| Sequence | Số hộp nhãn | Số hộp dự đoán | TP | Recall | Precision | IDSW | Frag |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sequence_01 | 1662 | 1450 | 1431 | 86.1011% (1431/1662) | 98.6897% (1431/1450) | 18 | 57 |
| sequence_02 | 1079 | 987 | 987 | 91.4736% (987/1079) | 100.0000% (987/987) | 0 | 26 |
| sequence_03 | 1155 | 1006 | 869 | 75.2381% (869/1155) | 86.3817% (869/1006) | 12 | 33 |
| sequence_04 | 1422 | 1125 | 1110 | 78.0591% (1110/1422) | 98.6667% (1110/1125) | 10 | 50 |
| sequence_05 | 1498 | 1301 | 1286 | 85.8478% (1286/1498) | 98.8470% (1286/1301) | 9 | 41 |
| ALL | 6816 | 5869 | 5683 | 83.3773% (5683/6816) | 96.8308% (5683/5869) | 49 | 207 |

## Theo sequence (v2)

| Sequence | Số hộp nhãn | Số hộp dự đoán | TP | Recall | Precision | IDSW | Frag |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sequence_01 | 1662 | 1378 | 1350 | 81.2274% (1350/1662) | 97.9681% (1350/1378) | 25 | 62 |
| sequence_02 | 1079 | 941 | 931 | 86.2836% (931/1079) | 98.9373% (931/941) | 11 | 32 |
| sequence_03 | 1155 | 969 | 825 | 71.4286% (825/1155) | 85.1393% (825/969) | 22 | 34 |
| sequence_04 | 1422 | 1099 | 1071 | 75.3165% (1071/1422) | 97.4522% (1071/1099) | 20 | 54 |
| sequence_05 | 1498 | 1286 | 1261 | 84.1789% (1261/1498) | 98.0560% (1261/1286) | 16 | 43 |
| ALL | 6816 | 5673 | 5438 | 79.7829% (5438/6816) | 95.8576% (5438/5673) | 94 | 225 |

## Giao thức đã kiểm

- Ngưỡng IoU: baseline BEV IoU ≥ 0,3; kiểm tra độ nhạy dùng ≥ 0,5. BEV dùng x, y, l, w, yaw; không dùng z và h. Không lọc score dự đoán.
- Cách khớp: `match_all` khớp riêng từng frame; `match_boxes` sắp cặp theo IoU giảm dần, nhận mỗi hộp tối đa một lần. Hòa IoU thì theo chỉ số dòng nhãn rồi dòng dự đoán. Ghép tham lam, không phải Hungarian. TP là số dòng nhãn có `lab_match >= 0`; FN = GT − TP, FP = Pred − TP.
- Có xét class không: không; cặp khác class vẫn có thể là TP hình học. Recall này không chứng minh class dự đoán đúng.
- Cách gộp sequence: cộng GT, Pred, TP, IDSW và Frag của 5 sequence rồi mới chia. Không lấy trung bình năm recall hoặc precision; không nối track ID giữa các sequence.
- IDSW mặc định: trên mỗi track nhãn theo thứ tự frame, so pred ID của lần khớp hiện tại với lần khớp gần nhất trước đó, kể cả có dòng không khớp hoặc gap xen giữa. `--consecutive-idsw` chỉ tính khi hai lần khớp ở frame kề nhau (`last_f == f − 1`). Không đếm đổi class, không cộng sự kiện ID ở phía track dự đoán vào metric IDSW.
- Frag: trên từng track nhãn, đếm số đoạn dòng GT liên tiếp có match rồi cộng `max(0, số đoạn − 1)`. Một dòng GT không khớp ngắt đoạn; không có match thì đóng góp 0. Theo code, frame thiếu hẳn dòng GT không tự ngắt đoạn, và gap trong ego không tự reset; không đồng nhất Frag với số gap hay mọi khoảng thiếu frame.
- Nếu có số không khớp công bố: baseline khớp ở độ chính xác công bố, không có chênh lệch số đếm chưa giải thích. Đổi IoU và cách đếm IDSW là hai phép thử riêng, mỗi phép chỉ đổi một yếu tố. Đây là kết quả T2 nhóm đã cung cấp, không chạy lại trong phiên này.

## Chênh lệch v2 − v1 từ số đếm gốc

| Chỉ số | v1 | v2 | Chênh lệch v2 − v1 |
| --- | --- | --- | --- |
| Recall | 83.3773% (5683/6816) | 79.7829% (5438/6816) | -3.5945 đpt = 100 × (5438 − 5683) / 6816 |
| Precision | 96.8308% (5683/5869) | 95.8576% (5438/5673) | -0.9732 đpt = 100 × (5438/5673 − 5683/5869) |
| GT | 6816 | 6816 | 0 |
| Pred | 5869 | 5673 | -196 |
| TP | 5683 | 5438 | -245 |
| FN | 1133 | 1378 | 245 |
| FP | 186 | 235 | 49 |
| IDSW | 49 | 94 | 45 |
| Frag | 207 | 225 | 18 |

Chênh lệch báo cáo = số đo trừ số công bố; chênh lệch hai phiên bản = v2 trừ v1. Các tỉ lệ và chênh lệch tính bằng phân số từ số đếm nguyên, chỉ làm tròn khi hiển thị (4 chữ số thập phân). Recall giảm 3,5945 đpt, làm tròn thành 3,6 đpt. Precision giảm 0,9732 đpt, làm tròn thành 1,0 đpt như bài lab; phép trừ hai số đã làm tròn 95,9 − 96,8 = −0,9 đpt làm mất độ chính xác. IDSW tăng 45/49 = 91,8367% so với v1; Frag tăng 18/207 = 8,6957%. Đây là mức tăng số sự kiện, không phải recall.

## Phân tích theo sequence ở IoU 0,3

| Sequence | Recall v1 | Recall v2 | Δ Recall (đpt) | Δ Precision (đpt) | Δ TP | Δ IDSW | Δ Frag | Phần giảm TP / tổng giảm TP |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sequence_01 | 86.1011% (1431/1662) | 81.2274% (1350/1662) | -4.8736 | -0.7216 | -81 | 7 | 5 | 81/245 (33.0612%) |
| sequence_02 | 91.4736% (987/1079) | 86.2836% (931/1079) | -5.1900 | -1.0627 | -56 | 11 | 6 | 56/245 (22.8571%) |
| sequence_03 | 75.2381% (869/1155) | 71.4286% (825/1155) | -3.8095 | -1.2424 | -44 | 10 | 1 | 44/245 (17.9592%) |
| sequence_04 | 78.0591% (1110/1422) | 75.3165% (1071/1422) | -2.7426 | -1.2144 | -39 | 10 | 4 | 39/245 (15.9184%) |
| sequence_05 | 85.8478% (1286/1498) | 84.1789% (1261/1498) | -1.6689 | -0.7911 | -25 | 7 | 2 | 25/245 (10.2041%) |

Cả 5 sequence đều giảm recall và precision, tăng IDSW và Frag; suy giảm không chỉ nằm ở một sequence. sequence_02 giảm recall nhiều nhất (−5,1900 đpt), dù vẫn có recall cao nhất cả hai bản. sequence_01 mất nhiều TP nhất: 81/245 = 33,0612% mức giảm tổng. sequence_03 có recall và precision thấp nhất ở cả hai bản; sequence_05 giảm recall ít nhất (−1,6689 đpt). Dải giảm recall là từ −5,1900 đến −1,6689 đpt.

Số đếm tổng hợp cho biết TP giảm ròng; chưa biết chính xác bao nhiêu hộp mất match và bao nhiêu hộp mới có match. T3 đã đối chiếu trên cùng GT: mất match 245, mới có match 0 theo báo cáo tổng hợp; chưa quy nguyên nhân. Không suy nguyên nhân nhãn, mô hình, cảm biến hoặc quy trình từ các khác biệt này.

## Kiểm tra độ nhạy: IoU 0,5

### Theo sequence (v1)

| Sequence | Số hộp nhãn | Số hộp dự đoán | TP | Recall | Precision | IDSW | Frag |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sequence_01 | 1662 | 1450 | 1403 | 84.4164% (1403/1662) | 96.7586% (1403/1450) | 18 | 65 |
| sequence_02 | 1079 | 987 | 975 | 90.3614% (975/1079) | 98.7842% (975/987) | 0 | 29 |
| sequence_03 | 1155 | 1006 | 854 | 73.9394% (854/1155) | 84.8907% (854/1006) | 11 | 32 |
| sequence_04 | 1422 | 1125 | 1104 | 77.6371% (1104/1422) | 98.1333% (1104/1125) | 10 | 51 |
| sequence_05 | 1498 | 1301 | 1262 | 84.2457% (1262/1498) | 97.0023% (1262/1301) | 9 | 44 |
| ALL | 6816 | 5869 | 5598 | 82.1303% (5598/6816) | 95.3825% (5598/5869) | 48 | 221 |

### Theo sequence (v2)

| Sequence | Số hộp nhãn | Số hộp dự đoán | TP | Recall | Precision | IDSW | Frag |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sequence_01 | 1662 | 1378 | 1330 | 80.0241% (1330/1662) | 96.5167% (1330/1378) | 25 | 65 |
| sequence_02 | 1079 | 941 | 920 | 85.2641% (920/1079) | 97.7683% (920/941) | 10 | 32 |
| sequence_03 | 1155 | 969 | 809 | 70.0433% (809/1155) | 83.4881% (809/969) | 21 | 34 |
| sequence_04 | 1422 | 1099 | 1065 | 74.8945% (1065/1422) | 96.9063% (1065/1099) | 20 | 55 |
| sequence_05 | 1498 | 1286 | 1235 | 82.4433% (1235/1498) | 96.0342% (1235/1286) | 16 | 47 |
| ALL | 6816 | 5673 | 5359 | 78.6238% (5359/6816) | 94.4650% (5359/5673) | 92 | 233 |

| Ngưỡng | Bản | GT | Pred | TP | Recall TP/GT | Precision TP/Pred | IDSW | Frag |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0,3 | v1 | 6816 | 5869 | 5683 | 83.3773% (5683/6816) | 96.8308% (5683/5869) | 49 | 207 |
| 0,3 | v2 | 6816 | 5673 | 5438 | 79.7829% (5438/6816) | 95.8576% (5438/5673) | 94 | 225 |
| 0,5 | v1 | 6816 | 5869 | 5598 | 82.1303% (5598/6816) | 95.3825% (5598/5869) | 48 | 221 |
| 0,5 | v2 | 6816 | 5673 | 5359 | 78.6238% (5359/6816) | 94.4650% (5359/5673) | 92 | 233 |

| Sequence | Δ Recall v2 − v1 tại IoU 0,3 (đpt) | Δ Recall v2 − v1 tại IoU 0,5 (đpt) |
| --- | --- | --- |
| sequence_01 | -4.8736 | -4.3923 |
| sequence_02 | -5.1900 | -5.0973 |
| sequence_03 | -3.8095 | -3.8961 |
| sequence_04 | -2.7426 | -2.7426 |
| sequence_05 | -1.6689 | -1.8024 |
| ALL | -3.5945 | -3.5065 |

Tăng IoU giữ nguyên GT và Pred, làm TP v1 giảm 85/6816 (recall giảm 1,2471 đpt), TP v2 giảm 79/6816 (recall giảm 1,1590 đpt). Ở IoU 0,5, v2 vẫn kém v1: recall −3,5065 đpt, precision −0,9175 đpt, IDSW +44 (92 − 48), Frag +12 (233 − 221). Cả 5 sequence vẫn giảm recall, sequence_02 vẫn giảm nhiều nhất và sequence_03 vẫn thấp nhất. Hướng suy giảm bền với hai ngưỡng đã thử; độ lớn thay đổi. Chưa có cơ sở nói kết luận bền với mọi ngưỡng.

IDSW/Frag phụ thuộc chuỗi match nên không buộc biến thiên đơn điệu theo IoU. Ở đây IDSW v1 49 → 48, v2 94 → 92; Frag v1 207 → 221, v2 225 → 233. Không dùng thay đổi ngưỡng làm bằng chứng nguyên nhân gốc.

## Kiểm tra độ nhạy: consecutive IDSW (IoU 0,3)

| Sequence | IDSW mặc định v1 | IDSW consecutive v1 | IDSW mặc định v2 | IDSW consecutive v2 | Δ consecutive v2 − v1 |
| --- | --- | --- | --- | --- | --- |
| sequence_01 | 18 | 15 | 25 | 17 | 2 |
| sequence_02 | 0 | 0 | 11 | 6 | 6 |
| sequence_03 | 12 | 5 | 22 | 11 | 6 |
| sequence_04 | 10 | 1 | 20 | 7 | 6 |
| sequence_05 | 9 | 6 | 16 | 10 | 4 |
| ALL | 49 | 27 | 94 | 51 | 24 |

Các chỉ số khác giữ nguyên baseline IoU 0,3: v1 GT=6816, Pred=5869, TP=5683, recall=5683/6816, precision=5683/5869, Frag=207; v2 GT=6816, Pred=5673, TP=5438, recall=5438/6816, precision=5438/5673, Frag=225. Các hàng sequence dùng đúng GT, Pred, TP, recall, precision và Frag trong hai bảng baseline; chỉ thay cột IDSW theo bảng trên.

Chỉ đếm lần khớp kề frame làm IDSW v1 giảm 22/49 = 44,8980%, v2 giảm 43/94 = 45,7447%. V2 vẫn cao hơn v1 24 sự kiện (51 − 27), tương ứng 24/27 = 88,8889%; mọi sequence đều tăng. Độ lớn phụ thuộc định nghĩa IDSW, còn hướng khác biệt nhất quán. 22 và 43 là các switch bị loại vì hai lần khớp không kề frame, không phải số gap hoặc số lỗi cảm biến.

## Giới hạn và bước tiếp theo

T2 xác nhận suy giảm tổng thể và tính nhạy với giao thức trên số đếm nhóm cung cấp. T3 do người dùng chạy offline, PASS GT=6816, TP v1=5683, TP v2=5438; phần đối soát T2/T3 chỉ dùng số tổng hợp, không chạy lại. Sau khi người dùng xác nhận coach cho AI đọc số chi tiết, T4 đã có 40 mã tạm từ bảng số và chưa có phản biện trực tiếp; không xem ảnh LiDAR. Nhãn nguồn giữ nguyên, T6 giữ đề nghị Hold. Xem `report/team/numeric_review.md`; không xác nhận nguyên nhân chung là nhãn hoặc đóng góp cá nhân chưa được người thực hiện xác nhận.
