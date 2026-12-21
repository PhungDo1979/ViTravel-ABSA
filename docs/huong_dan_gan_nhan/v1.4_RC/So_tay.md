# ViTravel-ABSA · Sổ tay gán nhãn

**v1.4 RC · 21/12/2026 · Bản đề nghị khóa cho đợt gán chính**

Dùng với Label Studio, cho bình luận tiếng Việt dưới video về Hạ Long, Sa Pa, Nha Trang, Đà Lạt, Cần Thơ và Phú Quốc. Bản này quy định cách gán cho Paper 1. Đọc trang đầu khi làm việc, tra các trang sau khi gặp ca khó. Nếu nhóm duyệt, các quy tắc dưới đây thay cho chỉ dẫn thao tác mâu thuẫn ở bản dài. Các ví dụ là tình huống minh họa, không phải đáp án sát hạch.

## 1 · Quyết định trong một lượt đọc

1. **Đọc riêng bình luận.** Tách theo ý. Gạch trong đầu phần chào, kể chuyện, dự định, lời người khác chưa được người viết xác nhận. Giữ phần còn lại.
2. **Tìm điều được khẳng định.** Người viết khen, chê, khuyên, thể hiện thái độ hay cho biết một thuộc tính du lịch? Nếu chỉ hỏi, gọi tên hoặc liệt kê, bỏ qua vế đó khi tạo khía cạnh.
3. **Tìm đối tượng.** Có từ chỉ đối tượng thì khoanh ASPECT. Thiếu từ thì thử điều kiện khía cạnh ẩn ở §2. Nếu còn hai cách hiểu cho nhãn khác nhau, đừng đoán.
4. **Chọn thuộc tính rồi chọn đối tượng chịu đánh giá.** Chọn một trong 18 mã ở §3. Chọn target theo §4. Cùng đối tượng có thể được đánh giá về nhiều thuộc tính.
5. **Khoanh và nối.** Ý kiến cần OPINION, cực tính riêng và EVIDENCE. Thông tin neutral nối A–E theo §5.
6. **Xét toàn bình luận.** Chọn comment_type theo bảng dưới, hoàn thành các trường phụ ở §7. Đọc lại từng liên kết trước khi nộp.

**Chọn dòng đầu tiên đúng, sau khi đã gán hết các vế.**

| Điều kiện | comment_type | Ví dụ |
|---|---|---|
| Có ý kiến khác neutral về điểm đến hoặc dịch vụ | OPINION | Biển đẹp, vé bao nhiêu? |
| Có đánh giá video, có thể kèm thông tin du lịch neutral | VIDEO_OPINION | Clip hay, vé 80k. |
| Còn lại có ít nhất một khía cạnh, tất cả neutral | INFORMATION | Vé 80k, có giảm cho trẻ em không? |
| Chưa có khía cạnh và hỏi thật | QUESTION | Đi tàu hết bao nhiêu? |
| Còn lại | OTHER | Muốn đi ghê! |

**QUESTION và OTHER** để trống cả bốn mảng khía cạnh, ý kiến, bằng chứng và liên kết. Chỉ QUESTION mới điền question_aspects. Hỏi tiền đi tàu chỉ chọn PRICE. Hỏi cả giá lẫn cách đi chọn PRICE và TRANSPORT. Không rõ mã thì để trống, ghi lý do. Hỏi tu từ có nhận định như “Sao vé đắt vậy?” là OPINION. “Vé đắt không?” chưa khẳng định đắt.

**Lưu ý cho lô thử** · Ca video kèm thông tin du lịch neutral vẫn giữ cả hai và ghi NEEDS_ADJUDICATION với mã VIDEO_FACT. Kiểm tra hai ca §8 trước khi nhập lô này vào GOLD.

## 2 · Có đủ căn cứ tạo khía cạnh?

**Xét từng mệnh đề.** Một vế không đủ bằng chứng không xóa các vế rõ. Chỉ gán điều người viết khẳng định. Không ấn định số khía cạnh mỗi câu.

| Nên gán | Bỏ qua |
|---|---|
| “Mê Sa Pa”, “Nên ghé chợ nổi”, “Đừng mua tour này” có ý yêu thích hoặc khuyến cáo | “Nhớ Sa Pa”, “Muốn đi”, “Mai mình đến”, “Mình đi rồi”, “Hóng clip” |
| “Chợ mở lúc 5 giờ”, “Vé 80k”, “Phòng có bồn tắm” cung cấp thuộc tính | “Đó là chợ X”, “Tới chợ rồi đi bến tàu” chỉ định danh, kể hành trình |
| “Bạn bảo biển đẹp, đi rồi thấy đúng thật” dùng ý xác nhận và lấy hai vế làm bằng chứng | “Bạn bảo biển đẹp”, “Nghe nói quán nổi tiếng” chỉ thuật lại |
| “Bạn giải thích dễ hiểu” đánh giá cách làm video | “Bạn xinh quá”, “Hay quá, cảm ơn bạn chia sẻ”, lời chúc, biểu tượng đơn lẻ |
| “Biển đẹp nhưng mình chưa đi” đánh giá điều nhìn thấy | “Chắc đi sẽ vui nếu trời đẹp” chỉ giả định, chưa nhận xét thực tế |

**Phạm vi địa lý.** Gán sáu điểm đến và các dịch vụ, điểm tham quan, món ăn, hoạt động gắn với chúng. Gán đặc điểm chung của vùng bao chứa khi liên hệ rõ với điểm đến, ví dụ con người miền Tây trong chủ đề Cần Thơ. Ghi REGION trong note. Bỏ lời khen cả nước. Địa điểm lân cận chỉ gán nếu tiêu đề hoặc mô tả xác nhận thuộc hành trình đang xét. Ghi ROUTE và nguồn. Khi nói về điểm khác trong sáu điểm, ghi CROSS cùng tên nơi thực sự được nói đến. Không đổi mã video.

**Thử bỏ ngữ cảnh.** Nếu che tiêu đề và mô tả mà mọi nhãn giữ nguyên thì context_used rỗng. Nếu cần, thử TITLE trước, rồi DESCRIPTION. Chọn nguồn tối thiểu đủ quyết định, chọn cả hai chỉ khi cần đồng thời. Không dùng bình luận cha, hình ảnh, danh tính tác giả, kiến thức tự tra, transcript hay tiêu đề để suy ra thái độ.

**Chỉ dùng IMPLICIT_ASPECT khi cùng đúng bốn điều.** Có ý kiến rõ trong bình luận, thiếu từ chỉ đối tượng, nguồn cho phép xác định đúng một đối tượng, xác định được thuộc tính và target. Không tạo khía cạnh ẩn neutral hoặc VIDEO_QUALITY.

| Bình luận | Ngữ cảnh | Quyết định |
|---|---|---|
| Đẹp quá! | Một video phong cảnh | OTHER vì cảnh và cách quay đều hợp lý |
| Ở đây đẹp quá! | Tiêu đề chỉ một vịnh | Ẩn, SCENERY, DESTINATION, positive, TITLE |
| Ở đây biển đẹp quá! | Không cần tiêu đề | Tường minh “biển”, cùng mã trên, không chọn nguồn |
| Mắc quá! | Tiêu đề một homestay | Ẩn, PRICE, SERVICE, negative, TITLE |
| Mắc quá! | Nhiều dịch vụ chưa phân biệt | OTHER |
| Đi một lần là mê! | Tiêu đề chỉ chợ nổi | Ẩn, ATTRACTION, DESTINATION, positive, TITLE |

“Đây”, “ở đó”, “chỗ này”, “nơi này” đứng riêng chỉ vị trí. “Quán này”, “phòng đó”, “bãi này” có danh từ chỉ loại cụ thể, gán tường minh. Không chép tên từ tiêu đề vào bình luận.

## 3 · Chọn một mã cho mỗi thuộc tính

Đọc từ diễn tả thuộc tính trước. Nếu chỉ có lời khen chê chung, chọn theo loại đối tượng. Mã OVERALL chỉ dành cho tổng thể điểm đến hoặc chuyến đi.

| Mã | Khi dùng | Ví dụ và ranh giới |
|---|---|---|
| OVERALL | Cảm nhận chung về cả nơi hoặc chuyến đi | “Đà Lạt đáng trở lại”. “Đà Lạt đẹp” là SCENERY. |
| SCENERY | Vẻ đẹp thị giác, cảnh, góc nhìn | “Hồ đẹp”, “View từ phòng đẹp”. Khen chính phòng dùng ACCOMMODATION. |
| WEATHER | Thời tiết, khí hậu tại điểm đến | “Sa Pa có tuyết”. “Máy lạnh hỏng” là FACILITIES. |
| ENVIRONMENT | Rác, nước, không khí, tiếng ồn công cộng | “Biển sạch”, “Đường đầy rác”. Có rủi ro cho người thì chọn SAFETY. |
| ATTRACTION | Nơi tham quan, quy mô, giờ mở, đáng ghé | “Chợ nổi đáng đi”. “Chợ nổi lên hình đẹp” là SCENERY nếu khen cảnh. |
| TRANSPORT | Hành trình, tàu xe, đường, bãi đỗ | “Đường xấu”, “Phà chạy đúng giờ”. Nguy hiểm rõ dùng SAFETY. |
| LOCATION | Vị trí, khoảng cách, gần hoặc xa | “Khách sạn cách chợ 2 km”. Thời gian đi xe là TRANSPORT. |
| ACCOMMODATION | Đánh giá nơi ở, phòng, cabin ngủ | “Phòng thoáng”. Giá, vệ sinh, thiết bị và view có mã riêng. |
| CLEANLINESS | Sạch bẩn của nơi ở | “Ga giường bẩn”. Vệ sinh quán ăn thuộc FOOD. |
| FACILITIES | Thiết bị, tiện nghi nơi ở | “Wifi resort yếu”. Tiện nghi trên xe là TRANSPORT, ở điểm tham quan là ATTRACTION. |
| FOOD | Món, đồ uống, ẩm thực, vệ sinh quán | “Bún ngon”, “Quán bẩn”. Thái độ chủ quán thuộc SERVICE. |
| SERVICE | Cách phục vụ, hành vi của người bán, tài xế, hướng dẫn viên | “Nhân viên nhiệt tình”. Người dân nói chung thuộc LOCAL_CULTURE. |
| PRICE | Chi phí, đắt rẻ, giá trị so với tiền | “Chuyến đi đáng tiền”. “Chuyến đi đáng nhớ” là OVERALL. |
| ACTIVITY | Việc làm, trải nghiệm, tour | “Chèo SUP thích lắm”. Điểm đáng ghé là ATTRACTION. |
| SAFETY | An ninh, lừa đảo, nguy cơ gây hại | “Đèo nguy hiểm”, “Có móc túi”. Chê nói thách xem §4. |
| CROWDING | Đông, vắng, chen lấn, xếp hàng vì quá tải | “Chợ quá đông”. Chờ do nhân viên chậm thuộc SERVICE. |
| LOCAL_CULTURE | Bản sắc, lễ hội, người địa phương | “Dân ở đây hiếu khách”. |
| VIDEO_QUALITY | Hình, tiếng, quay dựng, dẫn, độ chính xác, ích lợi nội dung | “Nhạc nền quá to”. “Cảnh trong clip đẹp” là SCENERY. |

**Khoảng trống của danh mục.** Ví dụ chỉ chê quán ăn thiếu ổ điện. Giữ các ý khác, bỏ riêng phần chưa có mã, chọn NEEDS_ADJUDICATION, ghi TAXONOMY cùng từ làm bằng chứng. Không ép vào OVERALL.

## 4 · Chọn target và đếm đúng đơn vị

**VIDEO** chỉ đi với VIDEO_QUALITY và ngược lại. Chỉ tạo A video khi đánh giá kỹ thuật, nội dung hoặc cách dẫn. Bỏ thông số thuần túy như độ dài clip. “Quay đẹp” có từ “Quay” làm khía cạnh tường minh. “Đẹp quá bạn ơi” chỉ gọi người nghe. “Clip nói sai về giá vé” chỉ chê clip nếu không khẳng định giá thực.

**SERVICE** khi đánh giá một cơ sở, sản phẩm, giao dịch hay lần dùng dịch vụ cụ thể. **DESTINATION** khi nói về điểm đến, cảnh quan, nơi tham quan, dịch vụ công cộng hoặc đặc điểm chung của vùng. Tên riêng không tự quyết định target.

| DESTINATION | SERVICE |
|---|---|
| Hải sản Phú Quốc tươi | Hải sản quán này tươi |
| Vé vào khu vui chơi đắt, vé cáp treo tham quan đắt | Vé tour đắt, tiền phòng đắt, vé xe hãng X đắt |
| Biển đẹp, núi đẹp | View từ resort đẹp |
| Người dân thân thiện, LOCAL_CULTURE | Chủ quán thân thiện, SERVICE |
| Đường đèo xấu, tàu công cộng tiện | Nhà xe này trễ, tàu của hãng này chật |
| Tự lặn biển rất vui | Tour lặn rất vui |

Nếu câu chỉ nói “giá phòng” hoặc “phòng” của nơi ở thì mặc định SERVICE. Với món ăn đứng riêng, không thấy quán hay giao dịch cụ thể, dùng DESTINATION. Nếu còn phân vân giữa hai target sau khi tra bảng, ghi DESTINATION tạm thời và chuyển phân xử.

**Cùng đối tượng, cùng thuộc tính, cùng target** chỉ tạo một khía cạnh trong bình luận. Chọn lần gọi tên đầy đủ ngắn nhất đầu tiên đủ phân biệt. Nối từng ý kiến riêng. Khi nhắc lại, mở rộng bằng chứng nếu cần để giữ đúng đối tượng. Hai phòng khác nhau được đánh giá riêng thì giữ từ phân biệt như “phòng đôi” và “phòng đơn”.

| Câu | Cách đếm |
|---|---|
| Phòng sạch và thơm. | 1 CLEANLINESS, hai ý cùng nói về vệ sinh. Không thêm ACCOMMODATION. |
| Phòng sạch nhưng nhỏ quá. | 2 khía cạnh cùng khoanh “Phòng”, một CLEANLINESS và một ACCOMMODATION. |
| Bãi biển đẹp và sạch. | 2 khía cạnh cùng khoanh “Bãi biển”, SCENERY và ENVIRONMENT. |
| Bãi biển và đồi cát đều đẹp. | 2 đối tượng, cùng SCENERY, dùng chung ý kiến “đẹp” và một bằng chứng. |
| Phố về đêm đẹp, tuyệt thật! | 1 SCENERY với hai lời khen. |
| Hạ Long đẹp, năm sau mình sẽ quay lại. | 1 SCENERY. Dự định không tự tạo thêm OVERALL. |
| Hạ Long đẹp và rất đáng quay lại. | 2 thuộc tính được khẳng định độc lập, SCENERY và OVERALL. |

“Người bán nói thách” chê hành vi nên dùng SERVICE. “Đồ ăn giá chặt chém” chê giá nên dùng PRICE. Chỉ gán cả hai khi có hai căn cứ như “Giá đắt mà chủ quán còn quát khách”.

## 5 · Khoanh đúng từng ký tự và nối đúng vùng

**ASPECT (A)** lấy cụm liên tục ngắn nhất gọi đúng đối tượng hoặc thuộc tính. Giữ tên riêng đi liền và từ phân biệt. “Những quán ăn này” → “quán ăn”. “Giá phòng ở Đà Lạt” → “Giá phòng”. “Biển Nha Trang” giữ đủ. Bỏ lượng từ, từ trỏ, sở hữu thừa, số tiền, giới từ và động từ dẫn. Giữ động từ nếu chính hoạt động là đối tượng, như “chèo SUP”. Giữ số thuộc tên riêng.

**OPINION (O)** lấy cụm ngắn nhất giữ nghĩa đánh giá. Giữ phủ định, từ mức độ sát bên và từ địa phương tăng mức độ như “không hề rẻ”, “rất đẹp”, “ngon dữ thần”. Bỏ “cũng”, “luôn”, “ạ”, “nha”, “thế”, tiếng gọi, emoji, dấu cuối và lý do. Giữ cụm cố định nếu bỏ từ làm đổi nghĩa như “cũng được”. Tách hai đánh giá độc lập dù cùng cực tính. “Phòng cũng rất đẹp luôn ạ!” → “rất đẹp”.

**EVIDENCE (E)** lấy mệnh đề liên tục ngắn nhất đủ kiểm tra nhãn. Giữ từ bên trong, bỏ lời gọi, liên từ nối vế ở đầu, khoảng trắng, dấu câu và emoji ở hai biên. Giữ chủ thể, lý do cần thiết, vế trích dẫn hoặc đối chiếu nếu thiếu sẽ đổi cách hiểu. Hai vế có chủ thể riêng dùng hai E. Các ý cùng chủ thể bị lược ở vế sau dùng chung E bao trọn phần cần thiết.

**Thao tác Label Studio**

1. Khoanh A, chọn category, target và sentiment tổng. Với khía cạnh ẩn đặt IMPLICIT_ASPECT trùng đúng O đầu tiên theo thứ tự chữ, xuất aspect_text rỗng. Không vẽ thêm vùng ẩn cho O sau.
2. Khoanh từng O, chọn link_sentiment. Khoanh E. Nối mỗi O với A tương ứng và **một** E chứa O. Một O dùng chung cho nhiều A phải có cùng cực tính và dùng chung một E chứa các A. Trình xuất ghép mọi A với mọi E nối vào O đó.
3. Với neutral, nối trực tiếp A–E, không vẽ O. Tệp JSONL không có link cho quan hệ này. Giữ bản xuất gốc để truy lại quan hệ.
4. Không sửa chữ, dấu, viết tắt hay khoảng trắng trong văn bản. Không khoanh [USER], [PHONE]. Nếu không có đoạn liên tục hợp lệ, ghi SPAN và chuyển phân xử. Khi từ lặp, chọn đúng lần trong bằng chứng. Nếu khi xuất không phân biệt được hai lần, thêm từ phân biệt liền kề hoặc ghi OFFSET.

**Ví dụ đầy đủ** · “Biển đẹp nhưng vé đắt.” Chỉ số bắt đầu từ 0, bỏ vị trí cuối, theo ký tự Python trên văn bản NFC.

| Vùng | Chữ và vị trí | Nhãn và liên kết |
|---|---|---|
| A1, O1, E1 | Biển [0,4), đẹp [5,8), Biển đẹp [0,8) | SCENERY, DESTINATION, positive. O1 nối A1 và E1, positive. |
| A2, O2, E2 | vé [15,17), đắt [18,21), vé đắt [15,21) | PRICE, DESTINATION, negative. O2 nối A2 và E2, negative. |

Ở ví dụ này, tiêu đề xác định vé tham quan. Chọn TITLE, OPINION, sarcasm NO và dialect_markers NONE. Để trống các danh sách còn lại.

## 6 · Chọn cực tính theo nghĩa người viết

| sentiment của A | Khi dùng | link_sentiment của O |
|---|---|---|
| positive | Khen, hài lòng, khuyến khích | Có ít nhất một O, tất cả positive |
| negative | Chê, thất vọng, cảnh báo rõ | Có ít nhất một O, tất cả negative |
| neutral | Chỉ cung cấp thuộc tính, không bày tỏ thái độ | Không có O, không link |
| undetermined | Biết đối tượng và thấy thái độ, chưa rõ chiều | O là undetermined. Nếu tường minh và không tách được O, nối A–E và ghi lý do. |
| mixed | Cùng khía cạnh có cả khen lẫn chê | Có O positive và O negative riêng |

**Đừng dùng undetermined để thay cho thiếu đối tượng.** Một ý mơ hồ bên cạnh một ý đã rõ cùng thuộc tính cần đọc lại trong ngữ cảnh. Nếu vẫn độc lập và không rõ chiều, giữ ý rõ, ghi POLARITY kèm phần mơ hồ để phân xử. Không tạo thêm A để hợp thức hóa liên kết.

| Cặp dễ nhầm | Quy tắc và ví dụ |
|---|---|
| Thông tin hay đánh giá | “Chợ đông” neutral. “Chợ quá đông” negative. “Chợ đông vui” positive. “Chợ gì mà rộng thế!” undetermined. |
| Mức trung bình | “Phòng tạm được” undetermined. “Giá vậy là ổn rồi” positive. “Kỳ vọng cao mà phòng chỉ tạm được” negative. |
| Từ gợi sắc thái | “Biển còn hoang sơ”, “Không khí trong lành”, “Phố yên bình”, “Làng mộc mạc” mặc định positive khi dùng để khen. “Hoang sơ quá nên bất tiện” là negative. “Phong cách mộc mạc” chỉ mô tả thì neutral. |
| Phủ định | “Không đẹp” negative. “Không hề đắt” positive. “Không biết có đẹp không” chưa khẳng định. |
| Trước và nay | “Biển trước sạch, giờ toàn rác” một ENVIRONMENT negative, O “toàn rác”, E cả hai vế. Chỉ nói quá khứ thì gán ý quá khứ. |
| So sánh | “Biển Phú Quốc sạch hơn biển Vũng Tàu” chỉ gán phía Phú Quốc, O “sạch hơn”. Không tự suy ra chê vế sau kể cả khi đó là điểm trong sáu nơi. |
| Hàm ý | “Phòng dột, phải lấy xô hứng” chê tình trạng phòng, giữ cả hệ quả trong E. “Vé 300k” không tự suy ra đắt. |
| Chơi chữ | “Bãi chém” dưới tiêu đề xác định Bãi Cháy, O “Bãi chém”, ẩn PRICE negative, TITLE. Không đủ căn cứ thì bỏ. |

**Mỉa mai** · Chỉ đánh YES khi có dấu hiệu đảo nghĩa, như lời khen đi cùng bằng chứng trái ngược. “Phục vụ nhanh ghê, chờ đến hai tiếng mới có món” → SERVICE, SERVICE, negative, O “nhanh ghê”, E cả hai vế. Không gán mixed theo nghĩa đen. Dấu cười, viết hoa, chê thẳng hoặc cường điệu riêng lẻ chưa đủ. Nếu chưa chắc, chọn NO, ghi SARCASM và chuyển phân xử.

## 7 · Ngôn ngữ, dấu hiệu vùng miền và ca khó

**Chỉ gán theo chữ đọc được.** Tôn trọng nguyên văn không dấu, sai chính tả và xen tiếng Anh. “bien dep wa” nếu chỉ có một cách đọc hợp lý trong ngữ cảnh thì khoanh “bien” và “dep wa”. Nếu hai cách đọc cho hai nhãn, giữ phần chắc và ghi READ. Câu hoàn toàn ngoài tiếng Việt chuyển kiểm tra ngôn ngữ. Không tự dịch.

**Dấu hiệu phương ngữ** xét cả bình luận dù không có khía cạnh. Chép đúng từ xuất hiện, viết thường, ngăn bằng dấu phẩy, không lặp. Chọn một miền theo nghĩa trong câu, MIXED khi có ít nhất hai miền, NONE và để trống khi không có. Không suy quê người viết từ điểm đến.

| Nhãn | Từ đối chiếu | Cạm bẫy |
|---|---|---|
| NORTH | nhỉ, thế, đấy, cơ, giời, chứ lị, dưng mà | “thế”, “cơ” chỉ tính khi là tiểu từ. Bỏ thế giới, cơ hội, như thế. |
| CENTRAL | răng, rứa, mô, tê, ni, nớ, chừ, mạ, chi, hỉ, hè | Bỏ Cái Răng, mùa hè, mô tả, chi phí, tê tái, mạ vàng. |
| SOUTH | mắc, hông, hổng, dữ thần, dữ dằn, quá trời, rẻ rề, bự, vô, thiệt, tui, nè, ổng, bả, dìa | “mắc” nghĩa đắt. Bỏ mắc kẹt, vô cùng, thiệt hại. |

“Khách sạn Sa Pa mắc quá” → SOUTH, mắc. “Chợ nổi Cái Răng hè này thế nào?” → NONE. “Tui thấy đẹp rứa” → MIXED, tui, rứa. Không tính teencode phổ thông. Từ ngoài bảng ghi DIALECT trong note để duyệt trước khi thêm. Người gán tự kiểm tra cả gợi ý có sẵn.

**Ca cần phân xử** · Chọn NEEDS_ADJUDICATION, ghi mã, đoạn gây vướng, hai cách hiểu và lựa chọn tạm. Ví dụ “TARGET | vé tàu | tàu công cộng hay vé tour | tạm DESTINATION”. Ca cần hỏi không được bỏ trống ghi chú. Các mã chỉ dùng trong note. Không tạo nhãn mới trong biểu mẫu.

**Trước khi nhấn DONE**

- Mỗi A có một thuộc tính, target, sentiment và bằng chứng đúng vị trí. Không tạo A chỉ vì thấy tên riêng.
- Mỗi O có cực tính và nối đúng A, E. Không nhân bản ý kiến. Mọi E đều được nối.
- Kiểm tra từ phủ định và hai mép vùng. Không khoanh khoảng trắng thừa.
- Kiểm tra loại bình luận sau cùng, nguồn ngữ cảnh tối thiểu và phương ngữ. Không chọn TRANSCRIPT. Để trống transcript_segment_ids.
- Nếu có thông tin nhận dạng chưa che, không chép vào ghi chú. Báo PII và chuyển người phụ trách.

## 8 · Bài tập dùng trong buổi hiệu chuẩn

Che cột đáp án khi tự làm. Các câu đều giả định thuộc phạm vi, trừ khi nêu rõ. Với câu nhiều ý, đếm số khía cạnh trước khi so từng vùng.

| Tình huống | Đáp án rút gọn |
|---|---|
| 01. Sa Pa có lạnh không, cần mang gì? | QUESTION, WEATHER, không A. |
| 02. Sa Pa tháng này lạnh. | INFORMATION, Sa Pa, WEATHER neutral, nối A–E. |
| 03. Sa Pa lạnh mà thích. | OPINION, WEATHER positive, O “thích”, E cả câu bỏ dấu cuối. |
| 04. Chợ nổi Cái Răng đẹp quá! | SCENERY positive, không đánh phương ngữ. |
| 05. Chợ nổi Cái Răng nên ghé. | ATTRACTION positive, O “nên ghé”. |
| 06. Ngồi xuồng đi chợ nổi vui lắm. | ACTIVITY positive, A “Ngồi xuồng”, O “vui lắm”. |
| 07. Resort đẹp, view hồ cũng đẹp. | ACCOMMODATION và SCENERY, đều SERVICE positive, hai O “đẹp” đúng từng vị trí. |
| 08. Phòng thoáng mát nhưng hơi nhỏ. | Một ACCOMMODATION mixed, O “thoáng mát” positive và “hơi nhỏ” negative, chung E. |
| 09. Phòng sạch, có wifi. | CLEANLINESS positive và FACILITIES neutral, target SERVICE. OPINION. |
| 10. Clip hay, vé vào cổng 80k. | VIDEO_OPINION, VIDEO_QUALITY positive và PRICE neutral. Ghi VIDEO_FACT trong lô thử. |
| 11. Video nói sai rồi, ở đây chưa từng có tuyết. | VIDEO_OPINION, VIDEO_QUALITY negative và WEATHER neutral với A “tuyết”. Giữ cả hai. |
| 12. Bãi này nhiều rác, nước lại chảy xiết nguy hiểm. | ENVIRONMENT và SAFETY, cùng DESTINATION negative. |
| 13. Thấy bảo món này ngon. | OTHER, chưa xác nhận. |
| 14. Nhìn ngon quá! | Video một món duy nhất → ẩn FOOD positive, ghi nguồn. Vlog nhiều món không phân biệt được → OTHER. |
| 15. Khách sạn gần biển, có xe đưa đón không? | INFORMATION, LOCATION neutral. Bỏ vế hỏi, question_aspects rỗng. |
| 16. Cảm ơn anh, anh hướng dẫn rất dễ hiểu. | VIDEO_OPINION, A “anh” ở vế sau, O “rất dễ hiểu”, VIDEO_QUALITY positive. |
| 17. Việt Nam đẹp, biển Nha Trang còn đầy rác. | Chỉ ENVIRONMENT negative cho “biển Nha Trang”. |
| 18. Phòng sạch ♥, còn giá thì mắc quá! | CLEANLINESS positive, PRICE negative, SERVICE. SOUTH, mắc. Không thêm ý kiến từ emoji. |

**Cho người điều phối** · Hai ca 10 và 11 cần quy tắc kiểm tra VIDEO_OPINION tương thích. Dùng bộ ví dụ kiểm thử đi kèm trước khi triển khai. Không dùng các câu đã xem đáp án để đo đồng thuận.
