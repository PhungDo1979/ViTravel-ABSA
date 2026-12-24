<!-- cover: TÀI LIỆU KỸ THUẬT BỘ DỮ LIỆU | Bộ dữ liệu cảm xúc theo khía cạnh cho bình luận YouTube tiếng Việt về du lịch -->

# Phạm vi tài liệu

Tài liệu này dành cho người phụ trách dữ liệu và người viết bài báo. Nội dung gồm thiết kế bộ dữ liệu, cấu trúc tệp, tổ chức gán nhãn, đo đồng thuận, kiểm tra tự động, thực nghiệm và công bố. Cách gán nhãn được trình bày trong tài liệu Hướng dẫn gán nhãn, phiên bản 1.4. Khi hai tài liệu khác nhau về cách gán, áp dụng Hướng dẫn gán nhãn.

Bản hướng dẫn 1.4 trước đây gộp cả hai nội dung. Phụ lục A đối chiếu số mục cũ với số mục mới. Thông báo của các script kiểm tra vẫn dùng số mục cũ. Trong các bảng, HD viết tắt cho Hướng dẫn gán nhãn.

# Phần I. Giới thiệu

## 1.1. Giới thiệu

Phân tích cảm xúc theo khía cạnh (Aspect-Based Sentiment Analysis — ABSA) là nhiệm vụ xử lý ngôn ngữ tự nhiên nhằm xác định các khía cạnh được đề cập trong văn bản và phân loại cảm xúc liên quan đến từng khía cạnh.

Trong lĩnh vực du lịch, một bình luận có thể chứa nhiều nhận xét về các đối tượng khác nhau như cảnh quan, khách sạn, giá cả, dịch vụ, ẩm thực, phương tiện di chuyển, văn hóa địa phương, và cả chính video mà người xem đang bình luận. Các nhận xét này có thể mang cảm xúc khác nhau trong cùng một bình luận.

Ví dụ:

“Sa Pa đẹp nhưng giá homestay mắc quá.”

Bình luận này chứa hai khía cạnh:

- Cảnh quan Sa Pa (đối tượng: điểm đến): tích cực.
- Giá homestay (đối tượng: dịch vụ lưu trú): tiêu cực.

Do đó, không thể chỉ gán một nhãn cảm xúc duy nhất cho toàn bộ bình luận. Ngoài ra, bình luận YouTube không phải lúc nào cũng là ý kiến về điểm đến: nhiều bình luận là câu hỏi lập kế hoạch, thông tin, hoặc nhận xét về chất lượng video. Hướng dẫn này yêu cầu phân biệt rõ các trường hợp đó.

## 1.2. Mục đích

Tài liệu này quy định các nguyên tắc, danh mục nhãn, quy trình và tiêu chí kiểm soát chất lượng khi xây dựng bộ dữ liệu ABSA tiếng Việt từ bình luận YouTube về sáu điểm đến du lịch, mỗi miền Bắc, Trung, Nam hai điểm đến.

Hướng dẫn phục vụ ba mục tiêu của đề tài:

Chi tiết cách đáp ứng và tiêu chí kiểm chứng của từng mục tiêu được trình bày ở mục 1.6.

| **Mục tiêu đề tài** | **Hướng dẫn đáp ứng qua** |
|---|---|
| 1. Xây dựng các bộ dữ liệu bình luận du lịch tiếng Việt (2 điểm đến mỗi miền) với hệ thống nhãn cốt lõi thống nhất, hướng dẫn gán nhãn, quy trình kiểm soát chất lượng và benchmark tái lập được; bộ dữ liệu có tính mới, tính khái quát hóa, đủ độ lớn, được chuẩn hóa, đủ độ tin cậy và được đánh giá bằng các mô hình ngôn ngữ lớn (LLM). | Thiết kế điểm đến 3 miền × 2 loại hình (mục 2.1); quy mô hai tầng (mục 2.4); schema và chuẩn hóa (Phần III, mục 3.8); kiểm soát chất lượng và đồng thuận (Phần VI–VIII); chia tập cố định theo video (mục 9.2); giao thức đánh giá LLM (mục 9.5). |
| 2. Phát triển và đánh giá phương pháp học đa nhiệm ABSA có xét ngữ cảnh từ tiêu đề và mô tả video YouTube: nhận diện khía cạnh, trích xuất cụm từ khía cạnh, phân loại cảm xúc, trích xuất ý kiến và bằng chứng. | Định nghĩa đầu vào/đầu ra (mục 1.4); nhãn đủ cho từng nhiệm vụ con và liên kết giữa chúng (Phần III, IV; Chương 2 đến 5 của Hướng dẫn gán nhãn); khía cạnh ẩn và quy tắc dùng ngữ cảnh (mục 2.4, 5.4 của Hướng dẫn gán nhãn); trường context_used để đo đóng góp của ngữ cảnh; phần mở rộng bản chép lời (Phần X). |
| 3. Nghiên cứu học chủ động, học bán giám sát và chiến lược kết hợp để giảm gán nhãn thủ công; đánh giá trong miền và khi thích ứng sang miền đích. | Kho dữ liệu chưa gán nhãn theo từng điểm đến (mục 2.4); gán nhãn theo vòng và ghi nguồn nhãn (mục 3.6, 6.3); tập kiểm thử do người gán nhãn, cố định trước (mục 9.2); thiết lập thực nghiệm (mục 9.6). |

Tài liệu được sử dụng làm căn cứ thống nhất cho tất cả người gán nhãn. Khi gặp trường hợp chưa được quy định, người gán nhãn không tự tạo nhãn mới mà thực hiện theo quy trình xử lý bất đồng tại Phần VI.

## 1.3. Phạm vi dữ liệu

Bộ dữ liệu gồm bình luận tiếng Việt trên các video YouTube về sáu điểm đến (chi tiết tại Phần II). Trong đề tài, “miền Trung” được hiểu theo nghĩa rộng, gồm duyên hải Trung Bộ và Tây Nguyên; Đà Lạt thuộc Tây Nguyên.

| **Miền** | **Điểm đến** | **Loại hình du lịch tiêu biểu** |
|---|---|---|
| Bắc | Vịnh Hạ Long | Biển, cảnh quan thiên nhiên, du thuyền |
| Bắc | Sa Pa | Núi, khí hậu, văn hóa bản địa, trekking |
| Trung | Nha Trang | Biển, đảo, nghỉ dưỡng, vui chơi |
| Trung | Đà Lạt | Cao nguyên, khí hậu mát, cảnh quan đồi núi, nông nghiệp |
| Nam | Phú Quốc | Biển đảo, nghỉ dưỡng |
| Nam | Cần Thơ | Sông nước, chợ nổi, văn hóa, ẩm thực |

Nội dung bình luận có thể đề cập đến:

- Điểm đến nói chung, cảnh quan, thời tiết, môi trường và điểm tham quan.
- Khách sạn, homestay, resort và phòng nghỉ.
- Nhà hàng, món ăn, đặc sản và thức uống.
- Giá cả, phương tiện di chuyển, vị trí và hoạt động du lịch.
- Chất lượng phục vụ, vệ sinh, tiện nghi, mức độ đông đúc và an toàn.
- Văn hóa, phong tục, lễ hội và người dân địa phương.
- Chất lượng video, nội dung video và người làm video.
- Câu hỏi thông tin, chia sẻ thông tin hoặc nội dung không thể hiện quan điểm.

Các bình luận có thể chứa tiếng lóng, phương ngữ ba miền, teencode, lỗi chính tả, emoji, câu hỏi, lời mỉa mai, nội dung trích dẫn hoặc nhiều ý kiến khác nhau trong cùng một câu.

## 1.4. Định nghĩa bài toán: đầu vào và đầu ra

Bài toán của đề tài được định nghĩa như sau:

| **Thành phần** | **Nội dung** | **Trường dữ liệu** |
|---|---|---|
| Đầu vào | Một bình luận du lịch tiếng Việt về một trong sáu điểm đến (2 điểm đến mỗi miền Bắc – Trung – Nam), kèm thông tin ngữ cảnh gồm tiêu đề video và mô tả video. | comment_text, video_title, video_description |
| Đầu vào mở rộng (tùy chọn) | Các đoạn bản chép lời video liên quan đến bình luận, có mốc thời gian (Phần X). | transcripts.jsonl |
| Đầu ra | Tập hợp (có thể rỗng) các bộ nhãn, mỗi bộ gồm:<br>(1) Khía cạnh: cụm từ khía cạnh, danh mục khía cạnh và đối tượng được đánh giá;<br>(2) Cực tính cảm xúc của khía cạnh;<br>(3) Ý kiến: các đoạn văn bản thể hiện đánh giá;<br>(4) Bằng chứng: các đoạn văn bản làm căn cứ cho khía cạnh và cảm xúc;<br>cùng liên kết giữa khía cạnh, ý kiến, bằng chứng. | aspect_sentiment (aspect_text, aspect_category, target, sentiment), opinion_spans, evidence_spans, links |

Có thể viết gọn đầu ra dưới dạng tập các bộ (khía cạnh, cực tính, ý kiến, bằng chứng):

```json
f(comment_text, video_title, video_description)
   = { (aspect_text, aspect_category, target, sentiment, opinion_span, evidence_span) }
```

Ngữ cảnh (tiêu đề, mô tả video và, trong phần mở rộng, các đoạn bản chép lời) chỉ dùng để **hiểu** bình luận, chủ yếu để xác định điểm đến và đối tượng đang được nói đến. Mọi đoạn ý kiến và bằng chứng ở đầu ra đều phải nằm trong comment_text. Bình luận trả lời được xử lý như một bình luận độc lập; nội dung bình luận cha không thuộc đầu vào.

Nhãn comment_type và sarcasm (mục 5.3 của Hướng dẫn gán nhãn) là lớp thông tin bổ sung phục vụ thống kê đặc trưng bình luận YouTube và phân tích lỗi, **không** thuộc đầu ra của bài toán.

## 1.5. Nguyên tắc chung

**Nguyên tắc 1 — Dựa trên văn bản:** Mọi nhãn phải có căn cứ trong bình luận hoặc trong ngữ cảnh được phép sử dụng.

**Nguyên tắc 2 — Không suy diễn:** Không tự gán cảm xúc dựa trên hiểu biết cá nhân về địa điểm, thương hiệu, dịch vụ hoặc vùng miền.

**Nguyên tắc 3 — Trích nguyên văn:** aspect_text, opinion_spans.text và evidence_spans.text phải khớp chính xác với đoạn văn bản tương ứng trong comment_text. Ngoại lệ duy nhất là khía cạnh ẩn (aspect_text = "") theo mục 2.4 của Hướng dẫn gán nhãn.

**Nguyên tắc 4 — Phân biệt các khía cạnh:** Những ý kiến về các thuộc tính khác nhau phải được tách riêng.

**Nguyên tắc 5 — Phân biệt nhãn tổng hợp và nhãn ý kiến:** aspect_sentiment.sentiment thể hiện cảm xúc ở cấp khía cạnh; links.sentiment thể hiện cảm xúc của ý kiến được liên kết.

**Nguyên tắc 6 — Giữ nguyên văn bản nguồn:** Không sửa chính tả, dấu câu, viết hoa, teencode, phương ngữ hoặc emoji trong comment_text.

**Nguyên tắc 7 — Giữ nguyên schema:** Mỗi bản ghi trong tệp nhãn chính có đúng 9 trường cấp cao nhất; mỗi phần tử aspect_sentiment có đúng 5 thuộc tính. Thông tin quản lý và nhãn bổ sung được lưu ở các tệp riêng, liên kết bằng video_id và comment_id (Phần III).

**Nguyên tắc 8 — Thống nhất trước khi gán nhãn hàng loạt:** Mọi thay đổi về taxonomy hoặc quy tắc gán nhãn phải được phê duyệt và ghi nhận phiên bản.

**Nguyên tắc 9 — Ngữ cảnh được phép:** Người gán nhãn chỉ được dùng comment_text và hai trường ngữ cảnh video_title, video_description (cùng metadata điểm đến của video, vốn suy ra từ tiêu đề và mô tả). Trong phần mở rộng, được dùng thêm các đoạn bản chép lời do công cụ hiển thị theo quy tắc ở Phần X. Không xem video, không dùng hình ảnh, bình luận cha, các bình luận khác, hoặc hiểu biết cá nhân để suy ra đối tượng hay cảm xúc.

**Nguyên tắc 10 — Phân biệt điểm đến, dịch vụ và video:** Cảm xúc dành cho chất lượng video không được gán cho điểm đến và ngược lại. Mỗi khía cạnh phải có target rõ ràng (mục 5.1 của Hướng dẫn gán nhãn).

## 1.6. Đáp ứng các mục tiêu của đề tài

### 1.6.1. Định vị so với các bộ dữ liệu đã khảo sát

Bảng sau so sánh bộ dữ liệu của đề tài với các bộ dữ liệu ABSA tiêu biểu trong và ngoài nước. Đây là căn cứ cho yêu cầu **tính mới** của mục tiêu 1.

| **Bộ dữ liệu** | **Ngôn ngữ, miền** | **Đơn vị, nguồn** | **Thành phần nhãn** | **Khác biệt so với đề tài** |
|---|---|---|---|---|
| SemEval-2014 Task 4 | Anh; nhà hàng, laptop | Câu trong đánh giá | Aspect term, category, polarity (có conflict) | Không có span ý kiến, không có ngữ cảnh ngoài câu, không có benchmark chuyển miền |
| SemEval-2015/2016 | Anh và 7 ngôn ngữ khác; nhà hàng, laptop, khách sạn, … | Câu trong ngữ cảnh đánh giá | Entity#Attribute, OTE, polarity | Không có span ý kiến; không có tiếng Việt; IAA chỉ báo cáo một phần |
| MAMS (2019) | Anh; nhà hàng | Câu có ≥ 2 khía cạnh khác cực tính | Aspect term/category, polarity | Một miền; không ngữ cảnh; không chuyển miền |
| ACOS (2021), ABSA-QUAD (2021) | Anh; nhà hàng, laptop | Câu | Bộ bốn aspect – category – opinion – sentiment; ACOS có khía cạnh/ý kiến ẩn | Không có bằng chứng, không có target video, không có ngữ cảnh video |
| MEMD-ABSA (2023) | Anh; 5 miền | Câu | Bộ bốn, khía cạnh/ý kiến ẩn; thí nghiệm chuyển miền | Không có miền điểm đến du lịch; không có bình luận video |
| VLSP 2018; bộ dữ liệu ABSA tiếng Việt cấp câu (2021) | Việt; khách sạn, nhà hàng | Đánh giá hoặc câu | Category (Entity#Attribute), polarity | Không có span khía cạnh, ý kiến, bằng chứng; không có miền điểm đến |
| ViMACSA (2024) | Việt; khách sạn | Đánh giá Traveloka kèm ảnh | 6 category, polarity | Chỉ lưu trú; không có span |
| M-ABSA (2025) | 21 ngôn ngữ, có tiếng Việt | Phần lớn dịch máy; YouTube giáo dục | Bộ ba | Không phải tiếng Việt tự nhiên; không phải du lịch |
| Đề tài | Việt tự nhiên; du lịch điểm đến, 6 miền dữ liệu | Bình luận YouTube kèm tiêu đề, mô tả (và bản chép lời tùy chọn) | Khía cạnh tường minh/ẩn, category, target, polarity, opinion span, evidence span, liên kết | — |

Từ bảng trên, tính mới của bộ dữ liệu gồm:

1. Bộ dữ liệu ABSA tiếng Việt đầu tiên (trong phạm vi khảo sát) trên bình luận YouTube về điểm đến du lịch, phủ ba miền. Khẳng định này phải được kiểm tra lại bằng một lượt khảo sát tài liệu cập nhật ngay trước khi công bố.
2. Đầu ra có **bằng chứng** và **liên kết** khía cạnh – ý kiến – bằng chứng, ngoài bộ bốn quen thuộc.
3. Thuộc tính **target** tách ý kiến về điểm đến, về dịch vụ và về video.
4. **Ngữ cảnh video** (tiêu đề, mô tả, bản chép lời tùy chọn) là một phần của đầu vào, có ghi nhận bình luận nào thực sự cần ngữ cảnh (context_used).
5. Sáu miền dữ liệu tổ chức theo 3 miền × 2 loại hình, cho phép benchmark chuyển miền ở nhiều mức.

### 1.6.2. Tiêu chí đáp ứng mục tiêu 1

| **Yêu cầu** | **Cách đáp ứng trong hướng dẫn** | **Tiêu chí kiểm chứng** | **Mục** |
|---|---|---|---|
| Tính mới | Lược đồ nhãn và đầu vào như mục 1.6.1 | Báo cáo tỷ lệ khía cạnh ẩn, tỷ lệ bình luận cần ngữ cảnh, tỷ lệ ý kiến về video, phân bố target | 1.6.1, HD 2.4, 5.4 |
| Tính khái quát hóa | Địa điểm: 6 điểm đến theo 3 miền × 2 loại hình; 6 loại video; ≥ 10 kênh mỗi điểm đến; trải nhiều năm và nhiều mùa; chia tập theo video. Vùng miền ngôn ngữ: nhãn dấu hiệu phương ngữ, phân tầng theo phương ngữ, tập chẩn đoán phương ngữ | Mỗi điểm đến có tập test khoảng 500 bình luận theo phân bố tự nhiên; báo cáo độ phân kỳ Jensen–Shannon của phân bố khía cạnh và tỷ lệ từ ngoài từ vựng giữa các điểm đến; báo cáo phân bố phương ngữ theo điểm đến và bảng chéo miền điểm đến × phương ngữ; ≥ 300 bình luận gold có dấu hiệu phương ngữ mỗi miền; kết quả mô hình theo điểm đến và theo nhóm phương ngữ | 2.1, 2.4.5, 9.2, 9.4, HD 5.4 |
| Đủ độ lớn | Hai tầng: tập gold và kho chưa gán nhãn | Gold khoảng 15.000 bình luận, tối thiểu 2.000 khía cạnh mỗi điểm đến (tổng tối thiểu 12.000 khía cạnh); kho tối thiểu 60.000 bình luận; mã chi tiết có dưới 100 khía cạnh được gộp lên nhóm cấp cao khi huấn luyện | 2.4, 4.1 |
| Được chuẩn hóa | Schema cố định, Unicode NFC, mã nhãn cố định, một công cụ gán nhãn cố định, script kiểm tra tự động, quản lý phiên bản | 100% bản ghi qua validate_absa.py; công bố schema, script kiểm tra và phiên bản hướng dẫn | Phần III, 3.8, 6.5, Phần VIII |
| Đủ độ tin cậy | Người gán nhãn từ cả ba miền, được đào tạo và sát hạch; gán nhãn độc lập, phân xử; tập test gán nhãn kép 100%; tập train và dev gán nhãn kép 10%; rà soát có hỗ trợ LLM | Kappa cho target, category, polarity đạt mục tiêu 0,80 (tối thiểu 0,60); báo cáo F1 bộ đầy đủ giữa người gán nhãn, đặt cạnh ACOS (75,86%) và MEMD-ABSA (68,52%); báo cáo số nhãn được sửa sau rà soát | 6.4, Phần VI, Phần VII, 8.6 |
| Đánh giá bằng LLM | Hai nghĩa: (1) dùng bộ dữ liệu làm benchmark đánh giá LLM; (2) dùng LLM hỗ trợ đánh giá chất lượng nhãn | (1) Công bố lời nhắc; báo cáo tỷ lệ đầu ra hợp lệ, F1 theo miền, đồng thuận LLM – người. (2) Báo cáo số bản ghi được LLM đánh dấu, tỷ lệ được người xác nhận là lỗi | 9.5, 8.6 |
| Benchmark tái lập | Tập test cố định trước, chia theo video, nhiều hạt ngẫu nhiên; chính sách phát hành dữ liệu | Công bố mã định danh, nhãn, tệp chia tập, script tải lại và kiểm tra, cấu hình; báo cáo tỷ lệ bình luận còn tải lại được; kết quả có trung bình và độ lệch chuẩn | 2.6, 6.3, 8.5, 9.2 |

### 1.6.3. Đáp ứng mục tiêu 2

Mỗi nhiệm vụ con của phương pháp học đa nhiệm có nhãn tương ứng trong cùng một bản ghi, nên có thể huấn luyện chung và đánh giá riêng:

| **Nhiệm vụ con** | **Nhãn dùng để huấn luyện và đánh giá** |
|---|---|
| Nhận diện khía cạnh (danh mục và đối tượng) | aspect_category, target |
| Trích xuất cụm từ chỉ khía cạnh | aspect_text; vị trí xác định bên trong evidence span tương ứng (mục 3.1 của Hướng dẫn gán nhãn); khía cạnh ẩn có aspect_text = "" |
| Phân loại cảm xúc | aspect_sentiment.sentiment (cấp khía cạnh), links.sentiment (cấp ý kiến) |
| Trích xuất ý kiến | opinion_spans (start, end) |
| Trích xuất bằng chứng | evidence_spans (start, end) |
| Ghép các thành phần | links |
| Sử dụng ngữ cảnh video | video_title, video_description, transcripts.jsonl (tùy chọn); context_used và segment_relevant là nhãn để đánh giá bước chọn ngữ cảnh; tập chẩn đoán ngữ cảnh (mục 9.2) để đo hiệu quả trên nhóm bình luận cần ngữ cảnh |

### 1.6.4. Đáp ứng mục tiêu 3

- Kho chưa gán nhãn riêng cho từng điểm đến, tách theo video với tập gold (mục 2.4).
- Metadata destination, region, video_type để định nghĩa miền nguồn và miền đích (mục 3.4).
- Tập test cố định trước, gán nhãn theo vòng với nhật ký nguồn nhãn, chiến lược chọn mẫu và thời gian gán nhãn (mục 3.6, 6.3).
- Thiết lập thực nghiệm trong miền và thích ứng miền với các cặp chuyển gần, chuyển xa (mục 9.6).

## 1.7. Giới hạn và rủi ro của thiết kế

Các giới hạn dưới đây được nêu rõ để kết luận của đề tài không vượt quá những gì dữ liệu cho phép:

| **Giới hạn hoặc rủi ro** | **Ảnh hưởng** | **Biện pháp** |
|---|---|---|
| Mỗi miền chỉ có 2 điểm đến | Khác biệt giữa các miền lẫn với đặc thù riêng của từng điểm đến | Trình bày kết quả khái quát hóa theo điểm đến và loại hình; kết luận về vùng miền chỉ nêu như xu hướng, kèm kết quả từng điểm đến |
| Chỉ một nguồn dữ liệu (YouTube) | Chưa kiểm chứng khả năng khái quát sang nền tảng khác | Nêu là giới hạn; có thể bổ sung một tập kiểm thử nhỏ từ nguồn khác ở nghiên cứu sau |
| Khẳng định về tính mới dựa trên khảo sát tại một thời điểm | Có thể đã có công trình mới tương tự | Cập nhật khảo sát tài liệu trước khi công bố (mục 1.6.1) |
| Các tham số quy mô (r, m) là giả định | Có thể không đạt tối thiểu 2.000 khía cạnh mỗi điểm đến | Đo trên tập gán nhãn thử, tính lại quy mô (mục 2.4.2) |
| Hạ Long, Cần Thơ chưa được khảo sát số lượng | Có thể thiếu bình luận | Khảo sát trước; dùng điểm dự phòng cùng miền (mục 2.1) |
| Điều khoản lưu trữ và chia sẻ dữ liệu YouTube | Hạn chế việc công bố văn bản bình luận, ảnh hưởng tính tái lập | Chính sách phát hành ở mục 2.6; xin ý kiến pháp chế |
| Tỷ lệ bình luận cần ngữ cảnh có thể thấp | So sánh có/không có ngữ cảnh thiếu ý nghĩa thống kê | Tập chẩn đoán ngữ cảnh (mục 9.2) |
| Khối lượng gán nhãn lớn (khoảng 370–750 giờ) | Chậm tiến độ | Gán nhãn theo vòng; LLM gán trước cho tập train; theo dõi annotation_seconds |
| Miền của điểm đến không trùng phương ngữ của người viết; dấu hiệu phương ngữ thưa, phương ngữ miền Trung có thể rất hiếm | Chọn đủ 3 miền điểm đến không bảo đảm phủ đủ phương ngữ 3 miền | Nhãn dấu hiệu phương ngữ; phân tầng và tập chẩn đoán phương ngữ (mục 2.4.5, 9.2 và mục 5.4 của Hướng dẫn gán nhãn); báo cáo trung thực nếu một nhóm không đạt mức tối thiểu |
| Một số kênh lớn chiếm phần lớn bình luận; video dồn vào một mùa hoặc một năm | Mô hình học đặc trưng của một kênh hoặc một mùa thay vì của điểm đến | Giới hạn theo kênh và video, phân tầng theo thời gian (mục 2.4.5) |

# Phần II. Điểm đến và thu thập dữ liệu

## 2.1. Lựa chọn điểm đến

Sáu điểm đến được chọn theo thiết kế **3 miền × 2 loại hình**: mỗi miền có một điểm biển/đảo và một điểm không phải biển. Thiết kế này nhằm trực tiếp vào yêu cầu tính khái quát hóa (mục tiêu 1) và thích ứng miền (mục tiêu 3).

| **Miền** | **Mã region** | **Biển / đảo** | **Không phải biển** | **Dự phòng** |
|---|---|---|---|---|
| Bắc | NORTH | Vịnh Hạ Long (HALONG) | Sa Pa (SAPA) — núi cao, văn hóa bản địa | Ninh Bình |
| Trung | CENTRAL | Nha Trang (NHATRANG) | Đà Lạt (DALAT) — cao nguyên | Huế (thay Đà Lạt) |
| Nam | SOUTH | Phú Quốc (PHUQUOC) | Cần Thơ (CANTHO) — sông nước, miền Tây | TP. Hồ Chí Minh (thay Cần Thơ) |

Lý do lựa chọn:

- **Nhiều cấp độ dịch chuyển miền:** chuyển gần giữa các điểm cùng loại hình ở các miền khác nhau (Hạ Long → Nha Trang → Phú Quốc; Sa Pa ↔ Đà Lạt cùng là vùng núi khí hậu mát) và chuyển xa giữa các loại hình (từ điểm biển sang Cần Thơ). Mỗi điểm đến cũng có thể làm miền đích trong thiết lập bỏ lần lượt từng điểm đến.
- **Phân bố khía cạnh khác nhau thật sự:** thời tiết, di chuyển đường đèo, homestay nổi bật ở Sa Pa và Đà Lạt; giá cả, mức độ đông đúc, dịch vụ biển nổi bật ở Hạ Long, Nha Trang, Phú Quốc; ẩm thực, văn hóa địa phương, người dân nổi bật ở Cần Thơ. Dịch chuyển miền vì vậy không chỉ là khác tên địa danh.
- **Đủ dữ liệu:** Đà Lạt, Nha Trang, Phú Quốc, Sa Pa thường xuyên nằm trong nhóm điểm đến nội địa được tìm kiếm nhiều nhất, bảo đảm kho bình luận chưa gán nhãn đủ lớn cho học chủ động và bán giám sát. Hạ Long và Cần Thơ cần được kiểm tra số lượng ở bước khảo sát.
- **Kế thừa:** Nha Trang và Đà Lạt là hai điểm đến của phiên bản 1.0, nên dữ liệu thử và quy tắc đã xây dựng được dùng lại.
- **Tránh chồng lấn:** không chọn đồng thời Đà Nẵng và Hội An vì từ 01/7/2025 hai nơi thuộc cùng thành phố Đà Nẵng và nhiều video gộp cả hai nơi, làm hai miền dữ liệu chồng lấn nhau.

Tên điểm đến dùng tên du lịch quen thuộc. Đơn vị hành chính sau sắp xếp năm 2025 (ví dụ Phú Quốc là đặc khu thuộc tỉnh An Giang; Đà Lạt thuộc tỉnh Lâm Đồng mới) được ghi trong tài liệu mô tả bộ dữ liệu, không ảnh hưởng đến nhãn.

Danh sách là cố định từ phiên bản 1.3. Một điểm đến chỉ được thay bằng điểm dự phòng cùng miền khi khảo sát ban đầu cho thấy không đủ video tập trung vào điểm đến đó hoặc không đủ bình luận để đạt quy mô ở mục 2.4. Nếu thay Đà Lạt bằng Huế, thí nghiệm chuyển gần Sa Pa ↔ Đà Lạt không còn; điều này phải được ghi nhận phiên bản.

## 2.2. Tiêu chí lựa chọn video

- Video bằng tiếng Việt, có nội dung tập trung vào **một** điểm đến cụ thể trong danh sách.
- Có phần bình luận hoạt động và lượng bình luận tiếng Việt đủ lớn.
- Hạn chế video tổng hợp nhiều tỉnh thành hoặc nhiều quốc gia trong cùng một nội dung, vì khó xác định đối tượng được đánh giá. Video kết hợp hai điểm đến liền kề (ví dụ “Hạ Long – Cát Bà”) chỉ được dùng khi tiêu đề hoặc mô tả xác định rõ điểm đến chính; trường destination ghi điểm đến chính.
- Phân bổ tương đối đồng đều số video giữa các điểm đến và giữa các loại video.
- Mỗi điểm đến lấy video từ nhiều kênh khác nhau (tối thiểu 10 kênh cho tập gold) và trải qua nhiều năm, nhiều mùa trong năm (mục 2.4.5).

Mỗi video được gán một loại video (video_type) theo bảng sau:

| **video_type** | **Nhóm video** | **Nội dung khai thác** | **Ví dụ bình luận kỳ vọng** |
|---|---|---|---|
| VLOG | Vlog du lịch, khám phá | Trải nghiệm thực tế tại điểm đến | “Cảnh ở đây đẹp quá, nhất định phải đến một lần.” |
| DESTINATION_REVIEW | Review điểm đến | Đánh giá tổng quan về điểm đến | “Mùa này đi có đông khách không?” |
| FOOD_REVIEW | Review ẩm thực | Món ăn, nhà hàng, đặc sản | “Món này ngon nhưng giá hơi cao.” |
| ACCOMMODATION_REVIEW | Review lưu trú | Phòng, tiện nghi, dịch vụ | “Phòng sạch sẽ, nhân viên nhiệt tình.” |
| TRAVEL_GUIDE | Hướng dẫn du lịch | Lịch trình, phương tiện, chi phí | “Từ Hà Nội lên Sa Pa đi xe khách mất bao lâu?” |
| CULTURE | Khám phá văn hóa | Lễ hội, phong tục, đời sống địa phương | “Người dân ở đây thân thiện quá.” |

## 2.3. Quy trình thu thập

1. Tìm kiếm video bằng tên điểm đến kết hợp từ khóa “du lịch”, “review”, “khám phá”, “trải nghiệm”, “ẩm thực”, “lịch trình”, “homestay”, “resort”.
2. Lọc video theo ngôn ngữ, nội dung và mức độ liên quan đến điểm đến; ghi destination, region và video_type vào videos.jsonl.
3. Thu thập bình luận cấp cao nhất và bình luận trả lời; lưu parent_comment_id cho bình luận trả lời.
4. Lưu tiêu đề và mô tả video làm ngữ cảnh khi gán nhãn; ghi parent_comment_id để phục vụ khử trùng lặp và phân tích sau này.
5. Loại bỏ bình luận trùng lặp, spam, quảng cáo và nội dung không liên quan theo mục 2.7; lưu thống kê làm sạch.
6. Nhận diện ngôn ngữ; giữ lại bình luận tiếng Việt, kể cả bình luận không dấu, teencode và phương ngữ nếu vẫn hiểu được. Bình luận chủ yếu bằng ngôn ngữ khác bị loại khỏi tập ABSA.
7. Kiểm tra thủ công một mẫu dữ liệu để đánh giá chất lượng trước khi mở rộng thu thập.

## 2.4. Quy mô dự kiến

### 2.4.1. Hai tầng dữ liệu

Mục tiêu 1 yêu cầu bộ dữ liệu đủ độ lớn; mục tiêu 3 cần thêm một kho bình luận chưa gán nhãn để chọn mẫu và tạo nhãn giả. Vì vậy dữ liệu của mỗi điểm đến được tổ chức hai tầng:

| **Tầng** | **Mô tả** | **Mục tiêu mỗi điểm đến** | **Tổng 6 điểm đến** |
|---|---|---|---|
| Tập gán nhãn thủ công (gold) | Gán nhãn đầy đủ theo hướng dẫn, kiểm soát chất lượng; gồm train/dev/test | khoảng 2.500 bình luận sau lọc và tối thiểu 2.000 khía cạnh, từ ít nhất 30–40 video | khoảng 15.000 bình luận; tối thiểu 12.000 khía cạnh |
| Kho chưa gán nhãn (pool) | Đã làm sạch, chưa gán nhãn; dùng cho học chủ động, bán giám sát; video tách riêng với tập gold | tối thiểu 10.000 bình luận | tối thiểu 60.000 bình luận |

Với mỗi điểm đến, tập gold được chia theo video_id thành:

| **Tập** | **Tỷ lệ** | **Số bình luận mỗi điểm đến** | **Cách lấy mẫu** | **Gán nhãn kép** |
|---|---|---|---|---|
| Kiểm thử (test) | 20% | khoảng 500 | Ngẫu nhiên theo phân bố tự nhiên, phân tầng theo video_type | 100%, có phân xử |
| Xác thực (dev) | 10% | khoảng 250 | Ngẫu nhiên theo phân bố tự nhiên | 10% |
| Huấn luyện (train) | 70% | khoảng 1.750 | Tập khởi tạo phân tầng và các vòng học chủ động (mục 6.3); được lọc bớt bình luận ít thông tin | 10% |

Tỷ lệ gán nhãn kép 10% cho train và dev được nhóm chốt ngày 09/12/2026 (mức thấp của khoảng 10–15% trong phiên bản 1.3).

### 2.4.2. Mục tiêu tính theo số khía cạnh

Một bình luận YouTube chưa chắc có khía cạnh: nhiều bình luận là câu hỏi, lời cảm ơn hay emoji. Vì vậy quy mô được đặt theo **số khía cạnh**, rồi quy đổi ra số bình luận cần gán nhãn:

- Số bình luận cần gán nhãn = Số khía cạnh mục tiêu / (r × m)
- r: tỷ lệ bình luận có ít nhất một khía cạnh
- m: số khía cạnh trung bình trên một bình luận có khía cạnh

Hai tham số r và m được đo trên tập gán nhãn thử (mục 7.1), riêng cho từng điểm đến. Ví dụ minh họa với giả định r = 0,6 và m = 1,4: để có 2.000 khía cạnh cần khoảng 2.000 / 0,84 ≈ 2.400 bình luận, phù hợp với mức 2.500 bình luận. Nếu số liệu đo được thấp hơn, tăng số bình luận cần gán nhãn của điểm đến đó cho đến khi đạt tối thiểu 2.000 khía cạnh. Quy mô cuối cùng được ghi nhận phiên bản sau gán nhãn thử.

### 2.4.3. Căn cứ lựa chọn quy mô

- **So với các bộ dữ liệu đã khảo sát:** mỗi điểm đến có quy mô tương đương một miền của ACOS (Restaurant: 2.286 câu) và MEMD-ABSA (2.373–5.152 câu mỗi miền); tổng 15.000 bình luận ở mức các bộ dữ liệu ABSA quy mô trung bình.
- **Tập kiểm thử đủ lớn cho từng miền đích:** mỗi điểm đến là một miền đích trong mục tiêu 3, nên tập kiểm thử được tăng lên 20% (khoảng 500 bình luận). Ước lượng nhanh: với F1 khoảng 0,6, khoảng tin cậy 95% xấp xỉ ±5,5 điểm khi có 300 mẫu, ±4,3 điểm khi có 500 mẫu và ±3 điểm khi có 1.000 mẫu. Với 300 mẫu, chênh lệch 3–4 điểm giữa các chiến lược thích ứng miền không phân biệt được. Khi báo cáo, dùng bootstrap trên tập kiểm thử để tính khoảng tin cậy thực tế.
- **Tập kiểm thử lấy theo phân bố tự nhiên:** để kết quả phản ánh dữ liệu thật, tập test và dev không lọc bớt bình luận ít thông tin. Chỉ tập train được lọc để tiết kiệm công gán nhãn; việc lọc được ghi qua selection_strategy.
- **Nhãn hiếm:** mã chi tiết có dưới 100 khía cạnh trên toàn bộ tập gold được gộp lên nhóm cấp cao khi huấn luyện; kết quả được báo cáo theo cả mã chi tiết và nhóm cấp cao.
- **Phù hợp mục tiêu 3:** tập train không cần lớn hơn, vì chính mục tiêu 3 nhằm chứng minh có thể đạt hiệu quả tương đương với ít nhãn hơn.

### 2.4.4. Ước lượng công sức gán nhãn

Giả sử mỗi bình luận cần 1–2 phút (khía cạnh, target, cực tính, span và liên kết), thời gian thực tế đo bằng annotation_seconds:

| **Hạng mục** | **Số bình luận** | **Thời gian ước tính** |
|---|---|---|
| Gán nhãn lượt thứ nhất toàn bộ tập gold | khoảng 15.000 | 250–500 giờ |
| Gán nhãn kép tập test | khoảng 3.000 | 50–100 giờ |
| Gán nhãn kép 10% tập train và dev | khoảng 1.200 | 20–40 giờ |
| Phân xử bất đồng | tùy tỷ lệ bất đồng | ước tính thêm 10–15% tổng thời gian |

Tổng khoảng 350–740 giờ, chia cho 6 người gán nhãn. Có thể giảm công sức tập train bằng LLM gán nhãn trước rồi người sửa (label_source = LLM_CORRECTED, mục 6.3), nhưng tập test luôn do người gán nhãn từ đầu.

Không cố định số bình luận bằng nhau cho từng điểm đến nếu điều đó buộc phải thu thập nhiều bình luận ít liên quan. Chênh lệch số lượng giữa các điểm đến được báo cáo trong thống kê bộ dữ liệu. Video của tập gold và kho chưa gán nhãn được tách theo video_id để tránh rò rỉ.

### 2.4.5. Phân tầng theo phương ngữ, kênh và thời gian

Để bảo đảm tính khái quát hóa theo cả **địa điểm** lẫn **vùng miền của ngôn ngữ**, tập gold phải thỏa các ràng buộc lấy mẫu sau. Script validate_absa.py với tùy chọn --check-sampling cảnh báo khi một ràng buộc chưa đạt.

| **Chiều** | **Ràng buộc trên tập gold** | **Lý do** |
|---|---|---|
| Phương ngữ của người viết | Tối thiểu 300 bình luận có dấu hiệu phương ngữ cho mỗi miền (NORTH, CENTRAL, SOUTH) trên toàn bộ tập gold. Nếu kho tự nhiên không đủ, lấy dư mẫu nhóm còn thiếu chỉ cho tập train, bằng gợi ý tự động từ từ điển phương ngữ (mục 5.4 của Hướng dẫn gán nhãn); ghi selection_strategy = STRATIFIED | Miền của điểm đến không trùng phương ngữ của người viết; dấu hiệu phương ngữ thưa trong văn bản viết |
| Kênh | Mỗi điểm đến có tối thiểu 10 kênh; một kênh không chiếm quá 20% bình luận gold của điểm đến | Tránh mô hình học đặc trưng của khán giả một kênh |
| Video | Một video không đóng góp quá 150 bình luận gold | Tránh một video phổ biến chi phối dữ liệu |
| Thời gian | Video của mỗi điểm đến trải ít nhất 3 năm đăng và đủ các mùa trong năm; ghi published_year, published_month | Tránh lệch theo mùa du lịch (ví dụ Sa Pa mùa đông, Đà Lạt mùa hoa) |

Tập test và dev vẫn lấy theo phân bố tự nhiên (mục 2.4.1); các ràng buộc về kênh, video và thời gian áp dụng cho việc chọn video của cả ba tập. Nếu sau khi thu thập một ràng buộc không thể đạt (ví dụ không đủ 300 bình luận có dấu hiệu phương ngữ miền Trung), ghi rõ con số thực tế trong mô tả bộ dữ liệu thay vì nới tiêu chí một cách âm thầm.

## 2.5. Tuân thủ và quyền riêng tư

- Thu thập bình luận, tiêu đề và mô tả qua YouTube Data API, theo điều khoản sử dụng của YouTube và chính sách của API.
- Không tải video hoặc âm thanh, trừ phần mở rộng ở Phần X với điều kiện pháp lý quy định tại đó.
- Chỉ lưu thông tin cần thiết cho nghiên cứu. Không lưu tên hiển thị, ảnh đại diện hoặc đường dẫn kênh của người bình luận trong các tệp phát hành.
- comment_id và video_id trong bộ dữ liệu là mã nội bộ; bảng ánh xạ sang mã gốc của YouTube được lưu riêng, chỉ nhóm nghiên cứu truy cập.
- Không sửa nội dung bình luận, nhưng có thể che thông tin cá nhân lộ trong bình luận (số điện thoại, địa chỉ cá nhân) trước khi phát hành; việc che phải thực hiện trước khi gán nhãn để chỉ số ký tự không bị lệch.

## 2.6. Chính sách phát hành dữ liệu

Chính sách dành cho nhà phát triển của YouTube yêu cầu không lưu dữ liệu người dùng vô thời hạn và có quy định về thời hạn xóa hoặc làm mới dữ liệu lấy qua API. Để vừa tuân thủ vừa bảo đảm benchmark tái lập được, bộ dữ liệu được phát hành theo cách sau:

| **Thành phần** | **Phát hành công khai** | **Ghi chú** |
|---|---|---|
| Mã video, mã bình luận gốc của YouTube | Có | Dùng để tải lại dữ liệu |
| Nhãn (aspect_sentiment, opinion_spans, evidence_spans, links) và comments_meta | Có | Chỉ số ký tự tính trên văn bản NFC tại thời điểm thu thập |
| Tệp chia tập train/dev/test, cấu hình thực nghiệm, lời nhắc LLM | Có | — |
| Script tải lại (qua YouTube Data API) và validate_absa.py | Có | Script tải lại chuẩn hóa NFC và đối chiếu mã băm của văn bản để phát hiện bình luận đã bị sửa |
| Mã băm (hash) của comment_text | Có | Kiểm tra văn bản tải lại có trùng với văn bản đã gán nhãn hay không |
| Văn bản bình luận, tiêu đề, mô tả | Không công khai | Chia sẻ có kiểm soát cho mục đích nghiên cứu nếu pháp chế của đơn vị đào tạo chấp thuận |
| Bản chép lời video | Không | Theo mục 10.2 |

- Báo cáo tỷ lệ bình luận còn tải lại được tại thời điểm công bố và định kỳ sau đó; kết quả benchmark được báo cáo kèm phiên bản dữ liệu tải lại.
- Không phát hành tên hiển thị, ảnh đại diện, mã kênh của người bình luận.
- Hồ sơ bộ dữ liệu, giấy phép, nơi lưu trữ và quản lý phiên bản phát hành theo Phần XI.
- Trước khi công bố, xin ý kiến bộ phận pháp chế hoặc hội đồng đạo đức nghiên cứu của đơn vị đào tạo về việc lưu trữ và chia sẻ dữ liệu.

## 2.7. Làm sạch bình luận spam và không liên quan

Spam và bình luận không liên quan được xử lý ở bước làm sạch, trước khi gán nhãn ABSA. Không thêm trường is_spam hay is_irrelevant vào tệp nhãn chính.

| **Loại bình luận** | **Ví dụ** | **Cách xử lý** |
|---|---|---|
| Spam quảng cáo | “Kiếm tiền online tại nhà, inbox ngay!” | Loại khỏi tập ABSA |
| Spam lặp lại | “Follow mình nhé” đăng hàng chục lần | Loại nếu xác định là spam |
| Quảng cáo dịch vụ du lịch | “Tour Phú Quốc bên mình giá tốt, liên hệ đặt tour!” | Loại; không gán positive vì cụm “giá tốt” |
| Bình luận lạc đề | “Ai biết cách sửa điện thoại không?” | Loại khỏi tập ABSA du lịch |
| Bình luận chủ yếu bằng ngôn ngữ khác | “So beautiful, I want to go there!” | Loại khỏi tập ABSA tiếng Việt |
| Lời chào, xã giao | “Hello mọi người!” | Giữ, các mảng rỗng, OTHER |
| Câu hỏi về video | “Video quay bằng máy gì vậy?” | Giữ, các mảng rỗng, QUESTION, question_aspects = [] |
| Phàn nàn gay gắt nhưng liên quan | “Khách sạn này phục vụ quá tệ.” | Giữ và gán nhãn bình thường |
| Chuỗi vô nghĩa | “abcxyz123” | Loại |

Không loại một bình luận chỉ vì nó ngắn, tiêu cực, có tiếng lóng, phương ngữ hoặc lỗi chính tả. Tiêu chí là mức độ liên quan đến đề tài và khả năng xác định nội dung. Bình luận lặp lại có nội dung đánh giá (một tài khoản đăng “Biển đẹp quá!” nhiều lần) chỉ giữ một bản.

Quy trình làm sạch: (1) lưu dữ liệu thô giữ nguyên nội dung và ID; (2) kiểm tra mức độ liên quan đến sáu điểm đến và trải nghiệm du lịch; (3) kiểm tra spam, trùng lặp, ngôn ngữ; (4) đưa trường hợp chưa rõ vào danh sách kiểm tra thủ công; (5) chỉ gán nhãn bản ghi đạt tiêu chí; (6) báo cáo số lượng và tỷ lệ bình luận bị loại theo từng lý do và từng điểm đến.

**Đánh dấu bình luận cần loại khi gán nhãn.** Bình luận thuộc các loại trên đôi khi còn sót sau bước làm sạch. Người gán nhãn không tự xóa và không gán nhãn ABSA cho các bình luận này: để các mảng rỗng, comment_type OTHER, sarcasm NO, dialect_markers NONE, chọn NEEDS_ADJUDICATION và ghi chú theo mẫu “LOAI: <mã>”. Người phụ trách dữ liệu quyết định loại và ghi vào nhật ký làm sạch.

| **Mã** | **Khi nào** |
|---|---|
| NGON_NGU | Phần đánh giá không viết bằng tiếng Việt. Câu tiếng Việt có chen từ tiếng Anh (“view”, “chill”, “resort”) vẫn được gán nhãn |
| QUANG_CAO | Rao bán, để lại số điện thoại hoặc Zalo, chủ cơ sở tự giới thiệu hoặc mời khách |
| LAC_DE | Không liên quan đến du lịch, điểm đến hay video |
| CONG_KICH | Xúc phạm cá nhân, kỳ thị vùng miền hoặc dân tộc, phát ngôn chính trị không đánh giá điểm đến |
| VO_NGHIA | Chuỗi ký tự vô nghĩa |

Lời lẽ gay gắt hoặc thô tục nhưng vẫn đánh giá một khía cạnh du lịch không bị loại (dòng “Phàn nàn gay gắt nhưng liên quan” ở bảng trên).

# Phần III. Tổ chức dữ liệu

## 3.1. Các tệp dữ liệu

Dữ liệu được lưu theo hai cấp: thông tin video và thông tin bình luận. Để giữ tệp nhãn chính gọn và ổn định cho huấn luyện, bộ dữ liệu gồm các tệp sau:

| **Tệp** | **Cấp** | **Nội dung** | **Khóa liên kết** |
|---|---|---|---|
| absa_labels.jsonl | Bình luận | Tệp nhãn chính: văn bản và bộ nhãn cốt lõi (Target, Aspect, Opinion, Polarity), đúng 9 trường. | comment_id, video_id |
| videos.jsonl | Video | Thông tin video: kênh, điểm đến, miền, loại video. | video_id |
| comments_meta.jsonl | Bình luận | Mã bình luận cha (chỉ để truy vết), ngôn ngữ, nhãn bổ sung comment_type, sarcasm, question_aspects. | comment_id |
| annotation_admin.csv | Quản trị | Người gán nhãn, phiên bản hướng dẫn, trạng thái, kết quả phân xử, nguồn nhãn và vòng gán nhãn. | comment_id |
| transcripts.jsonl (tùy chọn) | Video | Các đoạn bản chép lời có mốc thời gian (Phần X); không phát hành văn bản. | video_id, segment_id |

Mỗi comment_id trong absa_labels.jsonl phải có đúng một dòng tương ứng trong comments_meta.jsonl, và mỗi video_id phải có trong videos.jsonl.

## 3.2. Tệp nhãn chính — cấu trúc

Mỗi dòng của absa_labels.jsonl là một đối tượng JSON hoàn chỉnh với đúng 9 trường theo thứ tự quy định:

1. video_id
2. video_title
3. video_description
4. comment_id
5. comment_text
6. aspect_sentiment
7. opinion_spans
8. evidence_spans
9. links

Không thêm các trường như is_spam, annotator_id, annotation_status, notes, confidence, comment_type hoặc sarcasm vào bản ghi chính. Các thông tin này thuộc các tệp ở mục 3.4–3.6.

## 3.3. Định nghĩa trường dữ liệu của tệp nhãn chính

### 3.3.1. video_id

Mã định danh nội bộ của video nguồn, dạng V001, V002, … Mã phải duy nhất cho mỗi video và phải tồn tại trong videos.jsonl.

### 3.3.2. video_title

Tiêu đề video YouTube chứa bình luận. Giữ nguyên tiêu đề từ nguồn. Nếu không có thông tin, sử dụng chuỗi rỗng "".

### 3.3.3. video_description

Mô tả video nguồn nếu có. Không tự tạo mô tả khi nguồn không cung cấp. Nếu không có thông tin, sử dụng "". Có thể cắt mô tả dài ở phần đầu đủ để xác định nội dung video; quy tắc cắt phải áp dụng thống nhất.

### 3.3.4. comment_id

Mã định danh duy nhất của bình luận trong bộ dữ liệu, dạng C000001. Bình luận trả lời cũng có comment_id riêng và được gán nhãn như bình luận độc lập; mã bình luận cha chỉ ghi trong comments_meta.jsonl để truy vết. Nếu bình luận bị trùng lặp giữa các nguồn, áp dụng chính sách khử trùng lặp trước khi gán nhãn.

### 3.3.5. comment_text

Nội dung bình luận nguyên bản lấy từ YouTube. Không viết lại hoặc sửa câu để thuận tiện cho việc gán nhãn. Các chỉ số ký tự trong những trường khác phải được tính dựa trên chính chuỗi này.

### 3.3.6. aspect_sentiment

Mảng các khía cạnh được xác định trong bình luận. Mỗi phần tử có **đúng 5 thuộc tính** theo thứ tự:

- aspect_id: mã định danh khía cạnh trong bình luận.
- aspect_text: cụm từ chỉ khía cạnh, trích nguyên văn từ bình luận; là "" khi khía cạnh ẩn (mục 2.4 của Hướng dẫn gán nhãn).
- aspect_category: mã danh mục khía cạnh cấp chi tiết (mục 4.1).
- target: đối tượng được đánh giá, một trong DESTINATION, SERVICE, VIDEO (mục 5.1 của Hướng dẫn gán nhãn).
- sentiment: nhãn cảm xúc tổng hợp của khía cạnh (mục 5.2 của Hướng dẫn gán nhãn).

Nếu không có khía cạnh phù hợp, sử dụng [].

### 3.3.7. opinion_spans

Mảng các đoạn văn bản thể hiện ý kiến hoặc đánh giá. Mỗi phần tử có đúng 4 thuộc tính: opinion_id, text (đoạn ý kiến nguyên văn), start (chỉ số ký tự bắt đầu), end (chỉ số ký tự kết thúc, không bao gồm vị trí kết thúc). Nếu không có ý kiến, sử dụng [].

### 3.3.8. evidence_spans

Mảng các đoạn văn bản làm bằng chứng cho việc xác định khía cạnh hoặc cảm xúc. Mỗi phần tử có đúng 4 thuộc tính: evidence_id, text, start, end. Nếu không có bằng chứng phù hợp, sử dụng [].

### 3.3.9. links

Mảng liên kết giữa khía cạnh, ý kiến, bằng chứng và cảm xúc. Mỗi phần tử có đúng 4 thuộc tính: aspect_id, opinion_id, evidence_id, sentiment. Tất cả ID được tham chiếu phải tồn tại trong trường tương ứng. Không tạo liên kết giả định.

## 3.4. Tệp videos.jsonl

| **Trường** | **Kiểu** | **Mô tả** | **Giá trị** |
|---|---|---|---|
| video_id | chuỗi | Mã video nội bộ | V001, V002, … |
| channel_id | chuỗi | Mã kênh nội bộ (ẩn danh hóa) | CH001, CH002, … |
| destination | chuỗi | Điểm đến chính của video | HALONG, SAPA, NHATRANG, DALAT, PHUQUOC, CANTHO |
| region | chuỗi | Miền của điểm đến | NORTH, CENTRAL, SOUTH |
| video_type | chuỗi | Loại video (mục 2.2) | VLOG, DESTINATION_REVIEW, FOOD_REVIEW, ACCOMMODATION_REVIEW, TRAVEL_GUIDE, CULTURE |
| published_year | số nguyên | Năm đăng video | Ví dụ: 2025 |
| published_month | số nguyên | Tháng đăng video (dùng để kiểm tra phân bố theo mùa) | 1–12 |
| collected_date | chuỗi | Ngày thu thập bình luận | YYYY-MM-DD |
| data_tier | chuỗi | Video thuộc tập gold hay kho chưa gán nhãn (mục 2.4) | GOLD, POOL |
| has_transcript | logic | Có bản chép lời được phép sử dụng (Phần X) | true, false |
| transcript_basis | chuỗi | Căn cứ pháp lý để dùng bản chép lời | CREATOR_PERMISSION, CREATIVE_COMMONS, NONE |

## 3.5. Tệp comments_meta.jsonl

| **Trường** | **Kiểu** | **Mô tả** | **Giá trị** |
|---|---|---|---|
| comment_id | chuỗi | Mã bình luận | C000001, … |
| video_id | chuỗi | Mã video chứa bình luận | V001, … |
| parent_comment_id | chuỗi | Mã bình luận cha nếu là bình luận trả lời; không dùng làm ngữ cảnh gán nhãn | "" nếu là bình luận cấp cao nhất |
| language | chuỗi | Ngôn ngữ chính của bình luận | vi (chỉ bình luận vi được gán nhãn ABSA) |
| comment_type | chuỗi | Loại bình luận (mục 5.3 của Hướng dẫn gán nhãn) | OPINION, VIDEO_OPINION, QUESTION, INFORMATION, OTHER |
| sarcasm | chuỗi | Có mỉa mai hay không (mục 5.4 của Hướng dẫn gán nhãn) | YES, NO |
| dialect_markers | chuỗi | Dấu hiệu phương ngữ trong văn bản bình luận (mục 5.4 của Hướng dẫn gán nhãn) | NORTH, CENTRAL, SOUTH, MIXED, NONE |
| dialect_terms | mảng chuỗi | Các từ phương ngữ làm căn cứ, viết thường | Ví dụ: ["mắc"]; [] khi NONE |
| question_aspects | mảng chuỗi | Danh mục khía cạnh được hỏi, chỉ dùng khi comment_type = QUESTION (mục 5.3 của Hướng dẫn gán nhãn) | Ví dụ: ["TRANSPORT"]; [] nếu không áp dụng |
| context_used | mảng chuỗi | Nguồn ngữ cảnh cần thiết để ra nhãn (mục 5.4 của Hướng dẫn gán nhãn) | TITLE, DESCRIPTION, TRANSCRIPT; [] nếu chỉ cần bình luận |
| transcript_segment_ids | mảng chuỗi | Các đoạn bản chép lời đã dùng (Phần X) | Ví dụ: ["V011_S014"]; [] nếu không dùng |

Ví dụ một dòng:

```json
{"comment_id": "C000008", "video_id": "V007", "parent_comment_id": "", "language": "vi",
 "comment_type": "OPINION", "sarcasm": "NO", "dialect_markers": "NONE", "dialect_terms": [],
 "question_aspects": [],
 "context_used": ["TITLE", "DESCRIPTION"], "transcript_segment_ids": []}
```

## 3.6. Tệp quản trị annotation_admin.csv

Mỗi dòng ứng với một lượt gán nhãn của một người trên một bình luận, gồm:

- comment_id, annotator_id, guideline_version.
- status: DONE, NEEDS_ADJUDICATION, ADJUDICATED, EXCLUDED.
- adjudication: mô tả quyết định phân xử; note: ghi chú.
- label_source: HUMAN (người gán từ đầu) hoặc LLM_CORRECTED (LLM gán trước, người kiểm tra và sửa).
- annotation_round: số thứ tự vòng gán nhãn (0 là tập khởi tạo; 1, 2, … là các vòng học chủ động).
- selection_strategy: cách bình luận được chọn để gán nhãn (RANDOM, STRATIFIED, UNCERTAINTY, DIVERSITY, HYBRID). STRATIFIED gồm cả chọn theo điểm của bộ lọc (LLM hoặc từ khóa).
- annotation_seconds: thời gian gán nhãn, dùng để tính chi phí gán nhãn trong mục tiêu 3.

Tệp này không phát hành cùng bộ dữ liệu chính, nhưng các cột label_source, annotation_round và selection_strategy được phát hành ở dạng tổng hợp để thí nghiệm học chủ động có thể tái lập.

## 3.7. Quy ước về ID và mã nhãn

Trong một bình luận:

- aspect_id: dùng dạng A1, A2, A3, …
- opinion_id: dùng dạng O1, O2, O3, …
- evidence_id: dùng dạng E1, E2, E3, …

Các ID được cấp theo thứ tự xuất hiện trong bình luận. Với khía cạnh ẩn, aspect_id được cấp theo vị trí của opinion span đầu tiên liên kết với khía cạnh đó. Mỗi ID phải xác định duy nhất một phần tử trong trường tương ứng. Khi một khía cạnh có nhiều ý kiến, các ý kiến đó có thể cùng tham chiếu một aspect_id.

Mọi mã nhãn (aspect_category, target, sentiment, comment_type, sarcasm, destination, region, video_type) viết đúng như trong tài liệu, phân biệt chữ hoa chữ thường. Nhãn cảm xúc viết thường; các mã còn lại viết hoa.

## 3.8. Quy ước chỉ số ký tự

- start: vị trí bắt đầu, tính từ 0.
- end: vị trí kết thúc, không bao gồm ký tự tại vị trí đó.
- text phải bằng chính xác comment_text[start:end].

Ví dụ với bình luận "Biển đẹp.": "Biển" có start = 0, end = 4; "đẹp" có start = 5, end = 8; "Biển đẹp" có start = 0, end = 8. Dấu chấm ở vị trí 8 không nằm trong span "Biển đẹp".

Sử dụng chỉ số chuỗi Unicode của Python nhất quán cho cả công cụ gán nhãn và chương trình kiểm tra. comment_text phải được chuẩn hóa Unicode về dạng NFC **một lần** trước khi gán nhãn (tiếng Việt có thể được gõ bằng ký tự dựng sẵn hoặc tổ hợp, làm lệch chỉ số). Không tính span trên văn bản đã sửa lỗi chính tả. Emoji được tính theo số ký tự Python của chính emoji đó.

Không để khoảng trắng ở đầu hoặc cuối span; không đưa dấu câu và emoji ở đầu hoặc cuối vào span. Các placeholder [USER], [PHONE] không nằm trong span nào (mục 5.4 của Hướng dẫn gán nhãn).

**Vị trí của từ chỉ khía cạnh.** Tệp nhãn chính không lưu chỉ số của aspect_text. Vị trí được xác định là lần xuất hiện đầu tiên của aspect_text bên trong evidence span đầu tiên chứa nó.

# Phần IV. Hệ thống nhãn và liên kết

Định nghĩa từng danh mục, đối tượng, nhãn cảm xúc và quy tắc khoanh đoạn nằm ở Chương 2 đến Chương 5 của Hướng dẫn gán nhãn. Phần này chỉ giữ cấu trúc hai cấp của danh mục, cách chuyển đổi từ các phiên bản trước và ràng buộc của liên kết.

## 4.1. Taxonomy hai cấp

Taxonomy được tổ chức hai cấp, kế thừa cách tổ chức Entity – Attribute của SemEval 2015–2016 và VLSP 2018, mở rộng cho du lịch điểm đến. **Người gán nhãn chỉ chọn mã cấp chi tiết** (aspect_category). Nhóm cấp cao được suy ra tự động theo bảng ánh xạ dưới đây, dùng để báo cáo và để huấn luyện mô hình ở mức thô khi các mã chi tiết có quá ít dữ liệu.

### 4.1.1. Ánh xạ nhóm cấp cao – mã chi tiết

| **Nhóm cấp cao** | **Mã chi tiết (aspect_category)** | **Phạm vi** |
|---|---|---|
| OVERALL – Đánh giá tổng thể | OVERALL | Hài lòng, không hài lòng chung về chuyến đi hoặc điểm đến |
| NATURE_ENVIRONMENT – Thiên nhiên, môi trường | SCENERY, WEATHER, ENVIRONMENT | Cảnh quan, khí hậu, thời tiết, môi trường, không khí |
| ATTRACTION – Điểm tham quan | ATTRACTION | Danh lam, di tích, khu vui chơi cụ thể |
| TRANSPORTATION – Giao thông | TRANSPORT, LOCATION | Phương tiện, đường đi, vị trí và khả năng tiếp cận |
| ACCOMMODATION – Lưu trú | ACCOMMODATION, CLEANLINESS, FACILITIES | Phòng, vệ sinh, tiện nghi của cơ sở lưu trú |
| FOOD – Ẩm thực | FOOD | Món ăn, đặc sản, thức uống, nhà hàng |
| SERVICE_QUALITY – Dịch vụ | SERVICE_QUALITY | Thái độ và chất lượng phục vụ |
| PRICE – Chi phí | PRICE | Giá vé, giá dịch vụ, chi phí tổng thể |
| ACTIVITIES – Hoạt động | ACTIVITY | Tham quan, vui chơi, trải nghiệm |
| SAFETY – An toàn | SAFETY | An ninh, lừa đảo, tai nạn, an toàn cá nhân |
| CROWD – Mật độ khách | CROWDING | Đông đúc, chờ đợi, quá tải |
| LOCAL_CULTURE – Văn hóa địa phương | LOCAL_CULTURE | Phong tục, lễ hội, bản sắc, người dân |
| VIDEO_QUALITY – Video (bổ sung) | VIDEO_QUALITY | Chất lượng và nội dung video |

Nhóm VIDEO_QUALITY được bổ sung ngoài 12 nhóm về du lịch để ghi nhận ý kiến về video (target VIDEO), vì các nghiên cứu về bình luận YouTube du lịch cho thấy bình luận đề cập cả điểm đến lẫn chất lượng video.

**Tên mã và tên target.** Trong phiên bản 1.3, ba tên DESTINATION, SERVICE và VIDEO vừa là target vừa là tên nhóm, riêng SERVICE còn là một mã. Từ phiên bản 1.4, ba tên này chỉ dùng cho target; nhóm và mã dùng tên trong bảng trên.

## 4.2. Ánh xạ từ phiên bản 1.0

Dữ liệu đã gán nhãn theo phiên bản 1.0 (nếu có) được chuyển đổi như sau trước khi dùng chung với dữ liệu mới:

| **Mã v1.0** | **Mã v1.1** | **Cách chuyển đổi** |
|---|---|---|
| DESTINATION | OVERALL | Đổi tên tự động; bổ sung target DESTINATION. |
| CLEANLINESS (nơi công cộng) | ENVIRONMENT | Rà soát thủ công: vệ sinh nơi công cộng chuyển sang ENVIRONMENT. |
| FACILITIES (ngoài lưu trú) | Mã phù hợp | Rà soát thủ công: tiện nghi của khu tham quan → ATTRACTION, bãi đỗ xe → TRANSPORT. |
| Các mã còn lại | Giữ nguyên | Bổ sung target theo mục 5.1 của Hướng dẫn gán nhãn. |
| Câu hỏi gán neutral | — | Xóa khía cạnh; ghi comment_type QUESTION và question_aspects. |

**Từ phiên bản 1.3 sang 1.4.** Nhãn của đợt gán nhãn thử không phải gán lại. Khi chuyển đổi dữ liệu, giá trị SERVICE trong aspect_category và question_aspects được đổi tự động thành SERVICE_QUALITY; giá trị SERVICE trong target giữ nguyên. Nhóm cấp cao được suy ra lại theo bảng ở mục 4.1.1.

## 4.3. Nguyên tắc liên kết

Mỗi phần tử links thể hiện một mối quan hệ giữa một khía cạnh, một ý kiến, một bằng chứng và cảm xúc cụ thể của ý kiến đó. Các ID phải tồn tại trong trường tương ứng. Mỗi opinion span phải xuất hiện trong ít nhất một liên kết.

## 4.4. Phân biệt cảm xúc tổng hợp và cảm xúc của ý kiến

Khi một khía cạnh có hai ý kiến trái chiều: aspect_sentiment.sentiment là mixed; link của ý kiến tích cực là positive; link của ý kiến tiêu cực là negative. Khi các ý kiến cùng cực tính, nhãn tổng hợp là positive hoặc negative tương ứng.

links.sentiment chỉ nhận positive, negative hoặc undetermined (không dùng mixed và neutral ở cấp ý kiến). Đối với neutral, không có opinion span nên không tạo link. Đối với undetermined, chỉ tạo link khi có một biểu hiện thái độ đủ xác định để liên kết; nếu không, để links là [].

## 4.5. Quan hệ giữa cảm xúc tổng hợp và cảm xúc liên kết

| **aspect_sentiment.sentiment** | **links của khía cạnh đó phải thỏa mãn** |
|---|---|
| positive | Có ít nhất một link; mọi link đều positive |
| negative | Có ít nhất một link; mọi link đều negative |
| mixed | Có ít nhất một link positive và ít nhất một link negative |
| neutral | Không có link |
| undetermined | Không có link, hoặc mọi link đều undetermined |

# Phần V. Ví dụ bản ghi JSONL

Các ví dụ dưới đây phủ cả sáu điểm đến và các trường hợp chính của hướng dẫn. Mỗi bản ghi của tệp nhãn chính có đúng 9 trường; mỗi phần tử aspect_sentiment có đúng 5 thuộc tính. Bản ghi được trình bày nhiều dòng để dễ đọc; trong tệp JSONL thực tế, mỗi bản ghi nằm trên **một dòng**. Dòng comments_meta.jsonl tương ứng được đặt ngay sau mỗi bản ghi. Mọi chỉ số start/end trong các ví dụ đã được kiểm tra tự động bằng comment_text[start:end].

| **Ví dụ** | **Điểm đến** | **Trường hợp minh họa** |
|---|---|---|
| 1 | Sa Pa | Hai khía cạnh, hai cảm xúc, hai target; phương ngữ “mắc” |
| 2 | Đà Lạt | Một khía cạnh mixed |
| 3 | Phú Quốc | Khía cạnh neutral, bình luận thông tin |
| 4 | Nha Trang | Khía cạnh undetermined |
| 5 | Sa Pa | Câu hỏi, không gán cực tính |
| 6 | Vịnh Hạ Long | Ý kiến về video và về điểm đến |
| 7 | Phú Quốc | Mỉa mai |
| 8 | Cần Thơ | Khía cạnh ẩn xác định nhờ tiêu đề video |
| 9 | Cần Thơ | Văn hóa địa phương, ẩm thực, phương ngữ |
| 10 | Nha Trang | Không có khía cạnh được đánh giá |
| 11 | Đà Lạt | Phần mở rộng: khía cạnh ẩn xác định nhờ bản chép lời |

## 5.1. Ví dụ 1 — Hai khía cạnh, hai cảm xúc, hai đối tượng (Sa Pa, miền Bắc)

Tiêu đề video: “Review du lịch Sa Pa mùa lúa chín”. Mô tả: “Chia sẻ trải nghiệm 3 ngày ở Sa Pa.”

Bình luận: “Sa Pa đẹp nhưng giá homestay mắc quá.”

Tệp nhãn chính (absa_labels.jsonl):

```json
{
  "video_id": "V001",
  "video_title": "Review du lịch Sa Pa mùa lúa chín",
  "video_description": "Chia sẻ trải nghiệm 3 ngày ở Sa Pa.",
  "comment_id": "C000001",
  "comment_text": "Sa Pa đẹp nhưng giá homestay mắc quá.",
  "aspect_sentiment": [
    {
      "aspect_id": "A1",
      "aspect_text": "Sa Pa",
      "aspect_category": "SCENERY",
      "target": "DESTINATION",
      "sentiment": "positive"
    },
    {
      "aspect_id": "A2",
      "aspect_text": "giá homestay",
      "aspect_category": "PRICE",
      "target": "SERVICE",
      "sentiment": "negative"
    }
  ],
  "opinion_spans": [
    {
      "opinion_id": "O1",
      "text": "đẹp",
      "start": 6,
      "end": 9
    },
    {
      "opinion_id": "O2",
      "text": "mắc quá",
      "start": 29,
      "end": 36
    }
  ],
  "evidence_spans": [
    {
      "evidence_id": "E1",
      "text": "Sa Pa đẹp",
      "start": 0,
      "end": 9
    },
    {
      "evidence_id": "E2",
      "text": "giá homestay mắc quá",
      "start": 16,
      "end": 36
    }
  ],
  "links": [
    {
      "aspect_id": "A1",
      "opinion_id": "O1",
      "evidence_id": "E1",
      "sentiment": "positive"
    },
    {
      "aspect_id": "A2",
      "opinion_id": "O2",
      "evidence_id": "E2",
      "sentiment": "negative"
    }
  ]
}
```

Tệp nhãn bổ sung (comments_meta.jsonl):

```json
{"comment_id":"C000001","video_id":"V001","parent_comment_id":"","language":"vi","comment_type":"OPINION","sarcasm":"NO","dialect_markers":"SOUTH","dialect_terms":["mắc"],"question_aspects":[],"context_used":[],"transcript_segment_ids":[]}
```

**Giải thích:** “mắc” là cách nói “đắt” phổ biến ở miền Nam (xem mục 6.7 của Hướng dẫn gán nhãn), nên dialect_markers = SOUTH (mục 5.4 của Hướng dẫn gán nhãn) — đây là dấu hiệu ngôn ngữ trong văn bản, không phải thông tin về quê quán của người viết, dù video nói về một điểm đến miền Bắc. Giá homestay là giá của một dịch vụ lưu trú nên target là SERVICE; vẻ đẹp của Sa Pa là đặc điểm của điểm đến nên target là DESTINATION.

## 5.2. Ví dụ 2 — Một khía cạnh có cảm xúc hỗn hợp (Đà Lạt, miền Trung)

Tiêu đề video: “Review homestay view đồi thông Đà Lạt”. Mô tả: “Đánh giá phòng nghỉ ở ngoại ô Đà Lạt.”

Bình luận: “Phòng homestay thoáng nhưng hơi nhỏ.”

Tệp nhãn chính (absa_labels.jsonl):

```json
{
  "video_id": "V002",
  "video_title": "Review homestay view đồi thông Đà Lạt",
  "video_description": "Đánh giá phòng nghỉ ở ngoại ô Đà Lạt.",
  "comment_id": "C000002",
  "comment_text": "Phòng homestay thoáng nhưng hơi nhỏ.",
  "aspect_sentiment": [
    {
      "aspect_id": "A1",
      "aspect_text": "Phòng homestay",
      "aspect_category": "ACCOMMODATION",
      "target": "SERVICE",
      "sentiment": "mixed"
    }
  ],
  "opinion_spans": [
    {
      "opinion_id": "O1",
      "text": "thoáng",
      "start": 15,
      "end": 21
    },
    {
      "opinion_id": "O2",
      "text": "hơi nhỏ",
      "start": 28,
      "end": 35
    }
  ],
  "evidence_spans": [
    {
      "evidence_id": "E1",
      "text": "Phòng homestay thoáng nhưng hơi nhỏ",
      "start": 0,
      "end": 35
    }
  ],
  "links": [
    {
      "aspect_id": "A1",
      "opinion_id": "O1",
      "evidence_id": "E1",
      "sentiment": "positive"
    },
    {
      "aspect_id": "A1",
      "opinion_id": "O2",
      "evidence_id": "E1",
      "sentiment": "negative"
    }
  ]
}
```

Tệp nhãn bổ sung (comments_meta.jsonl):

```json
{"comment_id":"C000002","video_id":"V002","parent_comment_id":"","language":"vi","comment_type":"OPINION","sarcasm":"NO","dialect_markers":"NONE","dialect_terms":[],"question_aspects":[],"context_used":[],"transcript_segment_ids":[]}
```

**Giải thích:** Hai ý kiến trái chiều cùng nói về một khía cạnh nên aspect_sentiment có một phần tử với nhãn tổng hợp mixed, còn links có hai liên kết riêng.

## 5.3. Ví dụ 3 — Khía cạnh trung tính, bình luận thông tin (Phú Quốc, miền Nam)

Tiêu đề video: “Kinh nghiệm chọn resort ở Phú Quốc”. Mô tả: “Thông tin vị trí các resort.”

Bình luận: “Resort này cách chợ đêm Dương Đông khoảng 3 km.”

Tệp nhãn chính (absa_labels.jsonl):

```json
{
  "video_id": "V003",
  "video_title": "Kinh nghiệm chọn resort ở Phú Quốc",
  "video_description": "Thông tin vị trí các resort.",
  "comment_id": "C000003",
  "comment_text": "Resort này cách chợ đêm Dương Đông khoảng 3 km.",
  "aspect_sentiment": [
    {
      "aspect_id": "A1",
      "aspect_text": "Resort",
      "aspect_category": "LOCATION",
      "target": "SERVICE",
      "sentiment": "neutral"
    }
  ],
  "opinion_spans": [],
  "evidence_spans": [
    {
      "evidence_id": "E1",
      "text": "Resort này cách chợ đêm Dương Đông khoảng 3 km",
      "start": 0,
      "end": 46
    }
  ],
  "links": []
}
```

Tệp nhãn bổ sung (comments_meta.jsonl):

```json
{"comment_id":"C000003","video_id":"V003","parent_comment_id":"","language":"vi","comment_type":"INFORMATION","sarcasm":"NO","dialect_markers":"NONE","dialect_terms":[],"question_aspects":[],"context_used":[],"transcript_segment_ids":[]}
```

**Giải thích:** Câu chỉ cung cấp thông tin vị trí, không có từ đánh giá. Không tạo opinion span và link giả; comment_type là INFORMATION.

## 5.4. Ví dụ 4 — Khía cạnh chưa xác định được cảm xúc (Nha Trang, miền Trung)

Tiêu đề video: “Nha Trang 2026 có gì mới?”. Mô tả: “Cập nhật các điểm đến ở Nha Trang.”

Bình luận: “Nha Trang dạo này thật sự không biết nói sao.”

Tệp nhãn chính (absa_labels.jsonl):

```json
{
  "video_id": "V004",
  "video_title": "Nha Trang 2026 có gì mới?",
  "video_description": "Cập nhật các điểm đến ở Nha Trang.",
  "comment_id": "C000004",
  "comment_text": "Nha Trang dạo này thật sự không biết nói sao.",
  "aspect_sentiment": [
    {
      "aspect_id": "A1",
      "aspect_text": "Nha Trang",
      "aspect_category": "OVERALL",
      "target": "DESTINATION",
      "sentiment": "undetermined"
    }
  ],
  "opinion_spans": [],
  "evidence_spans": [
    {
      "evidence_id": "E1",
      "text": "Nha Trang dạo này thật sự không biết nói sao",
      "start": 0,
      "end": 44
    }
  ],
  "links": []
}
```

Tệp nhãn bổ sung (comments_meta.jsonl):

```json
{"comment_id":"C000004","video_id":"V004","parent_comment_id":"","language":"vi","comment_type":"OPINION","sarcasm":"NO","dialect_markers":"NONE","dialect_terms":[],"question_aspects":[],"context_used":[],"transcript_segment_ids":[]}
```

**Giải thích:** Có dấu hiệu thái độ đối với điểm đến nhưng không đủ căn cứ để xác định cực tính. Bình luận vẫn là OPINION vì có khía cạnh mang nhãn undetermined (xem mục 5.3 của Hướng dẫn gán nhãn).

## 5.5. Ví dụ 5 — Câu hỏi thông tin, không gán cực tính (Sa Pa, miền Bắc)

Tiêu đề video: “Review du lịch Sa Pa mùa lúa chín”. Mô tả: “Chia sẻ trải nghiệm 3 ngày ở Sa Pa.”

Bình luận: “Đi từ Hà Nội lên Sa Pa bằng xe giường nằm mất bao lâu vậy mọi người?”

Tệp nhãn chính (absa_labels.jsonl):

```json
{
  "video_id": "V001",
  "video_title": "Review du lịch Sa Pa mùa lúa chín",
  "video_description": "Chia sẻ trải nghiệm 3 ngày ở Sa Pa.",
  "comment_id": "C000005",
  "comment_text": "Đi từ Hà Nội lên Sa Pa bằng xe giường nằm mất bao lâu vậy mọi người?",
  "aspect_sentiment": [],
  "opinion_spans": [],
  "evidence_spans": [],
  "links": []
}
```

Tệp nhãn bổ sung (comments_meta.jsonl):

```json
{"comment_id":"C000005","video_id":"V001","parent_comment_id":"","language":"vi","comment_type":"QUESTION","sarcasm":"NO","dialect_markers":"NONE","dialect_terms":[],"question_aspects":["TRANSPORT"],"context_used":[],"transcript_segment_ids":[]}
```

**Giải thích:** Câu hỏi không được tự động gán neutral. Tệp nhãn chính để các mảng rỗng; danh mục được hỏi (TRANSPORT) chỉ ghi ở question_aspects trong comments_meta.jsonl.

## 5.6. Ví dụ 6 — Vừa nhận xét video vừa nhận xét điểm đến (Hạ Long, miền Bắc)

Tiêu đề video: “Flycam vịnh Hạ Long 4K”. Mô tả: “Toàn cảnh vịnh Hạ Long từ trên cao.”

Bình luận: “Video quay đẹp quá, nhìn vịnh Hạ Long mà mê luôn.”

Tệp nhãn chính (absa_labels.jsonl):

```json
{
  "video_id": "V005",
  "video_title": "Flycam vịnh Hạ Long 4K",
  "video_description": "Toàn cảnh vịnh Hạ Long từ trên cao.",
  "comment_id": "C000006",
  "comment_text": "Video quay đẹp quá, nhìn vịnh Hạ Long mà mê luôn.",
  "aspect_sentiment": [
    {
      "aspect_id": "A1",
      "aspect_text": "Video",
      "aspect_category": "VIDEO_QUALITY",
      "target": "VIDEO",
      "sentiment": "positive"
    },
    {
      "aspect_id": "A2",
      "aspect_text": "vịnh Hạ Long",
      "aspect_category": "SCENERY",
      "target": "DESTINATION",
      "sentiment": "positive"
    }
  ],
  "opinion_spans": [
    {
      "opinion_id": "O1",
      "text": "quay đẹp quá",
      "start": 6,
      "end": 18
    },
    {
      "opinion_id": "O2",
      "text": "mê",
      "start": 41,
      "end": 43
    }
  ],
  "evidence_spans": [
    {
      "evidence_id": "E1",
      "text": "Video quay đẹp quá",
      "start": 0,
      "end": 18
    },
    {
      "evidence_id": "E2",
      "text": "nhìn vịnh Hạ Long mà mê luôn",
      "start": 20,
      "end": 48
    }
  ],
  "links": [
    {
      "aspect_id": "A1",
      "opinion_id": "O1",
      "evidence_id": "E1",
      "sentiment": "positive"
    },
    {
      "aspect_id": "A2",
      "opinion_id": "O2",
      "evidence_id": "E2",
      "sentiment": "positive"
    }
  ]
}
```

Tệp nhãn bổ sung (comments_meta.jsonl):

```json
{"comment_id":"C000006","video_id":"V005","parent_comment_id":"","language":"vi","comment_type":"OPINION","sarcasm":"NO","dialect_markers":"NONE","dialect_terms":[],"question_aspects":[],"context_used":[],"transcript_segment_ids":[]}
```

**Giải thích:** “đẹp” ở vế đầu nói về cách quay (VIDEO), không phải về cảnh. Vì có ý kiến về điểm đến nên comment_type là OPINION theo thứ tự ưu tiên ở mục 5.3 của Hướng dẫn gán nhãn, không phải VIDEO_OPINION.

## 5.7. Ví dụ 7 — Bình luận mỉa mai (Phú Quốc, miền Nam)

Tiêu đề video: “Phú Quốc dịp lễ 30/4”. Mô tả: “Trải nghiệm Phú Quốc mùa cao điểm.”

Bình luận: “Đúng là thiên đường du lịch, bãi biển đông đến mức không nhúc nhích nổi!”

Tệp nhãn chính (absa_labels.jsonl):

```json
{
  "video_id": "V006",
  "video_title": "Phú Quốc dịp lễ 30/4",
  "video_description": "Trải nghiệm Phú Quốc mùa cao điểm.",
  "comment_id": "C000007",
  "comment_text": "Đúng là thiên đường du lịch, bãi biển đông đến mức không nhúc nhích nổi!",
  "aspect_sentiment": [
    {
      "aspect_id": "A1",
      "aspect_text": "bãi biển",
      "aspect_category": "CROWDING",
      "target": "DESTINATION",
      "sentiment": "negative"
    }
  ],
  "opinion_spans": [
    {
      "opinion_id": "O1",
      "text": "đông đến mức không nhúc nhích nổi",
      "start": 38,
      "end": 71
    }
  ],
  "evidence_spans": [
    {
      "evidence_id": "E1",
      "text": "Đúng là thiên đường du lịch, bãi biển đông đến mức không nhúc nhích nổi!",
      "start": 0,
      "end": 72
    }
  ],
  "links": [
    {
      "aspect_id": "A1",
      "opinion_id": "O1",
      "evidence_id": "E1",
      "sentiment": "negative"
    }
  ]
}
```

Tệp nhãn bổ sung (comments_meta.jsonl):

```json
{"comment_id":"C000007","video_id":"V006","parent_comment_id":"","language":"vi","comment_type":"OPINION","sarcasm":"YES","dialect_markers":"NONE","dialect_terms":[],"question_aspects":[],"context_used":[],"transcript_segment_ids":[]}
```

**Giải thích:** Lời khen “thiên đường du lịch” trái ngược với sự việc được kể. Cảm xúc gán theo ý thực sự (negative); evidence span bao cả hai vế; sarcasm = YES ghi trong comments_meta.jsonl.

## 5.8. Ví dụ 8 — Khía cạnh ẩn, đối tượng xác định nhờ tiêu đề video (Cần Thơ, miền Nam)

Tiêu đề video: “Chợ nổi Cái Răng lúc bình minh”. Mô tả: “Trải nghiệm chợ nổi Cái Răng, Cần Thơ.”

Bình luận: “Đi một lần là mê luôn, nhất định phải quay lại.”

Tệp nhãn chính (absa_labels.jsonl):

```json
{
  "video_id": "V007",
  "video_title": "Chợ nổi Cái Răng lúc bình minh",
  "video_description": "Trải nghiệm chợ nổi Cái Răng, Cần Thơ.",
  "comment_id": "C000008",
  "comment_text": "Đi một lần là mê luôn, nhất định phải quay lại.",
  "aspect_sentiment": [
    {
      "aspect_id": "A1",
      "aspect_text": "",
      "aspect_category": "ATTRACTION",
      "target": "DESTINATION",
      "sentiment": "positive"
    }
  ],
  "opinion_spans": [
    {
      "opinion_id": "O1",
      "text": "mê",
      "start": 14,
      "end": 16
    },
    {
      "opinion_id": "O2",
      "text": "nhất định phải quay lại",
      "start": 23,
      "end": 46
    }
  ],
  "evidence_spans": [
    {
      "evidence_id": "E1",
      "text": "Đi một lần là mê luôn",
      "start": 0,
      "end": 21
    },
    {
      "evidence_id": "E2",
      "text": "nhất định phải quay lại",
      "start": 23,
      "end": 46
    }
  ],
  "links": [
    {
      "aspect_id": "A1",
      "opinion_id": "O1",
      "evidence_id": "E1",
      "sentiment": "positive"
    },
    {
      "aspect_id": "A1",
      "opinion_id": "O2",
      "evidence_id": "E2",
      "sentiment": "positive"
    }
  ]
}
```

Tệp nhãn bổ sung (comments_meta.jsonl):

```json
{"comment_id":"C000008","video_id":"V007","parent_comment_id":"","language":"vi","comment_type":"OPINION","sarcasm":"NO","dialect_markers":"NONE","dialect_terms":[],"question_aspects":[],"context_used":["TITLE","DESCRIPTION"],"transcript_segment_ids":[]}
```

**Giải thích:** Đối tượng (chợ nổi Cái Răng) không xuất hiện trong bình luận nhưng được xác định duy nhất từ tiêu đề và mô tả video; “đi một lần” cho thấy bình luận nói về việc ghé nơi này chứ không phải về cách quay. Vì vậy aspect_text = "" (khía cạnh ẩn, mục 2.4 của Hướng dẫn gán nhãn). Ý kiến và bằng chứng vẫn chỉ lấy trong comment_text.

## 5.9. Ví dụ 9 — Văn hóa địa phương, ẩm thực và phương ngữ (Cần Thơ, miền Nam)

Tiêu đề video: “Ăn gì ở Cần Thơ?”. Mô tả: “Review đặc sản miền Tây.”

Bình luận: “Người dân miền Tây hiếu khách dữ thần, đặc sản ở đây thì ngon mà rẻ rề.”

Tệp nhãn chính (absa_labels.jsonl):

```json
{
  "video_id": "V008",
  "video_title": "Ăn gì ở Cần Thơ?",
  "video_description": "Review đặc sản miền Tây.",
  "comment_id": "C000009",
  "comment_text": "Người dân miền Tây hiếu khách dữ thần, đặc sản ở đây thì ngon mà rẻ rề.",
  "aspect_sentiment": [
    {
      "aspect_id": "A1",
      "aspect_text": "Người dân miền Tây",
      "aspect_category": "LOCAL_CULTURE",
      "target": "DESTINATION",
      "sentiment": "positive"
    },
    {
      "aspect_id": "A2",
      "aspect_text": "đặc sản",
      "aspect_category": "FOOD",
      "target": "DESTINATION",
      "sentiment": "positive"
    },
    {
      "aspect_id": "A3",
      "aspect_text": "đặc sản",
      "aspect_category": "PRICE",
      "target": "DESTINATION",
      "sentiment": "positive"
    }
  ],
  "opinion_spans": [
    {
      "opinion_id": "O1",
      "text": "hiếu khách dữ thần",
      "start": 19,
      "end": 37
    },
    {
      "opinion_id": "O2",
      "text": "ngon",
      "start": 57,
      "end": 61
    },
    {
      "opinion_id": "O3",
      "text": "rẻ rề",
      "start": 65,
      "end": 70
    }
  ],
  "evidence_spans": [
    {
      "evidence_id": "E1",
      "text": "Người dân miền Tây hiếu khách dữ thần",
      "start": 0,
      "end": 37
    },
    {
      "evidence_id": "E2",
      "text": "đặc sản ở đây thì ngon mà rẻ rề",
      "start": 39,
      "end": 70
    }
  ],
  "links": [
    {
      "aspect_id": "A1",
      "opinion_id": "O1",
      "evidence_id": "E1",
      "sentiment": "positive"
    },
    {
      "aspect_id": "A2",
      "opinion_id": "O2",
      "evidence_id": "E2",
      "sentiment": "positive"
    },
    {
      "aspect_id": "A3",
      "opinion_id": "O3",
      "evidence_id": "E2",
      "sentiment": "positive"
    }
  ]
}
```

Tệp nhãn bổ sung (comments_meta.jsonl):

```json
{"comment_id":"C000009","video_id":"V008","parent_comment_id":"","language":"vi","comment_type":"OPINION","sarcasm":"NO","dialect_markers":"SOUTH","dialect_terms":["dữ thần","rẻ rề"],"question_aspects":[],"context_used":[],"transcript_segment_ids":[]}
```

**Giải thích:** “dữ thần” là từ nhấn mạnh (= rất), “rẻ rề” = rất rẻ. Người dân không phải nhân viên phục vụ nên dùng LOCAL_CULTURE, không dùng SERVICE_QUALITY. “đặc sản ở đây” nói chung về ẩm thực của điểm đến, không chỉ đích danh quán nào, nên target là DESTINATION.

## 5.10. Ví dụ 10 — Bình luận không có khía cạnh được đánh giá (Nha Trang, miền Trung)

Tiêu đề video: “Lịch trình Nha Trang 3 ngày 2 đêm”. Mô tả: “Chia sẻ lịch trình tham quan Nha Trang.”

Bình luận: “Mình đi Nha Trang hồi tháng 6 năm ngoái.”

Tệp nhãn chính (absa_labels.jsonl):

```json
{
  "video_id": "V009",
  "video_title": "Lịch trình Nha Trang 3 ngày 2 đêm",
  "video_description": "Chia sẻ lịch trình tham quan Nha Trang.",
  "comment_id": "C000010",
  "comment_text": "Mình đi Nha Trang hồi tháng 6 năm ngoái.",
  "aspect_sentiment": [],
  "opinion_spans": [],
  "evidence_spans": [],
  "links": []
}
```

Tệp nhãn bổ sung (comments_meta.jsonl):

```json
{"comment_id":"C000010","video_id":"V009","parent_comment_id":"","language":"vi","comment_type":"OTHER","sarcasm":"NO","dialect_markers":"NONE","dialect_terms":[],"question_aspects":[],"context_used":[],"transcript_segment_ids":[]}
```

**Giải thích:** Không tạo OVERALL chỉ vì tên Nha Trang xuất hiện. Đây là kể lại thời điểm đi, không phải đánh giá và cũng không phải thông tin thuộc taxonomy, nên comment_type là OTHER.

## 5.11. Ví dụ 11 — Phần mở rộng: khía cạnh ẩn xác định nhờ bản chép lời (Đà Lạt, miền Trung)

Tiêu đề video: “Vlog Đà Lạt 3 ngày 2 đêm”. Mô tả: “Đi chợ đêm, săn mây, ghé khu du lịch thác.”

Bình luận: “6:12 công nhận đắt thật, lần sau chắc không vào.”

Tệp nhãn chính (absa_labels.jsonl):

```json
{
  "video_id": "V011",
  "video_title": "Vlog Đà Lạt 3 ngày 2 đêm",
  "video_description": "Đi chợ đêm, săn mây, ghé khu du lịch thác.",
  "comment_id": "C000011",
  "comment_text": "6:12 công nhận đắt thật, lần sau chắc không vào.",
  "aspect_sentiment": [
    {
      "aspect_id": "A1",
      "aspect_text": "",
      "aspect_category": "PRICE",
      "target": "DESTINATION",
      "sentiment": "negative"
    }
  ],
  "opinion_spans": [
    {
      "opinion_id": "O1",
      "text": "đắt thật",
      "start": 15,
      "end": 23
    },
    {
      "opinion_id": "O2",
      "text": "lần sau chắc không vào",
      "start": 25,
      "end": 47
    }
  ],
  "evidence_spans": [
    {
      "evidence_id": "E1",
      "text": "công nhận đắt thật",
      "start": 5,
      "end": 23
    },
    {
      "evidence_id": "E2",
      "text": "lần sau chắc không vào",
      "start": 25,
      "end": 47
    }
  ],
  "links": [
    {
      "aspect_id": "A1",
      "opinion_id": "O1",
      "evidence_id": "E1",
      "sentiment": "negative"
    },
    {
      "aspect_id": "A1",
      "opinion_id": "O2",
      "evidence_id": "E2",
      "sentiment": "negative"
    }
  ]
}
```

Đoạn bản chép lời được công cụ hiển thị (transcripts.jsonl, chỉ dùng nội bộ):

```json
{"video_id":"V011","segment_id":"V011_S014","start_sec":365,"end_sec":381.5,"text":"Vé vào khu du lịch thác này giờ là hai trăm năm mươi nghìn một người, mình thấy hơi đắt.","source":"ASR","asr_model":"vinai/PhoWhisper-large"}
```

Tệp nhãn bổ sung (comments_meta.jsonl):

```json
{"comment_id":"C000011","video_id":"V011","parent_comment_id":"","language":"vi","comment_type":"OPINION","sarcasm":"NO","dialect_markers":"NONE","dialect_terms":[],"question_aspects":[],"context_used":["TRANSCRIPT"],"transcript_segment_ids":["V011_S014"]}
```

**Giải thích:** Chỉ với tiêu đề và mô tả, “đắt” có thể nói về chợ đêm, chỗ ở hay khu du lịch, nên không đủ căn cứ. Mốc 6:12 trỏ tới đoạn V011_S014 (6:05–6:21), trong đó người làm video nói về giá vé khu du lịch thác. Vì vậy khía cạnh ẩn được xác định là PRICE, target DESTINATION (giá vé điểm tham quan, mục 5.1 của Hướng dẫn gán nhãn). Người bình luận tự nêu ý kiến “đắt thật”, nên gán nhãn; câu “mình thấy hơi đắt” trong bản chép lời là ý kiến của người làm video và không bao giờ được dùng làm span. Mốc “6:12” được giữ nguyên trong comment_text.

# Phần VI. Tổ chức gán nhãn

## 6.1. Tổ chức gán nhãn

**Giai đoạn 1 — Đào tạo:** Tất cả người gán nhãn đọc cùng phiên bản hướng dẫn và thực hành trên một tập ví dụ chung gồm bình luận của cả sáu điểm đến.

**Giai đoạn 2 — Gán nhãn thử:** Mỗi người gán nhãn độc lập trên cùng tập thử (Phần VII).

**Giai đoạn 3 — So sánh:** Đối chiếu target, khía cạnh, cảm xúc, span, liên kết, comment_type và sarcasm; tính chỉ số đồng thuận.

**Giai đoạn 4 — Phân xử:** Thảo luận bất đồng dựa trên bằng chứng. Nếu không thống nhất, người thứ ba hoặc người phụ trách dữ liệu đưa ra quyết định.

**Giai đoạn 5 — Điều chỉnh:** Xem xét trường hợp bất đồng, khía cạnh khó phân biệt và nhãn có tần suất thấp; cập nhật taxonomy và hướng dẫn trước khi triển khai trên dữ liệu lớn.

**Giai đoạn 6 — Gán nhãn chính thức:** Khóa phiên bản hướng dẫn và triển khai gán nhãn hàng loạt. Ưu tiên kiểm tra các trường hợp phức tạp như mỉa mai, nhiều khía cạnh, khía cạnh ẩn và phương ngữ.

**Giai đoạn 7 — Kiểm tra chất lượng:** Rà soát ngẫu nhiên theo từng điểm đến và kiểm tra tự động trước khi nghiệm thu.

Không dùng nhãn của một người làm đáp án chuẩn mặc định mà không có quy trình đối chiếu. Trong gán nhãn chính thức, tập test được gán nhãn kép 100% và phân xử; với tập train và dev, 10% bình luận của mỗi điểm đến được gán nhãn kép để theo dõi độ đồng thuận liên tục.

Tập test được gán nhãn kép bởi cặp người gán nhãn thuộc hai miền khác nhau, đổi cặp mỗi tuần trong 3 tuần; mỗi lô chèn 5% bình luận có đáp án (mục 6.4). Bất đồng mà cặp không thống nhất được do một người thứ ba thuộc miền không có trong cặp phân xử; người phụ trách dữ liệu quyết định cuối cùng (quyết định của nhóm ngày 16/12/2026).

## 6.2. Quy tắc giải quyết bất đồng

1. Xác định loại bất đồng: target, khía cạnh, danh mục, cảm xúc, span, liên kết, comment_type hoặc sarcasm.
2. Đọc lại bình luận gốc cùng tiêu đề và mô tả video.
3. Đối chiếu với định nghĩa và ví dụ trong hướng dẫn.
4. Xem xét các cách diễn giải có thể dựa trên bằng chứng.
5. Chọn phương án phù hợp nhất với quy tắc đã thống nhất.
6. Ghi lại quyết định trong annotation_admin.csv.
7. Nếu phát hiện vấn đề lặp lại, sửa hướng dẫn, tăng phiên bản và rà soát những bản ghi chịu ảnh hưởng.

## 6.3. Gán nhãn theo vòng cho học chủ động

Để phục vụ mục tiêu 3, việc gán nhãn tập gold được tổ chức theo vòng thay vì một lượt duy nhất:

1. **Cố định tập kiểm thử trước:** tập test (khoảng 500 bình luận) và dev (khoảng 250 bình luận) của mỗi điểm đến được chọn ngẫu nhiên phân tầng theo video_type; tập test được gán nhãn kép 100% và phân xử đầy đủ **trước** khi bắt đầu các vòng học chủ động. Tập này không bao giờ được chọn lại hay sửa nhãn theo kết quả mô hình.
2. **Vòng 0 (tập khởi tạo):** chọn ngẫu nhiên phân tầng một lượng nhỏ bình luận từ phần train của mỗi điểm đến (gợi ý 200–300 bình luận mỗi điểm đến); selection_strategy = STRATIFIED.
3. **Các vòng tiếp theo:** mô hình chọn một lô bình luận từ kho chưa gán nhãn theo chiến lược đang thử nghiệm; người gán nhãn xử lý lô đó theo đúng hướng dẫn này. Kích thước lô cố định trong cả thí nghiệm.
4. Người gán nhãn **không được biết** bình luận được chọn theo chiến lược nào hay mô hình dự đoán gì, để tránh thiên lệch.
5. Ghi annotation_round, selection_strategy và annotation_seconds cho mọi bình luận để vẽ đường cong học theo số nhãn và theo thời gian gán nhãn.
6. Nếu dùng LLM gán nhãn trước để giảm công sức, người gán nhãn phải kiểm tra và sửa toàn bộ; ghi label_source = LLM_CORRECTED. Tập test và dev luôn có label_source = HUMAN.
7. Nhãn giả do mô hình sinh ra (học bán giám sát) **không bao giờ** được ghi vào absa_labels.jsonl; chúng được lưu ở tệp riêng của thí nghiệm.

Một phần lô của mỗi vòng (gợi ý 10%) được gán nhãn kép để theo dõi chất lượng: các bình luận được chọn vì “khó” với mô hình thường cũng khó với người, nên độ đồng thuận có thể giảm so với tập ngẫu nhiên và cần được báo cáo riêng.

## 6.4. Người gán nhãn: lựa chọn, đào tạo và sát hạch

- **Lựa chọn:** 6 người gán nhãn chính, mỗi miền hai người, là người bản ngữ tiếng Việt; **có người đến từ cả ba miền** để hiểu đúng phương ngữ và cách nói địa phương. Ưu tiên người có kiến thức ngôn ngữ học hoặc xử lý ngôn ngữ tự nhiên, và có trải nghiệm du lịch tại ít nhất một điểm đến của đề tài. Người phân xử là thành viên nhóm nghiên cứu nắm vững hướng dẫn.
- **Đào tạo:** đọc toàn bộ hướng dẫn; thực hành trên tập 50 bình luận đã có đáp án (gồm đủ các trường hợp đặc biệt của Chương 6 của Hướng dẫn gán nhãn), nhận phản hồi từng lỗi.
- **Sát hạch:** gán nhãn độc lập một tập sát hạch 100 bình luận có đáp án; đạt khi Kappa với đáp án cho target, category và polarity từ 0,70 trở lên và F1 span từ 0,70 trở lên. Chưa đạt thì đào tạo lại và sát hạch bằng tập khác.

F1 span trong sát hạch tính theo khớp chồng lấn; bài báo báo cáo cả khớp chính xác và khớp chồng lấn (quyết định ngày 16/12/2026). Sát hạch đợt đầu chấm trên bản gán nhãn thử, vốn làm theo phiên bản 1.3: câu nào chỉ đúng hoặc sai vì một quy tắc mới của phiên bản 1.4 thì chấm theo phiên bản 1.3 hoặc bỏ khỏi bảng sát hạch, và ghi lại trong biên bản.

- **Hiệu chỉnh định kỳ:** họp hiệu chỉnh hằng tuần để thảo luận các trường hợp phân xử; mỗi đợt gán nhãn chèn ngẫu nhiên 5% bình luận có đáp án để theo dõi độ chính xác của từng người.
- **Điều kiện làm việc:** mỗi phiên gán nhãn không quá 2 giờ; ghi nhận thời gian bằng annotation_seconds; thù lao và điều kiện làm việc được ghi trong tài liệu mô tả bộ dữ liệu.
- Thông tin về người gán nhãn (vùng miền, kinh nghiệm) được báo cáo ở dạng tổng hợp, không nêu danh tính.

## 6.5. Công cụ gán nhãn

Chọn **một** công cụ và dùng cố định trong toàn bộ đề tài (ví dụ Label Studio hoặc INCEpTION). Công cụ phải đáp ứng:

1. Gán span theo chỉ số ký tự trên chính comment_text đã chuẩn hóa NFC, không tự tách từ hay chuẩn hóa lại văn bản.
2. Tạo quan hệ (liên kết) giữa khía cạnh, ý kiến và bằng chứng; gán thuộc tính cho khía cạnh (category, target, sentiment) và cho bình luận (comment_type, sarcasm, context_used).
3. Hiển thị tiêu đề, mô tả video và, trong phần mở rộng, các đoạn bản chép lời theo mục 10.5.1, ở dạng chỉ đọc.
4. Hỗ trợ nhiều người gán nhãn độc lập trên cùng bình luận, ẩn nhãn của người khác cho đến khi hoàn thành.
5. Ghi thời gian gán nhãn và xuất dữ liệu đầy đủ để chuyển đổi.

Dữ liệu xuất từ công cụ được chuyển sang schema của Phần III bằng một script chuyển đổi cố định, rồi kiểm tra bằng validate_absa.py (mục 8.7). Không sửa tay tệp JSONL sau khi chuyển đổi; mọi chỉnh sửa thực hiện trong công cụ rồi xuất lại.

Với Label Studio, đề tài dùng script absa_labelstudio.py (phát hành kèm validate_absa.py) gồm ba lệnh:

| **Lệnh** | **Chức năng** |
|---|---|
| config | Tạo label_config.xml: giao diện gán nhãn khớp schema, gồm các vùng ASPECT, IMPLICIT_ASPECT (khía cạnh ẩn, đặt lên chính opinion span), OPINION, EVIDENCE; thuộc tính theo vùng (category, target, sentiment, cảm xúc của ý kiến); nhãn cấp bình luận |
| tasks | Tạo tasks.json từ bình luận đã thu thập và videos.jsonl; chuẩn hóa NFC trước khi gán nhãn |
| export | Chuyển tệp JSON xuất từ Label Studio thành absa_labels.jsonl, comments_meta.jsonl, annotation_admin.csv; đổi chỉ số ký tự UTF-16 của Label Studio sang chỉ số Python; cấp ID theo thứ tự xuất hiện; báo lỗi khi ý kiến chưa được nối với khía cạnh và bằng chứng. Tùy chọn --all-annotators xuất riêng từng người để tính đồng thuận; --ground-truth lấy bản đã phân xử |

Quy ước liên kết trong Label Studio: mỗi ý kiến (OPINION) được nối bằng quan hệ với khía cạnh của nó và với bằng chứng của nó; script tự tạo phần tử links cho mọi cặp khía cạnh – bằng chứng nối với cùng một ý kiến. Khía cạnh neutral hoặc undetermined không có ý kiến thì nối trực tiếp với bằng chứng.

## 6.6. Ghi nhận thời gian và chi phí gán nhãn

Thời gian gán nhãn là số liệu bắt buộc của bài báo dữ liệu (chi phí xây dựng bộ dữ liệu) và là đầu vào của mục tiêu 3 (đường cong hiệu quả theo thời gian gán nhãn, mục 9.6). Việc ghi nhận bắt đầu **ngay từ đợt gán nhãn thử** và áp dụng cho mọi đợt sau.

Nguồn số liệu: với Label Studio, trường lead_time (giây) của mỗi lượt gán nhãn được script absa_labelstudio.py chuyển thành cột annotation_seconds trong annotation_admin.csv. Nếu dùng công cụ khác, phải có cơ chế ghi thời gian tương đương cho từng lượt.

- **Thời gian hoạt động:** người gán nhãn không để mở bình luận khi nghỉ. Khi xử lý, lượt có thời gian vượt 15 phút hoặc vượt phân vị 99 được cắt về ngưỡng đó; báo cáo số lượt bị cắt.
- **Tách theo công đoạn:** gán nhãn lần đầu (status DONE), phân xử (status ADJUDICATED, ghi thời gian của người phân xử), xem lại bản ghi do LLM đánh dấu (mục 8.6). Thời gian đào tạo và sát hạch người gán nhãn ghi riêng theo giờ.
- **Ghi nhận theo nguồn nhãn:** tách HUMAN và LLM_CORRECTED (cột label_source) để so sánh chi phí gán nhãn từ đầu với chi phí sửa nhãn do LLM gán trước.

Các số liệu cần báo cáo:

| **Chỉ số** | **Cách tính** | **Dùng cho** |
|---|---|---|
| Giây trên bình luận, giây trên khía cạnh | Trung vị và khoảng tứ phân vị, theo điểm đến, comment_type, độ dài bình luận, số khía cạnh | Bài báo dữ liệu |
| Tổng số giờ công | Tổng theo công đoạn (gán lần đầu, phân xử, rà soát, đào tạo) | Bài báo dữ liệu; kế hoạch kinh phí |
| Tốc độ theo thời gian | Giây trên bình luận theo thứ tự lô gán nhãn của từng người | Hiệu ứng làm quen; phân tích chất lượng |
| Chi phí theo nguồn nhãn | So sánh HUMAN với LLM_CORRECTED trên cùng loại bình luận | Mục tiêu 3 |
| Chi phí theo vòng học chủ động | Tổng giây của mỗi vòng và giây trên bình luận được chọn | Mục tiêu 3 (mẫu khó thường tốn thời gian hơn) |

**Lưu ý:** Số liệu thời gian chỉ dùng ở dạng tổng hợp và ẩn danh người gán nhãn; không dùng để đánh giá năng lực cá nhân.

# Phần VII. Đo đồng thuận

## 7.1. Tập gán nhãn thử

Tập thử gồm **300–500 bình luận**, phân tầng để đại diện cho cả ba miền, sáu điểm đến và các loại video. Gợi ý: 50–80 bình luận mỗi điểm đến, lấy từ ít nhất ba loại video khác nhau ở mỗi điểm đến.

Tập thử cần có đủ các dạng:

- Bình luận tích cực, tiêu cực, trung tính, hỗn hợp và chưa xác định.
- Bình luận có nhiều khía cạnh và nhiều target.
- Bình luận về video và bình luận vừa về video vừa về điểm đến.
- Câu hỏi thông tin và câu hỏi có hàm ý đánh giá.
- Bình luận có phủ định, mỉa mai hoặc hàm ý.
- Bình luận trích dẫn ý kiến người khác.
- Bình luận ngắn, emoji, khía cạnh ẩn.
- Bình luận có phương ngữ ba miền, teencode, không dấu.
- Bình luận chỉ liệt kê địa điểm, bình luận so sánh điểm đến.

Mỗi người gán nhãn độc lập trên cùng tập thử. Không thảo luận nhãn của từng bình luận trước khi hoàn thành lượt gán nhãn độc lập.

Từ tập thử, đo riêng cho từng điểm đến tỷ lệ bình luận có khía cạnh (r) và số khía cạnh trung bình (m) để tính lại số bình luận cần gán nhãn theo mục 2.4.2.

## 7.2. Chỉ số đồng thuận

Đánh giá **riêng** từng thành phần, để biết thành phần nào gây bất đồng:

| **Thành phần** | **Chỉ số** | **Ghi chú** |
|---|---|---|
| Target | Cohen’s Kappa (2 người) hoặc Fleiss’ Kappa (3 người) | Tính trên các khía cạnh đã căn chỉnh |
| aspect_category | Cohen’s Kappa hoặc Fleiss’ Kappa | Báo cáo thêm ở mức nhóm cấp cao |
| Cực tính (sentiment) | Cohen’s Kappa hoặc Fleiss’ Kappa | Tính trên các khía cạnh đã căn chỉnh |
| comment_type, sarcasm | Cohen’s Kappa hoặc Fleiss’ Kappa | Tính trên cấp bình luận |
| Phát hiện khía cạnh, opinion span, evidence span | Precision, Recall, F1 (khớp chính xác và khớp chồng lấn) | Coi một người là tham chiếu, tính hai chiều rồi lấy trung bình |
| Bộ đầy đủ (khía cạnh, target, cực tính, ý kiến) | F1 khớp chính xác bộ | Tương tự IAA của ACOS và MEMD-ABSA |
| Cấu trúc dữ liệu | Tỷ lệ bản ghi qua kiểm tra tự động | Mục tiêu 100% |

Hai khía cạnh của hai người được coi là căn chỉnh khi có cùng aspect_category và aspect_text trùng hoặc chồng lấn (với khía cạnh ẩn: cùng aspect_category và opinion span chồng lấn). Không so sánh trực tiếp nhãn của hai khía cạnh không căn chỉnh được.

Báo cáo chỉ số đồng thuận theo từng miền để phát hiện khó khăn riêng của từng vùng (ví dụ phương ngữ). Nếu triển khai phần mở rộng bản chép lời, đo thêm đồng thuận trên tập có và không có bản chép lời theo mục 10.6.

## 7.3. Phân tích bất đồng

Tổng hợp bất đồng theo nhóm:

- OVERALL so với SCENERY; SCENERY so với ATTRACTION; ATTRACTION so với ACTIVITY và LOCAL_CULTURE.
- SERVICE_QUALITY so với LOCAL_CULTURE; ENVIRONMENT so với CLEANLINESS; ACCOMMODATION so với PRICE.
- DESTINATION so với SERVICE; ý kiến về video so với ý kiến về điểm đến.
- neutral so với undetermined; mixed so với nhiều khía cạnh riêng biệt.
- Câu hỏi so với ý kiến; nghĩa đen so với mỉa mai; ý kiến người viết so với ý kiến trích dẫn.
- Khía cạnh ẩn: có nên tạo hay để mảng rỗng.
- Hiểu sai phương ngữ hoặc teencode.
- Span đúng ngữ nghĩa nhưng sai chỉ số ký tự; liên kết sai giữa khía cạnh và bằng chứng.

Không chỉ thống kê số lượng bất đồng; cần xác định nguyên nhân và bổ sung quy tắc cụ thể nếu có vấn đề mang tính hệ thống.

## 7.4. Tiêu chí nghiệm thu

- Kappa cho target, aspect_category và sentiment đạt mục tiêu tham khảo khoảng 0,80; nếu dưới 0,60, bắt buộc sửa hướng dẫn và gán nhãn thử lại.
- Không còn lỗi schema nghiêm trọng; mọi span khớp chính xác với văn bản gốc; mọi liên kết tham chiếu ID tồn tại.
- Các nhãn ít phổ biến được kiểm tra riêng.
- Những trường hợp bất đồng phổ biến đã có quy tắc giải quyết.
- Không có mã nhãn ngoài taxonomy được phê duyệt.

Mốc 0,80 không phải ngưỡng bắt buộc cho mọi nhiệm vụ. Cần báo cáo chỉ số thực tế và xem xét ảnh hưởng của mất cân bằng nhãn.

## 7.5. Hiệu năng con người trên tập kiểm thử

Hiệu năng con người là mức tham chiếu để diễn giải kết quả mô hình: khoảng cách giữa mô hình tốt nhất và con người cho biết bộ dữ liệu còn bao nhiêu dư địa nghiên cứu. Đo theo quy trình sau:

1. Lấy ngẫu nhiên khoảng **100 bình luận mỗi điểm đến** (khoảng 600 bình luận) từ tập test, phân tầng theo video.
2. Một người gán nhãn **không tham gia** gán nhãn hoặc phân xử tập test, đã qua sát hạch theo mục 6.4, gán nhãn độc lập với cùng giao diện, cùng ngữ cảnh (tiêu đề, mô tả) và cùng phiên bản hướng dẫn.
3. So sánh nhãn của người này với nhãn gold đã phân xử bằng đúng các chỉ số ở mục 9.4 (F1 theo nhiệm vụ, F1 bộ đầy đủ, F1 span khớp chính xác và chồng lấn).
4. Báo cáo theo điểm đến và theo nhóm khó (khía cạnh ẩn, mỉa mai, phương ngữ, bình luận cần ngữ cảnh), kèm khoảng tin cậy bootstrap.
- Không dùng nhãn của người đã tham gia phân xử để tính hiệu năng con người, vì nhãn gold được tạo từ chính nhãn của họ và kết quả sẽ bị đánh giá cao hơn thực tế.
- **Tùy chọn cho mục tiêu 2:** cho người gán nhãn thứ ba gán thêm khoảng 50 bình luận mỗi điểm đến lấy từ tập chẩn đoán ngữ cảnh **không kèm** tiêu đề và mô tả; mức giảm so với khi có ngữ cảnh là bằng chứng về vai trò của ngữ cảnh đối với con người, đối chiếu với mức giảm của mô hình.
- Ghi lại thời gian gán nhãn của bước này theo mục 6.6.

# Phần VIII. Kiểm tra tự động và quản lý dữ liệu

## 8.1. Kiểm tra cấu trúc tệp nhãn chính

1. JSON hợp lệ, mỗi dòng một bản ghi.
2. Có đúng 9 trường, đúng thứ tự, không có trường ngoài danh sách.
3. Mỗi phần tử aspect_sentiment có đúng 5 thuộc tính; opinion_spans, evidence_spans, links có đúng 4 thuộc tính.
4. Các trường danh sách có kiểu mảng; mảng rỗng là [], không phải null.
5. start và end là số nguyên không âm, start < end, span nằm trong giới hạn văn bản.
6. text bằng chính xác comment_text[start:end]; aspect_text là chuỗi con của comment_text hoặc "".
7. ID trong links tồn tại; không có ID trùng lặp trong cùng một trường.
8. aspect_category, target, sentiment thuộc danh mục cho phép.
9. comment_text đã ở dạng Unicode NFC.

## 8.2. Kiểm tra liên kết giữa các tệp

- Mỗi comment_id của tệp nhãn chính có đúng một dòng trong comments_meta.jsonl; mỗi video_id có trong videos.jsonl.
- video_id trong comments_meta.jsonl khớp với tệp nhãn chính.
- dialect_markers thuộc danh mục cho phép; mọi từ trong dialect_terms xuất hiện trong comment_text; nhãn khớp với miền của các từ theo từ điển (mục 5.4 của Hướng dẫn gán nhãn); NONE khi và chỉ khi dialect_terms rỗng.
- Mỗi giá trị trong transcript_segment_ids tồn tại trong transcripts.jsonl và thuộc cùng video_id; video có has_transcript = false thì không có đoạn nào được dùng.
- destination, region, video_type, comment_type, sarcasm thuộc danh mục cho phép; region khớp với destination (HALONG, SAPA → NORTH; NHATRANG, DALAT → CENTRAL; PHUQUOC, CANTHO → SOUTH).

## 8.3. Kiểm tra nhất quán nhãn

| **Quy tắc** | **Mô tả** |
|---|---|
| VIDEO_QUALITY ⇔ VIDEO | aspect_category VIDEO_QUALITY khi và chỉ khi target là VIDEO |
| Cảm xúc tổng hợp và links | Theo bảng mục 4.5 |
| neutral | Không có opinion span liên kết; có ít nhất một evidence span |
| Khía cạnh ẩn | aspect_text = "" thì phải có ít nhất một link |
| comment_type = QUESTION | aspect_sentiment là [] |
| comment_type = VIDEO_OPINION | Có ít nhất một khía cạnh target VIDEO; mọi khía cạnh target khác đều neutral |
| comment_type = OPINION | Có ít nhất một khía cạnh target khác VIDEO với cảm xúc khác neutral |
| comment_type = INFORMATION | Mọi khía cạnh đều neutral |
| comment_type = OTHER | aspect_sentiment là [] |
| question_aspects | Khác [] chỉ khi comment_type = QUESTION |
| context_used và bản chép lời | context_used chứa TRANSCRIPT khi và chỉ khi transcript_segment_ids khác [] |
| Khía cạnh ẩn và ngữ cảnh | Có aspect_text = "" thì context_used phải khác [] |
| Vị trí aspect_text | Khía cạnh tường minh: aspect_text nằm trọn trong ít nhất một evidence span (mục 3.1 của Hướng dẫn gán nhãn) |
| context_used trong mục tiêu 1 | Chỉ chứa TITLE, DESCRIPTION; transcript_segment_ids là [] |
| Khía cạnh ẩn và cảm xúc | aspect_text = "" thì sentiment khác neutral và aspect_category khác VIDEO_QUALITY (mục 2.4 của Hướng dẫn gán nhãn) |

## 8.4. Kiểm tra ngữ nghĩa

- Mỗi nhãn cảm xúc có bằng chứng phù hợp.
- Không tạo khía cạnh từ việc chỉ nhắc tên địa điểm.
- mixed có bằng chứng của cả hai cực tính.
- neutral không bị dùng cho câu hỏi hay trường hợp mơ hồ.
- undetermined không bị dùng cho trường hợp hoàn toàn không có khía cạnh.
- Cảm xúc về video không bị gán cho điểm đến và ngược lại.
- Các link phản ánh đúng quan hệ giữa ý kiến, khía cạnh và bằng chứng.

Các lỗi ngữ nghĩa cần được rà soát thủ công hoặc bằng công cụ hỗ trợ; không thể phát hiện đầy đủ chỉ bằng kiểm tra JSON.

## 8.5. Quản lý phiên bản

Mỗi lần sửa hướng dẫn phải ghi nhận: mã phiên bản, ngày cập nhật, nội dung thay đổi, lý do, nhãn hoặc quy tắc chịu ảnh hưởng, người phê duyệt và quyết định có cần gán nhãn lại dữ liệu cũ hay không. Không trộn quy tắc của nhiều phiên bản trong cùng một đợt gán nhãn chính thức mà không có kế hoạch chuyển đổi rõ ràng.

| **Phiên bản** | **Ngày** | **Nội dung** | **Gán nhãn lại** |
|---|---|---|---|
| 1.0 | 10/2026 | Bản đầu tiên cho Nha Trang và Đà Lạt; schema 9 trường; 15 mã khía cạnh; 5 nhãn cảm xúc. | — |
| 1.1 | 11/2026 | Chỉnh sửa lược đồ nhãn, schema và quy trình kiểm soát chất lượng (xem phần Tóm tắt thay đổi). | Có, nếu đã có dữ liệu v1.0: chuyển đổi theo mục 4.2 |
| 1.2 | 11/2026 | Chốt 6 điểm đến theo mục tiêu đề tài; đính chính nguồn; bổ sung học chủ động, đánh giá LLM, phần mở rộng bản chép lời. | Không với nhãn cốt lõi; bổ sung context_used cho dữ liệu đã gán |
| 1.3 | 11/2026 | Bổ sung nội dung phục vụ công bố bộ dữ liệu: ghi nhận thời gian gán nhãn, hiệu năng con người, bộ mô hình cơ sở của benchmark, hồ sơ công bố (Phần XI). | Không |
| 1.4 | 22/12/2026 (khóa 24/12/2026) | Bổ sung quy tắc và ví dụ sau đợt gán nhãn thử; duyệt bốn trường hợp C1–C4; đổi tên mã và nhóm trùng với target. Chủ nhiệm dự án duyệt. | Không. Mã SERVICE của đợt gán nhãn thử được đổi tên tự động (mục 4.2) |

## 8.6. Rà soát chất lượng có hỗ trợ LLM

Sau khi phân xử, dùng LLM để **đánh dấu** các bản ghi có thể sai nhãn; con người quyết định có sửa hay không:

1. LLM (cấu hình như mục 9.5) dự đoán nhãn cho từng bình luận; đồng thời được yêu cầu kiểm tra nhãn hiện có và nêu lý do nếu cho là sai.
2. Bản ghi được đánh dấu khi dự đoán của LLM khác nhãn gold về target, category hoặc polarity, hoặc khi LLM nêu lý do cụ thể.
3. Người phân xử xem lại các bản ghi được đánh dấu, đối chiếu với hướng dẫn và chỉ sửa khi xác nhận có lỗi. LLM không bao giờ tự sửa nhãn.
4. Với tập test, chỉ được dùng bước này để đánh dấu; việc xem lại do hai người thực hiện độc lập. Lời nhắc và mô hình dùng ở bước này khác với các mô hình được đánh giá trên benchmark, để tránh thiên lệch có lợi cho mô hình đó.
5. Báo cáo số bản ghi được đánh dấu, tỷ lệ được xác nhận là lỗi và loại lỗi; nếu một loại lỗi lặp lại, cập nhật hướng dẫn.

## 8.7. Script kiểm tra tự động validate_absa.py

Script kiểm tra tự động hiện thực các mục 8.1–8.3 và phát hành kèm bộ dữ liệu. Script chỉ dùng thư viện chuẩn của Python:

- python validate_absa.py --labels absa_labels.jsonl --meta comments_meta.jsonl \
- --videos videos.jsonl [--transcripts transcripts.jsonl] [--stats] [--check-sampling] \
- [--suggest-dialect suggestions.jsonl] [--report report.json]

- Báo cáo từng lỗi kèm mã bình luận và số mục tương ứng trong hướng dẫn; trả mã thoát 1 nếu còn lỗi.
- Với tùy chọn --check-sampling: cảnh báo khi tập gold chưa đạt các ràng buộc của mục 2.4.5 (số kênh, tỷ lệ kênh, số bình luận mỗi video, số bình luận có dấu hiệu phương ngữ mỗi miền).
- Với tùy chọn --suggest-dialect: ghi gợi ý dialect_markers và dialect_terms theo từ điển phương ngữ để người gán nhãn xác nhận (mục 5.4 của Hướng dẫn gán nhãn).
- Với tùy chọn --stats, ngoài các chỉ số dưới đây còn in: phân bố phương ngữ theo điểm đến, bảng chéo miền điểm đến × phương ngữ, mức tập trung theo kênh, phân bố năm và tháng đăng, ma trận độ phân kỳ Jensen–Shannon của phân bố khía cạnh và ma trận tỷ lệ từ ngoài từ vựng giữa các điểm đến.
- Với tùy chọn --stats: in thống kê theo điểm đến gồm số bình luận, số khía cạnh, r, m (mục 2.4.2), tỷ lệ khía cạnh ẩn, tỷ lệ bình luận cần ngữ cảnh, phân bố category, nhóm cấp cao, target, cực tính, comment_type, danh sách mã có dưới 100 khía cạnh và điểm đến đã đạt 2.000 khía cạnh hay chưa.
- Chạy sau mỗi lần xuất dữ liệu từ công cụ gán nhãn và bắt buộc đạt 100% trước khi chia tập hoặc công bố.

# Phần IX. Chuẩn bị dữ liệu cho mô hình

## 9.1. Phạm vi mô hình

Mô hình nhận đầu vào và sinh đầu ra đúng như định nghĩa ở mục 1.4: đầu vào gồm comment_text, video_title và video_description; đầu ra gồm các bộ khía cạnh – cực tính – ý kiến – bằng chứng. Bộ dữ liệu hỗ trợ:

- **Nhiệm vụ trích xuất:** phát hiện khía cạnh, trích xuất opinion span và evidence span, tạo liên kết.
- **Nhiệm vụ phân loại:** dự đoán aspect_category và target, phân loại cảm xúc theo khía cạnh, xử lý nhiều ý kiến trên cùng khía cạnh.
- **Nhiệm vụ đầy đủ:** dự đoán đồng thời cả bộ, theo hướng ACOS/ASQP.

Mô hình có thể triển khai theo kiến trúc nhiều bước, đa nhiệm hoặc sinh chuỗi (ví dụ T5). Có thể so sánh hai cấu hình đầu vào: chỉ comment_text và comment_text kèm tiêu đề, mô tả video, để đo đóng góp của ngữ cảnh.

## 9.2. Chia tập dữ liệu

Chia thành tập huấn luyện, xác thực và kiểm thử theo tỷ lệ **70/10/20**, riêng cho từng điểm đến (khoảng 1.750 / 250 / 500 bình luận). Tập kiểm thử được đặt lớn hơn thông lệ vì mỗi điểm đến còn đóng vai trò miền đích trong thí nghiệm thích ứng miền (mục 2.4.3). Việc chia **bắt buộc theo video_id**: mọi bình luận của cùng một video chỉ nằm trong một tập, vì bình luận cùng video có chung ngữ cảnh và chủ đề, chia ngẫu nhiên theo bình luận sẽ gây rò rỉ và làm kết quả lạc quan.

- Phân tầng theo destination và video_type để mỗi tập có đủ sáu điểm đến và các loại video.
- Kiểm tra video gần trùng nội dung (cùng kênh đăng lại) và bình luận đăng lại; xếp chúng vào cùng một tập.
- Tập test và dev lấy ngẫu nhiên theo phân bố tự nhiên, không lọc bớt bình luận ít thông tin.
- **Tập chẩn đoán phương ngữ** (tách riêng, không dùng để huấn luyện): khoảng 150–200 bình luận cho mỗi nhóm NORTH, CENTRAL, SOUTH, lấy dư mẫu từ các video thuộc tập test những bình luận có dấu hiệu phương ngữ, gán nhãn kép đầy đủ. Dùng để đánh giá khái quát hóa theo vùng miền của ngôn ngữ khi các nhóm này quá nhỏ trong tập test tự nhiên.
- **Tập chẩn đoán ngữ cảnh** (tách riêng, không dùng để huấn luyện): khoảng 100–150 bình luận mỗi điểm đến, lấy dư mẫu từ các video thuộc tập test những bình luận có khả năng cần ngữ cảnh (bình luận ngắn, có từ chỉ định như “ở đây”, “quán này”, có mốc thời gian), gán nhãn kép đầy đủ. Tập này dùng để so sánh các cấu hình đầu vào có và không có ngữ cảnh khi tỷ lệ bình luận cần ngữ cảnh trong tập test tự nhiên thấp. Kết quả trên tập này được báo cáo riêng, không gộp vào kết quả tập test.
- Khóa tập kiểm thử sau khi chia; không sửa nhãn kiểm thử chỉ để tăng điểm mô hình.
- Khi báo cáo kết quả, tính khoảng tin cậy 95% bằng bootstrap trên tập kiểm thử của từng điểm đến.

## 9.3. Thực nghiệm

| **Thực nghiệm** | **Cách thực hiện** | **Mục đích** |
|---|---|---|
| ABSA cơ bản | Huấn luyện và kiểm thử trên dữ liệu ba miền theo cách chia ở mục 9.2 | Đánh giá hiệu quả tổng thể |
| Tổng quát hóa vùng miền | Train Bắc + Trung, test Nam; luân phiên ba cấu hình (mỗi miền làm tập test một lần) | Kiểm tra khả năng chuyển miền theo vùng |
| Chuyển loại video | Train trên VLOG và DESTINATION_REVIEW, test trên TRAVEL_GUIDE hoặc FOOD_REVIEW | Đánh giá khả năng thích nghi với loại video |
| Đóng góp ngữ cảnh | So sánh ba cấu hình đầu vào: chỉ comment_text; thêm tiêu đề, mô tả; thêm đoạn bản chép lời (Phần X). Báo cáo riêng trên nhóm bình luận có context_used khác [] | Đánh giá vai trò của ngữ cảnh video (mục tiêu 2) |
| Thích ứng miền với ít nhãn | Xem mục 9.6 | Mục tiêu 3 |
| Khái quát hóa theo phương ngữ | Huấn luyện trên dữ liệu thông thường, đánh giá riêng trên từng nhóm NORTH, CENTRAL, SOUTH của tập test và tập chẩn đoán phương ngữ; so sánh với nhóm NONE. Thêm thiết lập: loại bỏ bình luận có dấu hiệu một miền khỏi tập train rồi đánh giá trên nhóm đó | Đánh giá khái quát hóa theo vùng miền của ngôn ngữ (mục tiêu 1) |
| Phân tích dữ liệu | Bảng chéo miền điểm đến × phương ngữ người viết; độ phân kỳ Jensen–Shannon và tỷ lệ từ ngoài từ vựng giữa các điểm đến; đối chiếu với mức giảm hiệu quả khi chuyển miền | Chứng minh các miền dữ liệu thực sự khác nhau |
| So sánh dữ liệu | So sánh dữ liệu tự gán nhãn với dữ liệu dịch máy như M-ABSA-vi | Đánh giá ảnh hưởng của đặc trưng tiếng Việt tự nhiên |
| Phân tích lỗi | Đánh giá riêng câu hỏi, mỉa mai, khía cạnh ẩn, teencode, phương ngữ | Xác định điểm yếu của mô hình |

Vì mỗi miền chỉ có hai điểm đến, trong thí nghiệm chuyển miền theo vùng cần báo cáo thêm kết quả theo từng điểm đến của miền kiểm thử để tránh kết luận chỉ dựa trên một điểm đến.

## 9.4. Chỉ số đánh giá mô hình

- Precision, Recall, F1 cho trích xuất khía cạnh, opinion span và evidence span (khớp chính xác và khớp chồng lấn).
- F1 và Macro-F1 cho phân loại aspect_category, target và cực tính.
- Exact Match/F1 cho toàn bộ bộ (khía cạnh, target, cực tính, ý kiến), thay vì chỉ đánh giá riêng cực tính.
- F1 cho liên kết khía cạnh – ý kiến – bằng chứng.
- Kết quả theo từng nhãn, từng miền và từng loại video.
- Kết quả theo nhóm dialect_markers (NORTH, CENTRAL, SOUTH, MIXED, NONE) và trên tập chẩn đoán phương ngữ.
- Kết quả riêng trên các nhóm: bình luận cần ngữ cảnh (context_used khác []), khía cạnh ẩn, mỉa mai, bình luận có evidence span khác opinion span, bình luận có phương ngữ hoặc teencode; và trên tập chẩn đoán ngữ cảnh.

Không chỉ báo cáo accuracy tổng thể, vì dữ liệu có thể mất cân bằng giữa các nhãn (ví dụ MEMD-ABSA ghi nhận miền Hotel có tỷ lệ positive trên 95%).

## 9.5. Đánh giá bằng mô hình ngôn ngữ lớn

Bộ dữ liệu được dùng để đánh giá các LLM theo giao thức cố định, để kết quả tái lập được:

- **Cấu hình:** zero-shot và few-shot (k ví dụ cố định, lấy từ tập train, cùng một bộ ví dụ cho mọi mô hình). Có thể bổ sung tinh chỉnh tham số hiệu quả (ví dụ LoRA) với mô hình mở.
- **Lời nhắc:** gồm định nghĩa taxonomy, target, năm nhãn cảm xúc và yêu cầu trả về JSON đúng cấu trúc aspect_sentiment, opinion_spans, evidence_spans, links. Toàn bộ lời nhắc được công bố kèm bộ dữ liệu.
- **Giải mã:** nhiệt độ 0 (hoặc thấp nhất cho phép); ghi tên mô hình, phiên bản, ngày gọi API.
- **Hậu kiểm:** đầu ra được kiểm tra bằng cùng công cụ ở Phần VIII. Span không khớp comment_text được ghép lại bằng khớp chuỗi chính xác; nếu không tìm thấy, tính là dự đoán sai. Báo cáo tỷ lệ đầu ra hợp lệ về cấu trúc.
- **Chỉ số:** như mục 9.4, báo cáo theo từng miền và từng loại video, so sánh với mô hình học đa nhiệm của đề tài.
- **LLM như người gán nhãn:** tính độ đồng thuận (Kappa, F1 bộ đầy đủ) giữa LLM và nhãn gold, đặt cạnh độ đồng thuận giữa hai người gán nhãn, để đánh giá khả năng dùng LLM gán nhãn trước trong mục 6.3.
- Không dùng LLM để tạo hoặc sửa nhãn của tập test.

## 9.6. Học chủ động, học bán giám sát và thích ứng miền

Thiết lập thực nghiệm cho mục tiêu 3:

| **Thiết lập** | **Dữ liệu có nhãn** | **Dữ liệu không nhãn** | **Đánh giá** |
|---|---|---|---|
| Trong miền | Tập khởi tạo + các vòng chọn mẫu của cùng điểm đến | Kho của cùng điểm đến | Tập test của điểm đến đó |
| Thích ứng miền | Toàn bộ train của miền nguồn (các điểm đến khác) | Kho của điểm đến đích; có thể thêm một ngân sách nhỏ nhãn đích chọn bằng học chủ động | Tập test của điểm đến đích |
| Cặp nguồn – đích | Chuyển gần: Hạ Long → Nha Trang, Sa Pa → Đà Lạt; chuyển xa: Phú Quốc → Cần Thơ; bỏ lần lượt từng điểm đến |   |   |

- **Chiến lược so sánh:** chọn ngẫu nhiên (đường cơ sở), theo độ bất định, theo độ đa dạng, kết hợp; học bán giám sát bằng tự huấn luyện hoặc nhãn giả có ngưỡng tin cậy; và kết hợp học chủ động với bán giám sát.
- **Báo cáo:** đường cong F1 theo số bình luận có nhãn và theo thời gian gán nhãn (annotation_seconds); số nhãn cần để đạt 95% hiệu quả của mô hình huấn luyện trên toàn bộ tập gold.
- **Mô phỏng:** các thí nghiệm học chủ động có thể mô phỏng trên tập gold đã gán nhãn (che nhãn rồi mở dần). Vì tập train của một điểm đến chỉ khoảng 1.750 bình luận, kho mô phỏng quá nhỏ để thấy khác biệt giữa các chiến lược; do đó mô phỏng trên **tập train gộp của 6 điểm đến** (khoảng 10.500 bình luận) cho thiết lập trong miền, và trên tập train gộp của các miền nguồn cho thiết lập thích ứng miền. Ghi rõ thí nghiệm nào là mô phỏng.
- **Vòng gán nhãn thật:** chạy ít nhất 3 vòng học chủ động thật trên kho chưa gán nhãn của 1–2 điểm đến đích (gợi ý Cần Thơ cho chuyển xa và Đà Lạt cho chuyển gần), mỗi vòng một lô cố định; so sánh với chọn ngẫu nhiên cùng ngân sách để xác nhận kết quả mô phỏng.
- Mọi thiết lập dùng cùng tập test cố định ở mục 6.3; lặp lại với nhiều hạt ngẫu nhiên và báo cáo trung bình, độ lệch chuẩn.

## 9.7. Phân tích lỗi mô hình

- Nhầm SCENERY với OVERALL, ATTRACTION với ACTIVITY.
- Gán cảm xúc về video cho điểm đến hoặc ngược lại.
- Không phát hiện ý kiến thứ hai trong khía cạnh mixed.
- Gán negative hoặc neutral cho câu hỏi.
- Bỏ sót phủ định, hiểu sai mỉa mai, phương ngữ hoặc teencode.
- Trích xuất span không chính xác; liên kết ý kiến với sai khía cạnh.

Kết quả phân tích lỗi có thể giúp cải thiện taxonomy hoặc hướng dẫn trong phiên bản sau.

## 9.8. Bộ mô hình cơ sở và giao thức báo cáo benchmark

Một benchmark chỉ có một mô hình cơ sở thường không đủ để công bố. Bộ dữ liệu được đánh giá với các nhóm mô hình sau, trên cùng cách chia và cùng tập test:

| **Nhóm** | **Mô hình gợi ý** | **Cách dùng** | **Vai trò** |
|---|---|---|---|
| Cơ sở đơn giản | Nhãn đa số; TF-IDF kết hợp hồi quy logistic hoặc SVM; CRF cho span | Phân loại category, target, cực tính; gán nhãn chuỗi cho span | Giới hạn dưới |
| Encoder tiếng Việt | PhoBERT (base, large), ViSoBERT | Gán nhãn chuỗi và phân loại; dạng nhiều bước (pipeline) và dạng kết hợp | Baseline chính |
| Encoder đa ngôn ngữ | XLM-R (base, large), mBERT | Như trên | So sánh mô hình riêng tiếng Việt với mô hình đa ngôn ngữ |
| Sinh chuỗi | BARTpho, ViT5 (hoặc mT5) | Sinh trực tiếp bộ đầy đủ dưới dạng chuỗi, theo hướng các mô hình sinh của ACOS/ASQP | Nhiệm vụ đầy đủ |
| LLM | Ít nhất một mô hình đóng và hai mô hình mở có kích thước khác nhau | Zero-shot, few-shot; tinh chỉnh LoRA với mô hình mở (mục 9.5) | So sánh với LLM |
| Mô hình của đề tài | Mô hình học đa nhiệm có xét ngữ cảnh (mục tiêu 2) | Hai cấu hình đầu vào có và không có ngữ cảnh | Đóng góp phương pháp |

Giao thức báo cáo:

- **Siêu tham số** chỉ chọn trên tập dev; công bố không gian tìm kiếm và giá trị được chọn cho từng mô hình.
- **Hạt ngẫu nhiên:** chạy 5 hạt (tối thiểu 3) cho mỗi mô hình tinh chỉnh; báo cáo trung bình ± độ lệch chuẩn và khoảng tin cậy 95% bằng bootstrap.
- **Kiểm định ý nghĩa:** so sánh mô hình của đề tài với baseline mạnh nhất bằng paired bootstrap hoặc approximate randomization; hiệu chỉnh Holm khi so sánh nhiều cặp.
- **Ngữ cảnh:** mọi baseline có thể nhận ngữ cảnh đều được chạy hai cấu hình đầu vào, để đóng góp của ngữ cảnh không bị lẫn với đóng góp của kiến trúc.
- **Tài nguyên:** ghi số tham số, loại GPU, thời gian huấn luyện; với LLM ghi chi phí API và số lượt gọi.
- **Nhiễm dữ liệu (data contamination) với LLM:** ưu tiên dữ liệu đăng sau mốc cắt kiến thức của mô hình khi có thể; báo cáo published_year và so sánh hiệu năng của LLM trên bình luận đăng trước và sau mốc cắt.
- **Công bố:** mã nguồn, tệp cấu hình, dự đoán của từng mô hình trên tập test (để người khác tính lại chỉ số) và checkpoint nếu giấy phép mô hình cho phép.
- Bảng kết quả chính đặt nhãn đa số ở dòng đầu và hiệu năng con người (mục 7.5) ở dòng cuối.

# Phần X. Mở rộng ngữ cảnh từ nội dung video

## 10.1. Mục đích và phạm vi

Bình luận thường nhắc đến những gì người làm video nói hoặc cho xem (“quán ở phút 5:30”, “đúng như bạn nói”). Tiêu đề và mô tả không chứa các thông tin đó. Phần mở rộng này bổ sung **bản chép lời video** làm ngữ cảnh, phục vụ mục tiêu 2: đo đóng góp của nội dung video và phát triển bước chọn ngữ cảnh cho mô hình học đa nhiệm.

- Phần này là **tùy chọn** và chỉ áp dụng cho các video đủ điều kiện ở mục 10.2.
- Đầu ra của bài toán **không thay đổi**: mọi khía cạnh, ý kiến và bằng chứng vẫn lấy từ comment_text.
- Benchmark chính vẫn dùng đầu vào là bình luận kèm tiêu đề và mô tả video, vì phần này tái lập và công bố được. Bản chép lời là một cấu hình đầu vào bổ sung.
- Hình ảnh trong video (khung hình) không được dùng trong phiên bản này vì chi phí lớn, vướng cùng điều kiện pháp lý, và ít bổ sung cho ABSA văn bản.

## 10.2. Điều kiện pháp lý và đạo đức

YouTube Data API chỉ cho phép tải phụ đề của video khi người dùng có quyền chỉnh sửa video đó. Điều khoản sử dụng của YouTube không cho phép tải nội dung trừ khi được dịch vụ cho phép rõ ràng hoặc có sự cho phép trước bằng văn bản. Vì vậy bản chép lời chỉ được tạo cho video thỏa mãn **một** trong hai điều kiện:

| **transcript_basis** | **Điều kiện** | **Lưu trữ** |
|---|---|---|
| CREATOR_PERMISSION | Có sự đồng ý bằng văn bản (email, tin nhắn lưu lại được) của chủ kênh cho mục đích nghiên cứu; hoặc chủ kênh tự cung cấp tệp phụ đề | Lưu bằng chứng đồng ý trong hồ sơ nội bộ |
| CREATIVE_COMMONS | Video được chủ kênh đặt giấy phép Creative Commons trên YouTube (kiểm tra qua thông tin giấy phép của video trong API), và đơn vị đào tạo xác nhận cách sử dụng phù hợp | Ghi ngày kiểm tra giấy phép |

- Video không thỏa điều kiện có has_transcript = false; bình luận của chúng vẫn được gán nhãn bình thường với tiêu đề và mô tả.
- **Không phát hành văn bản bản chép lời.** Chỉ phát hành video_id, segment_id, mốc thời gian, nguồn và tên phiên bản mô hình nhận dạng giọng nói, cùng script để người dùng có quyền hợp lệ tự tạo lại.
- Xóa bản chép lời và dữ liệu liên quan nếu chủ kênh rút lại sự đồng ý hoặc video bị gỡ.
- Che thông tin cá nhân của người xuất hiện trong video (số điện thoại, địa chỉ nhà riêng) nếu có trong bản chép lời.
- Trước khi triển khai, xin ý kiến bộ phận pháp chế hoặc hội đồng đạo đức nghiên cứu của đơn vị đào tạo.

## 10.3. Tạo bản chép lời

1. **Nguồn ưu tiên:** phụ đề do chủ kênh cung cấp (source = CREATOR_CAPTION). Nếu không có, dùng nhận dạng giọng nói tự động (source = ASR) với một mô hình tiếng Việt cố định trong suốt đề tài, ví dụ PhoWhisper (được huấn luyện trên dữ liệu nhiều giọng vùng miền). Ghi tên và phiên bản mô hình.
Chia đoạn: cắt theo khoảng lặng hoặc dấu câu, mỗi đoạn khoảng 10–30 giây; segment_id có dạng <video_id>_S<số thứ tự ba chữ số>.

2. **Chuẩn hóa:** đưa về Unicode NFC; **không** sửa lỗi nhận dạng, không thêm dấu câu bằng tay.
3. **Đo chất lượng:** chép tay một mẫu nhỏ (gợi ý 10 phút mỗi điểm đến, trải đều các giọng vùng miền) để tính tỷ lệ lỗi từ (WER) và báo cáo theo miền.
4. Bỏ các đoạn chỉ có nhạc nền hoặc tiếng ồn.

## 10.4. Tệp transcripts.jsonl

| **Trường** | **Kiểu** | **Mô tả** |
|---|---|---|
| video_id | chuỗi | Mã video, tồn tại trong videos.jsonl với has_transcript = true |
| segment_id | chuỗi | Mã đoạn, duy nhất trong toàn bộ tệp, ví dụ V011_S014 |
| start_sec, end_sec | số thực | Mốc bắt đầu và kết thúc của đoạn, tính bằng giây |
| text | chuỗi | Văn bản của đoạn (chỉ dùng nội bộ, không phát hành) |
| source | chuỗi | CREATOR_CAPTION hoặc ASR |
| asr_model | chuỗi | Tên và phiên bản mô hình nhận dạng; "" nếu source = CREATOR_CAPTION |

## 10.5. Quy tắc sử dụng khi gán nhãn

### 10.5.1. Đoạn nào được hiển thị

Người gán nhãn **không xem video**. Công cụ gán nhãn hiển thị các đoạn bản chép lời theo quy tắc cố định, giống nhau với mọi người gán nhãn:

1. Nếu bình luận có mốc thời gian (dạng “6:12”, “1:05:30”), hiển thị đoạn chứa mốc đó và một đoạn liền trước, một đoạn liền sau.
2. Nếu không có mốc thời gian, hiển thị k đoạn có độ tương đồng cao nhất với bình luận theo một phương pháp truy hồi cố định (ví dụ BM25), với k cố định cho toàn đề tài (gợi ý k = 3).

Người gán nhãn ghi thêm trong tệp quản trị đoạn nào thực sự liên quan (cột segment_relevant). Thông tin này là nhãn chuẩn để đánh giá và huấn luyện bước chọn ngữ cảnh của mô hình.

### 10.5.2. Được dùng bản chép lời để làm gì

- Xác định **đối tượng** mà bình luận nói đến: điểm đến, cơ sở dịch vụ hay video (target), và danh mục khía cạnh.
- Xác định **khía cạnh ẩn** khi thỏa mục 2.4 của Hướng dẫn gán nhãn: đối tượng được xác định duy nhất từ đoạn hiển thị.
- Phân biệt bình luận hỏi lại thông tin đã có trong video với câu hỏi mới (không ảnh hưởng nhãn cảm xúc).

### 10.5.3. Không được dùng bản chép lời để làm gì

- **Không suy ra cảm xúc của người bình luận từ ý kiến của người làm video.** Lời nhận xét trong bản chép lời là ý kiến của người khác, xử lý như mục 6.4 của Hướng dẫn gán nhãn (Phương án A).
- Không lấy opinion span, evidence span hoặc aspect_text từ bản chép lời. Mốc thời gian trong bình luận được giữ nguyên trong comment_text nhưng không dùng làm aspect_text.
- Không dựa vào đoạn có lỗi nhận dạng làm sai nghĩa; nếu đoạn hiển thị không đọc hiểu được, coi như không có ngữ cảnh.

| **Bình luận và đoạn hiển thị** | **Xử lý** |
|---|---|
| “Đúng như bạn nói, vé ở đó đắt thật.” — đoạn: người làm video chê giá vé khu du lịch thác | aspect_text "vé ở đó", PRICE, DESTINATION, negative; opinion "đắt thật"; context_used ["TRANSCRIPT"] nếu cần đoạn để biết “ở đó” là điểm tham quan |
| “Đồng ý!” — đoạn: người làm video khen chợ đêm | Các mảng rỗng; người bình luận không tự nêu ý kiến về đối tượng nào |
| “6:12 công nhận đắt thật, lần sau chắc không vào.” — đoạn chứa mốc 6:12 nói về giá vé khu du lịch thác | Khía cạnh ẩn PRICE, DESTINATION, negative (Ví dụ 11) |
| “Quay đoạn 3:40 đẹp ghê.” — đoạn: flycam đồi chè | Không xác định được “đẹp” nói về cảnh hay cách quay → các mảng rỗng (mục 4.19 của Hướng dẫn gán nhãn) |

### 10.5.4. Ghi nhận

Khi bản chép lời là cần thiết để ra nhãn, ghi "TRANSCRIPT" vào context_used và mã các đoạn đã dùng vào transcript_segment_ids trong comments_meta.jsonl. Nếu bản chép lời không thay đổi nhãn, không ghi.

## 10.6. Kiểm soát chất lượng

- Chọn một tập con (gợi ý 300 bình luận từ các video có bản chép lời, trải đều sáu điểm đến). Mỗi bình luận được gán nhãn hai lần trong hai điều kiện: **A** chỉ có tiêu đề và mô tả; **B** có thêm đoạn bản chép lời. Hai điều kiện do những người khác nhau thực hiện hoặc cách nhau đủ lâu để không nhớ nhãn.
- Báo cáo: tỷ lệ bình luận có nhãn thay đổi giữa A và B; số khía cạnh ẩn được bổ sung; độ đồng thuận giữa người gán nhãn trong từng điều kiện.
- Nhãn chính thức của các video có bản chép lời là nhãn điều kiện B; nhãn điều kiện A được lưu ở tệp riêng để làm thí nghiệm so sánh.
- Báo cáo WER của bản chép lời (mục 10.3) cạnh kết quả mô hình để phân tích ảnh hưởng của lỗi nhận dạng.

## 10.7. Thực nghiệm cho mục tiêu 2

| **Cấu hình đầu vào** | **Nội dung** | **Câu hỏi nghiên cứu** |
|---|---|---|
| C0 | Chỉ comment_text | Mức cơ sở |
| C1 | comment_text + tiêu đề + mô tả | Ngữ cảnh siêu dữ liệu giúp được bao nhiêu? |
| C2 | C1 + đoạn bản chép lời chọn theo mốc thời gian hoặc truy hồi | Nội dung video giúp thêm được bao nhiêu, nhất là với khía cạnh ẩn? |
| C3 | C1 + đoạn do mô hình tự chọn (học cùng nhiệm vụ ABSA) | Học chọn ngữ cảnh có tốt hơn quy tắc cố định không? |

So sánh trên cùng tập test gồm các video có bản chép lời, báo cáo riêng nhóm bình luận có context_used khác [] và nhóm có mốc thời gian. Với LLM, so sánh thêm việc đưa toàn bộ bản chép lời (nếu vừa độ dài ngữ cảnh) với việc chỉ đưa các đoạn được chọn.

# Phần XI. Chuẩn bị công bố

Phần này quy định các hồ sơ đi kèm bộ dữ liệu khi công bố. Các tạp chí và hội nghị về tài nguyên ngôn ngữ ngày càng yêu cầu, hoặc người phản biện mặc định mong đợi, các hồ sơ này.

## 11.1. Hồ sơ bộ dữ liệu (datasheet)

Hồ sơ được viết theo khung Datasheets for Datasets (Gebru và cộng sự), gồm bảy nhóm câu hỏi. Nội dung tương ứng của bộ dữ liệu này:

| **Nhóm** | **Nội dung cần điền** | **Nguồn trong hướng dẫn** |
|---|---|---|
| Động cơ | Mục đích xây dựng; khoảng trống so với các bộ dữ liệu đã có; đơn vị và nguồn kinh phí | Mục 1.2, 1.6 |
| Thành phần | Đơn vị dữ liệu (bình luận); số bình luận, khía cạnh, video, kênh theo điểm đến; các tệp và trường; nhãn; thông tin bị che; dữ liệu có thể gây khó chịu | Phần II, III; mục 2.4 |
| Quy trình thu thập | Cách chọn video, khoảng thời gian, YouTube Data API, ràng buộc lấy mẫu, tỷ lệ bị loại khi làm sạch | Mục 2.2–2.4 |
| Tiền xử lý và gán nhãn | Chuẩn hóa NFC, che thông tin cá nhân, quy trình gán nhãn và phân xử, IAA, hiệu năng con người, thời gian gán nhãn | Phần VI, XIV; mục 6.6, 7.5 |
| Mục đích sử dụng | Các nhiệm vụ được hỗ trợ; cách sử dụng không nên có: đánh giá, xếp hạng cá nhân người bình luận; suy đoán quê quán người dùng từ dấu hiệu phương ngữ | Mục 9.1 và mục 1.3 của Hướng dẫn gán nhãn |
| Phân phối | Hình thức phát hành (mã định danh, nhãn, script tải lại), giấy phép, nơi lưu trữ, DOI | Mục 2.6, 11.3 |
| Bảo trì | Người chịu trách nhiệm, cách báo lỗi, chính sách phiên bản, yêu cầu gỡ bình luận | Mục 8.5, 11.3, 11.4 |

## 11.2. Mô tả ngôn ngữ của dữ liệu (data statement)

Bổ sung cho datasheet theo khung Data Statements (Bender và Friedman), tập trung vào đặc điểm ngôn ngữ:

- **Lý do chọn dữ liệu:** bình luận YouTube về sáu điểm đến thuộc ba miền, chọn để kiểm tra khái quát hóa theo địa điểm và vùng miền ngôn ngữ.
- **Biến thể ngôn ngữ:** tiếng Việt (vi-VN), văn bản trực tuyến không trang trọng; có từ ngữ phương ngữ ba miền, teencode, viết không dấu, xen tiếng Anh. Báo cáo tỷ lệ dialect_markers.
- **Người viết:** người dùng YouTube bình luận công khai. Đề tài không thu thập thông tin nhân khẩu; dialect_markers chỉ là dấu hiệu ngôn ngữ trong văn bản, không phải thông tin về quê quán của người viết.
- **Người gán nhãn:** số người, miền xuất thân, trình độ, quá trình đào tạo và sát hạch, hình thức trả công.
- **Tình huống giao tiếp:** bình luận công khai, không đồng bộ, phản hồi một video cụ thể; có thể trả lời bình luận khác; thời gian đăng theo published_year.
- **Đặc điểm văn bản:** phân bố độ dài, tỷ lệ emoji, câu hỏi, mỉa mai; phân bố loại video.

## 11.3. Giấy phép, lưu trữ và quản lý phiên bản

- **Giấy phép:** nhãn và metadata do đề tài tạo theo CC BY 4.0 hoặc CC BY-NC 4.0 (chốt theo ý kiến pháp chế); mã nguồn theo MIT hoặc Apache-2.0. Văn bản bình luận không thuộc phạm vi giấy phép của đề tài và không được phát hành công khai (mục 2.6).
- **Lưu trữ:** mã nguồn và script trên một kho mã công khai; nhãn, tệp chia tập và thẻ bộ dữ liệu (dataset card) trên một nền tảng chia sẻ dữ liệu (ví dụ Hugging Face); mỗi phiên bản phát hành được lưu bản cố định có DOI (ví dụ Zenodo).
- **Phiên bản dữ liệu:** đánh số dạng MAJOR.MINOR.PATCH, tách khỏi phiên bản hướng dẫn nhưng ghi rõ guideline_version tương ứng. Tập test không thay đổi giữa các phiên bản MINOR và PATCH; thay đổi tập test phải tăng MAJOR.
- **Toàn vẹn:** mỗi tệp phát hành kèm mã băm SHA-256; nhật ký thay đổi (changelog) ghi số bản ghi thêm, sửa, gỡ.
- **Trích dẫn:** kèm tệp CITATION.cff và thông tin trích dẫn bài báo dữ liệu.

## 11.4. Đạo đức và sử dụng có trách nhiệm

- Tuân thủ mục 2.5 về quyền riêng tư; không phát hành thông tin nhận diện người bình luận; không tìm cách tái định danh.
- Người gán nhãn được thông báo về nội dung có thể gây khó chịu, tự nguyện tham gia và được trả công; ghi hình thức trả công trong data statement.
- Có kênh tiếp nhận yêu cầu gỡ bình luận; bình luận bị yêu cầu gỡ được loại khỏi phiên bản phát hành kế tiếp và ghi trong changelog.
- Nêu rõ giới hạn đại diện của dữ liệu (mục 1.7): sáu điểm đến, người dùng YouTube, giai đoạn thu thập; không khái quát kết quả cho toàn bộ du khách.

## 11.5. Số liệu cần chuẩn bị cho bài báo dữ liệu

Các bảng và hình dưới đây nên được tạo tự động từ dữ liệu (ví dụ bằng validate_absa.py --stats và các script thực nghiệm) để cập nhật được khi bộ dữ liệu thay đổi:

1. Bảng so sánh với các bộ dữ liệu ABSA đã có theo các tiêu chí: ngôn ngữ, nguồn, ngữ cảnh, span ý kiến và bằng chứng, khía cạnh ẩn, số miền, IAA, hình thức công bố.
2. Thống kê tổng quan: số video, kênh, bình luận, khía cạnh, ý kiến theo điểm đến và theo tập train/dev/test.
3. Phân bố aspect_category, target, cực tính, comment_type, sarcasm, dialect_markers theo điểm đến.
4. IAA theo từng trường (mục 7.2) trước và sau hiệu chỉnh hướng dẫn; các loại bất đồng chính (mục 7.3).
5. Hiệu năng con người (mục 7.5) và thời gian, chi phí gán nhãn (mục 6.6).
6. Độ khác biệt giữa các điểm đến: Jensen–Shannon, tỷ lệ từ ngoài từ vựng, bảng chéo điểm đến × phương ngữ.
7. Kết quả benchmark theo mục 9.8: trong miền, chuyển miền theo vùng, có và không có ngữ cảnh; kết quả trên các tập chẩn đoán.
8. Phân tích lỗi (mục 9.7) kèm ví dụ minh họa đã ẩn danh.

# Phần XII. Kiểm tra trước khi phát hành

## 12.1. Danh sách kiểm tra cho toàn bộ dữ liệu

- Hướng dẫn và taxonomy đã khóa phiên bản.
- Đã gán nhãn thử 300–500 bình luận phân tầng theo miền và loại video; đã tính lại quy mô theo r và m.
- Mỗi điểm đến có tối thiểu 2.000 khía cạnh trong tập gold; tập test khoảng 500 bình luận, gán nhãn kép 100%.
- Đã đo đồng thuận riêng cho target, aspect_category, sentiment, span và bộ đầy đủ.
- Đã phân tích nguyên nhân bất đồng và có quy trình phân xử.
- Đã kiểm tra tự động schema, span và liên kết giữa các tệp.
- Đã kiểm tra các nhãn ít phổ biến và phân bố nhãn theo từng miền.
- Đã kiểm tra trùng lặp và rò rỉ dữ liệu; đã chia tập theo video_id; tập test cố định trước các vòng học chủ động.
- Đã công bố lời nhắc và cấu hình đánh giá LLM.
- Người gán nhãn đã qua sát hạch; có người từ cả ba miền; công cụ gán nhãn cố định.
- Đã chạy rà soát có hỗ trợ LLM và báo cáo kết quả.
- Đã có tập chẩn đoán ngữ cảnh và tập chẩn đoán phương ngữ.
- Đã chạy --check-sampling; các ràng buộc về phương ngữ, kênh, video và thời gian đạt hoặc được báo cáo trung thực nếu không đạt.
- Đã báo cáo độ phân kỳ Jensen–Shannon, tỷ lệ từ ngoài từ vựng và bảng chéo miền điểm đến × phương ngữ.
- Đã xin ý kiến pháp chế; đã chuẩn bị gói phát hành theo mục 2.6 (mã định danh, nhãn, mã băm, script tải lại, validate_absa.py).
- Đã ghi thời gian gán nhãn từ đợt gán nhãn thử, tách theo công đoạn và nguồn nhãn (mục 6.6).
- Đã đo hiệu năng con người trên khoảng 600 bình luận của tập test (mục 7.5).
- Đã chạy đủ các nhóm mô hình cơ sở với nhiều hạt ngẫu nhiên, có kiểm định ý nghĩa và kiểm tra nhiễm dữ liệu với LLM (mục 9.8).
- Đã hoàn thành datasheet, data statement, giấy phép, DOI, CITATION.cff và changelog (Phần XI).
- Đã lưu thống kê làm sạch và tài liệu về các quyết định gán nhãn quan trọng.

Mọi người gán nhãn dùng cùng một phiên bản hướng dẫn trong mỗi đợt gán nhãn chính thức. Trường hợp chưa được quy định phải được ghi nhận, phân xử và cập nhật vào hướng dẫn khi cần.

# Phụ lục A. Đối chiếu số mục

Cột bên trái là số mục trong bản hướng dẫn 1.4 gộp. HD là Hướng dẫn gán nhãn, KT là tài liệu kỹ thuật này.

<!-- w 1.8 9.6 4.2 -->
| Mục cũ | Tên mục cũ | Vị trí mới |
|---|---|---|
| 1.1 | Giới thiệu | KT 1.1 |
| 1.2 | Mục đích | KT 1.2 |
| 1.3 | Phạm vi dữ liệu | KT 1.3 |
| 1.4 | Định nghĩa bài toán: đầu vào và đầu ra | KT 1.4 |
| 1.5 | Nhiệm vụ gán nhãn | HD 1.3 |
| 1.6 | Nguyên tắc chung | KT 1.5 |
| 1.7 | Đáp ứng các mục tiêu của đề tài | KT 1.6 |
| 1.8 | Giới hạn và rủi ro của thiết kế | KT 1.7 |
| 2.1 | Lựa chọn điểm đến | KT 2.1 |
| 2.2 | Tiêu chí lựa chọn video | KT 2.2 |
| 2.3 | Quy trình thu thập | KT 2.3 |
| 2.4 | Quy mô dự kiến | KT 2.4 |
| 2.5 | Tuân thủ và quyền riêng tư | KT 2.5 |
| 2.6 | Chính sách phát hành dữ liệu | KT 2.6 |
| 3.1 | Các tệp dữ liệu | KT 3.1 |
| 3.2 | Tệp nhãn chính — cấu trúc | KT 3.2 |
| 3.3 | Định nghĩa trường dữ liệu của tệp nhãn chính | KT 3.3 |
| 3.4 | Tệp videos.jsonl | KT 3.4 |
| 3.5 | Tệp comments_meta.jsonl | KT 3.5 |
| 3.6 | Tệp quản trị annotation_admin.csv | KT 3.6 |
| 3.7 | Quy ước về ID và mã nhãn | KT 3.7 |
| 4.1 | Định nghĩa | HD 5.1 |
| 4.2 | Quy tắc xác định target | HD 5.1 |
| 4.3 | Ràng buộc giữa target và aspect_category | HD 5.1 |
| 4.4 | Phân biệt ý kiến về điểm đến và ý kiến về video | HD 4.19 |
| 5.1 | Định nghĩa đơn vị khía cạnh | HD 1.2 |
| 5.2 | Quy tắc bắt buộc đối với aspect_text | HD 3.1 |
| 5.3 | Khía cạnh ẩn | HD 2.4 |
| 5.4 | Quy tắc xác định khía cạnh | HD 2.1 |
| 5.5 | Taxonomy hai cấp | KT 4.1 |
| 5.5.2 | Định nghĩa mã chi tiết | HD 4.2–4.19 |
| 5.6 | Phân biệt các nhãn dễ nhầm lẫn | HD 4.1 |
| 5.6.1 | OVERALL và SCENERY | HD 4.3 |
| 5.6.2 | SCENERY và ATTRACTION | HD 4.3 |
| 5.6.3 | ATTRACTION, ACTIVITY và LOCAL_CULTURE | HD 4.6 |
| 5.6.4 | SERVICE_QUALITY và LOCAL_CULTURE | HD 4.13 |
| 5.6.5 | ENVIRONMENT và CLEANLINESS | HD 4.5 |
| 5.6.6 | ACCOMMODATION và PRICE | HD 4.9 |
| 5.6.7 | LOCATION và TRANSPORT | HD 4.8 |
| 5.6.8 | VIDEO_QUALITY và các khía cạnh điểm đến | HD 4.19 |
| 5.6.9 | SCENERY và ACCOMMODATION | HD 4.3 |
| 5.6.10 | Tiện nghi ngoài cơ sở lưu trú | HD 4.11 |
| 5.6.11 | SAFETY và ENVIRONMENT | HD 4.5 |
| 5.6.12 | PRICE và SERVICE_QUALITY khi bị nói thách | HD 4.14 |
| 5.6.13 | Thứ tự chọn danh mục khi phân vân | HD 4.1 |
| 5.7 | Ánh xạ từ phiên bản 1.0 | KT 4.2 |
| 6.1 | Danh mục cảm xúc | HD 5.2 |
| 6.2 | Positive — Tích cực | HD 5.2 |
| 6.3 | Negative — Tiêu cực | HD 5.2 |
| 6.4 | Neutral — Trung tính | HD 5.2 |
| 6.5 | Mixed — Hỗn hợp | HD 5.2 |
| 6.6 | Undetermined — Chưa xác định | HD 5.2 |
| 6.7 | Phân biệt neutral và undetermined | HD 5.2 |
| 6.8 | Câu hỏi không được gán cực tính | HD 6.1 |
| 6.9 | Các từ đánh giá mức trung bình | HD 5.2 |
| 6.10 | Từ mô tả không tự mang cực tính | HD 5.2 |
| 6.11 | So sánh trước và nay; so sánh với địa điểm ngoài phạm vi | HD 6.5 |
| 7.1 | Quy tắc trích xuất opinion span | HD 3.2 |
| 7.2 | Quy tắc trích xuất evidence span | HD 3.3 |
| 7.3 | Quy ước chỉ số ký tự | KT 3.8 |
| 7.4 | Bằng chứng cho nhãn trung tính và chưa xác định | HD 3.3 |
| 7.5 | Trường hợp không có opinion span | HD 3.2 |
| 7.6 | Trường hợp không có evidence span | HD 3.3 |
| 8.1 | Một bình luận có nhiều khía cạnh | HD 5.2 |
| 8.2 | Một khía cạnh có nhiều ý kiến trái chiều | HD 5.2 |
| 8.3 | Một khía cạnh có nhiều ý kiến cùng cực tính | HD 3.2 |
| 8.4 | Một ý kiến có thể liên quan đến nhiều khía cạnh | HD 4.8 |
| 8.5 | Khía cạnh chồng lấn | HD 4.1 |
| 9.1 | Danh mục loại bình luận (comment_type) | HD 5.3 |
| 9.2 | Thứ tự ưu tiên khi bình luận thuộc nhiều loại | HD 5.3 |
| 9.3 | Nhãn mỉa mai (sarcasm) | HD 5.4 |
| 9.4 | Danh mục khía cạnh được hỏi (question_aspects) | HD 5.3 |
| 10.1 | Bình luận chỉ hỏi thông tin | HD 6.1 |
| 10.2 | Bình luận ngắn | HD 2.4 |
| 10.3 | Bình luận chỉ có emoji | HD 6.9 |
| 10.4 | Bình luận mỉa mai | HD 6.2 |
| 10.4.1 | Ví dụ bình luận mỉa mai trong du lịch | HD 6.2 |
| 10.4.2 | Xử lý khi không chắc chắn có phải mỉa mai hay không | HD 6.2 |
| 10.4.3 | Quy tắc xử lý bình luận mỉa mai | HD 6.2 |
| 10.5 | Bình luận có hàm ý | HD 6.3 |
| 10.6 | Bình luận trích dẫn ý kiến người khác | HD 6.4 |
| 10.7 | Bình luận spam hoặc không liên quan | KT 2.7 |
| 10.8 | Sử dụng ngữ cảnh tiêu đề và mô tả video | HD 5.4 |
| 10.9 | Phương ngữ, teencode và cách viết không chuẩn | HD 6.7 |
| 10.10 | Bình luận nhắc nhiều điểm đến hoặc so sánh | HD 6.5 |
| 10.11 | Nhãn dấu hiệu phương ngữ | HD 5.4 |
| 10.12 | Bình luận về người xuất hiện trong video | HD 6.6 |
| 10.13 | Bình luận chỉ ra video sai thông tin | HD 6.6 |
| 10.14 | Bình luận dài nhiều chủ đề | HD 6.9 |
| 10.15 | Chơi chữ và biệt danh | HD 6.7 |
| 11.1 | Nguyên tắc liên kết | KT 4.3 |
| 11.2 | Phân biệt cảm xúc tổng hợp và cảm xúc của ý kiến | KT 4.4 |
| 11.3 | Quan hệ giữa cảm xúc tổng hợp và cảm xúc liên kết | KT 4.5 |
| 11.4 | Thao tác trên công cụ gán nhãn | HD 7.1 |
| 12.1 | Ví dụ 1 — Hai khía cạnh, hai cảm xúc, hai đối tượng (Sa Pa, miền Bắc) | KT 5.1 |
| 12.2 | Ví dụ 2 — Một khía cạnh có cảm xúc hỗn hợp (Đà Lạt, miền Trung) | KT 5.2 |
| 12.3 | Ví dụ 3 — Khía cạnh trung tính, bình luận thông tin (Phú Quốc, miền Nam) | KT 5.3 |
| 12.4 | Ví dụ 4 — Khía cạnh chưa xác định được cảm xúc (Nha Trang, miền Trung) | KT 5.4 |
| 12.5 | Ví dụ 5 — Câu hỏi thông tin, không gán cực tính (Sa Pa, miền Bắc) | KT 5.5 |
| 12.6 | Ví dụ 6 — Vừa nhận xét video vừa nhận xét điểm đến (Hạ Long, miền Bắc) | KT 5.6 |
| 12.7 | Ví dụ 7 — Bình luận mỉa mai (Phú Quốc, miền Nam) | KT 5.7 |
| 12.8 | Ví dụ 8 — Khía cạnh ẩn, đối tượng xác định nhờ tiêu đề video (Cần Thơ, miền Nam) | KT 5.8 |
| 12.9 | Ví dụ 9 — Văn hóa địa phương, ẩm thực và phương ngữ (Cần Thơ, miền Nam) | KT 5.9 |
| 12.10 | Ví dụ 10 — Bình luận không có khía cạnh được đánh giá (Nha Trang, miền Trung) | KT 5.10 |
| 12.11 | Ví dụ 11 — Phần mở rộng: khía cạnh ẩn xác định nhờ bản chép lời (Đà Lạt, miền Trung) | KT 5.11 |
| 13.1 | Quy trình cho mỗi bình luận | HD 1.3 |
| 13.2 | Tổ chức gán nhãn | KT 6.1 |
| 13.3 | Quy tắc giải quyết bất đồng | KT 6.2 |
| 13.4 | Gán nhãn theo vòng cho học chủ động | KT 6.3 |
| 13.5 | Người gán nhãn: lựa chọn, đào tạo và sát hạch | KT 6.4 |
| 13.6 | Công cụ gán nhãn | KT 6.5 |
| 13.7 | Ghi nhận thời gian và chi phí gán nhãn | KT 6.6 |
| 14.1 | Tập gán nhãn thử | KT 7.1 |
| 14.2 | Chỉ số đồng thuận | KT 7.2 |
| 14.3 | Phân tích bất đồng | KT 7.3 |
| 14.4 | Tiêu chí nghiệm thu | KT 7.4 |
| 14.5 | Hiệu năng con người trên tập kiểm thử | KT 7.5 |
| 15.1 | Kiểm tra cấu trúc tệp nhãn chính | KT 8.1 |
| 15.2 | Kiểm tra liên kết giữa các tệp | KT 8.2 |
| 15.3 | Kiểm tra nhất quán nhãn | KT 8.3 |
| 15.4 | Kiểm tra ngữ nghĩa | KT 8.4 |
| 15.5 | Quản lý phiên bản | KT 8.5 |
| 15.6 | Rà soát chất lượng có hỗ trợ LLM | KT 8.6 |
| 15.7 | Script kiểm tra tự động validate_absa.py | KT 8.7 |
| 16.1 | Phạm vi mô hình | KT 9.1 |
| 16.2 | Chia tập dữ liệu | KT 9.2 |
| 16.3 | Thực nghiệm | KT 9.3 |
| 16.4 | Chỉ số đánh giá mô hình | KT 9.4 |
| 16.5 | Đánh giá bằng mô hình ngôn ngữ lớn | KT 9.5 |
| 16.6 | Học chủ động, học bán giám sát và thích ứng miền | KT 9.6 |
| 16.7 | Phân tích lỗi mô hình | KT 9.7 |
| 16.8 | Bộ mô hình cơ sở và giao thức báo cáo benchmark | KT 9.8 |
| 17.1 | Checklist cho từng bản ghi | HD 7.3 |
| 17.2 | Checklist cho toàn bộ bộ dữ liệu | KT 12.1 |
| 18.1 | Mục đích và phạm vi | KT 10.1 |
| 18.2 | Điều kiện pháp lý và đạo đức | KT 10.2 |
| 18.3 | Tạo bản chép lời | KT 10.3 |
| 18.4 | Tệp transcripts.jsonl | KT 10.4 |
| 18.5 | Quy tắc sử dụng khi gán nhãn | KT 10.5 |
| 18.6 | Kiểm soát chất lượng | KT 10.6 |
| 18.7 | Thực nghiệm cho mục tiêu 2 | KT 10.7 |
| 19.1 | Hồ sơ bộ dữ liệu (datasheet) | KT 11.1 |
| 19.2 | Mô tả ngôn ngữ của dữ liệu (data statement) | KT 11.2 |
| 19.3 | Giấy phép, lưu trữ và quản lý phiên bản | KT 11.3 |
| 19.4 | Đạo đức và sử dụng có trách nhiệm | KT 11.4 |
| 19.5 | Số liệu cần chuẩn bị cho bài báo dữ liệu | KT 11.5 |

# Phụ lục B. Lịch sử phiên bản

Số mục trong phụ lục này là số mục của bản hướng dẫn gộp, tra vị trí mới ở Phụ lục A.

## Phiên bản 1.4 (so với 1.3)

Phiên bản 1.4 bổ sung quy tắc và ví dụ cho các trường hợp mà người gán nhãn hiểu khác nhau trong đợt gán nhãn thử 300 bình luận với 6 người (κ của quyết định có khía cạnh hay không là 0,605; F1 span khía cạnh khớp chính xác 0,471; tỷ lệ bình luận có khía cạnh giữa các người gán nhãn dao động từ 28,4% đến 56,9%). **Các bổ sung suy ra từ nguyên tắc và quy tắc sẵn có của phiên bản 1.3**, trừ bốn trường hợp C1–C4 và các quyết định của nhóm được ghi rõ bên dưới. Phiên bản này đổi tên một mã và ba nhóm cho khỏi trùng với target (mục 5.5.1). Số lượng mã danh mục (18), nhóm (13), target (3), nhãn cảm xúc (5), nghĩa của từng mã và schema các tệp không thay đổi. Đợt gán nhãn thử dùng phiên bản 1.3; tập test, dev và train được gán nhãn theo phiên bản 1.4.

| **STT** | **Nội dung thay đổi** | **Vị trí** | **Căn cứ trong v1.3** |
|---|---|---|---|
| 1 | Bốn câu hỏi kiểm tra trước khi tạo khía cạnh; bảng phạm vi đối tượng; bảng phân biệt đánh giá và không đánh giá; cách xử lý khi còn phân vân | Mục 5.4; 13.1 | Nguyên tắc 1, 2, 10; mục 4.4, 5.3, 5.4, 6.4, 10.2, 10.6, 10.10, Ví dụ 10 |
| 2 | Làm rõ điều kiện khía cạnh ẩn: lời khen chung, từ đánh giá chỉ ra danh mục, từ chỉ việc đi hoặc trải nghiệm | Mục 5.3; 10.2; 15.3 | Mục 5.3, 10.2, 4.4, Ví dụ 8 |
| 3 | Ranh giới span: aspect_text, opinion span, evidence span; khoảng trắng, dấu câu, placeholder | Mục 5.2; 7.1; 7.2; 7.3; 8.1 | Mục 5.2, 7.1 (đoạn ngắn nhất), 7.2 |
| 4 | Ví dụ target cho các danh mục có hai target | Mục 4.3; 4.4 | Mục 4.1, 4.2, 4.3 |
| 5 | Cặp danh mục dễ nhầm: SCENERY và ACCOMMODATION, tiện nghi ngoài cơ sở lưu trú, SAFETY và ENVIRONMENT, PRICE và SERVICE_QUALITY khi bị nói thách; thứ tự chọn danh mục | Mục 5.6.1, 5.6.2, 5.6.5, 5.6.9–5.6.13; 10.9 | Mục 4.3, 5.5.2, 5.7, 8.5, 10.9 |
| 6 | Ví dụ cho các cụm đánh giá mức trung bình; từ mô tả không tự mang cực tính; so sánh trước và nay | Mục 6.9; 6.10; 6.11 | Mục 6.3, 6.4, 6.6, 6.7, 6.9, 7.2, 11.3 |
| 7 | comment_type: hệ quả của thứ tự ưu tiên, câu cảm thán dạng hỏi, câu hỏi kèm lời khen; sarcasm cần đủ hai vế | Mục 9.2; 9.3 | Mục 6.8, 9.2, 9.3, 10.4.2, 15.3 |
| 8 | Trường hợp đặc biệt mới: người xuất hiện trong video, video sai thông tin, bình luận dài nhiều chủ đề, chơi chữ; thêm dòng cho các bảng 10.2, 10.5, 10.9; phản ứng cảm xúc bằng chữ; danh tiếng; vùng và cả nước | Mục 10.2, 10.3, 10.5, 10.6, 10.9, 10.10, 10.12–10.15 | Mục 4.1, 5.5.2, 10.3, 10.4, 10.6, 10.10 |
| 9 | Cách đánh dấu bình luận cần loại khi gán nhãn | Mục 10.7 | Mục 10.7; 13.1 bước 2 và 12 |
| 10 | context_used chỉ dùng TITLE, DESCRIPTION trong mục tiêu 1; placeholder [USER], [PHONE]; dialect_terms chép đúng văn bản | Mục 10.8; 10.11; 15.3 | Mục 10.8, 10.11, 15.3, Phần XVIII |
| 11 | Thao tác trên công cụ gán nhãn: vùng, thuộc tính, relation | Mục 11.4 | Mục 11.1–11.3, 13.6 |
| 12 | Gán nhãn kép train và dev 10%; cặp gán nhãn test khác miền, đổi cặp hằng tuần; F1 span sát hạch tính theo khớp chồng lấn; cách chấm sát hạch đợt đầu; ghi đúng số người gán nhãn là 6, mỗi miền hai người | Mục 2.4.1; 2.4.4; 13.2; 13.5 | Quyết định của nhóm ngày 09/12 và 16/12/2026; mục 13.2 (10–15%) |
| 13 | Bổ sung checklist | Mục 17.1 | — |
| 14 | Đổi tên mã SERVICE thành SERVICE_QUALITY; đổi tên nhóm DESTINATION thành NATURE_ENVIRONMENT, SERVICE thành SERVICE_QUALITY, VIDEO thành VIDEO_QUALITY. Tên target giữ nguyên | Mục 5.5.1; 5.5.2; 5.7 | Mục 4.1, 5.5.1 |
| 15 | Bình luận có ý kiến về video kèm thông tin du lịch neutral là VIDEO_OPINION, thống nhất với thứ tự ưu tiên ở mục 9.2 | Mục 9.1; 15.3 | Mục 9.2 |
| 16 | selection_strategy: STRATIFIED gồm cả cách chọn theo điểm của bộ lọc | Mục 3.6 | Quyết định của nhóm ngày 21/12/2026 |

Ba đề xuất trong bản nháp họp ngày 16/12 không được đưa vào vì trái với phiên bản 1.3: khu vui chơi có vé là SERVICE (mục 4.3 quy định DESTINATION khi được đánh giá như điểm tham quan); cảnh nhìn từ nơi lưu trú là ACCOMMODATION (mục 4.3 và 8.5 quy định SCENERY, target SERVICE); “tạm” mặc định là positive (mục 6.9 quy định theo ngữ cảnh).

**Bốn trường hợp phiên bản 1.3 chưa quy định.** Chủ nhiệm dự án duyệt cách gán dưới đây ngày 22/12/2026; áp dụng cho toàn bộ dữ liệu gán theo phiên bản 1.4.

| **Mã** | **Trường hợp** | **Cách gán** | **Lý do** |
|---|---|---|---|
| C1 | Địa điểm lân cận thuộc tỉnh khác mà video giới thiệu trong chuyến đi (ví dụ một điểm thuộc Lai Châu trong video về Sa Pa) | Gán như thuộc điểm đến khi tiêu đề hoặc mô tả đặt địa điểm đó trong chuyến đi tới điểm đến | Video tập gold đã được duyệt là thuộc điểm đến; mục 10.10 chưa nói đến trường hợp này |
| C2 | Bình luận chỉ dùng từ trỏ nơi chốn, không kèm danh từ (“Ở đây đẹp quá”) | Khía cạnh ẩn, đối tượng lấy từ tiêu đề; context_used TITLE | Mục 5.3: đối tượng không được nêu bằng chữ; mục 10.8 chỉ có ví dụ kèm danh từ (“Ở đây biển đẹp thật”) |
| C3 | Lời khen chung kèm lời cảm ơn chia sẻ (“Hay quá, cảm ơn bạn chia sẻ”) | Không gán: các mảng rỗng, OTHER. Chỉ gán VIDEO_QUALITY khi bình luận nêu video, clip, kênh hoặc cách làm video | Nguyên tắc 2 và mục 10.2. |
| C4 | Thêm vào bảng 10.9: hoang sơ, yên bình, mộc mạc, trong lành → thường positive | Áp dụng như các dòng “Thường positive” khác của bảng | Bảng 10.9 là danh sách mở; đã duyệt theo nguyên tắc 8 |

**Một ví dụ của phiên bản 1.3 được đổi nhãn.** Chủ nhiệm dự án duyệt ngày 24/12/2026. Câu “Đường đèo lên Sa Pa khá nguy hiểm” chuyển từ TRANSPORT sang SAFETY, vì danh mục được chọn theo từ đánh giá và định nghĩa SAFETY đã gồm rủi ro tai nạn. Câu “Nhà xe chạy ẩu” cũng là SAFETY, target SERVICE. Nhận xét đường xấu, xa hay khó đi vẫn là TRANSPORT. Quy tắc nằm ở mục 4.7 của Hướng dẫn gán nhãn. Nhãn của đợt gán nhãn thử không gán lại.

## Phiên bản 1.3 (so với 1.2)

Phiên bản 1.3 bổ sung các nội dung cần thiết để công bố bộ dữ liệu (mục tiêu 1) trên tạp chí hoặc hội nghị uy tín; quy tắc gán nhãn cốt lõi không thay đổi.

| **STT** | **Nội dung thay đổi** | **Vị trí** | **Căn cứ** |
|---|---|---|---|
| 1 | Ghi nhận thời gian và chi phí gán nhãn ngay từ đợt gán nhãn thử, tách theo công đoạn, nguồn nhãn và vòng học chủ động. | Mục 13.7 | Mục tiêu 1, 3 |
| 2 | Đo hiệu năng con người trên tập test bằng một người gán nhãn độc lập; tùy chọn đo vai trò của ngữ cảnh đối với con người. | Mục 14.5 | Mục tiêu 1, 2 |
| 3 | Bộ mô hình cơ sở của benchmark (từ mô hình đơn giản đến LLM) và giao thức báo cáo: nhiều hạt ngẫu nhiên, kiểm định ý nghĩa, kiểm tra nhiễm dữ liệu với LLM. | Mục 16.8 | Mục tiêu 1, 2 |
| 4 | Hồ sơ công bố: datasheet, data statement, giấy phép, lưu trữ có DOI, quản lý phiên bản dữ liệu, đạo đức, danh sách số liệu cho bài báo dữ liệu. | Phần XIX; mục 2.6 | Mục tiêu 1 (chuẩn hóa, tái lập) |
| 5 | Bổ sung các mục tương ứng vào checklist; phần Quy định cuối cùng chuyển thành Phần XX. | Mục 17.2; Phần XX | — |

## Phiên bản 1.2 (so với 1.1)

Phiên bản 1.2 tổ chức lại hướng dẫn quanh ba mục tiêu của đề tài: chốt danh sách điểm đến, bổ sung tiêu chí đo được cho từng yêu cầu của bộ dữ liệu, quy trình cho học chủ động, giao thức đánh giá bằng LLM và phần mở rộng ngữ cảnh từ nội dung video.

| **STT** | **Nội dung thay đổi** | **Vị trí** | **Căn cứ** |
|---|---|---|---|
| 1 | Chốt 6 điểm đến theo thiết kế 3 miền × 2 loại hình: Vịnh Hạ Long, Sa Pa (Bắc); Nha Trang, Đà Lạt (Trung, hiểu theo nghĩa rộng gồm Trung Bộ và Tây Nguyên); Phú Quốc, Cần Thơ (Nam). | Mục 1.3, 2.1 | Mục tiêu 1, 3 |
| 2 | Bổ sung mục đáp ứng mục tiêu: định vị bộ dữ liệu so với các bộ dữ liệu ABSA đã khảo sát; tiêu chí đo được cho tính mới, khái quát hóa, độ lớn, chuẩn hóa, độ tin cậy, đánh giá LLM; ánh xạ nhiệm vụ con với trường nhãn. | Mục 1.7 | Mục tiêu 1, 2, 3 |
| 3 | Quy mô hai tầng (tập gold và kho chưa gán nhãn). Tập gold khoảng 2.500 bình luận và tối thiểu 2.000 khía cạnh mỗi điểm đến (tổng khoảng 15.000 bình luận); quy mô tính lại theo số khía cạnh sau gán nhãn thử. Tỷ lệ chia 70/10/20: tập kiểm thử khoảng 500 bình luận mỗi điểm đến, gán nhãn kép 100%. | Mục 2.4, 13.2, 14.1, 16.2 | Mục tiêu 1, 3 |
| 4 | Phần mở rộng (tùy chọn): ngữ cảnh từ bản chép lời video, gồm tệp transcripts.jsonl, quy tắc sử dụng, ghi nhận nguồn ngữ cảnh, đo đồng thuận có/không có bản chép lời, điều kiện pháp lý. | Phần XVIII; mục 1.4, 1.6, 3.1, 3.4, 3.5 | Mục tiêu 2 |
| 5 | Thống nhất target cho giá vé tham quan (DESTINATION) và giá của cơ sở kinh doanh (SERVICE). | Mục 4.3 | Tính nhất quán |
| 6 | Quy định aspect_text phải nằm trong một evidence span của khía cạnh, để xác định được vị trí cụm từ khía cạnh khi huấn luyện mô hình trích xuất. | Mục 5.2, 15.3 | Mục tiêu 2 |
| 7 | Quy trình gán nhãn theo vòng cho học chủ động; ghi nguồn nhãn, vòng gán nhãn, chiến lược chọn mẫu, thời gian gán nhãn. | Mục 3.6, 13.4 | Mục tiêu 3 |
| 8 | Giao thức đánh giá bằng LLM; thiết lập học chủ động, bán giám sát, thích ứng miền. | Mục 16.5, 16.6 | Mục tiêu 1, 3 |
| 9 | Cập nhật ví dụ theo 6 điểm đến; bổ sung Ví dụ 11 có bản chép lời. | Phần XII | — |
| 10 | Bổ sung mục giới hạn và rủi ro của thiết kế, kèm biện pháp giảm thiểu. | Mục 1.8 | Mục tiêu 1, 2, 3 |
| 11 | Bổ sung chính sách phát hành dữ liệu: công bố mã định danh, nhãn và script tải lại; chia sẻ văn bản có kiểm soát theo ý kiến pháp chế. | Mục 2.6 | Mục tiêu 1 (benchmark tái lập) |
| 12 | Bổ sung tiêu chí chọn, đào tạo, sát hạch người gán nhãn (có người từ cả ba miền) và yêu cầu đối với công cụ gán nhãn. | Mục 13.5, 13.6 | Mục tiêu 1 (độ tin cậy, chuẩn hóa) |
| 13 | Bổ sung rà soát chất lượng nhãn có hỗ trợ LLM và script kiểm tra tự động validate_absa.py. | Mục 15.6, 15.7 | Mục tiêu 1 (chuẩn hóa, đánh giá bằng LLM) |
| 14 | Làm rõ vai trò của evidence span; bổ sung tập chẩn đoán ngữ cảnh và báo cáo theo nhóm bình luận đặc biệt. | Mục 7.2, 16.2, 16.4 | Mục tiêu 2 |
| 15 | Bổ sung mô phỏng học chủ động trên tập train gộp và vòng gán nhãn thật trên miền đích. | Mục 16.6 | Mục tiêu 3 |
| 16 | Bổ sung nhãn dấu hiệu phương ngữ (dialect_markers, dialect_terms) và từ điển phương ngữ ba miền; tách dấu hiệu ngôn ngữ của người viết khỏi miền của điểm đến. | Mục 3.5, 10.11 | Mục tiêu 1 (khái quát hóa theo vùng miền ngôn ngữ) |
| 17 | Bổ sung ràng buộc lấy mẫu theo phương ngữ, kênh và thời gian; trường published_month. | Mục 2.2, 2.4.5, 3.4 | Mục tiêu 1 (khái quát hóa theo địa điểm) |
| 19 | Bổ sung script absa_labelstudio.py: cấu hình giao diện Label Studio, tạo task, chuyển dữ liệu xuất sang schema. | Mục 13.6 | Mục tiêu 1 (chuẩn hóa, tái lập) |
| 18 | Bổ sung tập chẩn đoán phương ngữ, thí nghiệm khái quát hóa theo phương ngữ, đo độ khác biệt giữa các miền dữ liệu (Jensen–Shannon, tỷ lệ từ ngoài từ vựng); cập nhật script kiểm tra. | Mục 15.7, 16.2–16.4 | Mục tiêu 1, 3 |

## Phiên bản 1.1 (so với 1.0)

Phiên bản 1.1 bổ sung lược đồ nhãn, schema và quy trình kiểm soát chất lượng dựa trên khảo sát các bộ dữ liệu ABSA trong và ngoài nước (SemEval 2014–2016, MAMS, ACOS, ABSA-QUAD, MEMD-ABSA, VLSP 2018, các bộ dữ liệu ABSA tiếng Việt cấp câu, ViMACSA, M-ABSA) và các nghiên cứu ABSA trên bình luận YouTube du lịch.

| **STT** | **Nội dung thay đổi** | **Vị trí** |
|---|---|---|
| 1 | Mở rộng phạm vi từ hai điểm đến (Nha Trang, Đà Lạt) sang 6 điểm đến thuộc 3 miền. | Mục 1.3, Phần II |
| 2 | Bổ sung phần thu thập dữ liệu: tiêu chí chọn video, loại video, quy trình thu thập, tuân thủ nền tảng. | Phần II |
| 3 | Bổ sung thuộc tính target (DESTINATION / SERVICE / VIDEO) cho từng khía cạnh. | Mục 3.3, Phần IV |
| 4 | Tổ chức taxonomy hai cấp: 13 nhóm cấp cao và 18 mã chi tiết; đổi mã DESTINATION cũ thành OVERALL; bổ sung LOCAL_CULTURE, ENVIRONMENT, VIDEO_QUALITY. | Mục 5.5–5.7 |
| 5 | Bổ sung nhãn loại bình luận (comment_type) và mỉa mai (sarcasm) ở tệp nhãn bổ sung. | Phần IX |
| 6 | Câu hỏi thông tin không còn được gán neutral; danh mục được hỏi ghi ở question_aspects. | Mục 6.8, 10.1 |
| 7 | Tổ chức dữ liệu thành tệp nhãn chính (9 trường), videos.jsonl, comments_meta.jsonl và tệp quản trị. | Phần III |
| 8 | Định nghĩa bài toán: đầu vào là bình luận kèm tiêu đề, mô tả video; đầu ra là các bộ khía cạnh – cực tính – ý kiến – bằng chứng; cho phép khía cạnh ẩn. | Mục 1.4, 1.6, 5.3, 10.8 |
| 9 | Bổ sung quy tắc phương ngữ ba miền, teencode và bình luận so sánh điểm đến. | Mục 10.9, 10.10 |
| 10 | Tập gán nhãn thử 300–500 bình luận phân tầng; đo đồng thuận riêng cho Target, Aspect, Polarity. | Phần XIV |
| 11 | Bắt buộc chia tập theo video_id (70/15/15, đổi thành 70/10/20 ở phiên bản 1.2); bổ sung thí nghiệm chuyển miền. | Phần XVI |
| 12 | Thay toàn bộ ví dụ JSONL, bổ sung ví dụ câu hỏi, video, mỉa mai, khía cạnh ẩn. | Phần XII |
