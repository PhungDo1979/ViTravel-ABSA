<!-- cover: HƯỚNG DẪN GÁN NHÃN | Cảm xúc theo khía cạnh cho bình luận YouTube tiếng Việt về du lịch -->

# Lời giới thiệu

Tài liệu này hướng dẫn cách gán nhãn cảm xúc theo khía cạnh cho bình luận tiếng Việt dưới các video YouTube về sáu điểm đến du lịch, gồm Hạ Long, Sa Pa, Nha Trang, Đà Lạt, Phú Quốc và Cần Thơ. Dữ liệu sau khi gán được dùng để huấn luyện và đánh giá các mô hình phân tích ý kiến của du khách.

Người mới nên đọc lần lượt từ Chương 1 đến Chương 7, sau đó làm bài tập ở Phụ lục C. Khi đã quen việc, có thể tra nhanh ở Phụ lục A. Người đã làm theo phiên bản 1.3 nên đọc thêm Phụ lục D để biết những điểm thay đổi.

Bốn nguyên tắc sau áp dụng cho mọi trường hợp.

1. **Dựa vào văn bản.** Mỗi nhãn phải có căn cứ trong bình luận. Tiêu đề và mô tả video chỉ giúp hiểu bình luận đang nói về đối tượng nào.
2. **Không suy diễn.** Không dùng hiểu biết cá nhân về địa điểm, thương hiệu hay vùng miền để đoán ý người viết.
3. **Giữ nguyên văn.** Không sửa chính tả, dấu câu, từ viết tắt hay emoji của bình luận.
4. **Làm việc độc lập.** Không trao đổi nhãn với người khác trước khi cả hai đã hoàn thành. Trường hợp chưa có quy định được đánh dấu để phân xử, không tự đặt nhãn mới.

# Chương 1. Nhiệm vụ gán nhãn

## 1.1. Một ví dụ hoàn chỉnh

Người gán nhãn đọc từng bình luận, xác định người viết đang đánh giá điều gì và đánh giá như thế nào. Xét bình luận sau dưới một video về Sa Pa.

> “Sa Pa đẹp nhưng giá homestay mắc quá.”

Người viết khen cảnh Sa Pa và chê giá homestay. Hai nhận xét này nói về hai điều khác nhau nên được ghi thành hai khía cạnh.

<!-- w 3.6 6 6 -->
*Bảng 1. Kết quả gán nhãn của bình luận ví dụ*

| Thành phần | Khía cạnh thứ nhất | Khía cạnh thứ hai |
|---|---|---|
| Từ chỉ khía cạnh | Sa Pa | giá homestay |
| Danh mục | SCENERY (cảnh quan) | PRICE (giá cả) |
| Đối tượng | DESTINATION (điểm đến) | SERVICE (dịch vụ) |
| Ý kiến | đẹp | mắc quá |
| Bằng chứng | Sa Pa đẹp | giá homestay mắc quá |
| Cảm xúc | positive (tích cực) | negative (tiêu cực) |

## 1.2. Các khái niệm

Sáu thành phần trong bảng trên được định nghĩa như sau. Tên tiếng Anh trong ngoặc là tên hiển thị trên công cụ hoặc trong tệp dữ liệu.

- **Từ chỉ khía cạnh** (aspect_text) là cụm từ gọi tên điều được đánh giá, chép đúng nguyên văn bình luận.
- **Danh mục** (aspect_category) cho biết thuộc tính được đánh giá, chọn một trong 18 mã ở Chương 4.
- **Đối tượng** (target) cho biết nhận xét hướng tới điểm đến, một dịch vụ cụ thể hay chính video.
- **Ý kiến** (opinion span) là đoạn ngắn nhất thể hiện lời đánh giá.
- **Bằng chứng** (evidence span) là đoạn đủ để người khác đọc và kiểm tra lại nhãn. Thông thường đó là mệnh đề chứa cả từ chỉ khía cạnh và ý kiến.
- **Cảm xúc** (sentiment) nhận một trong năm giá trị positive, negative, neutral, mixed và undetermined.

Một khía cạnh gồm đủ các thành phần trên. Khía cạnh được gọi là **tường minh** khi bình luận có từ chỉ khía cạnh, và gọi là **ẩn** khi đối tượng không xuất hiện trong bình luận nhưng xác định được từ tiêu đề hoặc mô tả video.

Một bình luận có thể có nhiều khía cạnh hoặc không có khía cạnh nào. Bình luận “Muốn đi Sa Pa quá” chỉ nêu mong muốn, người viết chưa đánh giá điều gì, vì vậy không tạo khía cạnh.

## 1.3. Các bước thực hiện

Mỗi bình luận được xử lý theo bảy bước.

1. Đọc tiêu đề, mô tả video và toàn bộ bình luận.
2. Kiểm tra bình luận có thuộc loại cần loại bỏ hay không (mục 6.8).
3. Xác định các khía cạnh bằng bốn câu hỏi ở Chương 2.
4. Khoanh từ chỉ khía cạnh, ý kiến và bằng chứng theo Chương 3.
5. Chọn danh mục theo Chương 4, chọn đối tượng và cảm xúc theo Chương 5.
6. Chọn loại bình luận và điền các thông tin bổ sung theo mục 5.3 và 5.4.
7. Kiểm tra lại theo danh sách ở cuối Chương 7 rồi nộp.

# Chương 2. Xác định khía cạnh

Bước này gây nhiều bất đồng nhất trong đợt gán nhãn thử. Trên cùng 300 bình luận, tỷ lệ bình luận được cho là có khía cạnh dao động từ 28,4% đến 56,9% tùy người gán nhãn. Vì vậy, mọi người cần trả lời các câu hỏi dưới đây theo đúng thứ tự.

## 2.1. Bốn câu hỏi

Bình luận có nhiều ý thì xét riêng từng ý. Nếu một câu hỏi có câu trả lời là “không”, dừng lại và không tạo khía cạnh cho ý đang xét. Các ý còn lại vẫn được xét bình thường.

<!-- w 0.9 6.7 8 -->
*Bảng 2. Bốn câu hỏi trước khi tạo khía cạnh*

| | Câu hỏi | Ví dụ không tạo khía cạnh |
|---|---|---|
| 1 | Nội dung có một cách hiểu hợp lý duy nhất không? | Câu viết không dấu có chữ “canh”, không rõ là “cảnh” hay “canh”, và phần còn lại của câu không giúp phân biệt. |
| 2 | Điều được nói đến có thuộc phạm vi đề tài không? (mục 2.2) | “Việt Nam đẹp quá”, vì cả nước không phải một trong sáu điểm đến. |
| 3 | Người viết có đánh giá, hoặc nêu thông tin về một thuộc tính trong 18 danh mục không? (mục 2.3) | “Nhớ Sa Pa ghê”, vì nỗi nhớ không phải lời đánh giá. |
| 4 | Có xác định được duy nhất điều đang được nói đến không? (mục 2.4) | “Đẹp quá!” dưới video vừa có cảnh đẹp vừa có cách quay đẹp. |

Có hai tình huống chưa chắc chắn, được xử lý khác nhau.

- Đã trả lời đủ bốn câu mà vẫn phân vân **có khía cạnh hay không** thì không tạo khía cạnh, chọn NEEDS_ADJUDICATION và ghi lý do.
- Chắc chắn có khía cạnh nhưng phân vân **danh mục, đối tượng hoặc cảm xúc** thì vẫn gán theo phương án hợp lý nhất, rồi chọn NEEDS_ADJUDICATION và ghi lý do.

## 2.2. Phạm vi của đề tài

<!-- w 7.8 7.8 -->
*Bảng 3. Nội dung thuộc và không thuộc phạm vi*

| Thuộc phạm vi | Không thuộc phạm vi |
|---|---|
| Sáu điểm đến của đề tài, kể cả khi video nói về một điểm đến khác trong sáu nơi | Địa điểm ngoài sáu điểm đến, như “Đà Nẵng thì đẹp hơn” |
| Vùng chứa điểm đến khi nói về đặc điểm chung, như “Người dân miền Tây hiếu khách” | Cả nước, như “Việt Nam đẹp quá”, “non sông gấm vóc” |
| Địa điểm lân cận mà tiêu đề hoặc mô tả giới thiệu là một phần của chuyến đi tới điểm đến | Du lịch nói chung, như “Đi du lịch thích thật” |
| Cơ sở, dịch vụ, món ăn, hoạt động, người dân và người bán ở điểm đến | Ngoại hình, tính cách, đời tư, cách ăn uống của người trong video |
| Video và người làm video, xét về cách quay, dựng, dẫn, nội dung và độ chính xác | Người bình luận, bình luận khác, kênh YouTube khác, chính trị |

## 2.3. Đánh giá và không đánh giá

Câu hỏi thứ ba khó trả lời nhất. Bảng dưới đây liệt kê những trường hợp thường gặp.

<!-- w 7.8 7.8 -->
*Bảng 4. Nội dung tạo khía cạnh và không tạo khía cạnh*

| Tạo khía cạnh | Không tạo khía cạnh |
|---|---|
| Khen, chê hoặc so sánh hơn kém. “Biển sạch.” “Giá chát.” | Mong muốn, kế hoạch, chờ đợi. “Muốn đi Sa Pa quá.” “Hóng tập sau.” |
| Khuyên đi hoặc thử một điều cụ thể. “Chợ nổi nên đi một lần.” “Ra đó nhớ thử bún quậy.” | Nhớ, hoài niệm, kể lại. “Nhớ Sa Pa ghê.” “Mình đi rồi.” “Hồi đó đi với gia đình.” |
| Yêu thích một nơi được nêu tên. “Mê Đà Lạt luôn.” Gán OVERALL, positive. | Chào hỏi, cảm ơn, chúc, cổ vũ kênh. “Cảm ơn bạn.” “Fan của chị nè.” |
| Nêu thông tin về giá, khoảng cách, giờ mở cửa, nội dung dịch vụ, cách đi lại, thời tiết, đông hay vắng. Gán neutral. | Chỉ gọi tên hoặc liệt kê. “Mình đi Fansipan, bản Cát Cát và chợ Sa Pa.” “Là khách sạn X đó ạ.” |
| Ấn tượng về điểm đến khi xem video. “Cảnh trong clip đẹp ghê.” “Nhìn món này ngon quá.” | Danh tiếng hoặc lời người khác. “Món nổi tiếng.” “Nghe nói đắt.” |
| Câu hỏi có ý khen chê rõ. “Sao vé đắt vậy?” | Góp ý mà không nhận xét hiện trạng. “Nên quy hoạch thêm.” “Lần sau review quán X nha.” |
| Nói rõ video sai thông tin. Gán VIDEO_QUALITY, negative. | Chưa trải nghiệm nên không đánh giá. “Món ăn thì không biết vì chưa ăn.” |
| | Phản ứng cảm xúc không nêu đối tượng. “Cười xỉu.” “Wow.” |
| | Giả định. “Nếu có thêm cây xanh thì đẹp hơn.” |

Ý muốn quay lại đi kèm lời khen thì được tính là ý kiến. Nếu đứng một mình thì là dự định, không tạo khía cạnh.

Nhiều bình luận có từ ngữ gần giống nhau nhưng kết quả khác nhau. Bảng sau đặt chúng cạnh nhau để so sánh.

<!-- w 4.4 4.4 6.8 -->
*Bảng 5. So sánh các bình luận gần giống nhau*

| Có khía cạnh | Không có khía cạnh | Lý do |
|---|---|---|
| “Mê Đà Lạt luôn” | “Nhớ Đà Lạt ghê” | Yêu thích một nơi được nêu tên là đánh giá. Nhớ một nơi thì chưa. |
| “Chợ nổi nên đi một lần” | “Năm sau phải đi mới được” | Câu đầu khuyên người khác đi. Câu sau chỉ nói dự định của người viết. |
| “Ở đây đẹp quá” | “Đẹp quá!” | Từ “ở đây” cho biết người viết nói về nơi chốn. Câu sau có thể khen cảnh hoặc khen video. |
| “Sao vé đắt vậy?” | “Vé bao nhiêu vậy?” | Câu đầu chê giá dù viết dưới dạng câu hỏi. Câu sau chỉ hỏi thông tin. |
| “Tránh ngày lễ ra, đông kinh khủng” | “Nên tránh ngày lễ” | Câu đầu nêu rõ thuộc tính là đông đúc. Câu sau không cho biết vì sao nên tránh. |
| “Bạn chia sẻ rất chi tiết” | “Hay quá, cảm ơn bạn chia sẻ” | Câu đầu nhận xét cách làm video. Câu sau là lời khen chung kèm cảm ơn. |

## 2.4. Khía cạnh ẩn

Khi bình luận có đánh giá nhưng không nêu đối tượng bằng chữ, chỉ tạo khía cạnh ẩn nếu thỏa mãn **cả ba** điều kiện sau.

1. Bình luận có ý kiến rõ ràng, khoanh được thành một đoạn.
2. Tiêu đề hoặc mô tả video xác định **duy nhất** một đối tượng.
3. Xác định được danh mục mà không phải đoán.

Với điều kiện thứ ba, cần xem từ đánh giá thuộc nhóm nào.

- **Từ đánh giá tự cho biết danh mục.** Chẳng hạn “mắc”, “rẻ” là PRICE, “trong lành” là ENVIRONMENT, “đông” là CROWDING, “lạnh” là WEATHER, và “ngon” dưới video về món ăn là FOOD. Nhóm này đủ điều kiện.
- **Lời khen chung đi kèm từ chỉ nơi chốn hoặc trải nghiệm** như “ở đây”, “chỗ này”, “đi”, “ghé”, “ăn”, “quay lại”. Người viết đang nói về nơi chốn hoặc dịch vụ, không nói về video. Nhóm này đủ điều kiện.
- **Lời khen chung đứng một mình** như “đẹp”, “tuyệt vời”, “hay”, “đỉnh”, “chất”, “xịn”, “thích”, “ok”. Video du lịch thường có cả cảnh lẫn cách quay nên không biết người viết khen điều nào. Nhóm này không đủ điều kiện.

<!-- w 4.6 4.2 6.8 -->
*Bảng 6. Ví dụ về khía cạnh ẩn*

| Bình luận | Tiêu đề video | Cách gán |
|---|---|---|
| “Đi một lần là mê luôn.” | Chợ nổi Cái Răng lúc bình minh | ATTRACTION, DESTINATION, positive |
| “Mắc quá!” | Review một homestay cụ thể | PRICE, SERVICE, negative |
| “Mắc quá!” | Vlog giới thiệu nhiều dịch vụ | Không tạo khía cạnh, vì không biết chê giá của dịch vụ nào |
| “Trong lành ghê!” | Video về một điểm đến | ENVIRONMENT, DESTINATION, positive |
| “Ở đây đẹp quá” | Video về một điểm đến | SCENERY, DESTINATION, positive |
| “Nhìn ngon quá!” | Video review một món duy nhất | FOOD, positive, đối tượng chọn theo tiêu đề |
| “Nhìn thích quá!” | Video có nhiều nội dung | Không tạo khía cạnh |
| “Tuyệt vời!”, “Đỉnh!” | Bất kỳ | Không tạo khía cạnh |

Khía cạnh ẩn luôn có ý kiến nên không mang cảm xúc neutral. Danh mục VIDEO_QUALITY không dùng khía cạnh ẩn, chỉ gán khi bình luận nhắc đến video, clip, kênh, cách quay, cách dẫn hoặc người làm video. Mỗi khía cạnh ẩn phải ghi nguồn đã dùng là TITLE hoặc DESCRIPTION trong ô context_used.

# Chương 3. Khoanh đoạn văn bản

Ba loại đoạn cần khoanh là từ chỉ khía cạnh, ý kiến và bằng chứng. Mỗi đoạn phải liên tục và đúng nguyên văn. Hai đầu đoạn không có khoảng trắng, dấu câu hay emoji. Các ký hiệu [USER] và [PHONE] thay cho thông tin đã che, không đưa vào đoạn nào và không đoán nội dung bị che.

## 3.1. Từ chỉ khía cạnh

Khoanh cụm từ ngắn nhất gọi đúng tên điều được đánh giá. Không thay bằng từ đồng nghĩa, không thêm dấu cho chữ không dấu, không ghép các từ nằm ở hai chỗ khác nhau.

<!-- w 7.8 7.8 -->
*Bảng 7. Ranh giới của từ chỉ khía cạnh*

| Lấy | Không lấy |
|---|---|
| Danh từ chính và phần làm nên tên gọi, như “quán ăn”, “chợ đêm”, “giá phòng”, “phòng tắm” | Từ chỉ định “này”, “đó”, “kia”, “ấy”. Với “quán này” chỉ lấy “quán”. |
| Tên riêng đi liền sau, như “biển Nha Trang”, “chợ nổi Cái Răng” | Cụm chỉ nơi chốn, như “ở Bãi Cháy”. Với “Khách sạn ở Bãi Cháy đắt quá” chỉ lấy “Khách sạn”. |
| Tên hoạt động khi danh mục là ACTIVITY, như “tắm biển”, “đi cáp treo” | Động từ đứng trước khi danh mục không phải ACTIVITY. Với “đi Đà Lạt” chỉ lấy “Đà Lạt”. |
| Từ chỉ video hoặc người làm video khi danh mục là VIDEO_QUALITY, như “clip”, “cách quay”, “bạn”, “anh” | Từ chỉ sở hữu “của mình”, từ chỉ lượng “những”, “các”, “nhiều”, và con số. Với “vé 170k” chỉ lấy “vé”. |

**Hai khía cạnh dùng chung một từ.** Một từ có thể được khoanh cho nhiều khía cạnh nếu các khía cạnh đó khác danh mục. Câu “Bãi tắm đẹp và sạch” có hai khía cạnh là SCENERY (đẹp) và ENVIRONMENT (sạch). Cả hai đều khoanh “Bãi tắm”.

**Một từ xuất hiện nhiều lần trong bình luận.** Làm theo hai bước sau.

1. Khoanh từ nằm trong bằng chứng của khía cạnh đang gán. Với “Phòng sạch. Phòng hơi nhỏ.” khi gán ý “hơi nhỏ” thì khoanh từ “Phòng” ở câu thứ hai.
2. Nếu từ đó lặp lại ngay trong một bằng chứng, công cụ sẽ hiểu là lần xuất hiện đầu tiên. Khi cần chọn lần sau, khoanh thêm vài từ liền kề để phân biệt. Với “So với quán đầu chợ thì quán cuối chợ ngon hơn”, nơi được khen là quán thứ hai, nên khoanh “quán cuối chợ” thay vì chỉ khoanh “quán”. Đây là ngoại lệ duy nhất được lấy thêm cụm chỉ nơi chốn so với Bảng 7.

## 3.2. Ý kiến

Khoanh đoạn ngắn nhất nhưng vẫn giữ đúng ý khen chê.

<!-- w 7.8 7.8 -->
*Bảng 8. Ranh giới của ý kiến*

| Lấy | Không lấy |
|---|---|
| Từ phủ định, như “không đẹp”, “hông ngon” | Dấu câu và emoji |
| Từ chỉ mức độ đi liền, như “rất”, “khá”, “hơi”, “quá”, “lắm”, “cực”, “siêu”, “ghê” | Từ đệm cuối câu, như “ạ”, “nhé”, “nha”, “luôn”, “thế”, “đấy”, “vậy”, “á”, “nè”, “hà” |
| Từ nhấn mạnh của địa phương, như “ngon dữ thần”, “đẹp mê” | Từ “cũng” và từ chỉ khía cạnh, như “cảnh”, “view”, “giá” |
| Từ so sánh, như “sạch hơn” | Phần nêu lý do bắt đầu bằng “vì”, “do”, “nên” |

Một số điểm cần lưu ý.

- Hai lời đánh giá nối bằng “và”, “nhưng”, “mà” hoặc dấu phẩy được khoanh thành hai ý kiến. Câu “Phòng thoáng mát và rất thoải mái” có hai ý kiến là “thoáng mát” và “rất thoải mái”.
- Với lời khuyên, khoanh phần khuyên, như “nên đi một lần”.
- Cụm cố định như “cũng được” được giữ nguyên, vì bỏ “cũng” sẽ làm đổi nghĩa.
- Khía cạnh neutral không có ý kiến. Không khoanh cả câu thành ý kiến chỉ để cho đủ thành phần.

## 3.3. Bằng chứng

Bằng chứng là phần bình luận cho thấy vì sao bạn gán khía cạnh đó. Mỗi khía cạnh phải có ít nhất một bằng chứng. Bằng chứng luôn lấy từ bình luận, không lấy từ tiêu đề hay mô tả video.

**Cách khoanh thông thường.** Khoanh một mệnh đề có cả từ chỉ khía cạnh và ý kiến. Nếu câu có nhiều mệnh đề, chỉ khoanh mệnh đề liên quan, không khoanh cả câu.

<!-- w 4.6 4.9 6.1 -->
| Trường hợp | Bình luận | Bằng chứng |
|---|---|---|
| Câu có nhiều mệnh đề | “Phòng sạch nhưng đồ ăn dở” | “Phòng sạch” cho khía cạnh về phòng, “đồ ăn dở” cho khía cạnh về món ăn |
| Nhiều khía cạnh trong một mệnh đề | “Bãi tắm đẹp và sạch” | Cả hai khía cạnh dùng chung “Bãi tắm đẹp và sạch” |
| Khía cạnh neutral | “Vé cáp treo giờ là 800 nghìn.” | Mệnh đề nêu thông tin, ở đây là cả câu |
| Khía cạnh ẩn | “Đi một lần là mê luôn.” | Mệnh đề chứa ý kiến, ở đây là cả câu |

**Khi nào cần khoanh dài hơn.** Trong sáu trường hợp sau, một mệnh đề có thể chưa đủ để hiểu đúng ý người viết, nên cần khoanh đủ các phần được nêu.

<!-- w 4.6 4.4 6.6 -->
| Trường hợp | Cần khoanh đủ | Ví dụ khoanh cả câu |
|---|---|---|
| Mỉa mai | Lời khen bề ngoài và sự việc trái ngược | “Dịch vụ tuyệt vời thật, chờ nhận phòng hai tiếng.” |
| Hàm ý | Phần kể sự việc dẫn đến đánh giá | “Gọi món từ 6 giờ, 8 giờ vẫn chưa có đồ ăn.” |
| Trích lời người khác | Lời được trích và ý của người viết | “Ai cũng bảo quán này ngon, mình ăn thấy dở.” |
| So sánh trước đây với hiện nay | Cả hai thời điểm | “Hồi trước biển sạch, giờ đầy rác.” |
| Có nêu lý do hoặc nơi được so sánh | Cả lý do hoặc nơi đó | “Biển ở đây sạch hơn biển Vũng Tàu.” |
| Từ chỉ khía cạnh và ý kiến nằm xa nhau hoặc ở hai mệnh đề | Đoạn chứa cả hai | “Quán này mình ghé hôm lễ, nói chung là ngon.” |

# Chương 4. Danh mục khía cạnh

Mỗi khía cạnh nhận đúng một trong 18 mã. Mục 4.1 trình bày cách chọn, các mục sau trình bày từng mã theo cùng thứ tự gồm định nghĩa, ví dụ và phần phân biệt với mã dễ nhầm. Bảng dưới đây cho cái nhìn chung về 18 mã, xếp theo 13 nhóm.

<!-- w 6.2 4.8 4.6 -->
| Nhóm | Mã cần chọn | Bình luận nói về |
|---|---|---|
| Đánh giá tổng thể (OVERALL) | OVERALL | Cả điểm đến hoặc cả chuyến đi |
| Thiên nhiên, môi trường (NATURE_ENVIRONMENT) | SCENERY, WEATHER, ENVIRONMENT | Cảnh đẹp, thời tiết, vệ sinh và không khí nơi công cộng |
| Điểm tham quan (ATTRACTION) | ATTRACTION | Nơi cụ thể có đáng ghé không, quy mô và tiện nghi của nơi đó |
| Giao thông (TRANSPORTATION) | TRANSPORT, LOCATION | Đường, xe và tàu, vị trí và khoảng cách |
| Lưu trú (ACCOMMODATION) | ACCOMMODATION, CLEANLINESS, FACILITIES | Chất lượng chung, độ sạch, tiện nghi của nơi lưu trú |
| Ẩm thực (FOOD) | FOOD | Món ăn, thức uống, quán ăn |
| Chất lượng phục vụ (SERVICE_QUALITY) | SERVICE_QUALITY | Thái độ và cách phục vụ |
| Giá cả (PRICE) | PRICE | Giá cả, đắt hay rẻ |
| Hoạt động (ACTIVITIES) | ACTIVITY | Hoạt động, trải nghiệm đã tham gia |
| An toàn (SAFETY) | SAFETY | Nguy hiểm, lừa đảo, tai nạn |
| Mức độ đông đúc (CROWD) | CROWDING | Đông, vắng, xếp hàng |
| Văn hóa địa phương (LOCAL_CULTURE) | LOCAL_CULTURE | Phong tục, lễ hội, người dân địa phương nói chung |
| Chất lượng video (VIDEO_QUALITY) | VIDEO_QUALITY | Video và người làm video |

Người gán chỉ chọn mã ở cột giữa, nhóm được suy ra tự động. Khi đang gán, có thể tra nhanh 18 mã ở Phụ lục A.

## 4.1. Cách chọn danh mục

Xem từ đánh giá trước, xem đối tượng sau.

1. **Từ đánh giá cho biết thuộc tính** thì chọn theo thuộc tính. “Ngon” là FOOD, “đắt” và “rẻ” là PRICE, “đông” là CROWDING, “sạch” và “bẩn” chọn theo nơi chốn ở Bảng 10.
2. **Từ đánh giá chung** như “tuyệt”, “thích”, “đáng đi”, “ổn” thì chọn theo loại đối tượng. Cả điểm đến là OVERALL, điểm tham quan có tên là ATTRACTION, nơi lưu trú là ACCOMMODATION, món ăn là FOOD, hoạt động là ACTIVITY, xe, tàu và đường là TRANSPORT.
3. **Từ “đẹp”** chọn theo điều được khen. Cảnh là SCENERY, nơi lưu trú là ACCOMMODATION, xe và tàu là TRANSPORT, món ăn là FOOD, video là VIDEO_QUALITY. Khen người trong video đẹp thì không gán.
4. **Vẫn còn hai mã phù hợp** thì chọn mã cụ thể hơn thay cho OVERALL, và chọn NEEDS_ADJUDICATION.

Trường hợp không mã nào phù hợp, không tự đặt mã mới và không gán tạm vào mã gần giống. Bỏ riêng ý đó, chọn NEEDS_ADJUDICATION và ghi “TAXONOMY: mô tả ngắn”. Một ví dụ là lời chê tiện nghi của quán ăn, hiện chưa có mã tương ứng.

## 4.2. OVERALL (đánh giá tổng thể)

**Định nghĩa.** Đánh giá chung về điểm đến hoặc chuyến đi, không chỉ ra thuộc tính cụ thể.

**Ví dụ.** “Đà Lạt đáng quay lại thật sự.” “Mê Đà Lạt luôn.” “Đà Lạt yên bình hơn Sa Pa.”

**Phân biệt.** Lời khen chung đứng ngay sau một lời khen cụ thể là ý kiến thứ hai của cùng khía cạnh. Câu “Phố về đêm đẹp quá, thật tuyệt vời” chỉ có một khía cạnh SCENERY, không thêm OVERALL.

## 4.3. SCENERY (cảnh quan)

**Định nghĩa.** Vẻ đẹp hoặc đặc điểm nhìn thấy được của cảnh quan, phong cảnh, tầm nhìn.

**Ví dụ.** “Ruộng bậc thang Sa Pa đẹp mê.” “Phong cảnh Đà Lạt thơ mộng.”

<!-- w 6 4.2 5.4 -->
*Bảng 9. Phân biệt SCENERY với các mã dễ nhầm*

| Bình luận | Danh mục | Lý do |
|---|---|---|
| “Hạ Long đẹp.” | SCENERY | Tên địa danh kèm “đẹp” mặc định là khen cảnh. |
| “Hạ Long đẹp, lần sau sẽ quay lại.” | OVERALL | Cả câu là đánh giá chung về trải nghiệm. |
| “Cảnh hồ Xuân Hương về đêm rất đẹp.” | SCENERY | Có từ chỉ cảnh như “cảnh”, “view”, “về đêm”, “hoàng hôn”. |
| “Hồ Xuân Hương là chỗ nhất định phải ghé.” | ATTRACTION | Nhận xét nơi này đáng ghé thăm. |
| “Resort view biển đẹp.” | SCENERY | Khen cảnh nhìn từ nơi lưu trú. Đối tượng là SERVICE. |
| “Resort đẹp quá.” | ACCOMMODATION | Khen chính nơi lưu trú. |

## 4.4. WEATHER (thời tiết)

**Định nghĩa.** Thời tiết, khí hậu trong trải nghiệm du lịch.

**Ví dụ.** “Sa Pa tháng 12 lạnh buốt.” “Mọi người bảo Sa Pa lạnh, nhưng mình thấy dễ chịu.”

## 4.5. ENVIRONMENT (môi trường)

**Định nghĩa.** Vệ sinh nơi công cộng, rác, ô nhiễm, không khí, tiếng ồn nơi công cộng.

**Ví dụ.** “Bãi biển nhiều rác quá.” “Không khí ở đây trong lành.” “Bên trong tháp ám khói đen.”

**Phân biệt.** Lời khen chê sạch bẩn được chọn mã theo nơi chốn.

<!-- w 6 4.2 5.4 -->
*Bảng 10. Chọn mã cho nhận xét về vệ sinh*

| Nơi được nhận xét | Danh mục và đối tượng | Ví dụ |
|---|---|---|
| Bãi biển, đường phố, sông, khu tham quan | ENVIRONMENT, DESTINATION | “Nước biển đục, nhiều rác.” |
| Cơ sở lưu trú | CLEANLINESS, SERVICE | “Phòng tắm khách sạn có mùi.” |
| Xe, tàu | TRANSPORT, SERVICE | “Tàu của hãng này sạch sẽ.” |
| Quán ăn, món ăn của quán | FOOD, SERVICE | “Quán bẩn quá.” |

Điều gây nguy hiểm cho người như nước xiết, đỉa, sứa thuộc SAFETY. Câu “Sông nhiều rác, lại có đỉa” có hai khía cạnh ENVIRONMENT và SAFETY.

## 4.6. ATTRACTION (điểm tham quan)

**Định nghĩa.** Điểm tham quan, di tích, công trình hoặc khu vui chơi cụ thể, được đánh giá là đáng hoặc không đáng ghé. Quy mô, đặc điểm và tiện nghi của điểm tham quan cũng thuộc mã này.

**Ví dụ.** “Tháp Bà Ponagar đáng ghé.” “Chợ nổi Cái Răng nên đi một lần.” “Quảng trường gì mà rộng thế!”

<!-- w 6 4.2 5.4 -->
*Bảng 11. Phân biệt ATTRACTION, ACTIVITY và LOCAL_CULTURE*

| Bình luận | Danh mục | Điều được đánh giá |
|---|---|---|
| “Chợ nổi Cái Răng nên đi một lần.” | ATTRACTION | Nơi chốn |
| “Đi xuồng ra chợ nổi rất thú vị.” | ACTIVITY | Việc làm tại nơi đó |
| “Văn hóa mua bán trên sông của miền Tây đặc sắc.” | LOCAL_CULTURE | Bản sắc, phong tục, con người |

## 4.7. TRANSPORT (đi lại)

**Định nghĩa.** Phương tiện và trải nghiệm di chuyển, đường sá, chỗ đỗ xe. Tiện nghi trên xe, tàu và bến, độ sạch của xe và tàu cũng thuộc mã này.

**Ví dụ.** “Đường đèo nhiều ổ gà.” “Grab ở Nha Trang tiện.” “Đường xa thật.”

**Phân biệt.** Chê đường xấu, xa hay khó đi là TRANSPORT. Chê đường sá, xe cộ nguy hiểm là SAFETY. Với du thuyền, nhận xét con tàu hoặc chuyến tàu là TRANSPORT, còn nhận xét phòng ngủ trên tàu là ACCOMMODATION.

## 4.8. LOCATION (vị trí)

**Định nghĩa.** Vị trí hoặc khoảng cách của một địa điểm, cơ sở.

**Ví dụ.** “Khách sạn ngay sát phố cổ.” “Khách sạn cách biển 500 mét.”

**Phân biệt.** Không gán TRANSPORT chỉ vì bình luận nêu khoảng cách. Câu “Khách sạn gần biển, đi taxi ra trung tâm khá nhanh” có hai khía cạnh, trong đó “gần biển” là LOCATION và việc đi taxi là TRANSPORT.

## 4.9. ACCOMMODATION (lưu trú)

**Định nghĩa.** Chất lượng chung của khách sạn, homestay, resort, phòng nghỉ.

**Ví dụ.** “Phòng homestay ấm cúng.” “Homestay xinh xắn.”

**Phân biệt.** Vệ sinh, tiện nghi, giá và cảnh nhìn ra ngoài có mã riêng. Câu “Phòng sạch sẽ nhưng giá cao” có hai khía cạnh CLEANLINESS và PRICE. Không thêm ACCOMMODATION nếu câu không có nhận xét nào khác về phòng.

## 4.10. CLEANLINESS (vệ sinh nơi lưu trú)

**Định nghĩa.** Mức độ sạch sẽ của cơ sở lưu trú. Vệ sinh ở nơi khác xem bảng ở mục 4.5.

**Ví dụ.** “Phòng tắm rất bẩn.”

## 4.11. FACILITIES (tiện nghi nơi lưu trú)

**Định nghĩa.** Cơ sở vật chất, trang thiết bị, tiện nghi của cơ sở lưu trú.

**Ví dụ.** “Hồ bơi resort rộng.” “Mất nước cả buổi.”

**Phân biệt.** Mã này chỉ dùng cho nơi lưu trú. Tiện nghi của khu tham quan là ATTRACTION. Bãi đỗ xe, tiện nghi trên xe và tàu là TRANSPORT.

## 4.12. FOOD (ẩm thực)

**Định nghĩa.** Hương vị, chất lượng, độ đa dạng, vệ sinh của món ăn, thức uống và quán ăn.

**Ví dụ.** “Bánh xèo ngon.” “Hải sản ở chợ không tươi.”

**Phân biệt.** Khen cảnh nhìn từ quán là SCENERY. Câu “Nhà hàng hải sản ven biển có view rất đẹp” không có nhận xét về món ăn nên chỉ gán SCENERY.

## 4.13. SERVICE_QUALITY (chất lượng phục vụ)

**Định nghĩa.** Thái độ và cách phục vụ của nhân viên, hướng dẫn viên, tài xế, người bán hàng.

**Ví dụ.** “Nhân viên resort nhiệt tình.” “Cô bán hàng ở chợ nói thách.”

**Phân biệt.** Người dân nói chung, không đang phục vụ du khách, thuộc LOCAL_CULTURE. Câu “Người Đà Lạt nói chuyện nhẹ nhàng” là LOCAL_CULTURE.

## 4.14. PRICE (giá cả)

**Định nghĩa.** Giá cả, chi phí, nhận xét đắt rẻ hoặc đáng tiền.

**Ví dụ.** “Vé cáp treo hơi mắc.” “Phú Quốc cái gì cũng đắt.”

<!-- w 6 4.4 5.2 -->
*Bảng 12. Phân biệt PRICE với SERVICE_QUALITY*

| Bình luận | Danh mục | Điều bị chê |
|---|---|---|
| “Đồ ăn chặt chém.”, “Bãi biển chặt chém.” | PRICE | Giá, hàng hóa hoặc nơi chốn |
| “Người bán hàng chặt chém.” | SERVICE_QUALITY | Hành vi của người bán |
| “Bán mắc mà còn quát khách.” | PRICE và SERVICE_QUALITY | Cả giá lẫn thái độ, tạo hai khía cạnh |

## 4.15. ACTIVITY (hoạt động)

**Định nghĩa.** Hoạt động hoặc trải nghiệm du lịch cụ thể.

**Ví dụ.** “Chèo SUP ở vịnh rất thích.” “Trekking Sa Pa mệt nhưng vui.” Cách phân biệt với ATTRACTION xem mục 4.6.

## 4.16. SAFETY (an toàn)

**Định nghĩa.** An ninh, lừa đảo, trộm cắp, nguy cơ tai nạn, điều gây hại cho người.

**Ví dụ.** “Đi đêm ở đây khá yên tâm.” “Đường đèo lên Sa Pa khá nguy hiểm.” Câu “Nhà xe chạy ẩu” cũng là SAFETY, với đối tượng SERVICE vì nói về một nhà xe cụ thể. Cách phân biệt với ENVIRONMENT xem mục 4.5, với TRANSPORT xem mục 4.7.

## 4.17. CROWDING (mức độ đông đúc)

**Định nghĩa.** Mức độ đông hay vắng, chen chúc, xếp hàng, quá tải.

**Ví dụ.** “Phố cổ cuối tuần đông nghẹt.” Câu “Bãi biển đông quá nên tắm không thoải mái” có hai khía cạnh là CROWDING và ACTIVITY.

## 4.18. LOCAL_CULTURE (văn hóa địa phương)

**Định nghĩa.** Phong tục, lễ hội, bản sắc, đời sống và sự thân thiện của người dân địa phương.

**Ví dụ.** “Người dân miền Tây hiếu khách.” “Festival Hoa Đà Lạt đặc sắc.” Cách phân biệt với SERVICE_QUALITY xem mục 4.13.

## 4.19. VIDEO_QUALITY (chất lượng video)

**Định nghĩa.** Hình ảnh, âm thanh, cách quay, cách dựng, nội dung, tính hữu ích của video và cách dẫn của người làm video.

**Ví dụ.** “Video quay mượt, nhạc hay.” “Bạn review kỹ, thông tin chi tiết.”

<!-- w 6.6 4.8 4.2 -->
*Bảng 13. Phân biệt nhận xét về video và về điểm đến*

| Bình luận | Cách gán | Lý do |
|---|---|---|
| “Video đẹp quá!” | VIDEO_QUALITY, positive | Khen video. |
| “Cảnh trong video đẹp quá!” | SCENERY, positive | Khen cảnh. |
| “Quay flycam đẹp thật, vịnh Hạ Long hùng vĩ.” | VIDEO_QUALITY, positive và SCENERY, positive | Khen cả hai. |
| “Nhờ video của bạn mà mình đi Đà Lạt rất suôn sẻ.” | VIDEO_QUALITY, positive | Khen video hữu ích, không đánh giá Đà Lạt. |
| “Anh dẫn duyên, nói dễ hiểu.” | VIDEO_QUALITY, positive | Khen cách dẫn. |
| “Đẹp quá chị Mai ơi!” | Không tạo khía cạnh | Không rõ khen người hay khen cảnh. |

# Chương 5. Đối tượng, cảm xúc và thông tin bổ sung

Chương 4 giúp chọn danh mục. Chương này hướng dẫn phần còn lại, gồm đối tượng và cảm xúc của từng khía cạnh (mục 5.1 và 5.2), rồi các nhãn chung cho cả bình luận (mục 5.3 và 5.4).

## 5.1. Đối tượng

Đối tượng cho biết lời nhận xét hướng tới đâu. Mỗi khía cạnh có đúng một đối tượng. Chọn theo điều được nhận xét, không chọn theo tên điểm đến có trong câu. Khi bình luận viết “quán này” hay “homestay này”, tiêu đề video cho biết đó là cơ sở nào.

- **DESTINATION** dùng khi nói về đặc điểm chung của điểm đến như cảnh, thời tiết, người dân, ẩm thực của vùng, mặt bằng giá và các điểm tham quan.
- **SERVICE** dùng khi nói về một cơ sở, sản phẩm hoặc một lần dùng dịch vụ cụ thể như khách sạn, quán ăn, nhà xe, tour, nhân viên.
- **VIDEO** dùng khi nói về video hoặc người làm video. VIDEO luôn đi với danh mục VIDEO_QUALITY, và ngược lại.

Với các danh mục có thể nhận cả hai đối tượng, xem bảng sau.

<!-- w 3.6 6 6 -->
*Bảng 14. Chọn giữa DESTINATION và SERVICE*

| Danh mục | DESTINATION | SERVICE |
|---|---|---|
| FOOD | “Hải sản ở đây tươi.” | “Quán này nướng ngon.” |
| PRICE | “Ở đây cái gì cũng đắt.” “Vé cáp treo hơi mắc.” | “Homestay này giá mềm.” “Giá phòng khá cao.” |
| TRANSPORT | “Đường đèo nhiều ổ gà.” | “Tàu của hãng này sạch sẽ.” |
| ACTIVITY | “Tắm biển ở đây thích lắm.” | “Tour lặn ngắm san hô vui lắm.” |
| LOCATION | “Bản Cát Cát gần trung tâm Sa Pa.” | “Khách sạn ngay sát phố cổ.” |
| SAFETY | “Đường đèo lên Sa Pa khá nguy hiểm.” | “Nhà xe chạy ẩu.” |
| CROWDING | “Phố cổ cuối tuần đông nghẹt.” | “Quán này đông nghẹt.” |
| SCENERY | “Phong cảnh Đà Lạt thơ mộng.” | “Homestay này view đẹp.” |

Giá vé điểm tham quan như cáp treo hoặc khu vui chơi là DESTINATION. Khu vui chơi có bán vé vẫn là DESTINATION khi được đánh giá như một điểm tham quan. Các mã không có trong Bảng 14 thường chỉ đi với một đối tượng. OVERALL, WEATHER, ENVIRONMENT, ATTRACTION và LOCAL_CULTURE đi với DESTINATION. ACCOMMODATION, CLEANLINESS, FACILITIES và SERVICE_QUALITY đi với SERVICE. VIDEO_QUALITY luôn đi với VIDEO.

Nếu vẫn không phân định được giữa DESTINATION và SERVICE, chọn DESTINATION và chọn NEEDS_ADJUDICATION.

## 5.2. Cảm xúc

<!-- w 2.9 6.4 6.3 -->
*Bảng 15. Năm nhãn cảm xúc của khía cạnh*

| Nhãn | Khi nào dùng | Ví dụ |
|---|---|---|
| positive | Khen, hài lòng, yêu thích, khuyên nên đi | “Nhân viên phục vụ nhiệt tình.” |
| negative | Chê, thất vọng, phàn nàn | “Bãi biển quá đông.” |
| neutral | Câu kể nêu thông tin, không thể hiện khen chê | “Khách sạn cách trung tâm 2 km.” |
| mixed | Cùng một khía cạnh có cả khen lẫn chê | “Phòng homestay thoáng nhưng hơi nhỏ.” |
| undetermined | Biết khía cạnh, thấy có thái độ nhưng không rõ khen hay chê | “Đà Lạt dạo này thật sự không biết nói sao.” |

Mỗi ý kiến cũng có cảm xúc riêng, nhận positive, negative hoặc undetermined. Cảm xúc của khía cạnh phải khớp với cảm xúc của các ý kiến nối với nó.

- Khía cạnh **positive** hoặc **negative** có ít nhất một ý kiến, và mọi ý kiến cùng chiều.
- Khía cạnh **mixed** có ít nhất một ý kiến positive và một ý kiến negative.
- Khía cạnh **neutral** không có ý kiến.
- Khía cạnh **undetermined** không có ý kiến, hoặc mọi ý kiến đều undetermined.

**Không nhầm mixed với hai khía cạnh khác nhau.** Câu “Sa Pa đẹp nhưng giá homestay mắc quá” khen cảnh và chê giá, đó là hai khía cạnh. Câu “Phòng sạch sẽ, thoáng mát nhưng hơi nhỏ” có khía cạnh CLEANLINESS positive với ý kiến “sạch sẽ”, và khía cạnh ACCOMMODATION mixed với hai ý kiến “thoáng mát” và “hơi nhỏ”.

**Không dùng neutral hoặc undetermined khi không hiểu câu.** Neutral dành cho thông tin rõ ràng. Undetermined dành cho thái độ có thật nhưng chưa rõ chiều. Nếu không xác định được khía cạnh thì không tạo khía cạnh.

**Từ mô tả như “rộng”, “xa”, “đông”, “vắng”, “lạnh”, “cũ”** không tự cho biết khen hay chê. Xem dấu hiệu trong câu.

<!-- w 7.4 3.2 5 -->
*Bảng 16. Chọn cảm xúc cho từ mô tả và từ mức trung bình*

| Bình luận | Cảm xúc | Lý do |
|---|---|---|
| “Cách trung tâm 3 km.” | neutral | Chỉ nêu sự việc |
| “Cuối tuần khách đông hơn ngày thường.” | neutral | Chỉ nêu sự việc |
| “Xa quá, đi mệt.” | negative | Có lời than phiền |
| “Đông nghẹt, chen không nổi.” | negative | Có lời than phiền |
| “Đông vui, nhộn nhịp.” | positive | Có lời khen |
| “Lạnh mà thích.” | positive | Có lời khen |
| “Quảng trường gì mà rộng thế!” | undetermined | Có thái độ, không rõ khen hay chê |
| “Giá vậy là ok rồi.” | positive | Chấp nhận, hài lòng |
| “Đồn ngon lắm, ăn thấy cũng tạm.” | negative | Thất vọng so với kỳ vọng |
| “Đồ ăn bình thường.” “Quán này cũng được.” | undetermined | Không đủ căn cứ để biết khen hay chê |

Các cụm mức trung bình như “bình thường”, “tạm được”, “cũng được”, “ok”, “ổn” là lời đánh giá nên không gán neutral. Có ý chấp nhận, hài lòng thì gán positive. Thất vọng so với kỳ vọng thì gán negative. Không đủ căn cứ thì gán undetermined. Cách nói “quá đông”, “đông quá” là than phiền nên gán negative. Từ chỉ tình trạng xấu như “rêu mốc”, “xuống cấp” cũng là negative.

## 5.3. Loại bình luận

Mỗi bình luận nhận một giá trị comment_type. Sau khi gán hết các khía cạnh, đọc bảng từ trên xuống và chọn dòng đầu tiên đúng.

<!-- w 0.9 6.9 3.6 4.2 -->
*Bảng 17. Chọn loại bình luận*

| | Điều kiện | Loại | Ví dụ |
|---|---|---|---|
| 1 | Có khía cạnh về điểm đến hoặc dịch vụ mang cảm xúc khác neutral | OPINION | “Biển Nha Trang sạch.” |
| 2 | Có khía cạnh về video | VIDEO_OPINION | “Video hay quá, homestay này giá bao nhiêu?” |
| 3 | Có khía cạnh, tất cả đều neutral | INFORMATION | “Vé cáp treo giờ là 800 nghìn.” |
| 4 | Không có khía cạnh và có câu hỏi thông tin | QUESTION | “Đi từ Hà Nội lên Sa Pa mất bao lâu?” |
| 5 | Các trường hợp còn lại | OTHER | “Cảm ơn bạn.” “Mình đi rồi.” |

QUESTION và OTHER luôn không có khía cạnh. Với QUESTION, ghi danh mục được hỏi vào ô question_aspects. Câu “Tháng 3 đi Sa Pa có lạnh không?” ghi WEATHER. Nếu không xác định được danh mục thì để trống. Các loại khác luôn để trống ô này.

## 5.4. Các thông tin bổ sung

**Nguồn ngữ cảnh (context_used).** Ghi TITLE hoặc DESCRIPTION khi phải nhờ tiêu đề hoặc mô tả mới gán được nhãn. Khía cạnh ẩn luôn phải ghi. Với khía cạnh tường minh, chỉ ghi khi bỏ ngữ cảnh đi thì nhãn sẽ khác. Với “Ở đây biển đẹp thật”, từ chỉ khía cạnh là “biển” nên đây là khía cạnh tường minh. Trong giai đoạn này không chọn TRANSCRIPT và để trống ô transcript_segment_ids.

**Mỉa mai (sarcasm).** Chọn YES khi bình luận có đủ lời khen bề ngoài và sự việc trái ngược. Các trường hợp còn lại chọn NO. Xem mục 6.2.

**Dấu hiệu phương ngữ (dialect_markers).** Chọn NORTH, CENTRAL hoặc SOUTH khi bình luận có từ địa phương của một miền, MIXED khi có từ của hai miền trở lên, và NONE khi không có. Chép các từ đó vào ô dialect_terms, viết thường, đúng như trong bình luận.

<!-- w 2.6 7.4 5.6 -->
*Bảng 18. Từ địa phương thường gặp*

| Nhãn | Từ | Không tính |
|---|---|---|
| SOUTH | mắc (đắt), hông, hổng (không), dữ thần, dữ dằn (rất), quá trời, rẻ rề, bự, vô (vào), thiệt (thật), tui, nè, ổng, bả, dìa (về) | “mắc” trong “mắc kẹt”, “vô” trong “vô cùng”, “thiệt” trong “thiệt hại” |
| CENTRAL | răng (sao), rứa (thế), mô (đâu), tê (kia), ni (này), nớ (đó), chừ (giờ), mạ (mẹ), chi (gì), hỉ, hè (nhỉ) | “mô” trong “mô tả”, “chi” trong “chi phí”, “hè” trong “mùa hè”, tên riêng như “Cái Răng” |
| NORTH | nhỉ, thế, đấy, cơ (từ đệm cuối câu), giời, chứ lị, dưng mà | “thế” trong “thế giới”, “thế nào”, “cơ” trong “cơ hội” |

Từ viết tắt trên mạng như “k”, “đc” và từ lóng chung như “đỉnh”, “xịn”, “chill” không phải từ địa phương. Từ địa phương chưa có trong bảng vẫn được ghi lại. Nhãn này chỉ mô tả ngôn ngữ của bình luận, không dùng để suy ra quê quán của người viết và không chọn theo miền của điểm đến.

# Chương 6. Các trường hợp khó

## 6.1. Câu hỏi

Câu chỉ hỏi thông tin không tạo khía cạnh và không gán neutral. Câu “Khách sạn này có gần biển không?” là QUESTION, danh mục được hỏi là LOCATION.

Câu hỏi có ý khen chê được gán như ý kiến. “Sao giá vé cáp treo Fansipan đắt vậy?” là PRICE, DESTINATION, negative với ý kiến “đắt”. “Khách sạn tên gì mà đẹp thế?” cũng là ý kiến.

Câu hỏi chỉ nêu điều quan sát được, như “Sao hôm nay vắng thế nhỉ?”, là QUESTION và không tạo khía cạnh. Câu cảm thán như “Quảng trường gì mà rộng thế!” không phải câu hỏi.

## 6.2. Mỉa mai

Gán theo ý thật của người viết, không theo nghĩa đen. Ý kiến là phần kể sự việc thật, không phải lời khen bề ngoài. Bằng chứng gồm cả hai phần.

> “Đúng là thiên đường du lịch, bãi biển đông đến mức không nhúc nhích nổi!”

Bình luận trên có từ chỉ khía cạnh “bãi biển”, danh mục CROWDING, cảm xúc negative, ý kiến “đông đến mức không nhúc nhích nổi”, bằng chứng là cả câu và sarcasm là YES.

<!-- w 6.4 5 4.2 -->
*Bảng 19. Nhận biết mỉa mai*

| Bình luận | Cách gán | Lý do |
|---|---|---|
| “Dịch vụ tuyệt vời thật, chờ nhận phòng hai tiếng.” | SERVICE_QUALITY, negative, YES | Lời khen trái với sự việc |
| “Phòng sạch sẽ ghê, bụi bám đầy.” | CLEANLINESS, negative, YES | Lời khen trái với sự việc |
| “Khách sạn tuyệt vời, nhân viên hỗ trợ rất nhanh.” | positive cho từng khía cạnh, NO | Khen thật |
| “Đỉnh cao luôn!” | Không tạo khía cạnh, NO. Chỉ chọn NEEDS_ADJUDICATION khi có dấu hiệu cụ thể của mỉa mai | Có thể mỉa mai nhưng thiếu căn cứ |

Từ cường điệu hoặc emoji 🙂 đứng một mình chưa đủ để kết luận mỉa mai.

## 6.3. Khen chê gián tiếp

Người viết có thể khen chê qua việc kể sự việc mà không dùng từ đánh giá. Gán bình thường khi biết rõ khía cạnh và thái độ. Khoanh đúng chữ trong bình luận, không viết lại ý suy ra.

<!-- w 5.8 5 4.8 -->
*Bảng 20. Ví dụ về hàm ý*

| Bình luận | Cách gán | Ghi chú |
|---|---|---|
| “Lên Sa Pa cuối tuần mà tìm mãi không có chỗ đậu xe.” | TRANSPORT, negative | Đỗ xe bất tiện |
| “Giá này thì chắc lần sau mình chọn chỗ khác.” | PRICE, negative | Không hài lòng về giá |
| “Phòng nhỏ đến mức mở vali cũng khó.” | ACCOMMODATION, negative | Phòng chật |
| “Khách sạn xa phố cổ, tối muốn đi chơi cũng ngại.” | LOCATION, negative | Vị trí bất tiện |
| “Cảnh bên dưới lộn xộn, nên quy hoạch lại.” | SCENERY, negative | Có nhận xét hiện trạng |
| “Âm thanh rè quá, mua mic đi.” | VIDEO_QUALITY, negative | Ý kiến là “rè quá” |
| “Đi một lần là đủ rồi.” | Không tạo khía cạnh nếu không rõ đối tượng | Chưa rõ nói về điều gì |
| “Mới 9 giờ tối mà hàng quán đã đóng gần hết.” | Gán tạm, chọn NEEDS_ADJUDICATION | Phân vân giữa SERVICE_QUALITY và LOCAL_CULTURE |

## 6.4. Kể lại lời người khác

Chỉ gán ý kiến của chính người bình luận. Lời thuật lại và danh tiếng không phải ý kiến của người viết, trừ khi người viết xác nhận. Nếu người viết phản bác, gán theo ý của người viết. Nếu không rõ lời đó là của ai, chọn NEEDS_ADJUDICATION.

<!-- w 7.4 8.2 -->
*Bảng 21. Xử lý lời trích dẫn*

| Bình luận | Cách gán |
|---|---|
| “Bạn mình bảo biển Phú Quốc đẹp lắm.” | Không tạo khía cạnh, vì chỉ thuật lại |
| “Bạn mình bảo biển Phú Quốc đẹp lắm, đi rồi mới thấy đúng thật.” | SCENERY, positive. Ý kiến là “đúng thật”, bằng chứng gồm cả hai phần |
| “Chủ khách sạn bảo phòng sạch, nhưng mình thấy bụi đầy.” | CLEANLINESS, negative. Ý kiến là “bụi đầy” |
| “Bạn mình bảo giá đắt, mình thấy cũng hợp lý.” | PRICE, positive. Ý kiến là “hợp lý” |
| “Có người khen, có người chê.” | Không tạo khía cạnh |

## 6.5. So sánh

- **So sánh hai nơi.** Chỉ gán cho nơi thuộc phạm vi được nhận xét trực tiếp. Câu “Biển Phú Quốc sạch hơn biển Vũng Tàu nhiều” là ENVIRONMENT, positive cho “Biển Phú Quốc”. Câu “Đà Lạt yên bình hơn Sa Pa” chỉ gán cho Đà Lạt, không suy ra lời chê Sa Pa.
- **Chỉ nêu nơi ngoài phạm vi.** Câu dạng “Nơi khác không sánh được” không nêu điểm đến của đề tài nên không gán.
- **So sánh trước đây với hiện nay.** Cảm xúc theo ý kiến về hiện nay, không gán mixed. Câu “Hồi trước nước trong, giờ toàn rác” là ENVIRONMENT, negative với ý kiến “toàn rác” và bằng chứng gồm cả hai phần. Nếu bình luận chỉ nói về quá khứ thì gán như bình thường.

## 6.6. Bình luận về người trong video

<!-- w 7 8.6 -->
*Bảng 22. Bình luận về người và nội dung trong video*

| Bình luận | Cách gán |
|---|---|
| “Chị xinh quá.” “Anh này ăn khỏe thật.” | Không tạo khía cạnh, OTHER, vì nói về ngoại hình và thói quen |
| “Cô bán hàng trong clip dễ thương ghê.” | SERVICE_QUALITY, SERVICE, positive, vì người bán phục vụ du khách |
| “MC nói sai rồi, phố này chưa từng có tuyết.” | VIDEO_QUALITY, negative với từ chỉ khía cạnh “MC”, và WEATHER, neutral với từ chỉ khía cạnh “tuyết”. Loại bình luận là VIDEO_OPINION |
| “Clip nói vé 30k mà giờ 170k rồi.” | PRICE, DESTINATION, neutral. Người viết chỉ cập nhật thông tin, không chê video |

## 6.7. Viết tắt, không dấu, tiếng lóng

Bình luận viết tắt, sai chính tả hoặc không dấu vẫn được gán nếu hiểu được. Khoanh nguyên văn. Với “bien dep qua”, từ chỉ khía cạnh là “bien”. Nếu gặp từ chưa rõ nghĩa và không có trong bảng dưới đây, ghi từ đó vào ghi chú để bổ sung cho phiên bản sau. Bình luận có chữ nhưng không hiểu được nghĩa thì không tạo khía cạnh và chọn OTHER. Nếu chỉ là chuỗi ký tự vô nghĩa thì xử lý theo mục 6.8.

<!-- w 5.6 4.4 5.6 -->
*Bảng 23. Từ thường gặp và ảnh hưởng đến nhãn*

| Cách viết | Nghĩa | Lưu ý khi gán |
|---|---|---|
| mắc, mắc dữ | đắt, rất đắt | PRICE, negative |
| rẻ rề, rẻ bèo | rất rẻ | PRICE, thường positive |
| chặt chém, chém, hét giá | bán giá cao bất hợp lý | Xem mục 4.14 |
| hông, hổng, hong, k, ko, hk, kh | không | Từ phủ định, giữ trong ý kiến |
| dữ thần, dữ dằn, quá trời, hết nấc, xỉu | rất | Giữ trong ý kiến |
| đc, dc, đk | được | “cũng đc” xử lý như “cũng được” |
| bt | bình thường hoặc biết | Xem ngữ cảnh. Không rõ thì không khoanh làm ý kiến |
| đỉnh, xịn, chill, phê | rất tốt, dễ chịu | Thường positive |
| tệ hại, phèn, xu cà na | kém | Thường negative |
| hoang sơ, yên bình, mộc mạc, trong lành | còn tự nhiên, yên tĩnh, giản dị, sạch | Thường positive |

Một số bình luận dùng cách chơi chữ. “Bãi chém” chơi chữ từ Bãi Cháy và có ý chê giá, được gán khía cạnh ẩn PRICE, DESTINATION, negative, ý kiến là cả cụm “Bãi chém”, nguồn ngữ cảnh là TITLE. Chơi chữ không rõ nghĩa thì không gán.

## 6.8. Bình luận cần loại bỏ

Người gán nhãn không tự xóa bình luận. Để trống phần khía cạnh, chọn comment_type OTHER, sarcasm NO, dialect_markers NONE và NEEDS_ADJUDICATION, rồi ghi chú “LOAI: mã” theo bảng sau.

<!-- w 3.4 12.2 -->
*Bảng 24. Mã loại bỏ*

| Mã | Khi nào dùng |
|---|---|
| NGON_NGU | Phần đánh giá không viết bằng tiếng Việt. Câu tiếng Việt có chen từ như “view”, “chill” vẫn được gán |
| QUANG_CAO | Rao bán, để lại số điện thoại hoặc Zalo, chủ cơ sở tự giới thiệu, mời khách |
| LAC_DE | Không liên quan đến du lịch, điểm đến hay video |
| CONG_KICH | Xúc phạm cá nhân, kỳ thị vùng miền hoặc dân tộc, phát ngôn chính trị không đánh giá điểm đến |
| VO_NGHIA | Chuỗi ký tự vô nghĩa |

Không loại bình luận chỉ vì ngắn, tiêu cực, thô tục hoặc sai chính tả. Lời chê gay gắt nhưng nói về du lịch vẫn được gán bình thường. Lời chào như “Hello mọi người!” là OTHER, câu hỏi về video như “Video quay bằng máy gì vậy?” là QUESTION và để trống question_aspects.

## 6.9. Emoji, bình luận dài, bình luận trả lời

- **Bình luận chỉ có emoji** không tạo khía cạnh và chọn OTHER, kể cả khi tiêu đề gợi ý đối tượng. Khi emoji đi kèm chữ, căn cứ vào phần chữ.
- **Bình luận dài nhiều chủ đề** được gán từng mệnh đề có đánh giá hoặc thông tin. Bỏ qua phần chính trị, chuyện riêng, lời chào và lời chúc. Không suy ra đánh giá từ giọng điệu chung.
- **Bình luận trả lời người khác** được xem như bình luận độc lập. Nếu không hiểu được khi tách riêng, như “Dạ không ạ” hay “Chuẩn rồi”, chọn OTHER.
- **Không suy ra cảm xúc từ tiêu đề.** Tiêu đề “Phú Quốc đắt đỏ?” không làm bình luận “Mình thấy cũng được” trở thành nhận xét về giá.

# Chương 7. Gán nhãn trên Label Studio

## 7.1. Các bước thao tác

Trên công cụ, mỗi đoạn chữ được khoanh bằng một trong bốn nhãn. ASPECT là từ chỉ khía cạnh, OPINION là ý kiến và EVIDENCE là bằng chứng. IMPLICIT_ASPECT dùng cho khía cạnh ẩn, khi bình luận không có từ chỉ khía cạnh. Với mỗi bình luận, làm lần lượt sáu bước sau.

1. Khoanh từ chỉ khía cạnh bằng nhãn ASPECT. Chọn danh mục (aspect_category), đối tượng (target) và cảm xúc (sentiment) cho đoạn vừa khoanh.
2. Khoanh ý kiến bằng nhãn OPINION. Chọn cảm xúc của ý kiến ở ô links.sentiment.
3. Khoanh bằng chứng bằng nhãn EVIDENCE.
4. Tạo quan hệ để nối OPINION với ASPECT mà nó nhận xét, rồi nối OPINION với EVIDENCE chứa nó.
5. Khi đã gán hết các khía cạnh, chọn nhãn chung cho cả bình luận gồm comment_type, sarcasm và dialect_markers. Điền thêm dialect_terms, question_aspects và context_used khi cần (mục 5.3 và 5.4).
6. Chọn DONE nếu đã gán xong. Nếu cần người phân xử xem lại, chọn NEEDS_ADJUDICATION và ghi chú theo mục 7.2.

Ví dụ với bình luận “Biển sạch.”, khoanh “Biển” là ASPECT, “sạch” là OPINION và “Biển sạch” là EVIDENCE. Chọn ENVIRONMENT, DESTINATION, positive cho “Biển” và chọn positive cho “sạch”. Sau đó nối “sạch” với “Biển”, rồi nối “sạch” với “Biển sạch”.

Ba trường hợp sau làm hơi khác.

- **Khía cạnh ẩn.** Khoanh ý kiến hai lần, một lần là OPINION và một lần là IMPLICIT_ASPECT. Với “Mắc quá!”, cả hai lần đều khoanh “Mắc quá”. Sau đó vẫn phải nối OPINION với IMPLICIT_ASPECT và với EVIDENCE như bước 4. Nếu có nhiều ý kiến, chỉ khoanh IMPLICIT_ASPECT trùng với ý kiến đầu tiên, rồi nối tất cả ý kiến với nó.
- **Khía cạnh neutral.** Không có ý kiến để khoanh, nên nối thẳng ASPECT với EVIDENCE. Khía cạnh undetermined mà không khoanh được ý kiến thì cũng làm như vậy.
- **Một ý kiến dùng cho nhiều khía cạnh.** Với “Phòng và đồ ăn đều tuyệt”, nối “tuyệt” với cả “Phòng” và “đồ ăn”, nhưng chỉ khoanh một bằng chứng chung là cả câu. Nếu nối “tuyệt” với nhiều bằng chứng, tất cả bằng chứng đó sẽ được tính cho cả hai khía cạnh.

## 7.2. Cách ghi chú khi cần phân xử

Khi chọn NEEDS_ADJUDICATION, viết ghi chú theo một trong ba mẫu ở Bảng 25 để người phân xử biết cần xem lại điều gì.

<!-- w 6.6 9 -->
*Bảng 25. Mẫu ghi chú*

| Mẫu | Khi nào dùng |
|---|---|
| Mục số: cách hiểu 1 / cách hiểu 2 | Phân vân giữa hai cách gán. Ví dụ “Mục 5.1: DESTINATION / SERVICE” |
| LOAI: mã | Bình luận cần loại bỏ (mục 6.8). Ví dụ “LOAI: QUANG_CAO” |
| TAXONOMY: mô tả | Không có danh mục phù hợp (mục 4.1). Ví dụ “TAXONOMY: tiện nghi của quán ăn” |

## 7.3. Kiểm tra trước khi nộp

Trước khi nộp mỗi bình luận, kiểm tra các điểm sau.

- Mỗi khía cạnh có đủ danh mục, đối tượng, cảm xúc và ít nhất một bằng chứng.
- Mỗi ý kiến đã được nối với khía cạnh và bằng chứng của nó. Không còn bằng chứng nào chưa nối.
- Từ chỉ khía cạnh nằm trọn trong bằng chứng của khía cạnh đó.
- Cảm xúc của khía cạnh khớp với cảm xúc của các ý kiến (mục 5.2).
- Hai đầu mỗi đoạn đã khoanh không có khoảng trắng, dấu câu hay emoji. Nếu ý kiến có từ phủ định thì đã khoanh cả từ đó.
- Khía cạnh ẩn đã ghi TITLE hoặc DESCRIPTION ở ô context_used. Khía cạnh ẩn không mang cảm xúc neutral và không thuộc VIDEO_QUALITY.
- Loại bình luận được chọn đúng theo Bảng 17.
- Bình luận chọn NEEDS_ADJUDICATION đã có ghi chú.

## 7.4. Quy định khi gán nhãn

- Mỗi phiên làm việc không quá 2 giờ. Khi nghỉ, không để mở bình luận đang gán, vì công cụ vẫn tính thời gian.
- Không tự dùng công cụ AI để gán nhãn. Nhãn của tập kiểm thử phải do người gán hoàn toàn.
- Không hỏi hay tìm hiểu vì sao một bình luận được chọn, để không bị ảnh hưởng khi gán.
- Mỗi lô có khoảng 5% bình luận đã có sẵn đáp án, dùng để theo dõi chất lượng gán nhãn.
- Khi hai người gán khác nhau, người phân xử đọc lại bình luận, đối chiếu với hướng dẫn, chọn nhãn cuối cùng rồi ghi lại quyết định.

# Phụ lục A. Bảng tổng hợp các danh mục khía cạnh

<!-- w 4 6.4 5.2 -->
*Bảng 26. Tóm tắt 18 danh mục khía cạnh*

| Danh mục | Dùng cho | Đối tượng thường gặp |
|---|---|---|
| OVERALL | Đánh giá chung về điểm đến, chuyến đi | DESTINATION |
| SCENERY | Cảnh đẹp, tầm nhìn | DESTINATION, SERVICE nếu là cảnh nhìn từ một cơ sở |
| WEATHER | Thời tiết, khí hậu | DESTINATION |
| ENVIRONMENT | Rác, nước, không khí, tiếng ồn nơi công cộng | DESTINATION |
| ATTRACTION | Điểm tham quan có đáng ghé không, quy mô và tiện nghi của nơi đó | DESTINATION |
| TRANSPORT | Đường, xe, tàu, chỗ đỗ xe, kể cả độ sạch và tiện nghi của xe, tàu | DESTINATION hoặc SERVICE |
| LOCATION | Vị trí, khoảng cách | DESTINATION hoặc SERVICE |
| ACCOMMODATION | Chất lượng chung của nơi lưu trú | SERVICE |
| CLEANLINESS | Vệ sinh nơi lưu trú | SERVICE |
| FACILITIES | Tiện nghi nơi lưu trú | SERVICE |
| FOOD | Món ăn, thức uống, vệ sinh quán | DESTINATION hoặc SERVICE |
| SERVICE_QUALITY | Thái độ, cách phục vụ của nhân viên, tài xế, người bán hàng | SERVICE |
| PRICE | Giá cả, đắt rẻ | DESTINATION hoặc SERVICE |
| ACTIVITY | Hoạt động, trải nghiệm đã tham gia | DESTINATION hoặc SERVICE |
| SAFETY | An ninh, lừa đảo, trộm cắp, tai nạn và mọi điều nguy hiểm, kể cả đường sá, xe cộ | DESTINATION, SERVICE nếu là một nhà xe, cơ sở cụ thể |
| CROWDING | Đông, vắng, xếp hàng | DESTINATION, SERVICE nếu là một cơ sở cụ thể |
| LOCAL_CULTURE | Phong tục, lễ hội, người dân địa phương nói chung | DESTINATION |
| VIDEO_QUALITY | Video và người làm video | VIDEO |

# Phụ lục B. Ví dụ hoàn chỉnh

Các ví dụ dưới đây ghi đủ thành phần của từng khía cạnh. Trong cột cuối, sarcasm là NO và dialect_markers là NONE nếu không ghi khác.

<!-- w 4.2 7.6 3.8 -->
*Bảng 27. Ví dụ hoàn chỉnh*

| Bình luận | Khía cạnh | Nhãn cấp bình luận |
|---|---|---|
| “Phòng homestay thoáng nhưng hơi nhỏ.” | Phòng homestay. ACCOMMODATION, SERVICE, mixed.<br>Ý kiến “thoáng” positive, “hơi nhỏ” negative.<br>Bằng chứng là cả câu. | OPINION |
| “Resort này cách chợ đêm Dương Đông khoảng 3 km.” | Resort. LOCATION, SERVICE, neutral.<br>Không có ý kiến. Bằng chứng là cả câu. | INFORMATION |
| “Nha Trang dạo này thật sự không biết nói sao.” | Nha Trang. OVERALL, DESTINATION, undetermined.<br>Không có ý kiến. Bằng chứng là cả câu. | OPINION |
| “Video quay đẹp quá, nhìn vịnh Hạ Long mà mê luôn.” | (1) Video. VIDEO_QUALITY, VIDEO, positive.<br>Ý kiến “quay đẹp quá”. Bằng chứng “Video quay đẹp quá”.<br>(2) vịnh Hạ Long. SCENERY, DESTINATION, positive.<br>Ý kiến “mê”. Bằng chứng “nhìn vịnh Hạ Long mà mê luôn”. | OPINION, vì có ý kiến về điểm đến |
| “Đi một lần là mê luôn, nhất định phải quay lại.”<br>Tiêu đề: Chợ nổi Cái Răng lúc bình minh | Khía cạnh ẩn. ATTRACTION, DESTINATION, positive.<br>Ý kiến “mê” và “nhất định phải quay lại”.<br>Bằng chứng “Đi một lần là mê luôn” và “nhất định phải quay lại”. | OPINION, context_used TITLE |
| “Người dân miền Tây hiếu khách dữ thần, đặc sản ở đây thì ngon mà rẻ rề.” | (1) Người dân miền Tây. LOCAL_CULTURE, DESTINATION, positive. Ý kiến “hiếu khách dữ thần”.<br>(2) đặc sản. FOOD, DESTINATION, positive. Ý kiến “ngon”.<br>(3) đặc sản. PRICE, DESTINATION, positive. Ý kiến “rẻ rề”.<br>Hai khía cạnh sau dùng chung bằng chứng “đặc sản ở đây thì ngon mà rẻ rề”. | OPINION, SOUTH với “dữ thần”, “rẻ rề” |
| “Đi từ Hà Nội lên Sa Pa bằng xe giường nằm mất bao lâu vậy mọi người?” | Không có khía cạnh. | QUESTION, question_aspects TRANSPORT |
| “Mình đi Nha Trang hồi tháng 6 năm ngoái.” | Không có khía cạnh, vì chỉ kể thời điểm đi. | OTHER |

# Phụ lục C. Bài tập

Tự gán 16 bình luận dưới đây rồi đối chiếu với đáp án ở trang sau. Các bình luận do nhóm soạn để luyện tập, không lấy từ dữ liệu của đề tài.

1. “Sa Pa có lạnh không, cần mang gì?”
2. “Sa Pa lạnh mà thích.”
3. “Chợ nổi Cái Răng nên đi một lần.”
4. “Tắm biển ở đây thích lắm.”
5. “Resort đẹp, view hồ cũng đẹp.”
6. “Phòng sạch, còn giá thì mắc quá!”
7. “Clip hay, vé vào cổng 80k.”
8. “Nghe nói món này ngon lắm.”
9. “Nhìn ngon quá!” dưới video review một quán bún quậy ở Phú Quốc.
10. “Cảm ơn anh, anh hướng dẫn rất dễ hiểu.”
11. “Việt Nam đẹp quá, biển Nha Trang sạch.”
12. “Dịch vụ tuyệt vời thật, chờ nhận phòng hai tiếng.”
13. “Hồi trước nước trong, giờ toàn rác.”
14. “Quán bún này cũng được.”
15. “Khách sạn gần biển, có xe đưa đón không?”
16. “Năm sau phải đi mới được.”

<!-- pagebreak -->

## Đáp án

<!-- w 0.9 9.5 5.2 -->
*Bảng 28. Đáp án bài tập*

| | Khía cạnh | Nhãn cấp bình luận |
|---|---|---|
| 1 | Không có. | QUESTION, WEATHER |
| 2 | Sa Pa. WEATHER, DESTINATION, positive. Ý kiến “thích”. | OPINION |
| 3 | Chợ nổi Cái Răng. ATTRACTION, DESTINATION, positive. Ý kiến “nên đi một lần”. | OPINION. “Răng” trong tên riêng không tính là phương ngữ |
| 4 | Tắm biển. ACTIVITY, DESTINATION, positive. Ý kiến “thích lắm”. | OPINION |
| 5 | (1) Resort. ACCOMMODATION, SERVICE, positive. Ý kiến “đẹp” thứ nhất.<br>(2) view hồ. SCENERY, SERVICE, positive. Ý kiến “đẹp” thứ hai. | OPINION |
| 6 | (1) Phòng. CLEANLINESS, SERVICE, positive. Ý kiến “sạch”.<br>(2) giá. PRICE, SERVICE, negative. Ý kiến “mắc quá”. | OPINION, SOUTH với “mắc” |
| 7 | (1) Clip. VIDEO_QUALITY, VIDEO, positive. Ý kiến “hay”.<br>(2) vé vào cổng. PRICE, DESTINATION, neutral. | VIDEO_OPINION |
| 8 | Không có, vì chỉ thuật lại lời người khác. | OTHER |
| 9 | Khía cạnh ẩn. FOOD, SERVICE, positive. Ý kiến “ngon quá”. | OPINION, context_used TITLE |
| 10 | anh (lần thứ hai). VIDEO_QUALITY, VIDEO, positive. Ý kiến “rất dễ hiểu”. | VIDEO_OPINION |
| 11 | biển Nha Trang. ENVIRONMENT, DESTINATION, positive. Ý kiến “sạch”. Phần nói về cả nước không gán. | OPINION |
| 12 | Dịch vụ. SERVICE_QUALITY, SERVICE, negative. Ý kiến “chờ nhận phòng hai tiếng”. Bằng chứng là cả câu. | OPINION, sarcasm YES |
| 13 | nước. ENVIRONMENT, DESTINATION, negative. Ý kiến “toàn rác”. Bằng chứng là cả câu. | OPINION |
| 14 | Quán bún. FOOD, SERVICE, undetermined. Ý kiến “cũng được”. | OPINION |
| 15 | Khách sạn. LOCATION, SERVICE, neutral. Phần hỏi về xe đưa đón không tạo khía cạnh. | INFORMATION, để trống question_aspects |
| 16 | Không có, vì chỉ nêu dự định. | OTHER |

# Phụ lục D. Điểm khác so với phiên bản 1.3

Phiên bản 1.4 bổ sung quy tắc cho những trường hợp mà người gán nhãn hiểu khác nhau trong đợt gán nhãn thử. Số lượng danh mục, đối tượng, nhãn cảm xúc và cấu trúc tệp dữ liệu không thay đổi. Nhãn của đợt gán nhãn thử không phải gán lại.

<!-- w 4.2 4.4 5.6 1.4 -->
*Bảng 29. Những điểm cần làm khác so với phiên bản 1.3*

| Tình huống | Phiên bản 1.3 | Phiên bản 1.4 | Mục |
|---|---|---|---|
| Quyết định bình luận có khía cạnh hay không | Chỉ có một nguyên tắc chung | Trả lời lần lượt bốn câu hỏi. Vẫn phân vân thì không tạo khía cạnh và chuyển phân xử | 2.1 |
| “Ở đây đẹp quá” | Chưa quy định | Tạo khía cạnh ẩn, lấy đối tượng từ tiêu đề | 2.4 |
| “Hay quá, cảm ơn bạn chia sẻ” | Chưa quy định | Không tạo khía cạnh | 2.3 |
| “Mê Đà Lạt luôn” và “Nhớ Sa Pa ghê” | Chưa có ví dụ | Câu đầu là OVERALL, positive. Câu sau không gán | 2.3 |
| “Món nổi tiếng” | Chưa nói đến danh tiếng | Không gán, trừ khi người viết xác nhận | 6.4 |
| “Chị xinh quá” | Chưa nói đến ngoại hình | Không gán | 6.6 |
| Địa điểm lân cận thuộc tỉnh khác | Chưa quy định | Gán khi tiêu đề hoặc mô tả đặt nơi đó trong chuyến đi | 2.2 |
| Khoanh từ chỉ khía cạnh và ý kiến | Lấy đoạn ngắn nhất đủ nghĩa | Vẫn lấy đoạn ngắn nhất, có bảng quy định phần lấy và không lấy | 3.1, 3.2 |
| “Rộng”, “xa”, “đông”, “lạnh” | Chưa có quy tắc riêng | Nêu sự việc là neutral, có dấu hiệu khen chê thì theo dấu hiệu | 5.2 |
| “Hồi trước nước trong, giờ toàn rác” | Chưa quy định | Cảm xúc theo hiện nay, không gán mixed | 6.5 |
| Người bán “chặt chém” | PRICE, có thể thêm mã về phục vụ | Chê giá là PRICE, chê người bán là SERVICE_QUALITY | 4.14 |
| “Đường đèo khá nguy hiểm” | TRANSPORT | SAFETY. Chê đường xấu, xa hay khó đi vẫn là TRANSPORT | 4.7 |
| “Hoang sơ”, “yên bình”, “mộc mạc”, “trong lành” | Chưa có trong bảng từ | Thường positive | 6.7 |
| Khen video kèm thông tin du lịch neutral | Hai mục quy định chưa khớp nhau | VIDEO_OPINION | 5.3 |
| Bình luận quảng cáo, lạc đề còn sót | Chưa có cách đánh dấu | Ghi chú “LOAI: mã” | 6.8 |
| Mã về chất lượng phục vụ | SERVICE | SERVICE_QUALITY. Tên SERVICE chỉ còn dùng cho đối tượng | 4.13 |
