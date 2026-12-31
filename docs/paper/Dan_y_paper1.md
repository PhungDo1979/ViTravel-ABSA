**Dàn ý bài báo dữ liệu – ABSA bình luận YouTube du lịch tiếng Việt**

25/11/2026 · phungdo

**Thông tin chung**

Bài báo công bố bộ dữ liệu của Mục tiêu 1 kèm benchmark. Đóng góp chính: bộ dữ liệu ABSA tiếng Việt đầu tiên trên bình luận YouTube du lịch, có ngữ cảnh video, đoạn ý kiến và bằng chứng, phủ sáu điểm đến thuộc ba miền.


| **Hạng mục**             | **Đề xuất**                                                                                               |
| ------------------------ | --------------------------------------------------------------------------------------------------------- |
| Tên bài (tạm, tiếng Anh) | A Context-Aware Aspect-Based Sentiment Dataset of Vietnamese YouTube Travel Comments across Three Regions |
| Tên bộ dữ liệu           | Đặt một tên ngắn, dễ trích dẫn (ví dụ ViTravel-ABSA); kiểm tra chưa trùng tên đã có                       |
| Nơi đăng chính           | Language Resources and Evaluation (Springer)                                                              |
| Nơi đăng dự phòng        | ACM Transactions on Asian and Low-Resource Language Information Processing (TALLIP)                       |
| Hình thức nộp            | Nộp thẳng tạp chí một lần, bản đầy đủ sáu điểm đến; không đăng hội nghị trước                             |
| Ngôn ngữ viết            | Tiếng Anh; ví dụ minh họa giữ nguyên tiếng Việt kèm bản dịch                                              |
| Độ dài                   | Theo quy định hiện hành của nơi đăng; kiểm tra lại trước khi viết                                         |


Các tiêu chí phản biện cần đáp ứng: tính mới so với bộ dữ liệu đã có, độ tin cậy của nhãn, benchmark đủ mạnh, khả năng tái lập và có phát hiện đáng chú ý từ dữ liệu.

**Tóm tắt (Abstract)**

Viết sau cùng, khoảng 200 từ, năm câu, mỗi câu có số liệu khi có thể:

- **Bối cảnh và khoảng trống:** bình luận YouTube du lịch ngắn, phụ thuộc ngữ cảnh video, đa phương ngữ; tài nguyên ABSA tiếng Việt hiện chủ yếu là đánh giá khách sạn, nhà hàng.
- **Bộ dữ liệu:** N bình luận, M khía cạnh, sáu điểm đến, ba miền; mỗi bình luận kèm tiêu đề và mô tả video; nhãn gồm đối tượng, nhóm khía cạnh, cụm từ khía cạnh, cực tính, đoạn ý kiến và bằng chứng.
- **Chất lượng:** IAA (kappa, F1 span) và hiệu năng con người.
- **Benchmark:** các nhóm mô hình từ đơn giản đến LLM; phát hiện chính về khoảng cách với con người, mức giảm khi chuyển điểm đến hoặc vùng, và đóng góp của ngữ cảnh.
- **Công bố:** nhãn, mã định danh, script tải lại và mã nguồn; đường dẫn và DOI.

**1. Giới thiệu**

Bốn đoạn, kết thúc bằng danh sách đóng góp:

- **Vấn đề:** bình luận YouTube là nguồn ý kiến du lịch lớn; ABSA cho biết du khách khen chê khía cạnh nào (cảnh quan, giao thông, giá cả…).
- **Đặc điểm khó:** bình luận ngắn, nhắc đến nội dung video (“ở đây”, “quán này”), khía cạnh và ý kiến ẩn, mỉa mai, phương ngữ ba miền, teencode; ý kiến về điểm đến lẫn với ý kiến về video.
- **Khoảng trống:** bộ dữ liệu ABSA tiếng Việt hiện có thuộc miền khách sạn, nhà hàng, cấp câu, không có ngữ cảnh, ít công bố IAA; các nghiên cứu YouTube du lịch chưa công bố dữ liệu chuẩn.
- **Câu hỏi nghiên cứu của bài:** mô hình hiện nay làm tốt đến đâu so với con người? Hiệu năng giảm bao nhiêu khi chuyển sang điểm đến, vùng miền hay phương ngữ khác? Ngữ cảnh video giúp ở đâu?

Danh sách đóng góp:

- Bộ dữ liệu (tên), quy mô, sáu điểm đến, nhãn đầy đủ kèm ngữ cảnh và bằng chứng.
- Hướng dẫn gán nhãn và quy trình kiểm soát chất lượng công khai, IAA và hiệu năng con người.
- Benchmark các nhóm mô hình, kèm thiết lập chuyển điểm đến, vùng miền, phương ngữ và có/không ngữ cảnh.
- Phân tích cho thấy (phát hiện chính, điền sau khi có kết quả).
- Gói phát hành tuân thủ điều khoản YouTube: mã định danh, nhãn, script tải lại, mã nguồn.

**2. Các công trình liên quan**

Lấy từ mục 2.3 của bài luận NCS, rút gọn; mỗi tiểu mục kết thúc bằng một câu nêu điểm khác của bộ dữ liệu mới.

- **2.1 Bộ dữ liệu ABSA tiếng Anh và đa ngôn ngữ:** SemEval 2014–2016, MAMS, ACOS, ASQP, MEMD-ABSA, M-ABSA — xu hướng từ cặp sang bộ ba, bộ bốn, ý kiến ẩn, đa miền.
- **2.2 Tài nguyên ABSA tiếng Việt:** VLSP 2018, Van Thin và cộng sự, ViMACSA, bộ dữ liệu dịch máy M-ABSA-vi — miền khách sạn, nhà hàng, cấp câu, không ngữ cảnh.
- **2.3 Phân tích bình luận YouTube và du lịch:** các nghiên cứu YouTube du lịch, đánh giá khách sạn Việt Nam (Cao và cộng sự, 2026; Le và cộng sự, 2026) — chưa có dữ liệu chuẩn công bố.
- **2.4 Ngữ cảnh trong phân tích cảm xúc:** ngữ cảnh hội thoại, ngữ cảnh đa phương thức — ít bộ dữ liệu gắn bình luận với siêu dữ liệu video.

**Bảng 1 (bắt buộc)** — so sánh với các bộ dữ liệu đã có, dạng có/không để đọc nhanh:


| **Bộ dữ liệu**        | **Ngôn ngữ** | **Nguồn** | **Số miền** | **Ngữ cảnh** | **Span ý kiến** | **Bằng chứng** | **Khía cạnh ẩn** | **IAA** | **Công bố** |
| --------------------- | ------------ | --------- | ----------- | ------------ | --------------- | -------------- | ---------------- | ------- | ----------- |
| SemEval 2016          |              |           |             |              |                 |                |                  |         |             |
| ACOS                  |              |           |             |              |                 |                |                  |         |             |
| MEMD-ABSA             |              |           |             |              |                 |                |                  |         |             |
| VLSP 2018             |              |           |             |              |                 |                |                  |         |             |
| ViMACSA               |              |           |             |              |                 |                |                  |         |             |
| Bộ dữ liệu của đề tài |              |           |             |              |                 |                |                  |         |             |


Điền từ Bảng 2.1 của bài luận; chỉ giữ cột mà bộ dữ liệu mới khác biệt.

**3. Xây dựng bộ dữ liệu**

Mô tả đủ để người khác lặp lại quy trình; số liệu lấy từ hướng dẫn gán nhãn v1.3 và nhật ký thu thập.

- **3.1 Chọn điểm đến:** thiết kế ba miền × hai loại hình (biển, đảo / không phải biển); lý do chọn từng điểm đến; tiêu chí thay thế nếu thiếu dữ liệu.
- **3.2 Chọn video và kênh:** từ khóa, khoảng thời gian, loại video (vlog, review điểm đến, hướng dẫn, ẩm thực); ràng buộc tối thiểu 10 kênh mỗi điểm đến, mỗi kênh không quá 20%, mỗi video không quá 150 bình luận.
- **3.3 Thu thập và làm sạch bình luận:** YouTube Data API; lọc ngôn ngữ, spam, trùng lặp; chuẩn hóa NFC; che thông tin cá nhân trước khi gán nhãn. Báo cáo số bình luận còn lại sau mỗi bước (nên vẽ thành phễu).
- **3.4 Lấy mẫu tập gold và chia tập:** tập gold so với kho chưa gán nhãn; chia 70/10/20 theo video_id; tập test gán nhãn kép 100%; tập chẩn đoán ngữ cảnh và phương ngữ.
- **3.5 Quyền riêng tư và phát hành:** chỉ công bố mã định danh, nhãn, mã băm văn bản và script tải lại; báo cáo tỷ lệ bình luận còn tải lại được tại thời điểm công bố.

**4. Lược đồ nhãn và quy trình gán nhãn**

Phần người phản biện đọc kỹ nhất: mỗi quyết định thiết kế nhãn cần một câu lý do và một ví dụ.

- **4.1 Bài toán và đơn vị nhãn:** đầu vào (bình luận + tiêu đề + mô tả), đầu ra (đối tượng, nhóm khía cạnh, cụm từ khía cạnh, cực tính, đoạn ý kiến, bằng chứng, liên kết). Một hình minh họa bình luận có các span được tô màu.
- **4.2 Taxonomy:** 13 nhóm, 18 mã chi tiết; ba đối tượng DESTINATION, SERVICE, VIDEO; năm nhãn cực tính (kể cả mixed, undetermined) và lý do tách neutral với undetermined.
- **4.3 Nhãn bổ sung:** loại bình luận, mỉa mai, dấu hiệu phương ngữ, nguồn ngữ cảnh đã dùng (context_used).
- **4.4 Người gán nhãn và quy trình:** số người, miền xuất thân, đào tạo và sát hạch; công cụ Label Studio; gán nhãn thử và các vòng sửa hướng dẫn; phân xử bất đồng.
- **4.5 Độ đồng thuận (IAA):** bảng kappa cho target, nhóm khía cạnh, cực tính; F1 khớp chính xác và chồng lấn cho span; F1 bộ đầy đủ; trước và sau hiệu chỉnh hướng dẫn. Kèm ma trận nhầm lẫn giữa hai người và các loại bất đồng chính.
- **4.6 Hiệu năng con người:** khoảng 600 bình luận test, người gán nhãn độc lập; tùy chọn đo thêm khi không có ngữ cảnh.
- **4.7 Chi phí gán nhãn:** giây trên bình luận và trên khía cạnh (trung vị, khoảng tứ phân vị), tổng giờ công theo công đoạn.

**5. Thống kê và phân tích bộ dữ liệu**

Mục này chứng minh bộ dữ liệu khó và đa dạng thật sự; mọi bảng, hình tạo tự động bằng validate_absa.py --stats.

- **Bảng 2 – Tổng quan:** số video, kênh, bình luận, khía cạnh, ý kiến theo điểm đến và theo train/dev/test.
- **Hình – Phân bố nhãn:** nhóm khía cạnh × điểm đến (bản đồ nhiệt); cực tính theo điểm đến (cột chồng 100%).
- **Độ khó:** tỷ lệ khía cạnh ẩn, bình luận nhiều khía cạnh, mixed, mỉa mai, câu hỏi; tỷ lệ bình luận cần ngữ cảnh (context_used khác rỗng).
- **Phương ngữ:** tỷ lệ dialect_markers; bảng chéo điểm đến × phương ngữ người viết.
- **Khác biệt giữa các điểm đến:** ma trận Jensen–Shannon và tỷ lệ từ ngoài từ vựng giữa từng cặp điểm đến (bản đồ nhiệt 6 × 6); đây là bằng chứng cho tính khái quát hóa.
- **So sánh với bộ dữ liệu khác:** độ dài trung bình, số khía cạnh mỗi bình luận, tỷ lệ ẩn so với VLSP 2018 và ACOS.
- **Ví dụ minh họa:** 3–4 bình luận đã ẩn danh cho các hiện tượng khó (cần ngữ cảnh, mỉa mai, phương ngữ, ý kiến về video lẫn điểm đến).

**6. Benchmark**

Benchmark dùng đúng giao thức mục 16.8 của hướng dẫn v1.3; mô hình đa nhiệm của Mục tiêu 2 để dành cho bài phương pháp riêng, ở đây chỉ cần baseline mạnh.

- **6.1 Nhiệm vụ:** nhận diện nhóm khía cạnh và target; trích xuất cụm từ khía cạnh; phân loại cực tính theo khía cạnh; trích xuất đoạn ý kiến và bằng chứng; dự đoán bộ đầy đủ.
- **6.2 Mô hình:** nhãn đa số và TF-IDF/CRF; PhoBERT, ViSoBERT; XLM-R, mBERT; BARTpho, ViT5; LLM đóng và mở (zero-shot, few-shot, LoRA).
- **6.3 Thiết lập và chỉ số:** 5 hạt ngẫu nhiên, trung bình ± độ lệch chuẩn, khoảng tin cậy bootstrap, kiểm định paired bootstrap; Macro-F1, F1 span khớp chính xác và chồng lấn, F1 bộ đầy đủ.
- **6.4 Kết quả trong miền (Bảng 3):** mỗi dòng một mô hình, dòng đầu nhãn đa số, dòng cuối hiệu năng con người.
- **6.5 Khái quát hóa (Bảng 4 hoặc hình):** ma trận nguồn → đích giữa sáu điểm đến; bỏ-một-miền; kết quả theo nhóm phương ngữ; đối chiếu mức giảm với độ phân kỳ Jensen–Shannon ở Mục 5.
- **6.6 Vai trò của ngữ cảnh:** có và không có tiêu đề, mô tả trên tập test và tập chẩn đoán ngữ cảnh; so với mức giảm của con người khi bỏ ngữ cảnh.
- **6.7 LLM:** so với mô hình tinh chỉnh; tỷ lệ đầu ra hợp lệ; kiểm tra nhiễm dữ liệu theo năm đăng.
- **6.8 Phân tích lỗi:** lấy ngẫu nhiên khoảng 200 lỗi của mô hình tốt nhất, phân loại theo mục 16.7 của hướng dẫn, báo cáo tỷ lệ từng loại kèm ví dụ.

**7. Thảo luận, giới hạn, đạo đức và kết luận**

- **7.1 Thảo luận:** ba đến bốn phát hiện chính và ý nghĩa cho nghiên cứu ABSA tiếng Việt và cho ngành du lịch (ví dụ khía cạnh bị chê nhiều theo từng điểm đến).
- **7.2 Giới hạn:** sáu điểm đến; người dùng YouTube không đại diện cho mọi du khách; giai đoạn thu thập; bình luận có thể bị xóa theo thời gian; nhãn phương ngữ chỉ là dấu hiệu ngôn ngữ.
- **7.3 Đạo đức:** tuân thủ điều khoản YouTube, không phát hành thông tin nhận diện, chế độ cho người gán nhãn, kênh yêu cầu gỡ bình luận; ý kiến của hội đồng đạo đức hoặc pháp chế.
- **7.4 Kết luận:** một đoạn tóm lại đóng góp và hướng tiếp theo (mô hình đa nhiệm có ngữ cảnh, học chủ động).
- **Khả dụng dữ liệu:** đường dẫn kho mã, Hugging Face, DOI Zenodo; giấy phép.

**Phụ lục**

- A. Taxonomy đầy đủ kèm định nghĩa và ví dụ.
- B. Tóm tắt hướng dẫn gán nhãn (bản đầy đủ trong kho dữ liệu).
- C. Datasheet và data statement.
- D. Siêu tham số, tài nguyên tính toán, lời nhắc LLM.
- E. Kết quả chi tiết theo từng điểm đến và từng nhãn.

**Nguồn số liệu và lộ trình**

Mỗi mục của bài đã có nơi quy định cách tạo số liệu trong hướng dẫn gán nhãn v1.3:


| **Mục bài báo**         | **Mục trong hướng dẫn v1.3** |
| ----------------------- | ---------------------------- |
| 3. Xây dựng bộ dữ liệu  | Phần II; mục 2.6, 16.2       |
| 4. Lược đồ nhãn, IAA    | Phần III–XI, XIII, XIV       |
| 4.6 Hiệu năng con người | Mục 14.5                     |
| 4.7 Chi phí gán nhãn    | Mục 13.7                     |
| 5. Thống kê             | Mục 15.7 (--stats), 19.5     |
| 6. Benchmark            | Mục 16.3–16.8                |
| 7.3 Đạo đức; Phụ lục C  | Phần XIX                     |


Lộ trình nộp một lần:

- **Gom số liệu từ đợt gán nhãn thử:** IAA ban đầu, thời gian gán nhãn, các vòng sửa hướng dẫn.
- **Hoàn tất sáu điểm đến:** khóa tập test, đo hiệu năng con người, chạy đủ benchmark mục 16.8.
- **Phát hành dữ liệu trước khi nộp:** lưu trữ có DOI kèm datasheet; nếu tạp chí phản biện ẩn danh, dùng đường dẫn ẩn danh cho người phản biện.
- **Viết và nộp bài tạp chí** theo dàn ý này: nơi chính Language Resources and Evaluation, dự phòng ACM TALLIP.
- **Xác lập thời điểm công bố:** vì không có bài hội nghị trước, cân nhắc đưa bản preprint lên arXiv khi nộp, sau khi kiểm tra chính sách preprint của tạp chí.

