# Cắt lát — Nhóm NHOM47

Kết quả tổng hợp T3 offline, IoU BEV ≥ 0,3; API `load_seq`, `match_all`. Ghép tham lam trên toàn bộ hộp trong từng frame trước khi lọc lát, không xét class. Mỗi hộp GT khớp khi `lab_match >= 0`. Không lọc score, không rematch riêng từng lát.

Mỗi recall ghi TP/GT; delta = 100 × (TP v2 − TP v1) / GT, tính trước khi làm tròn. GT < 30 được cảnh báo ít mẫu; GT = 0 ghi N/A. Các nhóm lát khác nhau chồng lặp, chỉ cộng các lát trong cùng một nhóm.

| Lát | Định nghĩa | Recall v1 (a/b) | Recall v2 (a/b) | Nhận xét |
| --- | --- | --- | --- | --- |
| Khoảng cách BEV: < 10 m | hypot(x, y) của tâm GT; [0,10), [10,20), [20,30), [30,+∞) m | 92.3077% (492/533) | 91.1820% (486/533) | Δ -1.1257 đpt |
| Khoảng cách BEV: 10–20 m | hypot(x, y) của tâm GT; [0,10), [10,20), [20,30), [30,+∞) m | 89.1546% (1044/1171) | 80.7857% (946/1171) | Δ -8.3689 đpt |
| Khoảng cách BEV: 20–30 m | hypot(x, y) của tâm GT; [0,10), [10,20), [20,30), [30,+∞) m | 84.8031% (1077/1270) | 79.0551% (1004/1270) | Δ -5.7480 đpt |
| Khoảng cách BEV: ≥ 30 m | hypot(x, y) của tâm GT; [0,10), [10,20), [20,30), [30,+∞) m | 79.9063% (3070/3842) | 78.1364% (3002/3842) | Δ -1.7699 đpt |
| Class nhãn: Class 1 | cls của GT, lần lượt 1, 2, 3, 4, 5; matching vẫn không xét class | 82.8366% (3808/4597) | 82.3798% (3787/4597) | Δ -0.4568 đpt |
| Class nhãn: Class 2 | cls của GT, lần lượt 1, 2, 3, 4, 5; matching vẫn không xét class | 90.9910% (202/222) | 90.9910% (202/222) | Δ +0.0000 đpt |
| Class nhãn: Class 3 | cls của GT, lần lượt 1, 2, 3, 4, 5; matching vẫn không xét class | 80.6452% (125/155) | 80.6452% (125/155) | Δ +0.0000 đpt |
| Class nhãn: Class 4 | cls của GT, lần lượt 1, 2, 3, 4, 5; matching vẫn không xét class | 83.8636% (1107/1320) | 82.8030% (1093/1320) | Δ -1.0606 đpt |
| Class nhãn: Class 5 | cls của GT, lần lượt 1, 2, 3, 4, 5; matching vẫn không xét class | 84.4828% (441/522) | 44.2529% (231/522) | Δ -40.2299 đpt |
| Điểm LiDAR: < 8 điểm | support[(label, frame, track_id)].n_points; thiếu, âm hoặc không nguyên vào nhóm riêng | 8.2207% (73/888) | 7.9955% (71/888) | Δ -0.2252 đpt |
| Điểm LiDAR: 8–19 điểm | support[(label, frame, track_id)].n_points; thiếu, âm hoặc không nguyên vào nhóm riêng | 93.7790% (1010/1077) | 91.4578% (985/1077) | Δ -2.3213 đpt |
| Điểm LiDAR: 20–39 điểm | support[(label, frame, track_id)].n_points; thiếu, âm hoặc không nguyên vào nhóm riêng | 91.0035% (1052/1156) | 84.7751% (980/1156) | Δ -6.2284 đpt |
| Điểm LiDAR: ≥ 40 điểm | support[(label, frame, track_id)].n_points; thiếu, âm hoặc không nguyên vào nhóm riêng | 96.0217% (3548/3695) | 92.0704% (3402/3695) | Δ -3.9513 đpt |
| Điểm LiDAR: Thiếu/không hợp lệ | support[(label, frame, track_id)].n_points; thiếu, âm hoặc không nguyên vào nhóm riêng | N/A (0/0; không có GT) | N/A (0/0; không có GT) | Δ N/A đpt; ÍT MẪU (GT < 30) |
| Vị trí sequence: Đầu | floor(3 × frame / n_frames): 0=đầu, 1=giữa, 2=cuối; dùng chỉ số frame, không chia theo số GT | 87.9985% (2427/2758) | 83.7563% (2310/2758) | Δ -4.2422 đpt |
| Vị trí sequence: Giữa | floor(3 × frame / n_frames): 0=đầu, 1=giữa, 2=cuối; dùng chỉ số frame, không chia theo số GT | 83.1647% (1808/2174) | 79.2088% (1722/2174) | Δ -3.9558 đpt |
| Vị trí sequence: Cuối | floor(3 × frame / n_frames): 0=đầu, 1=giữa, 2=cuối; dùng chỉ số frame, không chia theo số GT | 76.8577% (1448/1884) | 74.6285% (1406/1884) | Δ -2.2293 đpt |
| Khoảng đứt: Gần khoảng đứt | gap g nằm giữa g−1 và g; gần nếu min(abs(f−(g−1)), abs(f−g)) ≤ 2, tức [g−3,g+2] cắt theo sequence | 89.1639% (1333/1495) | 85.2174% (1274/1495) | Δ -3.9465 đpt |
| Khoảng đứt: Ngoài vùng gần khoảng đứt | gap g nằm giữa g−1 và g; gần nếu min(abs(f−(g−1)), abs(f−g)) ≤ 2, tức [g−3,g+2] cắt theo sequence | 81.7516% (4350/5321) | 78.2560% (4164/5321) | Δ -3.4956 đpt |

## Kiểm tổng các phân hoạch

| Nhóm | GT | TP v1 | TP v2 | Đối chiếu baseline |
| --- | --- | --- | --- | --- |
| Khoảng cách BEV | 6816 | 5683 | 5438 | PASS |
| Class nhãn | 6816 | 5683 | 5438 | PASS |
| Điểm LiDAR | 6816 | 5683 | 5438 | PASS |
| Vị trí sequence | 6816 | 5683 | 5438 | PASS |
| Khoảng đứt | 6816 | 5683 | 5438 | PASS |

Baseline: v1 83.3773% (5683/6816), v2 79.7829% (5438/6816); Δ -3.5945 đpt. Chỉ ghi tệp sau khi mọi kiểm tra GT, tử số và mẫu số đạt.

## Lát nào suy giảm nhiều nhất từ v1 sang v2?

Suy giảm lớn nhất trong các lát GT ≥ 30: Class nhãn / Class 5: 84.4828% (441/522) → 44.2529% (231/522), Δ -40.2299 đpt.

Các lát ít mẫu vẫn được giữ trong bảng, không dùng để xếp hạng chính. Chênh lệch giữa lát có thể phản ánh thành phần mẫu; đây là mô tả, chưa kiểm định ý nghĩa thống kê.

## Lát nào có recall thấp ở cả hai bản (khả năng không phải do mô hình)?

Quy ước mô tả: thấp nếu cả hai recall < 80% và GT ≥ 30; ngưỡng này không phải tiêu chí gán nguyên nhân.

Khoảng cách BEV / ≥ 30 m: 79.9063% (3070/3842) và 78.1364% (3002/3842); Điểm LiDAR / < 8 điểm: 8.2207% (73/888) và 7.9955% (71/888); Vị trí sequence / Cuối: 76.8577% (1448/1884) và 74.6285% (1406/1884).

Recall thấp ở cả hai bản không đủ để loại trừ lỗi mô hình hoặc kết luận lỗi nhãn/cảm biến/quy trình. Cần T4 và bằng chứng do nhóm kiểm tra trực tiếp trước khi gán nguyên nhân gốc.

## Theo sequence và đối chiếu trên cùng GT

| Sequence | GT | Recall v1 | Recall v2 | Δ đpt | TP v1 mất ở v2 | TP v2 mới có |
| --- | --- | --- | --- | --- | --- | --- |
| sequence_01 | 1662 | 86.1011% (1431/1662) | 81.2274% (1350/1662) | -4.8736 | 81 | 0 |
| sequence_02 | 1079 | 91.4736% (987/1079) | 86.2836% (931/1079) | -5.1900 | 56 | 0 |
| sequence_03 | 1155 | 75.2381% (869/1155) | 71.4286% (825/1155) | -3.8095 | 44 | 0 |
| sequence_04 | 1422 | 78.0591% (1110/1422) | 75.3165% (1071/1422) | -2.7426 | 39 | 0 |
| sequence_05 | 1498 | 85.8478% (1286/1498) | 84.1789% (1261/1498) | -1.6689 | 25 | 0 |

Mất = khớp v1 nhưng không khớp v2; mới có = không khớp v1 nhưng khớp v2. TP v2 − TP v1 = mới có − mất. Đây là trạng thái matching, không phải kết luận nguồn lỗi.

## Recall theo sequence và đoạn thời gian

| Sequence | Đoạn | Recall v1 TP/GT | Recall v2 TP/GT | Δ đpt | Lưu ý |
| --- | --- | --- | --- | --- | --- |
| sequence_01 | Đầu | 91.7836% (458/499) | 87.1743% (435/499) | -4.6092 |  |
| sequence_01 | Giữa | 92.4242% (427/462) | 85.7143% (396/462) | -6.7100 |  |
| sequence_01 | Cuối | 77.8887% (546/701) | 74.0371% (519/701) | -3.8516 |  |
| sequence_02 | Đầu | 90.8273% (505/556) | 84.8921% (472/556) | -5.9353 |  |
| sequence_02 | Giữa | 92.5697% (299/323) | 88.2353% (285/323) | -4.3344 |  |
| sequence_02 | Cuối | 91.5000% (183/200) | 87.0000% (174/200) | -4.5000 |  |
| sequence_03 | Đầu | 93.4694% (458/490) | 87.9592% (431/490) | -5.5102 |  |
| sequence_03 | Giữa | 59.3443% (181/305) | 54.4262% (166/305) | -4.9180 |  |
| sequence_03 | Cuối | 63.8889% (230/360) | 63.3333% (228/360) | -0.5556 |  |
| sequence_04 | Đầu | 74.1220% (401/541) | 70.0555% (379/541) | -4.0665 |  |
| sequence_04 | Giữa | 74.7368% (426/570) | 72.2807% (412/570) | -2.4561 |  |
| sequence_04 | Cuối | 90.9968% (283/311) | 90.0322% (280/311) | -0.9646 |  |
| sequence_05 | Đầu | 90.0298% (605/672) | 88.2440% (593/672) | -1.7857 |  |
| sequence_05 | Giữa | 92.4125% (475/514) | 90.0778% (463/514) | -2.3346 |  |
| sequence_05 | Cuối | 66.0256% (206/312) | 65.7051% (205/312) | -0.3205 |  |

## Lỗi theo thời gian

Các bảng sau chỉ tổng hợp theo sequence và ba đoạn thời gian, không chứa dòng hộp, ID track, frame cụ thể hay episode. Với 60 frame: đầu 0–19, giữa 20–39, cuối 40–59. Khoảng đứt dùng `gaps` chính thức, không coi `ego[0] = None` là gap. Vùng ±2 frame được tính từ cả hai bờ của gap; khác quy ước `near_gap` ±1 trong `episodes.py`.

Lỗi: miss=GT không khớp; FP=dự đoán không khớp; cls=class khác; yaw=lệch góc quấn >90°; size=tỉ số kích thước bất kỳ vượt 1,3 theo kiểm tra log của evalkit; id_L/id_P=đổi ID đối ứng so với lần khớp gần nhất trên từng phía. id_P không cộng vào metric IDSW. Các loại lỗi có thể chồng lặp trên cùng hộp.

| Sequence | Bản | Đoạn | Recall TP/GT | FN | FP | id_L | id_P | cls | yaw | size | GT track-frame lỗi | FP track-frame | Frame ≥2 GT track lỗi / frame đoạn |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sequence_01 | v1 | Đầu | 91.7836% (458/499) | 41 | 8 | 0 | 0 | 14 | 5 | 2 | 62 | 8 | 15/20 |
| sequence_01 | v1 | Giữa | 92.4242% (427/462) | 35 | 11 | 2 | 3 | 0 | 5 | 5 | 48 | 11 | 16/20 |
| sequence_01 | v1 | Cuối | 77.8887% (546/701) | 155 | 0 | 16 | 13 | 17 | 0 | 0 | 181 | 0 | 20/20 |
| sequence_01 | v2 | Đầu | 87.1743% (435/499) | 64 | 8 | 4 | 2 | 14 | 5 | 19 | 106 | 8 | 20/20 |
| sequence_01 | v2 | Giữa | 85.7143% (396/462) | 66 | 16 | 6 | 5 | 0 | 5 | 12 | 90 | 16 | 17/20 |
| sequence_01 | v2 | Cuối | 74.0371% (519/701) | 182 | 4 | 15 | 11 | 36 | 7 | 1 | 236 | 4 | 20/20 |
| sequence_02 | v1 | Đầu | 90.8273% (505/556) | 51 | 0 | 0 | 0 | 0 | 0 | 0 | 51 | 0 | 15/20 |
| sequence_02 | v1 | Giữa | 92.5697% (299/323) | 24 | 0 | 0 | 0 | 0 | 0 | 0 | 24 | 0 | 7/20 |
| sequence_02 | v1 | Cuối | 91.5000% (183/200) | 17 | 0 | 0 | 0 | 0 | 0 | 0 | 17 | 0 | 4/20 |
| sequence_02 | v2 | Đầu | 84.8921% (472/556) | 84 | 6 | 5 | 4 | 0 | 1 | 31 | 121 | 6 | 19/20 |
| sequence_02 | v2 | Giữa | 88.2353% (285/323) | 38 | 0 | 4 | 2 | 7 | 2 | 0 | 51 | 0 | 14/20 |
| sequence_02 | v2 | Cuối | 87.0000% (174/200) | 26 | 4 | 2 | 0 | 0 | 0 | 0 | 28 | 4 | 8/20 |
| sequence_03 | v1 | Đầu | 93.4694% (458/490) | 32 | 6 | 5 | 2 | 2 | 0 | 0 | 38 | 6 | 10/20 |
| sequence_03 | v1 | Giữa | 59.3443% (181/305) | 124 | 130 | 0 | 0 | 0 | 0 | 0 | 124 | 130 | 13/20 |
| sequence_03 | v1 | Cuối | 63.8889% (230/360) | 130 | 1 | 7 | 0 | 0 | 0 | 0 | 137 | 1 | 15/20 |
| sequence_03 | v2 | Đầu | 87.9592% (431/490) | 59 | 6 | 11 | 6 | 2 | 0 | 1 | 72 | 6 | 15/20 |
| sequence_03 | v2 | Giữa | 54.4262% (166/305) | 139 | 128 | 1 | 0 | 0 | 0 | 6 | 146 | 128 | 17/20 |
| sequence_03 | v2 | Cuối | 63.3333% (228/360) | 132 | 10 | 10 | 2 | 0 | 0 | 19 | 161 | 10 | 20/20 |
| sequence_04 | v1 | Đầu | 74.1220% (401/541) | 140 | 1 | 1 | 0 | 0 | 0 | 0 | 141 | 1 | 18/20 |
| sequence_04 | v1 | Giữa | 74.7368% (426/570) | 144 | 10 | 9 | 0 | 0 | 0 | 10 | 163 | 10 | 20/20 |
| sequence_04 | v1 | Cuối | 90.9968% (283/311) | 28 | 4 | 0 | 0 | 0 | 4 | 0 | 32 | 4 | 8/20 |
| sequence_04 | v2 | Đầu | 70.0555% (379/541) | 162 | 1 | 3 | 2 | 0 | 0 | 6 | 171 | 1 | 20/20 |
| sequence_04 | v2 | Giữa | 72.2807% (412/570) | 158 | 11 | 17 | 4 | 4 | 6 | 17 | 202 | 11 | 20/20 |
| sequence_04 | v2 | Cuối | 90.0322% (280/311) | 31 | 16 | 0 | 0 | 0 | 4 | 2 | 37 | 16 | 11/20 |
| sequence_05 | v1 | Đầu | 90.0298% (605/672) | 67 | 12 | 1 | 0 | 4 | 0 | 0 | 72 | 12 | 17/20 |
| sequence_05 | v1 | Giữa | 92.4125% (475/514) | 39 | 3 | 6 | 5 | 4 | 8 | 7 | 62 | 3 | 16/20 |
| sequence_05 | v1 | Cuối | 66.0256% (206/312) | 106 | 0 | 2 | 2 | 0 | 0 | 0 | 108 | 0 | 16/20 |
| sequence_05 | v2 | Đầu | 88.2440% (593/672) | 79 | 17 | 6 | 2 | 14 | 9 | 6 | 114 | 17 | 18/20 |
| sequence_05 | v2 | Giữa | 90.0778% (463/514) | 51 | 8 | 8 | 7 | 4 | 8 | 27 | 96 | 8 | 18/20 |
| sequence_05 | v2 | Cuối | 65.7051% (205/312) | 107 | 0 | 2 | 2 | 0 | 0 | 2 | 111 | 0 | 16/20 |

GT track-frame lỗi đếm mỗi track nhãn tối đa một lần mỗi frame, gộp miss/cls/yaw/size/id_L/id_P; id_P khớp được quy về track GT hiện tại. FP track-frame đếm track dự đoán chưa khớp riêng. Không gộp ID số của hai phía thành cùng một track.

## Số track đồng thời bị lỗi

| Sequence | Bản | 0 GT track | 1 GT track | 2 GT track | 3–4 GT track | ≥5 GT track | Max GT track | Max FP track | Max tổng hai phía | Tổng frame |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sequence_01 | v1 | 4 | 5 | 9 | 15 | 27 | 14 | 1 | 14 | 60 |
| sequence_01 | v2 | 2 | 1 | 3 | 14 | 40 | 17 | 3 | 17 | 60 |
| sequence_02 | v1 | 14 | 20 | 14 | 10 | 2 | 6 | 0 | 6 | 60 |
| sequence_02 | v2 | 7 | 12 | 11 | 14 | 16 | 13 | 2 | 13 | 60 |
| sequence_03 | v1 | 11 | 11 | 6 | 11 | 21 | 33 | 38 | 71 | 60 |
| sequence_03 | v2 | 3 | 5 | 5 | 20 | 27 | 33 | 34 | 67 | 60 |
| sequence_04 | v1 | 5 | 9 | 10 | 16 | 20 | 27 | 2 | 29 | 60 |
| sequence_04 | v2 | 3 | 6 | 5 | 21 | 25 | 36 | 2 | 38 | 60 |
| sequence_05 | v1 | 5 | 6 | 14 | 16 | 19 | 22 | 2 | 22 | 60 |
| sequence_05 | v2 | 2 | 6 | 9 | 13 | 30 | 22 | 2 | 22 | 60 |

Năm cột phân bố là số frame, cộng lại bằng tổng frame (kể cả frame không có GT). Cực đại tổng tính trực tiếp từng frame, không cộng hai cực đại riêng.

## Mức tập trung lỗi

| Sequence | Bản | Top frame / tất cả frame | FN trong top / tổng FN | Track-frame lỗi trong top / tổng | FN trong cửa sổ liên tục lớn nhất / tổng FN | Độ rộng cửa sổ |
| --- | --- | --- | --- | --- | --- | --- |
| sequence_01 | v1 | 6/60 | 25.9740% (60/231) | 21.9355% (68/310) | 48/231 | 5 |
| sequence_01 | v2 | 6/60 | 22.7564% (71/312) | 19.7826% (91/460) | 59/312 | 5 |
| sequence_02 | v1 | 6/60 | 28.2609% (26/92) | 28.2609% (26/92) | 21/92 | 5 |
| sequence_02 | v2 | 6/60 | 29.7297% (44/148) | 29.5238% (62/210) | 38/148 | 5 |
| sequence_03 | v1 | 6/60 | 40.2098% (115/286) | 48.8532% (213/436) | 85/286 | 5 |
| sequence_03 | v2 | 6/60 | 34.8485% (115/330) | 40.3442% (211/523) | 85/330 | 5 |
| sequence_04 | v1 | 6/60 | 40.7051% (127/312) | 39.3162% (138/351) | 110/312 | 5 |
| sequence_04 | v2 | 6/60 | 39.3162% (138/351) | 36.5297% (160/438) | 121/351 | 5 |
| sequence_05 | v1 | 6/60 | 37.2642% (79/212) | 30.7393% (79/257) | 70/212 | 5 |
| sequence_05 | v2 | 6/60 | 33.3333% (79/237) | 23.9884% (83/346) | 70/237 | 5 |

Top = ceil(10% số frame), xếp riêng theo FN hoặc tổng track-frame lỗi; hai tập top có thể khác nhau và có thể rời nhau theo thời gian. Cửa sổ liên tục rộng min(5, n_frames), không vượt ranh giới sequence; không tính thời gian mất giữa các frame ở gap. Bảng ba đoạn ở trên cho biết vị trí tập trung. Nhiều track lỗi đồng thời hoặc lỗi gần gap là tương quan, chưa chứng minh nguyên nhân.

## Recall có trọng số phục vụ T6

| Cách tính | v1 | v2 | Δ đpt |
| --- | --- | --- | --- |
| Recall thường | 83.3773% (5683/6816) | 79.7829% (5438/6816) | -3.5945 |
| Class 1–3: w=1; class 4–5: w=2 | 83.5181% (7231/8658) | 78.1012% (6762/8658) | -5.4170 |

Weighted recall = Σ(w × matched) / Σw trên cùng GT; tử/mẫu số có trọng số không phải số hộp. Không lấy trung bình recall các class. IDSW là số đếm riêng, không nhân trọng số. T3 chỉ bổ sung số liệu tổng hợp; T4 và kết luận T6 chưa được xác nhận.

## Nhận xét P1 sau đối soát số tổng hợp

Class 5 giảm 210 TP trên 522 GT, chiếm 210/245=85,7143% tổng giảm TP ròng; class 2 và 3 không đổi. Đây là nơi làm thay đổi kết luận theo class, chưa phải tỉ lệ suy giảm do một nguyên nhân. Dải 10–20 m giảm mạnh nhất theo khoảng cách (1044/1171→946/1171, −8,3689 đpt); ngoài 30 m có recall thấp hơn ở cả hai bản nhưng giảm ít hơn. Các lát class/khoảng cách/số điểm có thể chứa cùng GT, không cộng phần giảm của các nhóm này.

Weighted recall giảm 469/8658×100=5,4170 đpt, mạnh hơn mức thường 245/6816×100=3,5945 đpt; độ chênh 1,8225 đpt được tính trước khi làm tròn. Cần ưu tiên class 5 khi kiểm T4 và đánh giá mô hình, không suy từ trọng số rằng class đó có ý nghĩa an toàn cụ thể khi chưa có định nghĩa class.

Theo thời gian, sequence_03 giữa có recall 181/305→166/305; v2 có FN=139, FP=128, 17/20 frame có ≥2 GT track lỗi. sequence_03 cuối có 20/20 frame thỏa điều kiện này. Trong toàn sequence_03, 6/60 frame top chứa 115/330=34,8485% FN v2; max đồng thời là 33 GT track lỗi và 67 track lỗi tổng hai phía. Chưa có tọa độ frame cụ thể hoặc kết luận đồng bộ. sequence_04 v2 có 138/351=39,3162% FN ở 6/60 frame top; điều này cho thấy lỗi tập trung, không đồng nghĩa một nguyên nhân chung.

Gần gap v2 đạt 1274/1495=85,2174%, ngoài vùng đạt 4164/5321=78,2560%; mức gộp không cho thấy recall gần gap thấp hơn. Cần kiểm cùng class/khoảng cách/số điểm và timestamps trực tiếp trước khi quy PRC. <8 điểm có recall thấp ở cả hai bản (73/888 và 71/888), nhưng ≥40 điểm vẫn giảm (3548/3695→3402/3695), nên số điểm riêng lẻ không phân biệt hết MDL/LBL/SNS/PRC.

Kiểm bằng `audit_aggregates.py`: 19 lát, 5 phân hoạch, 130 tỉ lệ hiển thị và 30 hàng thời gian đối chiếu đúng số đếm; weighted kiểm lại từ 5 class là 7231/8658 và 6762/8658. Phần đối soát T3 chỉ dùng báo cáo tổng hợp, không chạy lại T3. Lượt tiếp tục T4 đã đọc bảng chi tiết sau khi người dùng xác nhận coach cho phép, vẫn không xem ảnh LiDAR; xem tổng hợp mã tạm và giới hạn trong `report/team/numeric_review.md`.
