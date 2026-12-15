# Lời dẫn trình bày Day 28 — NHOM47

Cập nhật bàn giao: đã nhập nguyên trạng bản nhóm Dương gửi, giữ P2/P3 mỗi vai 10/10. Hải đã trực tiếp kiểm 5 mục P2 và cung cấp quan sát; đã lưu 5 lượt phản biện, trong đó 2 mục còn chưa chắc. Bản trả đủ 40 mục, chỉ thêm 5 cờ phản biện; P1 phụ trách vẫn 9/10, 1 mục mở lại. Dương tiếp tục hợp nhất và đọc nhận xét riêng, chưa chốt nguyên nhân hoặc hồ sơ cuối.
Đây là kịch bản nháp dùng với `ket-qua/present.pdf` hiện tại, chưa phải xác nhận đã trình bày. Các vai và thời lượng dưới đây là đề nghị để nhóm luyện nói. Kịch bản chỉ có số tổng hợp; các mã T4 vẫn tạm; P4 báo 10/10 phụ trách và 10/10 phản biện, đang cần đối chiếu phạm vi với thông tin Hải từng báo 5 P2. T5 chưa có căn cứ trực tiếp và điểm coach. Khi có kết quả mới, phải cập nhật báo cáo/slide trước rồi sửa lời dẫn tương ứng.

| Slide | Người nói đề nghị | Thời gian | Nội dung |
| --- | --- | --- | --- |
| 1 | Hải · P1 | 0:00–0:45 · 45 giây | Câu hỏi và giao thức |
| 2 | Hải · P1 | 0:45–2:00 · 75 giây | Baseline và độ nhạy |
| 3 | Hùng · P4 | 2:00–3:15 · 75 giây | Lát class và weighted |
| 4 | Dương · P2, rồi Hạ · P3 | 3:15–5:00 · 105 giây | T4 60 giây, T5 45 giây |
| 5 | Hạ · P3, rồi Hùng · P4 | 5:00–6:00 · 60 giây | Điều kiện kiểm 30 giây, quyết định 30 giây |
| Q&A | Theo đầu việc | 6:00–8:00 · 120 giây | Trả lời dựa trên số và giới hạn |

Tổng năm slide chính là 360 giây. Không đọc hết các con số trên slide; chỉ nói số có vai trò trong lập luận. Slide 6 là bonus riêng, chỉ dùng nếu coach cho phép thêm thời gian; không cộng phần demo vào 6 phút chính.

## Slide 1 — Hải

“Nhóm đánh giá độc lập vì recall của v2 thấp hơn v1. Chúng em dùng cùng 6.816 hộp GT của năm sequence, matching BEV IoU từ 0,3, tham lam và không xét class. Chúng em cộng tử số và mẫu số rồi mới chia. Bốn giả thuyết cần phân biệt là mô hình, nhãn, cảm biến và quy trình. T2/T3 đã có số; T4 có bản phân tích số tạm; đã ghi 10 quan sát trực tiếp P1 do Hải cung cấp, chưa phải nguyên nhân đã xác nhận.”

Chuyển ý: “Trước hết, mức suy giảm có còn xuất hiện khi đổi ngưỡng và cách đếm IDSW không?”

## Slide 2 — Hải

“Recall giảm từ 5683/6816 xuống 5438/6816, tương ứng giảm 3,5945 điểm phần trăm. Precision giảm từ 5683/5869 xuống 5438/5673, giảm 0,9732 điểm phần trăm. Các hiệu này tính từ phân số gốc, không lấy hiệu phần trăm đã làm tròn. IDSW tăng từ 49 lên 94 và Frag tăng từ 207 lên 225.

Khi tăng IoU lên 0,5, TP là 5598 và 5359 trên cùng mẫu số 6816; recall vẫn giảm 3,5065 điểm phần trăm. Nếu chỉ đếm IDSW giữa hai lần khớp ở frame kề nhau, kết quả vẫn tăng từ 27 lên 51. Hai phép thử giữ hướng suy giảm. Điều này cho thấy kết quả không chỉ do một lựa chọn ngưỡng, nhưng chưa xác định nguyên nhân.”

Nếu còn thời gian: “Cả năm sequence đều giảm recall. Sequence_02 giảm mạnh nhất theo điểm phần trăm; sequence_01 đóng góp số TP mất lớn nhất.”

## Slide 3 — Hùng

“Lát class 5 giảm từ 441/522 xuống 231/522: mất ròng 210 TP, bằng 210/245 tổng TP giảm ròng. Vì vậy, nhóm ưu tiên kiểm class 5. Đây là vị trí tập trung suy giảm, chưa phải 85,7143% suy giảm do một nguyên nhân.

Với trọng số class 1–3 bằng 1 và class 4–5 bằng 2, recall có trọng số giảm từ 7231/8658 xuống 6762/8658, giảm 5,4170 điểm phần trăm. Mức giảm lớn hơn recall thường. Đây là kiểm độ nhạy khi tăng ưu tiên class 4–5; nhóm chưa khẳng định ý nghĩa an toàn của từng mã class.

Ít điểm không giải thích hết: ở lát từ 40 điểm trở lên, recall vẫn giảm. Recall v2 gần gap còn cao hơn ngoài vùng gap theo số gộp, nên không thể quy mọi lỗi cho khoảng đứt. Các thành phần lát khác nhau có thể gây nhiễu.”

## Slide 4 — Dương, rồi Hạ

Dương: “Mẫu NHOM47 giữ nguyên 40 episode. Bản phân tích số hiện có 18 MDL, 7 LBL, 13 SNS và 2 PRC; cả bốn số là mã tạm từ phân tích số, đã nhận kiểm chéo 5 mục P1/người từ Hạ và Dương, chờ ID, chưa có điểm độ đúng. Loại episode không phải nguyên nhân. Hải đã cung cấp đủ 10 quan sát P1, được lưu vào bản nhóm; Hạ và Dương mỗi người đã thảo luận/đối chiếu 5 mục P1 trên lớp, thống nhất theo xác nhận của Hải; Thông tin Hùng kiểm 5 mục P2 đang mâu thuẫn với bản chuyển lại ghi 10/10, cần đối chiếu với Hùng/Dương. P1 đã phản biện 5 mục P2 với 2 mục còn chưa chắc; tiếp tục đối chiếu các nhánh và hồ sơ cuối. Nhóm tiếp tục đối chiếu v1/v2 trên cùng GT, support, mật độ, nhãn và timeline của từng mục.

Trong một cửa sổ 7 frame, cùng 92 dự đoán có 6 khớp nhãn cùng frame và 92 khớp nhãn frame trước. Đây là phép thử chẩn đoán PRC phía dự đoán, chưa bù ego và không phải recall GT sau dịch frame. Nhóm chưa sửa frame hoặc baseline. Mẫu T4 ưu tiên lỗi cấu trúc nên không thể nhân tỷ lệ nguyên nhân của mẫu với 245 TP mất.”

Hạ: “T5 hiện giữ nguyên nhãn với 0 thao tác trong fixes. Hai ứng viên xóa nhãn chồng ngắn được giữ riêng nội bộ. Checker xác nhận cú pháp và thứ tự 2/2 ứng viên, Hải đã thấy hai nhãn cùng một vật ở một ứng viên, nhưng phạm vi frame và ID/class phải giữ chưa được xác nhận và phản biện. Nhóm cần kiểm LiDAR và frame lân cận trước khi chọn sửa. Không có điểm cải thiện hoặc điểm coach để báo cáo lúc này.”

## Slide 5 — Hạ, rồi Hùng

Hạ: “Trước khi chốt, mỗi người cần kiểm 10 mục phụ trách và phản biện ít nhất 5 mục của người khác. Mọi sửa phải có căn cứ trực tiếp, không quá 30 thao tác, được kiểm lại theo thứ tự và ID sau split/merge. Hồ sơ chi tiết chỉ nộp qua nơi được coach xác nhận; repo công khai chỉ chứa mã và tổng hợp.”

Hùng: “Nhóm đề nghị Hold v2 và giữ nhãn hiện tại. Ưu tiên kiểm class 5 cùng các cụm lỗi theo thời gian. Chỉ xem xét đổi quyết định sau khi nguyên nhân, biện pháp và tiêu chí chấp nhận đã được kiểm chứng. Mức suy giảm đã có số; độ đúng nguyên nhân và chất lượng sửa nhãn vẫn cần bằng chứng. Slide và lời dẫn này chưa thay việc trình bày, chất vấn, exit ticket hay LMS.”

## Chuẩn bị trả lời chất vấn

| Câu hỏi | Người phụ trách đề nghị | Trả lời ngắn có căn cứ |
| --- | --- | --- |
| Vì sao precision không giảm 0,9 đpt như lấy 95,9−96,8? | Hải | Hai số đó đã làm tròn. Tính 100×(5438/5673−5683/5869)=−0,9732 đpt từ số đếm gốc. |
| Tăng IoU có làm thay đổi kết luận? | Hải | IoU 0,5 vẫn giảm 100×(5359−5598)/6816=−3,5065 đpt. Chưa chứng minh nguyên nhân ổn định theo ngưỡng. |
| Vì sao ưu tiên class 5? | Hùng | Mất ròng 210/522 TP trên lát, đóng góp 210/245 TP giảm ròng; đây là ưu tiên điều tra, chưa quy lỗi cho mô hình/nhãn. |
| 18/40 MDL có phải 45% suy giảm do mô hình? | Dương | Không. Mã còn tạm; mẫu ưu tiên cấu trúc và đơn vị episode khác hộp GT mất match. Chưa có phép ước lượng nguyên nhân toàn dữ liệu. |
| Support bằng 0 đủ kết luận SNS hoặc xóa nhãn? | Dương/Hạ | Chưa đủ. Có thể là che khuất, nhãn sai vị trí hoặc đồng bộ. Cần kiểm trực tiếp vật/hộp, lân cận và timeline. |
| Tại sao dùng episode thay từng frame? | Dương | Lỗi kéo dài thuộc cùng sự kiện. Trong mẫu, id có 18 episode/22 lượt episode-frame, size có 5/34; đổi đơn vị đếm làm đổi ưu tiên. Không coi lượt episode-frame là frame duy nhất. |
| Vì sao chưa chọn hai ứng viên sửa? | Hạ | Đúng cú pháp chưa chứng minh đúng vật/class/ID. Nhãn nguồn còn nguyên; cần căn cứ trực tiếp rồi mới đưa vào hồ sơ sửa. |
| Vì sao Hold? Khi nào có thể đổi? | Hùng | Recall giảm ở cả năm sequence, IDSW tăng, class 5 giảm mạnh; biện pháp và căn cứ T4/T5 chưa xác nhận. Cần kiểm chúng và thống nhất tiêu chí chấp nhận với coach. |
| Bonus đã chứng minh tiết kiệm bao nhiêu thời gian? | Hải | Chưa đo thời gian người kiểm. 2,2833 giây là một lượt chương trình gồm đọc/matching/xuất HTML, không phải thời gian tiết kiệm. |

Nếu câu hỏi cần dữ liệu chi tiết hoặc ảnh, nhóm đối chiếu trực tiếp offline theo quyền coach; không đưa chúng vào slide, ảnh chụp hoặc repo công khai. Nếu chưa đo, trả lời “chưa đo” và nêu phép kiểm tiếp theo.

## Slide 6 — Demo bonus riêng, tối đa 2 phút nếu được trình bày

Đây là kế hoạch demo, chưa ghi nhận đã thực hiện. Người trình diễn mở trực tiếp `local/track_health.html` tại máy nhóm; Không tạo ảnh chụp hoặc đưa giao diện dữ liệu thật ra kênh công khai. Nếu cần giữ riêng dữ liệu khi trình bày, hỏi coach cách xem tại chỗ phù hợp; không tự công khai bảng track.

| Thời gian | Thao tác đề nghị |
| --- | --- |
| 0:00–0:20 | Nêu mục tiêu: ưu tiên track cần kiểm, không tự gán nguyên nhân hoặc sửa nhãn. |
| 0:20–1:00 | Giới thiệu bốn cờ size, yaw quấn, thiếu frame và IDSW; thành viên chọn một trường hợp đã tự kiểm để minh họa tại chỗ. Chưa kiểm thì không nói cờ đó là lỗi thật. |
| 1:00–1:30 | Báo 347/1763 track có cờ; 398 chuyển tiếp size, 137 yaw, 2 khoảng thiếu, 94 IDSW. Cờ có thể chồng nhau; tổng không phải số lỗi độc lập. |
| 1:30–2:00 | Báo một lượt 2,2833 s, 772,14 track/s; nêu chưa đo precision hoặc thời gian người kiểm trước–sau. Dừng đúng thời gian. |

Nếu muốn đo hiệu quả con người sau này: giữ cùng danh sách track và tiêu chí lỗi, ghi thời gian bắt đầu/kết thúc thực tế khi có/không công cụ; công bố số trường hợp đã kiểm và mẫu số. Không điền thời gian hoặc kết quả giả để hoàn thiện bonus.
