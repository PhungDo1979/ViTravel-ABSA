<!-- Tệp này được xuất tự động từ ABSA_Du_Lich_Annotation_Guidelines_version1.4_DoThiMinhPhung.docx. Sửa nội dung ở bản .docx (hoặc trong script dựng) rồi xuất lại, không sửa tay tệp này. -->

ĐẠI HỌC QUỐC GIA TP. HỒ CHÍ MINH

**TRƯỜNG ĐẠI HỌC CÔNG NGHỆ THÔNG TIN**

**KHOA KHOA HỌC VÀ KỸ THUẬT THÔNG TIN**

**ĐỖ THỊ MINH PHỤNG**

**ANNOTATION GUIDELINES**

**HƯỚNG DẪN GÁN NHÃN DỮ LIỆU PHÂN TÍCH CẢM XÚC THEO KHÍA CẠNH (ASPECT-BASED SENTIMENT ANALYSIS — ABSA) CHO BÌNH LUẬN YOUTUBE VỀ DU LỊCH TẠI SÁU ĐIỂM ĐẾN THUỘC BA MIỀN BẮC – TRUNG – NAM**

**Phiên bản:** 1.4 (chốt nội dung 22/12/2026, khóa 24/12/2026)

**Ngôn ngữ:** Tiếng Việt

**Nguồn dữ liệu:** YouTube

**Điểm đến:** Vịnh Hạ Long, Sa Pa (Bắc); Nha Trang, Đà Lạt (Trung); Phú Quốc, Cần Thơ (Nam)

**Đầu vào:** Bình luận du lịch tiếng Việt kèm tiêu đề và mô tả video; mở rộng tùy chọn: đoạn bản chép lời video

**Đầu ra:** Khía cạnh – cực tính cảm xúc, ý kiến – bằng chứng liên quan

**Định dạng dữ liệu:** JSONL: tệp nhãn chính 9 trường, kèm videos.jsonl và comments_meta.jsonl

**Số người gán nhãn:** 6 người, mỗi miền hai người

**TP. HỒ CHÍ MINH, THÁNG 12 NĂM 2026**

# TÓM TẮT THAY ĐỔI QUA CÁC PHIÊN BẢN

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

**Những điểm người gán nhãn cần làm khác so với phiên bản 1.3.** Bảng này tóm tắt để tra nhanh; quy tắc đầy đủ nằm ở mục được dẫn.

| **Tình huống** | **Phiên bản 1.3** | **Phiên bản 1.4** | **Mục** |
|---|---|---|---|
| Quyết định bình luận có khía cạnh hay không | Một nguyên tắc chung: có căn cứ cho thấy đối tượng đang được đánh giá | Trả lời lần lượt bốn câu hỏi; tra bảng phạm vi và bảng đánh giá. Vẫn còn hai cách hiểu thì không tạo khía cạnh, chọn NEEDS_ADJUDICATION | 5.4 |
| “Ở đây đẹp quá”, “Chỗ này thích ghê” | Chưa quy định | Khía cạnh ẩn, đối tượng lấy từ tiêu đề, context_used TITLE | 5.3 |
| “Hay quá, cảm ơn bạn chia sẻ” | Chưa quy định | Không gán, OTHER | 10.2 |
| “Mê Đà Lạt luôn” và “Nhớ Sa Pa ghê” | Chưa có ví dụ | Câu đầu là OVERALL, positive; câu sau không gán | 5.4 |
| “Món nổi tiếng”, “Nghe nói đắt” | Không gán khi chỉ thuật lại lời người khác; chưa nói đến danh tiếng | Danh tiếng cũng xử lý như thuật lại: không gán, trừ khi người viết xác nhận | 10.6 |
| “Chị xinh quá”, “Anh dẫn duyên” | Cách dẫn thuộc VIDEO; chưa nói đến ngoại hình | Ngoại hình, tính cách, đời tư: không gán. Cách dẫn, nội dung: VIDEO_QUALITY | 10.12 |
| Địa điểm lân cận thuộc tỉnh khác | Chưa quy định | Gán khi tiêu đề hoặc mô tả đặt địa điểm đó trong chuyến đi tới điểm đến | 10.10 |
| Khoanh aspect_text và opinion span | Lấy đoạn ngắn nhất đủ nghĩa | Vẫn ngắn nhất, có bảng Lấy và Không lấy. Bỏ “này”, “đó”, tiểu từ cuối câu, dấu câu, emoji; giữ từ phủ định và từ chỉ mức độ | 5.2; 7.1 |
| “Rộng”, “xa”, “đông”, “lạnh” | Chưa có quy tắc riêng | Nêu sự việc là neutral; có dấu hiệu khen chê thì theo dấu hiệu | 6.10 |
| “Hồi trước nước trong, giờ toàn rác” | Chưa quy định | Cảm xúc theo ý kiến về hiện nay, không gán mixed | 6.11 |
| Người bán “chặt chém” | PRICE, có thể thêm mã về phục vụ | Chê giá: PRICE. Chê người bán: SERVICE_QUALITY. Gán cả hai khi bình luận chê cả hai | 5.6.12; 10.9 |
| Khen video kèm thông tin du lịch neutral | Định nghĩa ở mục 9.1 đòi mọi khía cạnh có target VIDEO, chưa khớp mục 9.2 | VIDEO_OPINION | 9.1; 9.2 |
| Bình luận spam, lạc đề còn sót | Có danh sách loại, chưa có cách đánh dấu khi gán | Để mảng rỗng, OTHER, NEEDS_ADJUDICATION, ghi chú “LOAI: <mã>” | 10.7 |
| Mã về chất lượng phục vụ | SERVICE | SERVICE_QUALITY. SERVICE chỉ còn là target | 5.5.1 |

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

# PHẦN I. GIỚI THIỆU VÀ MỤC ĐÍCH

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

Chi tiết cách đáp ứng và tiêu chí kiểm chứng của từng mục tiêu được trình bày ở mục 1.7.

| **Mục tiêu đề tài** | **Hướng dẫn đáp ứng qua** |
|---|---|
| 1. Xây dựng các bộ dữ liệu bình luận du lịch tiếng Việt (2 điểm đến mỗi miền) với hệ thống nhãn cốt lõi thống nhất, hướng dẫn gán nhãn, quy trình kiểm soát chất lượng và benchmark tái lập được; bộ dữ liệu có tính mới, tính khái quát hóa, đủ độ lớn, được chuẩn hóa, đủ độ tin cậy và được đánh giá bằng các mô hình ngôn ngữ lớn (LLM). | Thiết kế điểm đến 3 miền × 2 loại hình (mục 2.1); quy mô hai tầng (mục 2.4); schema và chuẩn hóa (Phần III, mục 7.3); kiểm soát chất lượng và đồng thuận (Phần XIII–XV); chia tập cố định theo video (mục 16.2); giao thức đánh giá LLM (mục 16.5). |
| 2. Phát triển và đánh giá phương pháp học đa nhiệm ABSA có xét ngữ cảnh từ tiêu đề và mô tả video YouTube: nhận diện khía cạnh, trích xuất cụm từ khía cạnh, phân loại cảm xúc, trích xuất ý kiến và bằng chứng. | Định nghĩa đầu vào/đầu ra (mục 1.4); nhãn đủ cho từng nhiệm vụ con và liên kết giữa chúng (Phần III–VIII, XI); khía cạnh ẩn và quy tắc dùng ngữ cảnh (mục 5.3, 10.8); trường context_used để đo đóng góp của ngữ cảnh; phần mở rộng bản chép lời (Phần XVIII). |
| 3. Nghiên cứu học chủ động, học bán giám sát và chiến lược kết hợp để giảm gán nhãn thủ công; đánh giá trong miền và khi thích ứng sang miền đích. | Kho dữ liệu chưa gán nhãn theo từng điểm đến (mục 2.4); gán nhãn theo vòng và ghi nguồn nhãn (mục 3.6, 13.4); tập kiểm thử do người gán nhãn, cố định trước (mục 16.2); thiết lập thực nghiệm (mục 16.6). |

Tài liệu được sử dụng làm căn cứ thống nhất cho tất cả người gán nhãn. Khi gặp trường hợp chưa được quy định, người gán nhãn không tự tạo nhãn mới mà thực hiện theo quy trình xử lý bất đồng tại Phần XIII.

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
| Đầu vào mở rộng (tùy chọn) | Các đoạn bản chép lời video liên quan đến bình luận, có mốc thời gian (Phần XVIII). | transcripts.jsonl |
| Đầu ra | Tập hợp (có thể rỗng) các bộ nhãn, mỗi bộ gồm:<br>(1) Khía cạnh: cụm từ khía cạnh, danh mục khía cạnh và đối tượng được đánh giá;<br>(2) Cực tính cảm xúc của khía cạnh;<br>(3) Ý kiến: các đoạn văn bản thể hiện đánh giá;<br>(4) Bằng chứng: các đoạn văn bản làm căn cứ cho khía cạnh và cảm xúc;<br>cùng liên kết giữa khía cạnh, ý kiến, bằng chứng. | aspect_sentiment (aspect_text, aspect_category, target, sentiment), opinion_spans, evidence_spans, links |

Có thể viết gọn đầu ra dưới dạng tập các bộ (khía cạnh, cực tính, ý kiến, bằng chứng):

```json
f(comment_text, video_title, video_description)
   = { (aspect_text, aspect_category, target, sentiment, opinion_span, evidence_span) }
```

Ngữ cảnh (tiêu đề, mô tả video và, trong phần mở rộng, các đoạn bản chép lời) chỉ dùng để **hiểu** bình luận, chủ yếu để xác định điểm đến và đối tượng đang được nói đến. Mọi đoạn ý kiến và bằng chứng ở đầu ra đều phải nằm trong comment_text. Bình luận trả lời được xử lý như một bình luận độc lập; nội dung bình luận cha không thuộc đầu vào.

Nhãn comment_type và sarcasm (Phần IX) là lớp thông tin bổ sung phục vụ thống kê đặc trưng bình luận YouTube và phân tích lỗi, **không** thuộc đầu ra của bài toán.

## 1.5. Nhiệm vụ gán nhãn

Đối với mỗi bình luận, người gán nhãn thực hiện:

1. Đọc bình luận cùng tiêu đề và mô tả video (nguyên tắc 9).
2. Xác định loại bình luận (comment_type) và có mỉa mai hay không (sarcasm).
3. Xác định khía cạnh được đề cập và đánh giá.
4. Xác định đối tượng được đánh giá (target) của từng khía cạnh.
5. Gán danh mục khía cạnh (aspect_category) theo taxonomy.
6. Xác định cảm xúc của từng khía cạnh.
7. Trích xuất các đoạn văn bản thể hiện ý kiến (opinion_spans).
8. Trích xuất các đoạn văn bản làm bằng chứng (evidence_spans).
9. Tạo liên kết giữa khía cạnh, ý kiến, bằng chứng và cảm xúc (links).
10. Kiểm tra tính hợp lệ của bản ghi và metadata.

Một bình luận có thể không có khía cạnh được đánh giá, có một khía cạnh hoặc có nhiều khía cạnh. Một khía cạnh cũng có thể có nhiều ý kiến, bao gồm các ý kiến trái chiều.

Bộ nhãn cốt lõi của đề tài là bộ bốn **(Target, Aspect, Opinion, Polarity)**, được lưu trong tệp nhãn chính. Nhãn comment_type và sarcasm là lớp thông tin bổ sung, lưu trong tệp comments_meta.jsonl.

## 1.6. Nguyên tắc chung

**Nguyên tắc 1 — Dựa trên văn bản:** Mọi nhãn phải có căn cứ trong bình luận hoặc trong ngữ cảnh được phép sử dụng.

**Nguyên tắc 2 — Không suy diễn:** Không tự gán cảm xúc dựa trên hiểu biết cá nhân về địa điểm, thương hiệu, dịch vụ hoặc vùng miền.

**Nguyên tắc 3 — Trích nguyên văn:** aspect_text, opinion_spans.text và evidence_spans.text phải khớp chính xác với đoạn văn bản tương ứng trong comment_text. Ngoại lệ duy nhất là khía cạnh ẩn (aspect_text = "") theo mục 5.3.

**Nguyên tắc 4 — Phân biệt các khía cạnh:** Những ý kiến về các thuộc tính khác nhau phải được tách riêng.

**Nguyên tắc 5 — Phân biệt nhãn tổng hợp và nhãn ý kiến:** aspect_sentiment.sentiment thể hiện cảm xúc ở cấp khía cạnh; links.sentiment thể hiện cảm xúc của ý kiến được liên kết.

**Nguyên tắc 6 — Giữ nguyên văn bản nguồn:** Không sửa chính tả, dấu câu, viết hoa, teencode, phương ngữ hoặc emoji trong comment_text.

**Nguyên tắc 7 — Giữ nguyên schema:** Mỗi bản ghi trong tệp nhãn chính có đúng 9 trường cấp cao nhất; mỗi phần tử aspect_sentiment có đúng 5 thuộc tính. Thông tin quản lý và nhãn bổ sung được lưu ở các tệp riêng, liên kết bằng video_id và comment_id (Phần III).

**Nguyên tắc 8 — Thống nhất trước khi gán nhãn hàng loạt:** Mọi thay đổi về taxonomy hoặc quy tắc gán nhãn phải được phê duyệt và ghi nhận phiên bản.

**Nguyên tắc 9 — Ngữ cảnh được phép:** Người gán nhãn chỉ được dùng comment_text và hai trường ngữ cảnh video_title, video_description (cùng metadata điểm đến của video, vốn suy ra từ tiêu đề và mô tả). Trong phần mở rộng, được dùng thêm các đoạn bản chép lời do công cụ hiển thị theo quy tắc ở Phần XVIII. Không xem video, không dùng hình ảnh, bình luận cha, các bình luận khác, hoặc hiểu biết cá nhân để suy ra đối tượng hay cảm xúc.

**Nguyên tắc 10 — Phân biệt điểm đến, dịch vụ và video:** Cảm xúc dành cho chất lượng video không được gán cho điểm đến và ngược lại. Mỗi khía cạnh phải có target rõ ràng (Phần IV).

## 1.7. Đáp ứng các mục tiêu của đề tài

### 1.7.1. Định vị so với các bộ dữ liệu đã khảo sát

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

### 1.7.2. Tiêu chí đáp ứng mục tiêu 1

| **Yêu cầu** | **Cách đáp ứng trong hướng dẫn** | **Tiêu chí kiểm chứng** | **Mục** |
|---|---|---|---|
| Tính mới | Lược đồ nhãn và đầu vào như mục 1.7.1 | Báo cáo tỷ lệ khía cạnh ẩn, tỷ lệ bình luận cần ngữ cảnh, tỷ lệ ý kiến về video, phân bố target | 1.7.1, 5.3, 10.8 |
| Tính khái quát hóa | Địa điểm: 6 điểm đến theo 3 miền × 2 loại hình; 6 loại video; ≥ 10 kênh mỗi điểm đến; trải nhiều năm và nhiều mùa; chia tập theo video. Vùng miền ngôn ngữ: nhãn dấu hiệu phương ngữ, phân tầng theo phương ngữ, tập chẩn đoán phương ngữ | Mỗi điểm đến có tập test khoảng 500 bình luận theo phân bố tự nhiên; báo cáo độ phân kỳ Jensen–Shannon của phân bố khía cạnh và tỷ lệ từ ngoài từ vựng giữa các điểm đến; báo cáo phân bố phương ngữ theo điểm đến và bảng chéo miền điểm đến × phương ngữ; ≥ 300 bình luận gold có dấu hiệu phương ngữ mỗi miền; kết quả mô hình theo điểm đến và theo nhóm phương ngữ | 2.1, 2.4.5, 10.11, 16.2–16.4 |
| Đủ độ lớn | Hai tầng: tập gold và kho chưa gán nhãn | Gold khoảng 15.000 bình luận, tối thiểu 2.000 khía cạnh mỗi điểm đến (tổng tối thiểu 12.000 khía cạnh); kho tối thiểu 60.000 bình luận; mã chi tiết có dưới 100 khía cạnh được gộp lên nhóm cấp cao khi huấn luyện | 2.4, 5.5 |
| Được chuẩn hóa | Schema cố định, Unicode NFC, mã nhãn cố định, một công cụ gán nhãn cố định, script kiểm tra tự động, quản lý phiên bản | 100% bản ghi qua validate_absa.py; công bố schema, script kiểm tra và phiên bản hướng dẫn | Phần III, 7.3, 13.6, XV |
| Đủ độ tin cậy | Người gán nhãn từ cả ba miền, được đào tạo và sát hạch; gán nhãn độc lập, phân xử; tập test gán nhãn kép 100%; tập train và dev gán nhãn kép 10%; rà soát có hỗ trợ LLM | Kappa cho target, category, polarity đạt mục tiêu 0,80 (tối thiểu 0,60); báo cáo F1 bộ đầy đủ giữa người gán nhãn, đặt cạnh ACOS (75,86%) và MEMD-ABSA (68,52%); báo cáo số nhãn được sửa sau rà soát | 13.5, XIII, XIV, 15.6 |
| Đánh giá bằng LLM | Hai nghĩa: (1) dùng bộ dữ liệu làm benchmark đánh giá LLM; (2) dùng LLM hỗ trợ đánh giá chất lượng nhãn | (1) Công bố lời nhắc; báo cáo tỷ lệ đầu ra hợp lệ, F1 theo miền, đồng thuận LLM – người. (2) Báo cáo số bản ghi được LLM đánh dấu, tỷ lệ được người xác nhận là lỗi | 16.5, 15.6 |
| Benchmark tái lập | Tập test cố định trước, chia theo video, nhiều hạt ngẫu nhiên; chính sách phát hành dữ liệu | Công bố mã định danh, nhãn, tệp chia tập, script tải lại và kiểm tra, cấu hình; báo cáo tỷ lệ bình luận còn tải lại được; kết quả có trung bình và độ lệch chuẩn | 2.6, 13.4, 15.5, 16.2 |

### 1.7.3. Đáp ứng mục tiêu 2

Mỗi nhiệm vụ con của phương pháp học đa nhiệm có nhãn tương ứng trong cùng một bản ghi, nên có thể huấn luyện chung và đánh giá riêng:

| **Nhiệm vụ con** | **Nhãn dùng để huấn luyện và đánh giá** |
|---|---|
| Nhận diện khía cạnh (danh mục và đối tượng) | aspect_category, target |
| Trích xuất cụm từ chỉ khía cạnh | aspect_text; vị trí xác định bên trong evidence span tương ứng (mục 5.2); khía cạnh ẩn có aspect_text = "" |
| Phân loại cảm xúc | aspect_sentiment.sentiment (cấp khía cạnh), links.sentiment (cấp ý kiến) |
| Trích xuất ý kiến | opinion_spans (start, end) |
| Trích xuất bằng chứng | evidence_spans (start, end) |
| Ghép các thành phần | links |
| Sử dụng ngữ cảnh video | video_title, video_description, transcripts.jsonl (tùy chọn); context_used và segment_relevant là nhãn để đánh giá bước chọn ngữ cảnh; tập chẩn đoán ngữ cảnh (mục 16.2) để đo hiệu quả trên nhóm bình luận cần ngữ cảnh |

### 1.7.4. Đáp ứng mục tiêu 3

- Kho chưa gán nhãn riêng cho từng điểm đến, tách theo video với tập gold (mục 2.4).
- Metadata destination, region, video_type để định nghĩa miền nguồn và miền đích (mục 3.4).
- Tập test cố định trước, gán nhãn theo vòng với nhật ký nguồn nhãn, chiến lược chọn mẫu và thời gian gán nhãn (mục 3.6, 13.4).
- Thiết lập thực nghiệm trong miền và thích ứng miền với các cặp chuyển gần, chuyển xa (mục 16.6).

## 1.8. Giới hạn và rủi ro của thiết kế

Các giới hạn dưới đây được nêu rõ để kết luận của đề tài không vượt quá những gì dữ liệu cho phép:

| **Giới hạn hoặc rủi ro** | **Ảnh hưởng** | **Biện pháp** |
|---|---|---|
| Mỗi miền chỉ có 2 điểm đến | Khác biệt giữa các miền lẫn với đặc thù riêng của từng điểm đến | Trình bày kết quả khái quát hóa theo điểm đến và loại hình; kết luận về vùng miền chỉ nêu như xu hướng, kèm kết quả từng điểm đến |
| Chỉ một nguồn dữ liệu (YouTube) | Chưa kiểm chứng khả năng khái quát sang nền tảng khác | Nêu là giới hạn; có thể bổ sung một tập kiểm thử nhỏ từ nguồn khác ở nghiên cứu sau |
| Khẳng định về tính mới dựa trên khảo sát tại một thời điểm | Có thể đã có công trình mới tương tự | Cập nhật khảo sát tài liệu trước khi công bố (mục 1.7.1) |
| Các tham số quy mô (r, m) là giả định | Có thể không đạt tối thiểu 2.000 khía cạnh mỗi điểm đến | Đo trên tập gán nhãn thử, tính lại quy mô (mục 2.4.2) |
| Hạ Long, Cần Thơ chưa được khảo sát số lượng | Có thể thiếu bình luận | Khảo sát trước; dùng điểm dự phòng cùng miền (mục 2.1) |
| Điều khoản lưu trữ và chia sẻ dữ liệu YouTube | Hạn chế việc công bố văn bản bình luận, ảnh hưởng tính tái lập | Chính sách phát hành ở mục 2.6; xin ý kiến pháp chế |
| Tỷ lệ bình luận cần ngữ cảnh có thể thấp | So sánh có/không có ngữ cảnh thiếu ý nghĩa thống kê | Tập chẩn đoán ngữ cảnh (mục 16.2) |
| Khối lượng gán nhãn lớn (khoảng 370–750 giờ) | Chậm tiến độ | Gán nhãn theo vòng; LLM gán trước cho tập train; theo dõi annotation_seconds |
| Miền của điểm đến không trùng phương ngữ của người viết; dấu hiệu phương ngữ thưa, phương ngữ miền Trung có thể rất hiếm | Chọn đủ 3 miền điểm đến không bảo đảm phủ đủ phương ngữ 3 miền | Nhãn dấu hiệu phương ngữ; phân tầng và tập chẩn đoán phương ngữ (mục 2.4.5, 10.11, 16.2); báo cáo trung thực nếu một nhóm không đạt mức tối thiểu |
| Một số kênh lớn chiếm phần lớn bình luận; video dồn vào một mùa hoặc một năm | Mô hình học đặc trưng của một kênh hoặc một mùa thay vì của điểm đến | Giới hạn theo kênh và video, phân tầng theo thời gian (mục 2.4.5) |

# PHẦN II. PHẠM VI ĐIỂM ĐẾN VÀ THU THẬP DỮ LIỆU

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
5. Loại bỏ bình luận trùng lặp, spam, quảng cáo và nội dung không liên quan theo mục 10.7; lưu thống kê làm sạch.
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
| Huấn luyện (train) | 70% | khoảng 1.750 | Tập khởi tạo phân tầng và các vòng học chủ động (mục 13.4); được lọc bớt bình luận ít thông tin | 10% |

Tỷ lệ gán nhãn kép 10% cho train và dev được nhóm chốt ngày 09/12/2026 (mức thấp của khoảng 10–15% trong phiên bản 1.3).

### 2.4.2. Mục tiêu tính theo số khía cạnh

Một bình luận YouTube chưa chắc có khía cạnh: nhiều bình luận là câu hỏi, lời cảm ơn hay emoji. Vì vậy quy mô được đặt theo **số khía cạnh**, rồi quy đổi ra số bình luận cần gán nhãn:

```json
Số bình luận cần gán nhãn = Số khía cạnh mục tiêu / (r × m)
  r: tỷ lệ bình luận có ít nhất một khía cạnh
  m: số khía cạnh trung bình trên một bình luận có khía cạnh
```

Hai tham số r và m được đo trên tập gán nhãn thử (mục 14.1), riêng cho từng điểm đến. Ví dụ minh họa với giả định r = 0,6 và m = 1,4: để có 2.000 khía cạnh cần khoảng 2.000 / 0,84 ≈ 2.400 bình luận, phù hợp với mức 2.500 bình luận. Nếu số liệu đo được thấp hơn, tăng số bình luận cần gán nhãn của điểm đến đó cho đến khi đạt tối thiểu 2.000 khía cạnh. Quy mô cuối cùng được ghi nhận phiên bản sau gán nhãn thử.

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

Tổng khoảng 350–740 giờ, chia cho 6 người gán nhãn. Có thể giảm công sức tập train bằng LLM gán nhãn trước rồi người sửa (label_source = LLM_CORRECTED, mục 13.4), nhưng tập test luôn do người gán nhãn từ đầu.

Không cố định số bình luận bằng nhau cho từng điểm đến nếu điều đó buộc phải thu thập nhiều bình luận ít liên quan. Chênh lệch số lượng giữa các điểm đến được báo cáo trong thống kê bộ dữ liệu. Video của tập gold và kho chưa gán nhãn được tách theo video_id để tránh rò rỉ.

### 2.4.5. Phân tầng theo phương ngữ, kênh và thời gian

Để bảo đảm tính khái quát hóa theo cả **địa điểm** lẫn **vùng miền của ngôn ngữ**, tập gold phải thỏa các ràng buộc lấy mẫu sau. Script validate_absa.py với tùy chọn --check-sampling cảnh báo khi một ràng buộc chưa đạt.

| **Chiều** | **Ràng buộc trên tập gold** | **Lý do** |
|---|---|---|
| Phương ngữ của người viết | Tối thiểu 300 bình luận có dấu hiệu phương ngữ cho mỗi miền (NORTH, CENTRAL, SOUTH) trên toàn bộ tập gold. Nếu kho tự nhiên không đủ, lấy dư mẫu nhóm còn thiếu chỉ cho tập train, bằng gợi ý tự động từ từ điển phương ngữ (mục 10.11); ghi selection_strategy = STRATIFIED | Miền của điểm đến không trùng phương ngữ của người viết; dấu hiệu phương ngữ thưa trong văn bản viết |
| Kênh | Mỗi điểm đến có tối thiểu 10 kênh; một kênh không chiếm quá 20% bình luận gold của điểm đến | Tránh mô hình học đặc trưng của khán giả một kênh |
| Video | Một video không đóng góp quá 150 bình luận gold | Tránh một video phổ biến chi phối dữ liệu |
| Thời gian | Video của mỗi điểm đến trải ít nhất 3 năm đăng và đủ các mùa trong năm; ghi published_year, published_month | Tránh lệch theo mùa du lịch (ví dụ Sa Pa mùa đông, Đà Lạt mùa hoa) |

Tập test và dev vẫn lấy theo phân bố tự nhiên (mục 2.4.1); các ràng buộc về kênh, video và thời gian áp dụng cho việc chọn video của cả ba tập. Nếu sau khi thu thập một ràng buộc không thể đạt (ví dụ không đủ 300 bình luận có dấu hiệu phương ngữ miền Trung), ghi rõ con số thực tế trong mô tả bộ dữ liệu thay vì nới tiêu chí một cách âm thầm.

## 2.5. Tuân thủ và quyền riêng tư

- Thu thập bình luận, tiêu đề và mô tả qua YouTube Data API, theo điều khoản sử dụng của YouTube và chính sách của API.
- Không tải video hoặc âm thanh, trừ phần mở rộng ở Phần XVIII với điều kiện pháp lý quy định tại đó.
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
| Bản chép lời video | Không | Theo mục 18.2 |

- Báo cáo tỷ lệ bình luận còn tải lại được tại thời điểm công bố và định kỳ sau đó; kết quả benchmark được báo cáo kèm phiên bản dữ liệu tải lại.
- Không phát hành tên hiển thị, ảnh đại diện, mã kênh của người bình luận.
- Hồ sơ bộ dữ liệu, giấy phép, nơi lưu trữ và quản lý phiên bản phát hành theo Phần XIX.
- Trước khi công bố, xin ý kiến bộ phận pháp chế hoặc hội đồng đạo đức nghiên cứu của đơn vị đào tạo về việc lưu trữ và chia sẻ dữ liệu.

# PHẦN III. TỔ CHỨC DỮ LIỆU VÀ SCHEMA

## 3.1. Các tệp dữ liệu

Dữ liệu được lưu theo hai cấp: thông tin video và thông tin bình luận. Để giữ tệp nhãn chính gọn và ổn định cho huấn luyện, bộ dữ liệu gồm các tệp sau:

| **Tệp** | **Cấp** | **Nội dung** | **Khóa liên kết** |
|---|---|---|---|
| absa_labels.jsonl | Bình luận | Tệp nhãn chính: văn bản và bộ nhãn cốt lõi (Target, Aspect, Opinion, Polarity), đúng 9 trường. | comment_id, video_id |
| videos.jsonl | Video | Thông tin video: kênh, điểm đến, miền, loại video. | video_id |
| comments_meta.jsonl | Bình luận | Mã bình luận cha (chỉ để truy vết), ngôn ngữ, nhãn bổ sung comment_type, sarcasm, question_aspects. | comment_id |
| annotation_admin.csv | Quản trị | Người gán nhãn, phiên bản hướng dẫn, trạng thái, kết quả phân xử, nguồn nhãn và vòng gán nhãn. | comment_id |
| transcripts.jsonl (tùy chọn) | Video | Các đoạn bản chép lời có mốc thời gian (Phần XVIII); không phát hành văn bản. | video_id, segment_id |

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

```json
Mã định danh nội bộ của video nguồn, dạng V001, V002, … Mã phải duy nhất cho mỗi video và phải tồn tại trong videos.jsonl.
```

### 3.3.2. video_title

Tiêu đề video YouTube chứa bình luận. Giữ nguyên tiêu đề từ nguồn. Nếu không có thông tin, sử dụng chuỗi rỗng "".

### 3.3.3. video_description

Mô tả video nguồn nếu có. Không tự tạo mô tả khi nguồn không cung cấp. Nếu không có thông tin, sử dụng "". Có thể cắt mô tả dài ở phần đầu đủ để xác định nội dung video; quy tắc cắt phải áp dụng thống nhất.

### 3.3.4. comment_id

```json
Mã định danh duy nhất của bình luận trong bộ dữ liệu, dạng C000001. Bình luận trả lời cũng có comment_id riêng và được gán nhãn như bình luận độc lập; mã bình luận cha chỉ ghi trong comments_meta.jsonl để truy vết. Nếu bình luận bị trùng lặp giữa các nguồn, áp dụng chính sách khử trùng lặp trước khi gán nhãn.
```

### 3.3.5. comment_text

Nội dung bình luận nguyên bản lấy từ YouTube. Không viết lại hoặc sửa câu để thuận tiện cho việc gán nhãn. Các chỉ số ký tự trong những trường khác phải được tính dựa trên chính chuỗi này.

### 3.3.6. aspect_sentiment

Mảng các khía cạnh được xác định trong bình luận. Mỗi phần tử có **đúng 5 thuộc tính** theo thứ tự:

```json
aspect_id: mã định danh khía cạnh trong bình luận.
aspect_text: cụm từ chỉ khía cạnh, trích nguyên văn từ bình luận; là "" khi khía cạnh ẩn (mục 5.3).
aspect_category: mã danh mục khía cạnh cấp chi tiết (mục 5.5).
target: đối tượng được đánh giá, một trong DESTINATION, SERVICE, VIDEO (Phần IV).
sentiment: nhãn cảm xúc tổng hợp của khía cạnh (Phần VI).
```

Nếu không có khía cạnh phù hợp, sử dụng [].

### 3.3.7. opinion_spans

```json
Mảng các đoạn văn bản thể hiện ý kiến hoặc đánh giá. Mỗi phần tử có đúng 4 thuộc tính: opinion_id, text (đoạn ý kiến nguyên văn), start (chỉ số ký tự bắt đầu), end (chỉ số ký tự kết thúc, không bao gồm vị trí kết thúc). Nếu không có ý kiến, sử dụng [].
```

### 3.3.8. evidence_spans

```json
Mảng các đoạn văn bản làm bằng chứng cho việc xác định khía cạnh hoặc cảm xúc. Mỗi phần tử có đúng 4 thuộc tính: evidence_id, text, start, end. Nếu không có bằng chứng phù hợp, sử dụng [].
```

### 3.3.9. links

```json
Mảng liên kết giữa khía cạnh, ý kiến, bằng chứng và cảm xúc. Mỗi phần tử có đúng 4 thuộc tính: aspect_id, opinion_id, evidence_id, sentiment. Tất cả ID được tham chiếu phải tồn tại trong trường tương ứng. Không tạo liên kết giả định.
```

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
| has_transcript | logic | Có bản chép lời được phép sử dụng (Phần XVIII) | true, false |
| transcript_basis | chuỗi | Căn cứ pháp lý để dùng bản chép lời | CREATOR_PERMISSION, CREATIVE_COMMONS, NONE |

## 3.5. Tệp comments_meta.jsonl

| **Trường** | **Kiểu** | **Mô tả** | **Giá trị** |
|---|---|---|---|
| comment_id | chuỗi | Mã bình luận | C000001, … |
| video_id | chuỗi | Mã video chứa bình luận | V001, … |
| parent_comment_id | chuỗi | Mã bình luận cha nếu là bình luận trả lời; không dùng làm ngữ cảnh gán nhãn | "" nếu là bình luận cấp cao nhất |
| language | chuỗi | Ngôn ngữ chính của bình luận | vi (chỉ bình luận vi được gán nhãn ABSA) |
| comment_type | chuỗi | Loại bình luận (mục 9.1) | OPINION, VIDEO_OPINION, QUESTION, INFORMATION, OTHER |
| sarcasm | chuỗi | Có mỉa mai hay không (mục 9.3) | YES, NO |
| dialect_markers | chuỗi | Dấu hiệu phương ngữ trong văn bản bình luận (mục 10.11) | NORTH, CENTRAL, SOUTH, MIXED, NONE |
| dialect_terms | mảng chuỗi | Các từ phương ngữ làm căn cứ, viết thường | Ví dụ: ["mắc"]; [] khi NONE |
| question_aspects | mảng chuỗi | Danh mục khía cạnh được hỏi, chỉ dùng khi comment_type = QUESTION (mục 9.4) | Ví dụ: ["TRANSPORT"]; [] nếu không áp dụng |
| context_used | mảng chuỗi | Nguồn ngữ cảnh cần thiết để ra nhãn (mục 10.8) | TITLE, DESCRIPTION, TRANSCRIPT; [] nếu chỉ cần bình luận |
| transcript_segment_ids | mảng chuỗi | Các đoạn bản chép lời đã dùng (Phần XVIII) | Ví dụ: ["V011_S014"]; [] nếu không dùng |

Ví dụ một dòng:

```json
{"comment_id": "C000008", "video_id": "V007", "parent_comment_id": "", "language": "vi",
 "comment_type": "OPINION", "sarcasm": "NO", "dialect_markers": "NONE", "dialect_terms": [],
 "question_aspects": [],
 "context_used": ["TITLE", "DESCRIPTION"], "transcript_segment_ids": []}
```

## 3.6. Tệp quản trị annotation_admin.csv

Mỗi dòng ứng với một lượt gán nhãn của một người trên một bình luận, gồm:

```json
comment_id, annotator_id, guideline_version.
status: DONE, NEEDS_ADJUDICATION, ADJUDICATED, EXCLUDED.
adjudication: mô tả quyết định phân xử; note: ghi chú.
label_source: HUMAN (người gán từ đầu) hoặc LLM_CORRECTED (LLM gán trước, người kiểm tra và sửa).
annotation_round: số thứ tự vòng gán nhãn (0 là tập khởi tạo; 1, 2, … là các vòng học chủ động).
selection_strategy: cách bình luận được chọn để gán nhãn (RANDOM, STRATIFIED, UNCERTAINTY, DIVERSITY, HYBRID). STRATIFIED gồm cả chọn theo điểm của bộ lọc (LLM hoặc từ khóa).
annotation_seconds: thời gian gán nhãn, dùng để tính chi phí gán nhãn trong mục tiêu 3.
```

Tệp này không phát hành cùng bộ dữ liệu chính, nhưng các cột label_source, annotation_round và selection_strategy được phát hành ở dạng tổng hợp để thí nghiệm học chủ động có thể tái lập.

## 3.7. Quy ước về ID và mã nhãn

Trong một bình luận:

- aspect_id: dùng dạng A1, A2, A3, …
- opinion_id: dùng dạng O1, O2, O3, …
- evidence_id: dùng dạng E1, E2, E3, …

Các ID được cấp theo thứ tự xuất hiện trong bình luận. Với khía cạnh ẩn, aspect_id được cấp theo vị trí của opinion span đầu tiên liên kết với khía cạnh đó. Mỗi ID phải xác định duy nhất một phần tử trong trường tương ứng. Khi một khía cạnh có nhiều ý kiến, các ý kiến đó có thể cùng tham chiếu một aspect_id.

Mọi mã nhãn (aspect_category, target, sentiment, comment_type, sarcasm, destination, region, video_type) viết đúng như trong tài liệu, phân biệt chữ hoa chữ thường. Nhãn cảm xúc viết thường; các mã còn lại viết hoa.

# PHẦN IV. ĐỐI TƯỢNG ĐƯỢC ĐÁNH GIÁ (TARGET)

## 4.1. Định nghĩa

Target cho biết ý kiến của khía cạnh đang hướng đến **loại đối tượng** nào. Thuộc tính này giúp tách cảm xúc dành cho địa điểm du lịch khỏi cảm xúc dành cho dịch vụ cụ thể và cho chất lượng video, tránh việc mô hình nhầm lẫn giữa các nguồn cảm xúc.

| **target** | **Ý nghĩa** | **Bao gồm** | **Ví dụ** |
|---|---|---|---|
| DESTINATION | Điểm đến và các đặc điểm chung của điểm đến | Cảnh quan, thời tiết, môi trường, điểm tham quan, văn hóa và người dân, mức độ đông đúc, an toàn, giao thông công cộng, mặt bằng giá chung, ẩm thực của vùng nói chung | “Biển Nha Trang sạch.”<br>“Phú Quốc cái gì cũng đắt.”<br>“Đặc sản Cần Thơ ngon.” |
| SERVICE | Một cơ sở hoặc dịch vụ cụ thể mà du khách sử dụng | Khách sạn, homestay, resort, nhà hàng, quán ăn cụ thể, nhà xe, tour, du thuyền, nhân viên, người bán hàng, giá của dịch vụ cụ thể | “Homestay này view đẹp.”<br>“Quán bánh mì đó dở.”<br>“Nhà xe phục vụ tệ.” |
| VIDEO | Video, nội dung video hoặc người làm video | Hình ảnh, âm thanh, cách quay, dựng, thông tin hữu ích trong video, cách dẫn của người làm video | “Video quay đẹp thật.”<br>“Bạn review chi tiết, cảm ơn.” |

## 4.2. Quy tắc xác định target

1. Xác định đối tượng mà opinion span thực sự hướng đến, không dựa vào tên điểm đến xuất hiện trong câu.
2. Nếu bình luận nhắc đến **một cơ sở, sản phẩm hoặc dịch vụ cụ thể** (có tên riêng, có từ chỉ định như “quán này”, “khách sạn mình ở”, hoặc là trải nghiệm mua dịch vụ cụ thể), dùng SERVICE.
3. Nếu bình luận nói về **đặc điểm chung của điểm đến** (cả vùng, cả bãi biển, ẩm thực của vùng, người dân, giá cả nói chung), dùng DESTINATION.
4. Nếu bình luận nói về **video, cách quay, cách dựng, cách dẫn, thông tin video cung cấp** hoặc người làm video, dùng VIDEO.
5. Một bình luận có thể có nhiều khía cạnh với các target khác nhau. Mỗi khía cạnh chỉ có một target.
6. Nếu không phân định được giữa DESTINATION và SERVICE theo các quy tắc trên, chọn DESTINATION và đánh dấu NEEDS_ADJUDICATION trong tệp quản trị.

## 4.3. Ràng buộc giữa target và aspect_category

Bảng sau cho biết các tổ hợp thường gặp. Ràng buộc **bắt buộc** duy nhất là: VIDEO_QUALITY luôn đi với target VIDEO, và target VIDEO chỉ đi với VIDEO_QUALITY.

| **aspect_category** | **target thường gặp** | **Ghi chú** |
|---|---|---|
| OVERALL, SCENERY, WEATHER, ENVIRONMENT, LOCAL_CULTURE, CROWDING, SAFETY | DESTINATION | Có thể là SERVICE khi đánh giá một cơ sở cụ thể, ví dụ “resort này view đẹp” (SCENERY, SERVICE). |
| ATTRACTION | DESTINATION | Khu vui chơi có vé (VinWonders, Sun World) vẫn là DESTINATION khi đánh giá như điểm tham quan. |
| ACCOMMODATION, CLEANLINESS, FACILITIES | SERVICE | Gắn với cơ sở lưu trú. |
| FOOD | SERVICE hoặc DESTINATION | Quán cụ thể → SERVICE; ẩm thực của vùng → DESTINATION. |
| PRICE | SERVICE hoặc DESTINATION | Giá của cơ sở kinh doanh cụ thể (lưu trú, ăn uống, tour, nhà xe) → SERVICE; giá vé điểm tham quan (cáp treo, khu vui chơi) và chi phí chung của chuyến đi hoặc điểm đến → DESTINATION. |
| TRANSPORT, LOCATION | DESTINATION hoặc SERVICE | Đường sá, khả năng tiếp cận → DESTINATION; nhà xe, vị trí khách sạn → SERVICE. |
| SERVICE_QUALITY, ACTIVITY | SERVICE hoặc DESTINATION | Nhân viên, tour → SERVICE; hoạt động tự do như tắm biển → DESTINATION. |
| VIDEO_QUALITY | VIDEO (bắt buộc) | — |

**Ví dụ bổ sung (v1.4).** Với các danh mục có thể đi với hai target, áp dụng quy tắc 4.2: cơ sở, sản phẩm hoặc một lần dùng dịch vụ cụ thể là SERVICE; đặc điểm chung của điểm đến là DESTINATION.

- FOOD: “Hải sản ở đây tươi” → DESTINATION (ẩm thực của vùng); “Quán này nướng ngon”, “Bữa tối hôm đó dở” → SERVICE (một quán, một lần dùng dịch vụ).
- PRICE: “Ở đây cái gì cũng đắt” → DESTINATION; “Vé cáp treo hơi mắc” → DESTINATION (giá vé điểm tham quan); “Homestay này giá mềm” → SERVICE.
- TRANSPORT: “Đường đèo nhiều ổ gà” → DESTINATION; “Nhà xe chạy ẩu”, “Tàu của hãng này sạch sẽ”, “Thuê xe qua ứng dụng rất tiện” → SERVICE.
- ACTIVITY: “Tắm biển ở đây thích lắm” → DESTINATION (hoạt động tự do); “Tour lặn ngắm san hô vui lắm” → SERVICE (dịch vụ đã mua).
- ATTRACTION: khu vui chơi có vé vẫn là DESTINATION khi được đánh giá như một điểm tham quan (bảng trên).

## 4.4. Phân biệt ý kiến về điểm đến và ý kiến về video

Đây là trường hợp dễ nhầm nhất vì từ “đẹp” có thể dùng cho cả cảnh và cách quay.

| **Bình luận** | **Xử lý** | **Lý do** |
|---|---|---|
| “Video đẹp quá!” | VIDEO_QUALITY, VIDEO, positive | Đối tượng được nói rõ là video. |
| “Cảnh trong video đẹp quá!” | SCENERY, DESTINATION, positive | Đối tượng là cảnh; “trong video” chỉ nơi người xem nhìn thấy cảnh. |
| “Quay flycam đẹp thật, vịnh Hạ Long hùng vĩ.” | A1: VIDEO_QUALITY, VIDEO, positive<br>A2: SCENERY, DESTINATION, positive | Hai đối tượng, hai khía cạnh. |
| “Đẹp quá!” (video flycam vịnh Hạ Long) | Các mảng rỗng; comment_type OTHER | Không xác định được “đẹp” nói về cảnh hay về cách quay (mục 10.2). |
| “Nhờ video của bạn mà mình đi Đà Lạt rất suôn sẻ.” | VIDEO_QUALITY, VIDEO, positive | Khen tính hữu ích của video, không đánh giá Đà Lạt. |
| “Anh dẫn duyên, nói dễ hiểu.” | VIDEO_QUALITY, VIDEO, positive | Khen cách dẫn của người làm video (mục 4.1). |
| “Chị xinh quá.”, “Anh này ăn khỏe ghê.” | Các mảng rỗng; OTHER | Nhận xét ngoại hình hoặc thói quen của người trong video, không phải video và không phải điểm đến (mục 10.12). |
| “Đẹp quá chị Mai ơi!” | Các mảng rỗng; OTHER | Có thể khen người được gọi tên, có thể khen cảnh (mục 10.2). |
| “Cảnh trong clip đẹp thật, mà nhạc nền to quá.” | A1: SCENERY, DESTINATION, positive<br>A2: VIDEO_QUALITY, VIDEO, negative | Hai đối tượng, hai khía cạnh. |

# PHẦN V. QUY TẮC XÁC ĐỊNH KHÍA CẠNH

## 5.1. Định nghĩa đơn vị khía cạnh

Đơn vị khía cạnh (Aspect Unit) là đối tượng hoặc thuộc tính có thể xác định trong bình luận và được người viết đánh giá, nhận xét hoặc thể hiện ý kiến về nó. Cần phân biệt:

- aspect_text: cụm từ thực sự xuất hiện trong bình luận.
- aspect_category: loại khía cạnh theo taxonomy.
- target: loại đối tượng được đánh giá.
- opinion_span: cụm từ thể hiện đánh giá.
- evidence_span: đoạn văn bản làm căn cứ gán nhãn.

Ví dụ: “Giá phòng ở Đà Lạt khá cao.” → aspect_text "Giá phòng", aspect_category PRICE, target SERVICE, opinion_span "khá cao", evidence_span "Giá phòng ở Đà Lạt khá cao".

## 5.2. Quy tắc bắt buộc đối với aspect_text

aspect_text phải là một đoạn con liên tục, xuất hiện nguyên văn trong comment_text, hoặc là chuỗi rỗng "" theo mục 5.3. Không được:

- Thay từ bằng từ đồng nghĩa.
- Dịch từ tiếng Anh sang tiếng Việt hoặc ngược lại.
- Thêm từ không xuất hiện trong câu, kể cả thêm dấu cho bình luận không dấu.
- Ghép các từ ở hai vị trí không liên tục thành một aspect_text.
- Chuẩn hóa cụm từ thành một thuộc tính không xuất hiện trong bình luận.

Ví dụ: “Khách sạn ở Bãi Cháy đắt quá.” có thể gán aspect_text "Khách sạn", aspect_category PRICE, target SERVICE, opinion_span "đắt quá". Nếu câu viết “Giá khách sạn đắt quá”, dùng aspect_text "Giá khách sạn".

**Vị trí của aspect_text:** với khía cạnh tường minh, aspect_text phải nằm trọn trong ít nhất một evidence span của khía cạnh đó. Vị trí của cụm từ khía cạnh được xác định là lần xuất hiện đầu tiên của aspect_text bên trong evidence span đầu tiên chứa nó. Nếu cách xác định này cho ra sai vị trí (cụm từ lặp lại trong cùng evidence span), mở rộng aspect_text thêm từ liền kề cho đến khi duy nhất. Quy tắc này cho phép huấn luyện mô hình trích xuất cụm từ khía cạnh mà không cần thêm trường chỉ số.

aspect_text không nhất thiết tự nó nêu rõ thuộc tính; thuộc tính được biểu diễn bằng aspect_category. Người gán nhãn chọn cụm từ nguyên văn phù hợp nhất và ngắn nhất chỉ đối tượng đang được đánh giá.

**Ranh giới của aspect_text (v1.4).** Lấy danh từ trung tâm cùng các định ngữ làm nên tên đối tượng; bỏ các thành phần không gọi tên đối tượng. Quy tắc này cụ thể hóa yêu cầu “ngắn nhất chỉ đối tượng” ở trên.

| **Lấy** | **Không lấy** |
|---|---|
| Danh từ trung tâm và định ngữ: “quán ăn”, “cáp treo”, “chợ đêm”, “giá phòng”, “phòng tắm” | Từ chỉ định: “này”, “đó”, “kia”, “ấy” (“quán này” → “quán”) |
| Tên riêng đi liền sau danh từ: “biển Nha Trang”, “chợ nổi Cái Răng” | Cụm giới từ chỉ nơi chốn: “ở Bãi Cháy”, “bên trong” (“Khách sạn ở Bãi Cháy đắt quá” → “Khách sạn”, như ví dụ trên) |
| Tên hoạt động khi chính hoạt động là khía cạnh ACTIVITY: “tắm biển”, “đi cáp treo” | Sở hữu: “của mình”, “của anh”; lượng từ và số từ: “những”, “các”, “nhiều”, “mấy”, “khoảng” |
| Với VIDEO_QUALITY: từ chỉ video hoặc người làm video: “video”, “clip”, “kênh”, “cách quay”, “bạn”, “anh” | Con số và giá: “vé 170k” → “vé”; động từ đứng trước khi khía cạnh không phải hoạt động: “đi Đà Lạt” → “Đà Lạt” |

## 5.3. Khía cạnh ẩn

Khía cạnh ẩn là trường hợp bình luận có ý kiến rõ ràng nhưng đối tượng không được nêu bằng chữ trong comment_text. Khi đó dùng aspect_text = "" nếu **đồng thời** thỏa mãn các điều kiện sau:

1. Bình luận có opinion span rõ ràng.
2. Đối tượng được xác định **duy nhất** từ tiêu đề hoặc mô tả video (nguyên tắc 9), hoặc, trong phần mở rộng, từ đoạn bản chép lời do công cụ hiển thị (Phần XVIII).
3. Danh mục khía cạnh có thể xác định mà không cần suy đoán thêm.

Ví dụ: video có tiêu đề “Chợ nổi Cái Răng lúc bình minh”, bình luận “Đi một lần là mê luôn, nhất định phải quay lại.” → aspect_text "", ATTRACTION, DESTINATION, positive (xem Ví dụ 8, Phần XII).

Không dùng khía cạnh ẩn khi bình luận chỉ có từ cảm thán chung (“Đẹp quá!”, “Tuyệt vời!”) và ngữ cảnh có từ hai đối tượng có thể được đánh giá trở lên (ví dụ video vừa có cảnh vừa có cách quay). Khi đó để các mảng rỗng.

**Làm rõ điều kiện khía cạnh ẩn (v1.4):**

- Lời khen chung gồm “đẹp”, “tuyệt”, “tuyệt vời”, “hay”, “đỉnh”, “chất”, “xịn”, “ấn tượng”, “đã mắt”, “thích”, “ok”. Video du lịch hầu như luôn có cả cảnh lẫn cách quay, nên lời khen chung đứng một mình không đủ điều kiện khía cạnh ẩn (“Đẹp quá!” ở mục 4.4 và 10.2).
- Lời khen chung đủ điều kiện khi bình luận có từ chỉ việc đi hoặc trải nghiệm (“đi”, “ghé”, “ở”, “ăn”, “quay lại”, “nhất định phải đến”): khi đó người viết nói về nơi chốn hoặc dịch vụ, không nói về video. Ví dụ 8: “Đi một lần là mê luôn…” dưới video về chợ nổi → ATTRACTION.
- Điều kiện “danh mục có thể xác định mà không cần suy đoán” được thỏa khi từ đánh giá tự nó chỉ ra danh mục, hoặc chỉ ra danh mục khi đọc cùng tiêu đề: “mắc”, “rẻ” → PRICE (“Mắc quá!” ở mục 10.2); “trong lành” → ENVIRONMENT; “đông”, “chen chúc” → CROWDING; “lạnh”, “nóng”, “mưa” → WEATHER; “ngon”, “dở” dưới video về món ăn → FOOD.
- Khía cạnh ẩn luôn có opinion span (điều kiện thứ nhất) nên không bao giờ mang nhãn neutral. Khía cạnh ẩn luôn ghi TITLE hoặc DESCRIPTION trong context_used (mục 15.3); không chỉ ra được tiêu đề hay mô tả nào xác định đối tượng thì không phải khía cạnh ẩn.
- VIDEO_QUALITY không dùng khía cạnh ẩn: chỉ gán khi bình luận nêu video, clip, kênh, cách quay, cách dẫn hoặc người làm video (mục 4.4).
- Bình luận chỉ dùng từ trỏ nơi chốn, không kèm danh từ (“Ở đây đẹp quá”, “Chỗ này thích ghê”): từ trỏ nơi chốn cho biết người viết nói về nơi chốn, không nói về video. Gán khía cạnh ẩn với đối tượng lấy từ tiêu đề (trường hợp C2).

**Lưu ý:** Khía cạnh ẩn cần được đánh dấu khi thống kê bộ dữ liệu (tỷ lệ khía cạnh tường minh và khía cạnh ẩn), tương tự cách ACOS và MEMD-ABSA báo cáo.

## 5.4. Quy tắc xác định khía cạnh

Một đối tượng chỉ được tạo thành khía cạnh khi có căn cứ cho thấy đối tượng đó đang được đánh giá, hoặc được cung cấp thông tin thuộc phạm vi taxonomy (khía cạnh neutral).

Ví dụ: “Mình đi Fansipan, bản Cát Cát và chợ Sa Pa.” chỉ là liệt kê địa điểm, không tạo khía cạnh. Nếu bình luận là “Mình đi Fansipan, bản Cát Cát và chợ Sa Pa. Bản Cát Cát đẹp nhất.” thì chỉ tạo khía cạnh cho phần được đánh giá: aspect_text "Bản Cát Cát", ATTRACTION, DESTINATION, positive.

**Bốn câu hỏi trước khi tạo khía cạnh (v1.4).** Trong đợt gán nhãn thử, tỷ lệ bình luận có khía cạnh giữa các người gán nhãn dao động từ 28,4% đến 56,9%, chủ yếu vì mỗi người hiểu khác nhau thế nào là “đối tượng được đánh giá”. Trước khi tạo khía cạnh, trả lời lần lượt bốn câu hỏi dưới đây; dừng ở câu đầu tiên có câu trả lời “không” và để các mảng rỗng.

- **(1) Đọc hiểu được không?** Chỉ gán khi bình luận có một cách hiểu hợp lý duy nhất, kể cả khi viết không dấu hoặc sai chính tả (mục 10.9). Nếu một phần bình luận có hai cách đọc cho ra nhãn khác nhau và phần còn lại không giúp phân định, không gán phần đó.
- **(2) Đối tượng có thuộc phạm vi không?** Xem bảng phạm vi dưới đây.
- **(3) Người viết có đánh giá, hoặc cung cấp thông tin thuộc phạm vi taxonomy không?** Xem bảng đánh giá dưới đây.
- **(4) Có xác định được một đối tượng duy nhất không?** Đối tượng được nêu bằng chữ → khía cạnh tường minh. Không được nêu bằng chữ → chỉ tạo khía cạnh ẩn khi đủ điều kiện ở mục 5.3.

Phạm vi đối tượng:

| **Thuộc phạm vi: được tạo khía cạnh** | **Ngoài phạm vi: không tạo khía cạnh** |
|---|---|
| Sáu điểm đến của đề tài, kể cả khi bình luận nói về điểm đến khác với điểm đến của video (mục 10.10) | Địa điểm ngoài sáu điểm đến: “Đà Nẵng thì đẹp hơn” (mục 10.10) |
| Vùng chứa điểm đến, khi nói đặc điểm chung của vùng: “Người dân miền Tây hiếu khách” (ví dụ LOCAL_CULTURE, mục 5.5.2) | Cả nước: “Việt Nam đẹp quá”, “non sông gấm vóc”, vì không phải một trong sáu điểm đến (mục 10.10) |
| Cơ sở, dịch vụ, món ăn, hoạt động, người dân và người bán ở điểm đến | Người xuất hiện trong video khi bình luận nói về ngoại hình, tính cách, đời tư, cách ăn uống của họ (mục 10.12) |
| Video và người làm video trong vai trò làm video: cách quay, dựng, dẫn, nội dung, độ chính xác (VIDEO_QUALITY) | Chính người bình luận, các bình luận khác, các kênh YouTube khác, chính trị |
| Địa điểm lân cận mà tiêu đề hoặc mô tả giới thiệu là một phần của chuyến đi tới điểm đến (trường hợp C1) | “Du lịch” nói chung, không gắn với điểm đến nào: “Đi du lịch thích thật” |

Đánh giá và không đánh giá:

| **Tạo khía cạnh** | **Không tạo khía cạnh** |
|---|---|
| Khen, chê, so sánh hơn kém: “Biển sạch”, “Giá chát”, “Sạch hơn biển Vũng Tàu” | Mong muốn, kế hoạch, chờ đợi: “Muốn đi Sa Pa quá”, “Năm sau phải đi mới được”, “Hóng tập sau” |
| Khuyên đi hoặc thử một đối tượng cụ thể → positive: “Chợ nổi nên đi một lần” (ví dụ ATTRACTION, mục 5.5.2), “Ra đó nhớ thử bún quậy” | Nhớ, hoài niệm, kể lại: “Nhớ Sa Pa ghê” (mục 10.10 chỉ gán khi có ý kiến rõ), “Mình đi rồi” (mục 10.2), “Hồi đó đi với gia đình” (Ví dụ 10) |
| Yêu thích gắn với một đối tượng được nêu tên: “Mê Đà Lạt luôn”, “Ghiền Phú Quốc rồi” → OVERALL, positive (cùng loại với “Đi một lần là mê luôn” ở mục 5.3) | Chào hỏi, cảm ơn, lời chúc, cổ vũ kênh: “Cảm ơn bạn”, “Ủng hộ anh”, “Fan của chị nè” (mục 10.2) |
| Thông tin về một thuộc tính thuộc taxonomy → neutral: giá, khoảng cách, giờ mở cửa, dịch vụ gồm những gì, cách đi lại, thời tiết, đông hay vắng (mục 6.4) | Chỉ gọi tên hoặc định danh, không nêu thuộc tính: “Là khách sạn X đó ạ”, “Cá vược thì phải”, liệt kê địa điểm (mục 5.4) |
| Ấn tượng của người xem về điểm đến qua video: “Cảnh trong clip đẹp ghê”, “Nhìn món này ngon quá” (mục 4.4) | Danh tiếng hoặc lời người khác: “Món nổi tiếng”, “Đặc sản ai cũng biết”, “Nghe nói đắt” (mục 10.6) |
| Câu hỏi có ý kiến rõ: “Sao vé đắt vậy?” (mục 6.8) | Góp ý, đề xuất không kèm đánh giá hiện trạng: “Nên quy hoạch thêm”, “Lần sau review quán X nha” (mục 10.5) |
| Bình luận nói rõ video sai thông tin → VIDEO_QUALITY, negative (mục 10.13) | Chưa trải nghiệm nên không đánh giá: “Món ăn thì không biết vì chưa ăn”; không gán undetermined (mục 6.6) |
|   | Phản ứng cảm xúc không nêu đối tượng: “Cười xỉu”, “Rùng mình luôn”, “Wow”; bình luận chỉ có emoji (mục 10.3) |
|   | Giả định, điều kiện: “Nếu có thêm cây xanh thì đẹp hơn” |

Đã trả lời hết bốn câu mà vẫn còn hai cách hiểu về việc có khía cạnh hay không: không tạo khía cạnh (nguyên tắc 2), chọn NEEDS_ADJUDICATION và ghi lý do (mục 13.1). Chắc chắn có khía cạnh nhưng còn phân vân danh mục, target hoặc cảm xúc: vẫn gán theo mục 5.6.13 và 6.10, rồi chọn NEEDS_ADJUDICATION.

## 5.5. Taxonomy hai cấp

Taxonomy được tổ chức hai cấp, kế thừa cách tổ chức Entity – Attribute của SemEval 2015–2016 và VLSP 2018, mở rộng cho du lịch điểm đến. **Người gán nhãn chỉ chọn mã cấp chi tiết** (aspect_category). Nhóm cấp cao được suy ra tự động theo bảng ánh xạ dưới đây, dùng để báo cáo và để huấn luyện mô hình ở mức thô khi các mã chi tiết có quá ít dữ liệu.

### 5.5.1. Ánh xạ nhóm cấp cao – mã chi tiết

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

**Tên mã và tên target (v1.4).** Trong phiên bản 1.3, ba tên DESTINATION, SERVICE và VIDEO vừa là target vừa là tên nhóm, riêng SERVICE còn là một mã. Từ phiên bản 1.4, ba tên này chỉ dùng cho target; nhóm và mã dùng tên trong bảng trên.

### 5.5.2. Định nghĩa mã chi tiết

| **Mã** | **Định nghĩa** | **Ví dụ** |
|---|---|---|
| OVERALL | Đánh giá tổng thể về điểm đến hoặc chuyến đi, không chỉ ra thuộc tính cụ thể | “Đà Lạt đáng quay lại thật sự.”<br>“Chuyến đi Phú Quốc quá đáng tiền.” |
| SCENERY | Vẻ đẹp hoặc đặc điểm thị giác của cảnh quan, phong cảnh, view | “Ruộng bậc thang Sa Pa đẹp mê.” |
| WEATHER | Thời tiết, khí hậu trong trải nghiệm du lịch | “Sa Pa tháng 12 lạnh buốt.” |
| ENVIRONMENT | Vệ sinh môi trường công cộng, rác, ô nhiễm, không khí, tiếng ồn nơi công cộng | “Bãi biển nhiều rác quá.”<br>“Không khí ở đây trong lành.” |
| ATTRACTION | Điểm tham quan, di tích, công trình hoặc khu vui chơi cụ thể được đánh giá như một nơi đáng (hoặc không đáng) ghé thăm | “Tháp Bà Ponagar đáng ghé.”<br>“Chợ nổi Cái Răng nên đi một lần.” |
| TRANSPORT | Phương tiện và trải nghiệm di chuyển, đường sá, đỗ xe | “Đường đèo lên Sa Pa khá nguy hiểm.”<br>“Grab ở Nha Trang tiện.” |
| LOCATION | Vị trí địa lý hoặc vị trí tương đối của địa điểm, cơ sở | “Khách sạn ngay sát phố cổ.” |
| ACCOMMODATION | Chất lượng tổng thể của khách sạn, homestay, resort, phòng nghỉ | “Phòng homestay ấm cúng.” |
| CLEANLINESS | Mức độ sạch sẽ hoặc vệ sinh của cơ sở lưu trú | “Phòng tắm rất bẩn.” |
| FACILITIES | Cơ sở vật chất, trang thiết bị, tiện nghi của cơ sở lưu trú | “Hồ bơi resort rộng.”<br>“Mất nước cả buổi.” |
| FOOD | Hương vị, chất lượng, độ đa dạng, vệ sinh an toàn của món ăn, thức uống | “Bánh xèo ngon.”<br>“Hải sản ở chợ không tươi.” |
| SERVICE_QUALITY | Chất lượng phục vụ, thái độ nhân viên, hướng dẫn viên, người bán hàng | “Nhân viên resort nhiệt tình.”<br>“Người bán hàng chặt chém.” |
| PRICE | Giá cả, chi phí, đánh giá đắt rẻ hoặc đáng tiền | “Vé cáp treo hơi mắc.” |
| ACTIVITY | Hoạt động hoặc trải nghiệm du lịch cụ thể | “Chèo SUP ở vịnh rất thích.”<br>“Trekking Sa Pa mệt nhưng vui.” |
| SAFETY | An toàn, an ninh, lừa đảo, rủi ro tai nạn | “Đi đêm ở đây khá yên tâm.” |
| CROWDING | Mức độ đông người, chen chúc, xếp hàng, quá tải | “Phố cổ cuối tuần đông nghẹt.” |
| LOCAL_CULTURE | Phong tục, lễ hội, bản sắc văn hóa, đời sống và sự thân thiện của người dân địa phương | “Người dân miền Tây hiếu khách.”<br>“Festival Hoa Đà Lạt đặc sắc.” |
| VIDEO_QUALITY | Chất lượng hình ảnh, âm thanh, cách quay, dựng, nội dung, tính hữu ích của video và cách dẫn của người làm video | “Video quay mượt, nhạc hay.” |

Nếu gặp trường hợp không thuộc danh mục, không tự tạo mã mới. Ghi nhận trường hợp vào tệp quản trị để người phụ trách taxonomy xem xét trước khi quyết định bổ sung. Sau gán nhãn thử, mã chi tiết nào có quá ít mẫu có thể được gộp vào nhóm cấp cao khi huấn luyện; quyết định này được ghi nhận phiên bản.

## 5.6. Phân biệt các nhãn dễ nhầm lẫn

### 5.6.1. OVERALL và SCENERY

OVERALL là đánh giá tổng thể về điểm đến; SCENERY là đánh giá phong cảnh. “Đà Lạt rất đáng để du lịch.” → OVERALL. “Phong cảnh Đà Lạt thơ mộng.” → SCENERY.

Với câu “Hạ Long đẹp”, nếu không có ngữ cảnh bổ sung, áp dụng quy tắc mặc định: dùng SCENERY khi “đẹp” được hiểu là vẻ đẹp thị giác; dùng OVERALL khi câu hoặc ngữ cảnh cho thấy rõ đây là đánh giá tổng thể về trải nghiệm (“Hạ Long đẹp, lần sau sẽ quay lại”). Nếu không xác định được, đưa vào danh sách phân xử.

Làm rõ (v1.4): “X đẹp” đứng một mình dùng SCENERY. Bình luận có từ chỉ cảnh cụ thể (“cảnh”, “view”, “về đêm”, “hoàng hôn”) luôn là SCENERY. Lời khen chung đứng ngay sau một lời khen cụ thể (“Phố về đêm đẹp quá, thật tuyệt vời”) là ý kiến thứ hai của cùng khía cạnh (mục 8.3), không tạo thêm khía cạnh OVERALL.

### 5.6.2. SCENERY và ATTRACTION

“Cảnh hồ Xuân Hương về đêm rất đẹp.” → SCENERY. “Hồ Xuân Hương là chỗ nhất định phải ghé.” → ATTRACTION. Một địa điểm có thể liên quan đến cả hai nhãn, nhưng chỉ gán cả hai khi có bằng chứng về hai khía cạnh riêng biệt.

Quy mô hoặc đặc điểm của chính điểm tham quan (“Chợ gì mà rộng thế!”) → ATTRACTION.

### 5.6.3. ATTRACTION, ACTIVITY và LOCAL_CULTURE

- ATTRACTION: đánh giá **nơi chốn** như một điểm đáng ghé (“Chợ nổi Cái Răng nên đi một lần”).
- ACTIVITY: đánh giá **việc làm** tại nơi đó (“Đi xuồng ra chợ nổi rất thú vị”).
- LOCAL_CULTURE: đánh giá **bản sắc, phong tục, con người** (“Văn hóa mua bán trên sông của miền Tây đặc sắc”).

### 5.6.4. SERVICE_QUALITY và LOCAL_CULTURE

Người đang phục vụ du khách trong vai trò dịch vụ (nhân viên, hướng dẫn viên, tài xế, người bán hàng) → SERVICE_QUALITY. Người dân địa phương nói chung, không trong vai trò cung cấp dịch vụ → LOCAL_CULTURE. “Cô bán hàng ở chợ nói thách” → SERVICE_QUALITY; “Người Đà Lạt nói chuyện nhẹ nhàng” → LOCAL_CULTURE.

### 5.6.5. ENVIRONMENT và CLEANLINESS

Vệ sinh nơi công cộng (bãi biển, đường phố, sông, khu tham quan) → ENVIRONMENT, target DESTINATION. Vệ sinh của cơ sở lưu trú → CLEANLINESS, target SERVICE. Vệ sinh của quán ăn hoặc món ăn → FOOD.

Ví dụ bổ sung (v1.4): “Nước biển đục, nhiều rác”, “Bên trong tháp ám khói đen” (khu tham quan) → ENVIRONMENT, DESTINATION; “Phòng tắm khách sạn có mùi” → CLEANLINESS, SERVICE; “Quán bẩn quá” → FOOD, SERVICE.

### 5.6.6. ACCOMMODATION và PRICE

“Phòng sạch sẽ nhưng giá cao.” → “Phòng … sạch sẽ”: CLEANLINESS, SERVICE, positive; “giá”: PRICE, SERVICE, negative. Đề tài chọn cách **tách riêng thuộc tính**: nhận xét về sạch sẽ dùng CLEANLINESS, không tạo thêm khía cạnh ACCOMMODATION chỉ để lặp lại cùng ý kiến, trừ khi câu có đánh giá độc lập về chất lượng phòng.

### 5.6.7. LOCATION và TRANSPORT

“Khách sạn gần biển, đi taxi ra trung tâm khá nhanh.” → “gần biển”: LOCATION; “đi taxi ra trung tâm khá nhanh”: TRANSPORT. Không gán TRANSPORT chỉ vì bình luận nêu khoảng cách hoặc vị trí.

### 5.6.8. VIDEO_QUALITY và các khía cạnh điểm đến

Xem mục 4.4. Chỉ dùng VIDEO_QUALITY khi đối tượng được đánh giá là video hoặc người làm video; cảnh được nhìn thấy qua video vẫn là khía cạnh của điểm đến.

### 5.6.9. SCENERY và ACCOMMODATION

Khen hoặc chê chính nơi lưu trú (“Resort đẹp quá”, “Homestay xinh xắn”) → ACCOMMODATION, SERVICE. Khen cảnh nhìn từ nơi lưu trú (“Resort view biển đẹp”, “Phòng nhìn ra ruộng bậc thang”) → SCENERY, SERVICE, theo bảng mục 4.3 và mục 8.5. Bình luận có cả hai (“Resort đẹp, view hồ cũng đẹp”) → hai khía cạnh.

### 5.6.10. Tiện nghi ngoài cơ sở lưu trú

FACILITIES chỉ dùng cho cơ sở lưu trú (mục 5.5.2). Theo mục 5.7: tiện nghi của khu tham quan → ATTRACTION; bãi đỗ xe, tiện nghi trên xe, tàu, bến → TRANSPORT. Với du thuyền: đánh giá con tàu hoặc chuyến đi tàu → TRANSPORT; đánh giá cabin hay phòng ngủ trên tàu → ACCOMMODATION. Tiện nghi của quán ăn hoặc cơ sở khác chưa có mã phù hợp: tạm thời không tạo khía cạnh, chọn NEEDS_ADJUDICATION với ghi chú “TAXONOMY: …” để người phụ trách taxonomy xem xét (mục 5.5.2), không tự gán FACILITIES.

### 5.6.11. SAFETY và ENVIRONMENT

Rác, ô nhiễm, nước đục, tiếng ồn → ENVIRONMENT. Nguy hiểm cho người: lừa đảo, trộm cắp, tai nạn, nước xiết, sạt lở, sinh vật gây hại (đỉa, sứa) → SAFETY (mục 5.5.2). Bình luận có cả hai (“Sông nhiều rác, lại có đỉa”) → hai khía cạnh.

### 5.6.12. PRICE và SERVICE_QUALITY khi bị nói thách

Danh mục theo chủ thể bị chê (mục 10.9). Chủ thể là giá, hàng hóa hoặc nơi chốn (“Đồ ăn chặt chém”, “Bãi biển chặt chém”) → PRICE, negative. Chủ thể là người bán hoặc nhân viên (“Người bán hàng chặt chém”, ví dụ SERVICE_QUALITY ở mục 5.5.2) → SERVICE_QUALITY, negative. Bình luận chê cả hai (“Bán mắc mà còn quát khách”) → hai khía cạnh.

### 5.6.13. Thứ tự chọn danh mục khi phân vân

Cụ thể hóa năm bước cuối mục 8.5:

- Từ đánh giá chỉ ra thuộc tính → chọn theo thuộc tính: “đẹp” với cảnh → SCENERY; “sạch”, “bẩn” → theo nơi chốn (mục 5.6.5); “ngon” → FOOD; “đắt”, “rẻ” → PRICE; “đông” → CROWDING; “thân thiện” → SERVICE_QUALITY hoặc LOCAL_CULTURE theo vai trò (mục 5.6.4).
- Từ đánh giá chung (“tuyệt”, “thích”, “đáng đi”, “ổn”) → chọn theo loại đối tượng: cả điểm đến → OVERALL; điểm tham quan có tên → ATTRACTION; nơi lưu trú → ACCOMMODATION; món ăn → FOOD; hoạt động → ACTIVITY; xe, tàu, đường → TRANSPORT.
- “Đẹp” với đối tượng không phải cảnh: nơi lưu trú → ACCOMMODATION; tàu, xe → TRANSPORT; món ăn → FOOD; video → VIDEO_QUALITY; người trong video → không gán (mục 10.12).
- Vẫn còn hai mã: chọn mã cụ thể hơn (khác OVERALL) và chọn NEEDS_ADJUDICATION (mục 8.5, bước 5).

## 5.7. Ánh xạ từ phiên bản 1.0

Dữ liệu đã gán nhãn theo phiên bản 1.0 (nếu có) được chuyển đổi như sau trước khi dùng chung với dữ liệu mới:

| **Mã v1.0** | **Mã v1.1** | **Cách chuyển đổi** |
|---|---|---|
| DESTINATION | OVERALL | Đổi tên tự động; bổ sung target DESTINATION. |
| CLEANLINESS (nơi công cộng) | ENVIRONMENT | Rà soát thủ công: vệ sinh nơi công cộng chuyển sang ENVIRONMENT. |
| FACILITIES (ngoài lưu trú) | Mã phù hợp | Rà soát thủ công: tiện nghi của khu tham quan → ATTRACTION, bãi đỗ xe → TRANSPORT. |
| Các mã còn lại | Giữ nguyên | Bổ sung target theo Phần IV. |
| Câu hỏi gán neutral | — | Xóa khía cạnh; ghi comment_type QUESTION và question_aspects. |

**Từ phiên bản 1.3 sang 1.4.** Nhãn của đợt gán nhãn thử không phải gán lại. Khi chuyển đổi dữ liệu, giá trị SERVICE trong aspect_category và question_aspects được đổi tự động thành SERVICE_QUALITY; giá trị SERVICE trong target giữ nguyên. Nhóm cấp cao được suy ra lại theo bảng ở mục 5.5.1.

# PHẦN VI. NHÃN CẢM XÚC

## 6.1. Danh mục cảm xúc

```json
Bộ dữ liệu sử dụng đúng năm nhãn: positive, negative, neutral, mixed, undetermined. Nhãn cảm xúc được gán ở cấp khía cạnh. Nếu có nhiều ý kiến trên cùng một khía cạnh, người gán nhãn tổng hợp theo quy tắc dưới đây.
```

| **Nhãn** | **Định nghĩa** | **Ví dụ** |
|---|---|---|
| positive | Nội dung thể hiện cảm xúc hoặc đánh giá tích cực đối với khía cạnh | “Biển Nha Trang trong xanh.” |
| negative | Nội dung thể hiện cảm xúc hoặc đánh giá tiêu cực đối với khía cạnh | “Giá phòng quá cao, nhân viên phục vụ tệ.” |
| neutral | Nội dung cung cấp thông tin hoặc mô tả sự việc về một khía cạnh mà không thể hiện rõ cảm xúc | “Khách sạn cách trung tâm 2 km.” |
| mixed | Có bằng chứng thể hiện cả cảm xúc tích cực và tiêu cực đối với cùng một khía cạnh | “Phòng homestay trang trí đẹp và ấm cúng, nhưng vẫn khá lạnh vào ban đêm.” |
| undetermined | Nội dung mơ hồ, thiếu ngữ cảnh hoặc không đủ bằng chứng để kết luận cực tính, dù xác định được khía cạnh | “Đà Lạt dạo này thật sự không biết nói sao.” |

## 6.2. Positive — Tích cực

Gán positive khi có bằng chứng rõ ràng về sự hài lòng, khen ngợi, yêu thích hoặc đánh giá có lợi. Ví dụ: “Biển Phú Quốc rất đẹp.”, “Nhân viên phục vụ nhiệt tình.”, “Phòng sạch sẽ và thoải mái.”, “Hải sản Hạ Long rất tươi.”

Không gán positive chỉ vì có từ ngữ tích cực nếu ngữ cảnh cho thấy mỉa mai hoặc phủ định.

## 6.3. Negative — Tiêu cực

Gán negative khi có bằng chứng rõ ràng về sự không hài lòng, chê bai, phàn nàn hoặc đánh giá bất lợi. Ví dụ: “Khách sạn khá đắt.”, “Phòng quá bẩn.”, “Nhân viên phục vụ chậm.”, “Bãi biển quá đông.”, “Bị chặt chém.” Cần xét toàn bộ ngữ cảnh để xử lý phủ định hoặc cách nói mỉa mai.

## 6.4. Neutral — Trung tính

Các khía cạnh có nội dung thông tin rõ ràng nhưng không thể hiện cảm xúc tích cực hoặc tiêu cực được gán neutral. Ví dụ: “Resort này cách chợ đêm Dương Đông khoảng 3 km.” → aspect_text "Resort này", LOCATION, SERVICE, neutral.

Do không có ý kiến đánh giá, opinion_spans là [], evidence span có thể là toàn bộ câu, links là [] vì không có opinion span để liên kết.

Neutral **chỉ** dùng cho câu trần thuật cung cấp thông tin. Câu hỏi không được gán neutral (mục 6.8). Nếu bình luận chỉ liệt kê địa điểm mà không đánh giá hoặc cung cấp thông tin thuộc phạm vi taxonomy, dùng các mảng rỗng.

## 6.5. Mixed — Hỗn hợp

Gán mixed khi cùng một khía cạnh có ít nhất một ý kiến tích cực và một ý kiến tiêu cực được thể hiện rõ ràng. Ví dụ: “Phòng homestay thoáng nhưng hơi nhỏ.” → “thoáng”: positive; “hơi nhỏ”: negative; khía cạnh “Phòng homestay”: mixed. Trong aspect_sentiment chỉ tạo một phần tử với nhãn mixed; trong links tạo hai liên kết riêng với positive và negative.

Không gán mixed chỉ vì một khía cạnh tích cực và một khía cạnh khác tiêu cực. “Sa Pa đẹp nhưng giá homestay mắc quá.” là hai khía cạnh (SCENERY positive, PRICE negative), không phải một khía cạnh mixed.

## 6.6. Undetermined — Chưa xác định

Gán undetermined khi xác định được khía cạnh và có dấu hiệu thái độ nhưng không đủ căn cứ xác định cực tính. Ví dụ: “Đà Lạt dạo này thật sự không biết nói sao.”, “Trải nghiệm chợ nổi khó diễn tả quá.” Nếu không xác định được khía cạnh, không tự tạo aspect để gán undetermined.

## 6.7. Phân biệt neutral và undetermined

| **Tiêu chí** | **neutral** | **undetermined** |
|---|---|---|
| Nội dung | Rõ ràng, có thể diễn giải | Mơ hồ hoặc thiếu căn cứ |
| Thái độ | Không thể hiện cực tính | Có dấu hiệu thái độ nhưng chưa xác định được cực tính |
| Dạng câu | Câu trần thuật thông tin | Câu cảm thán, bày tỏ mơ hồ |
| Ví dụ | “Khách sạn cách biển 500 mét.” | “Không biết phải nói thế nào về Đà Lạt.” |

Không dùng neutral chỉ vì người gán nhãn không hiểu câu. Không dùng undetermined chỉ vì câu không có từ biểu thị cảm xúc.

## 6.8. Câu hỏi không được gán cực tính

Bình luận chỉ hỏi thông tin **không** được tự động gán neutral. Các nghiên cứu về bình luận YouTube du lịch ghi nhận nhiều câu hỏi lập kế hoạch chuyến đi; gán neutral cho chúng sẽ làm nhãn neutral bị chi phối bởi câu hỏi. Câu hỏi không biểu đạt đánh giá nên không tạo khía cạnh trong tệp nhãn chính; danh mục được hỏi ghi vào question_aspects (mục 9.4).

Nếu câu hỏi **chứa** ý kiến rõ ràng (“Sao giá vé cáp treo Fansipan đắt vậy?”), phần ý kiến được gán nhãn bình thường (PRICE, negative) và bình luận có comment_type OPINION. Xem thêm mục 10.1.

## 6.9. Các từ đánh giá mức trung bình

Các cụm như “bình thường”, “tạm được”, “cũng được”, “ok”, “không có gì đặc biệt” thường gặp trong bình luận du lịch:

- Gán **negative** khi ngữ cảnh cho thấy sự thất vọng so với kỳ vọng (“Nghe đồn ngon lắm, ăn thử thấy bình thường”).
- Gán **positive** khi câu có ý chấp nhận, hài lòng (“Giá vậy là ok rồi”).
- Gán **undetermined** khi không có căn cứ phân định (“Đồ ăn bình thường”).
- Không gán neutral cho các cụm này, vì đây là đánh giá chứ không phải thông tin.

Ví dụ bổ sung (v1.4), xử lý theo ba trường hợp trên: “Giá vậy là được rồi” → positive (chấp nhận); “Quán này cũng được” → undetermined (không có căn cứ phân định); “Đồn ngon lắm, ăn thấy cũng tạm” → negative (thất vọng so với kỳ vọng). “Tạm”, “tạm được”, “ổn”, “bt” được xử lý như các cụm trên.

## 6.10. Từ mô tả không tự mang cực tính

Nhiều từ mô tả (“rộng”, “cao”, “xa”, “gần”, “mới”, “cũ”, “nhiều”, “ít”, “đông”, “vắng”, “lạnh”, “nóng”) không tự cho biết khen hay chê. Áp dụng mục 6.4, 6.6 và 6.7:

- Câu trần thuật nêu sự việc → neutral: “Cách trung tâm 3 km”, “Cuối tuần khách đông hơn ngày thường”.
- Câu có dấu hiệu khen hoặc chê → theo dấu hiệu: “Xa quá, đi mệt” → negative; “Lạnh mà thích” → positive; “Đông nghẹt, chen không nổi” → negative; “Đông vui, nhộn nhịp” → positive; “Vắng, yên tĩnh dễ chịu” → positive; “Vắng tanh, buồn” → negative.
- “Quá đông”, “đông quá” là than phiền → negative, như ví dụ “Bãi biển quá đông” ở mục 6.3.
- Câu cảm thán có thái độ nhưng không rõ khen hay chê → undetermined: “Chợ gì mà rộng thế!”.
- Từ chỉ tình trạng xấu tự nó là chê: “ám khói đen”, “rêu mốc”, “xuống cấp” → negative.

## 6.11. So sánh trước và nay; so sánh với địa điểm ngoài phạm vi

Khi bình luận so sánh tình trạng trước đây với hiện nay của cùng một khía cạnh (“Hồi trước nước trong, giờ toàn rác”), chỉ ý kiến về hiện nay là opinion span và quyết định cảm xúc của khía cạnh; phần mô tả trước đây đưa vào evidence span (mục 7.2). Làm như vậy để không gán mixed cho một thay đổi theo thời gian và giữ đúng bảng 11.3. Đánh giá chỉ nói về quá khứ, không có vế so sánh, vẫn gán bình thường.

So sánh với địa điểm ngoài phạm vi: chỉ gán khi điểm đến trong phạm vi được nêu bằng chữ (mục 10.10). Câu dạng “[một nơi khác] không sánh được” không nêu điểm đến của video nên không gán (nguyên tắc 2).

# PHẦN VII. OPINION SPANS VÀ EVIDENCE SPANS

## 7.1. Quy tắc trích xuất opinion span

Opinion span là đoạn văn bản thể hiện ý kiến hoặc đánh giá của người viết. Người gán nhãn lấy đoạn ngắn nhất nhưng vẫn đủ thể hiện nội dung đánh giá. Ví dụ: “Biển Nha Trang rất đẹp.” → "rất đẹp"; “Khách sạn khá đắt.” → "khá đắt"; “Nhân viên phục vụ chậm.” → "chậm".

Không lấy toàn bộ câu làm opinion span nếu chỉ một cụm từ biểu đạt đánh giá. Đối với câu phủ định, lấy đủ phần cần thiết để giữ nguyên cực tính: với “không đẹp”, không chỉ lấy “đẹp”. Từ nhấn mạnh phương ngữ đi liền với từ đánh giá được giữ trong span (“ngon dữ thần”, “đẹp mê”).

**Ranh giới của opinion span (v1.4):**

| **Lấy** | **Không lấy** |
|---|---|
| Từ phủ định: “không đẹp”, “hông ngon” | Dấu câu, emoji |
| Phó từ chỉ mức độ đi liền: “rất”, “khá”, “hơi”, “quá”, “lắm”, “cực”, “siêu”, “ghê” | Tiểu từ cuối câu: “ạ”, “nhé”, “nha”, “luôn”, “thế”, “đấy”, “vậy”, “á”, “nè”, “hà” |
| Từ nhấn mạnh phương ngữ: “dữ thần”, “quá trời”, “mê” | “cũng” và chính danh từ khía cạnh (“cảnh”, “view”, “giá”) |
| Từ so sánh: “sạch hơn” (đối tượng được so sánh đưa vào evidence span) | Vế lý do “vì…”, “do…”, “nên…” (đưa vào evidence span) |

- Hai từ đánh giá nối bằng “và”, “nhưng”, “mà” hoặc dấu phẩy là hai opinion span riêng (mục 8.3).
- Lời khuyên: opinion span là cụm khuyên (“nên đi một lần”, “nhớ thử”).
- Một từ vừa gọi đối tượng vừa thể hiện đánh giá (chơi chữ, mục 10.15): opinion span là cả từ đó.

## 7.2. Quy tắc trích xuất evidence span

Evidence span là đoạn văn bản làm căn cứ xác định khía cạnh và cảm xúc. Ví dụ: “Biển Nha Trang rất đẹp.” → aspect_text "Biển Nha Trang", opinion span "rất đẹp", evidence span "Biển Nha Trang rất đẹp".

Evidence span có thể dài hơn opinion span để thể hiện rõ đối tượng được đánh giá. Evidence span luôn nằm trong comment_text; không đưa nội dung của tiêu đề hoặc mô tả video vào evidence span, kể cả khi ngữ cảnh đó được dùng để xác định khía cạnh ẩn.

**Vai trò của evidence span.** Opinion span cho biết **lời đánh giá**; evidence span cho biết **đoạn văn bản đủ để một người đọc kiểm chứng nhãn** (khía cạnh, target và cực tính). Hai span chỉ gần như trùng nhau ở các câu đơn giản. Evidence span phải rộng hơn opinion span trong các trường hợp:

- Mỉa mai: cần cả vế khen bề mặt và vế sự việc thực (mục 10.4).
- Hàm ý: cần phần mô tả sự việc dẫn đến đánh giá (mục 10.5).
- Trích dẫn và phản bác: cần cả vế trích dẫn và vế ý kiến của người viết (mục 10.6).
- Khía cạnh và ý kiến cách xa nhau trong câu, hoặc nằm ở hai mệnh đề khác nhau.

Khi đánh giá mô hình, báo cáo riêng nhóm bình luận có evidence span khác opinion span ngoài phần cụm từ khía cạnh (mục 16.4), để thấy giá trị của nhiệm vụ trích xuất bằng chứng.

Làm rõ (v1.4): mặc định evidence span là một mệnh đề chứa cả khía cạnh và ý kiến; không lấy cả câu nhiều mệnh đề. Evidence span của khía cạnh neutral là mệnh đề nêu thông tin. Evidence span của khía cạnh ẩn là mệnh đề chứa opinion span. Nhiều khía cạnh trong cùng một mệnh đề dùng chung một evidence span. Vế lý do và phần mô tả trước đây trong so sánh trước và nay (mục 6.11) nằm trong evidence span.

## 7.3. Quy ước chỉ số ký tự

- start: vị trí bắt đầu, tính từ 0.
- end: vị trí kết thúc, không bao gồm ký tự tại vị trí đó.
- text phải bằng chính xác comment_text[start:end].

Ví dụ với bình luận "Biển đẹp.": "Biển" có start = 0, end = 4; "đẹp" có start = 5, end = 8; "Biển đẹp" có start = 0, end = 8. Dấu chấm ở vị trí 8 không nằm trong span "Biển đẹp".

Sử dụng chỉ số chuỗi Unicode của Python nhất quán cho cả công cụ gán nhãn và chương trình kiểm tra. comment_text phải được chuẩn hóa Unicode về dạng NFC **một lần** trước khi gán nhãn (tiếng Việt có thể được gõ bằng ký tự dựng sẵn hoặc tổ hợp, làm lệch chỉ số). Không tính span trên văn bản đã sửa lỗi chính tả. Emoji được tính theo số ký tự Python của chính emoji đó.

Không để khoảng trắng ở đầu hoặc cuối span; không đưa dấu câu và emoji ở đầu hoặc cuối vào span. Các placeholder [USER], [PHONE] không nằm trong span nào (mục 10.8).

## 7.4. Bằng chứng cho nhãn trung tính và chưa xác định

Đối với neutral, evidence span có thể là câu thông tin thể hiện rõ nội dung được đề cập; không bắt buộc tạo opinion span. Đối với undetermined, evidence span nên chứa phần văn bản làm căn cứ cho sự mơ hồ. Trong cả hai trường hợp, không tạo links nếu thiếu opinion span hoặc nếu không thể xác định một liên kết có căn cứ.

## 7.5. Trường hợp không có opinion span

Nếu câu chỉ cung cấp thông tin trung tính và không có cụm từ đánh giá, sử dụng opinion_spans: []. Không tự tạo opinion span từ toàn bộ câu chỉ để hoàn thiện cấu trúc.

## 7.6. Trường hợp không có evidence span

Nếu không có bằng chứng phù hợp, sử dụng evidence_spans: []. Mỗi khía cạnh trong aspect_sentiment phải có ít nhất một evidence span tương ứng; chỉ bình luận không có khía cạnh mới được có evidence_spans rỗng.

# PHẦN VIII. QUY TẮC XỬ LÝ NHIỀU KHÍA CẠNH VÀ NHIỀU Ý KIẾN

## 8.1. Một bình luận có nhiều khía cạnh

Ví dụ: “Sa Pa đẹp nhưng giá homestay mắc quá.” → Khía cạnh 1: "Sa Pa", SCENERY, DESTINATION, positive. Khía cạnh 2: "giá homestay", PRICE, SERVICE, negative. Không gán một nhãn cảm xúc chung cho toàn bộ câu thay cho các nhãn ở cấp khía cạnh.

Hai khía cạnh khác danh mục có thể dùng chung aspect_text (như mục 8.2): “Bãi tắm đẹp và sạch” → SCENERY (“đẹp”) và ENVIRONMENT (“sạch”), cả hai có aspect_text “Bãi tắm”.

## 8.2. Một khía cạnh có nhiều ý kiến trái chiều

Ví dụ: “Phòng sạch sẽ, thoáng mát nhưng hơi nhỏ.” Theo lựa chọn tách riêng thuộc tính (mục 5.6.6), tách thành hai khía cạnh:

- CLEANLINESS: “sạch sẽ” → positive.
- ACCOMMODATION: “thoáng mát” → positive, “hơi nhỏ” → negative. Vì cùng khía cạnh có ý kiến trái chiều nên cảm xúc tổng hợp là mixed.

Hai khía cạnh có thể dùng chung aspect_text "Phòng" nhưng có aspect_id khác nhau. Cách phân loại này đã được khóa cho toàn bộ bộ dữ liệu; không trộn với chiến lược gộp tất cả vào ACCOMMODATION.

## 8.3. Một khía cạnh có nhiều ý kiến cùng cực tính

Ví dụ: “Phòng thoáng mát và rất thoải mái.” → tạo một phần tử aspect_sentiment, các opinion span riêng cho từng ý kiến, nhãn tổng hợp positive và liên kết riêng cho từng ý kiến. Không gộp nhiều ý kiến thành một span dài nếu có thể tách thành các cụm độc lập.

## 8.4. Một ý kiến có thể liên quan đến nhiều khía cạnh

Ví dụ: “Khách sạn gần bến tàu nên đi đảo rất tiện.” → LOCATION: "gần bến tàu" (thông tin vị trí); TRANSPORT: "đi đảo rất tiện" (đánh giá tích cực về di chuyển). Chỉ ghi nhận nhiều khía cạnh khi câu có đủ căn cứ cho từng khía cạnh; không nhân đôi một ý kiến theo suy đoán.

## 8.5. Khía cạnh chồng lấn

| **Bình luận** | **Khía cạnh có thể chồng lấn** | **Giải thích** |
|---|---|---|
| “Khách sạn gần biển nên đi lại rất thuận tiện.” | LOCATION – TRANSPORT | Vị trí gần biển liên quan đến sự thuận tiện di chuyển. |
| “Nhà hàng hải sản ven biển có view rất đẹp.” | FOOD – SCENERY | Đánh giá cảnh nhìn; chưa có đánh giá món ăn nên chỉ gán SCENERY (target SERVICE). |
| “Quán cà phê trên đồi, ngắm toàn cảnh Sa Pa rất đẹp.” | LOCATION – SCENERY | Vị trí và vẻ đẹp cảnh quan được đề cập cùng lúc. |
| “Resort sang trọng nhưng giá phòng quá cao.” | ACCOMMODATION – PRICE | Đánh giá chất lượng lưu trú và chi phí. |
| “Bãi biển đông quá nên tắm không thoải mái.” | CROWDING – ACTIVITY | Tình trạng đông đúc ảnh hưởng đến trải nghiệm tắm biển. |
| “Đường đèo Ô Quy Hồ quanh co nhưng cảnh hai bên rất đẹp.” | TRANSPORT – SCENERY | Đặc điểm tuyến đường và cảnh quan được đánh giá riêng. |

Phân tích ví dụ “Bãi biển đông quá nên tắm không thoải mái.”: Khía cạnh 1 — CROWDING, aspect_text "Bãi biển", opinion "đông quá", negative. Khía cạnh 2 — ACTIVITY, aspect_text "tắm", opinion "không thoải mái", negative. Hai khía cạnh có quan hệ nguyên nhân – kết quả nhưng vẫn gán riêng vì mỗi khía cạnh có đối tượng và ý kiến tương ứng.

Khi một cụm từ có thể thuộc nhiều danh mục: (1) xác định đối tượng đang được đánh giá; (2) đối chiếu định nghĩa và ví dụ; (3) chọn nhãn phù hợp nhất; (4) chỉ gán nhiều khía cạnh khi có bằng chứng cho các ý kiến riêng biệt; (5) đưa trường hợp khó vào danh sách phân xử. Không tự tạo mã nhãn mới để giải quyết bất đồng.

# PHẦN IX. LOẠI BÌNH LUẬN VÀ MỈA MAI (NHÃN BỔ SUNG)

Hai nhãn trong phần này được lưu ở comments_meta.jsonl. Chúng không thuộc đầu ra của bài toán ABSA (mục 1.4) nhưng giúp thống kê đặc trưng bình luận YouTube, phân tích lỗi mô hình theo nhóm và kiểm tra tính nhất quán của nhãn chính.

## 9.1. Danh mục loại bình luận (comment_type)

| **comment_type** | **Định nghĩa** | **Ví dụ** |
|---|---|---|
| OPINION | Có ít nhất một khía cạnh với target DESTINATION hoặc SERVICE mang cảm xúc positive, negative, mixed hoặc undetermined | “Biển Nha Trang sạch, nước trong.” |
| VIDEO_OPINION | Có khía cạnh target VIDEO; khía cạnh về điểm đến hoặc dịch vụ, nếu có, đều neutral | “Video quay đẹp thật, xem rất cuốn.” |
| QUESTION | Hỏi thông tin, không biểu đạt đánh giá | “Đi từ Hà Nội lên Sa Pa mất bao lâu?” |
| INFORMATION | Cung cấp thông tin thuộc phạm vi taxonomy; mọi khía cạnh (nếu có) đều neutral | “Resort cách chợ đêm 3 km.”<br>“Vé cáp treo giờ là 800 nghìn.” |
| OTHER | Lời chào, cảm ơn chung, kể lại không đánh giá, cảm thán hoặc emoji không xác định được đối tượng | “Cảm ơn bạn.”, “Đẹp quá!”, “Mình đi rồi.” |

Bình luận spam và không liên quan bị loại ở bước làm sạch (mục 10.7) nên không có giá trị comment_type riêng; số lượng của chúng được báo cáo trong thống kê làm sạch.

## 9.2. Thứ tự ưu tiên khi bình luận thuộc nhiều loại

Một bình luận có thể vừa hỏi vừa nhận xét. Chọn **một** giá trị theo thứ tự ưu tiên sau, dừng ở điều kiện đầu tiên thỏa mãn:

1. Có khía cạnh target DESTINATION hoặc SERVICE với cảm xúc khác neutral → OPINION.
2. Có khía cạnh target VIDEO → VIDEO_OPINION.
3. Có câu hỏi thông tin → QUESTION.
4. Có khía cạnh neutral → INFORMATION.
5. Các trường hợp còn lại → OTHER.

Ví dụ: “Video hay quá, cho mình hỏi homestay này giá bao nhiêu?” → có khía cạnh VIDEO (positive) và một câu hỏi, không có ý kiến về điểm đến → VIDEO_OPINION.

**Làm rõ (v1.4):**

- Hệ quả của thứ tự trên, khớp với kiểm tra ở mục 15.3: QUESTION và OTHER luôn không có khía cạnh; chưa có khía cạnh nào thì không thể là OPINION hay INFORMATION; đã có khía cạnh target DESTINATION hoặc SERVICE mang cảm xúc khác neutral thì luôn là OPINION, kể cả khi bình luận có câu hỏi.
- Dạng “X gì mà Y thế!” (“Chợ gì mà rộng thế!”) là câu cảm thán, không phải câu hỏi.
- Câu hỏi chứa đánh giá (“Sao vé đắt vậy?”, “Khách sạn tên gì mà đẹp thế?”) được gán như ý kiến (mục 6.8). Câu hỏi chỉ chứa một quan sát không mang đánh giá (“Sao hôm nay vắng thế nhỉ?”) là QUESTION, không tạo khía cạnh.

## 9.3. Nhãn mỉa mai (sarcasm)

```json
YES: bình luận có bằng chứng rõ về mỉa mai — nghĩa bề mặt (thường là lời khen) trái ngược với sự việc được kể hoặc thái độ thực sự (xem mục 10.4, trường hợp A).
NO: không có mỉa mai, hoặc có thể là mỉa mai nhưng thiếu căn cứ (trường hợp B). Trường hợp B được đánh dấu NEEDS_ADJUDICATION trong tệp quản trị.
```

Nhãn sarcasm không thay đổi cách gán cảm xúc: cảm xúc luôn gán theo ý thực sự của người viết. sarcasm = YES chỉ ghi nhận **hình thức diễn đạt**.

Làm rõ (v1.4): chỉ chọn YES khi bình luận có đủ hai vế, gồm lời khen bề mặt và sự việc trái ngược nằm ngay trong bình luận (trường hợp A, mục 10.4.2). Chỉ có từ cường điệu, emoji 🙂 hoặc “đỉnh cao luôn” mà không có vế trái ngược thì chọn NO (trường hợp B và C).

## 9.4. Danh mục khía cạnh được hỏi (question_aspects)

Khi comment_type = QUESTION, ghi các mã aspect_category mà câu hỏi hướng đến vào question_aspects, ví dụ “Vé cáp treo Hòn Thơm bao nhiêu tiền?” → ["PRICE"]; “Tháng 3 đi Sa Pa có lạnh không?” → ["WEATHER"]. Nếu không xác định được, để []. Với các comment_type khác, question_aspects luôn là [].

Trường này giữ lại thông tin “câu hỏi về khía cạnh nào” mà không cần gán cực tính giả cho câu hỏi.

# PHẦN X. CÁC TRƯỜNG HỢP ĐẶC BIỆT

## 10.1. Bình luận chỉ hỏi thông tin

Ví dụ: “Từ trung tâm Nha Trang đi VinWonders bằng cách nào?” Đây là câu hỏi về di chuyển, không mặc nhiên là tích cực, tiêu cực hay trung tính. Cách xử lý:

- Tệp nhãn chính: aspect_sentiment, opinion_spans, evidence_spans, links đều là [].
- comments_meta.jsonl: comment_type = QUESTION, question_aspects = ["TRANSPORT"].
- Không gán positive chỉ vì câu hỏi thể hiện sự quan tâm; không gán neutral.

“Khách sạn này có gần biển không?” → các mảng rỗng, QUESTION, question_aspects = ["LOCATION"]. Không suy đoán khách sạn gần hay xa biển.

Câu hỏi có hàm ý đánh giá rõ được xử lý như ý kiến: “Sao giá vé cáp treo Fansipan đắt vậy?” → PRICE, DESTINATION, negative, opinion "đắt vậy"; comment_type OPINION. Câu hỏi tu từ mỉa mai xử lý theo mục 10.4.

## 10.2. Bình luận ngắn

Bình luận ngắn thường thiếu đối tượng được đánh giá hoặc chỉ chứa một từ cảm xúc. Không suy đoán khía cạnh hoặc cảm xúc vượt quá những gì bình luận và ngữ cảnh được phép hỗ trợ. Tiêu đề và mô tả video có thể giúp xác định đối tượng theo điều kiện khía cạnh ẩn ở mục 5.3.

| **Bình luận** | **Cách xử lý** | **Lý do** |
|---|---|---|
| “Đẹp quá!” | Các mảng rỗng; OTHER | Có cảm xúc tích cực nhưng chưa biết đối tượng (cảnh hay cách quay) |
| “Biển đẹp quá!” | SCENERY, DESTINATION, positive | Có đối tượng và ý kiến rõ ràng |
| “Mắc quá!” (video review một homestay cụ thể) | PRICE, SERVICE, negative, aspect_text "" | Tiêu đề xác định duy nhất đối tượng là homestay được review; “mắc” chỉ có thể nói về giá |
| “Mắc quá!” (vlog tổng hợp nhiều dịch vụ) | Các mảng rỗng; OTHER | Không xác định được giá của dịch vụ nào |
| “OK”, “Cảm ơn!” | Các mảng rỗng; OTHER | Lời xã giao, không đánh giá khía cạnh du lịch |
| “Cảm ơn bạn, video rất hữu ích.” | VIDEO_QUALITY, VIDEO, positive | Đánh giá tính hữu ích của video |
| “Đã đi rồi.” | Các mảng rỗng; OTHER | Chỉ kể trải nghiệm |
| “Bao nhiêu tiền?” | Các mảng rỗng; QUESTION, ["PRICE"] | Câu hỏi thông tin, không gán cực tính |
| “Không đáng tiền!” | PRICE — negative nếu xác định được đối tượng | Có đánh giá tiêu cực về giá trị |
| “Quá đông!” | CROWDING, DESTINATION, negative nếu tiêu đề xác định một địa điểm duy nhất | Cần biết địa điểm nào đông |
| “Tuyệt vời!”, “Đỉnh!”, “Quá chất!”, “Hay!” | Các mảng rỗng; OTHER | Lời khen chung, chưa biết khen cảnh, dịch vụ hay video (mục 5.3) |
| “Đẹp quá chị Mai ơi!” | Các mảng rỗng; OTHER | Có thể khen người được gọi tên |
| “Nhìn ngon quá!” (video review một món duy nhất) | FOOD, positive, aspect_text "", target theo tiêu đề | “ngon” chỉ ra danh mục; tiêu đề xác định một đối tượng |
| “Nhìn thích quá!” (video có nhiều đối tượng) | Các mảng rỗng; OTHER | Không xác định được đối tượng |
| “Trong lành ghê!” (video về một điểm đến) | ENVIRONMENT, DESTINATION, positive, aspect_text "" | “trong lành” chỉ ra danh mục |
| “Dạ không ạ”, “Chuẩn rồi” (trả lời bình luận khác) | Các mảng rỗng; OTHER | Không hiểu được khi tách khỏi bình luận cha (mục 10.8) |
| “Hay quá, cảm ơn bạn chia sẻ” | Các mảng rỗng; OTHER (trường hợp C3) | Không nêu video hay cách làm video |

## 10.3. Bình luận chỉ có emoji

Bình luận chỉ có emoji luôn được để các mảng rỗng, comment_type OTHER, kể cả khi tiêu đề video gợi ý đối tượng. Lý do: emoji có nhiều nghĩa (yêu thích, đồng ý, chế giễu, ghê sợ, xúc động…) và không đủ căn cứ để xác định cả đối tượng lẫn cực tính một cách nhất quán giữa những người gán nhãn.

Khi emoji đi kèm văn bản (“Biển đẹp quá 😍”), văn bản là căn cứ chính; emoji có thể nằm trong evidence span nhưng không dùng làm opinion span duy nhất. Emoji có thể là dấu hiệu bổ sung của mỉa mai (“Dịch vụ nhanh ghê 🙂 chờ 2 tiếng”) nhưng không tự nó quyết định nhãn sarcasm.

Phản ứng cảm xúc viết bằng chữ (“Cười xỉu”, “Rùng mình luôn”, “Wow”, “Huhu”) được xử lý như emoji: các mảng rỗng, OTHER, trừ khi bình luận nêu rõ đối tượng và đánh giá (“Video hài quá” → VIDEO_QUALITY).

## 10.4. Bình luận mỉa mai

Bình luận mỉa mai được gán nhãn theo ý nghĩa mà người bình luận muốn truyền đạt, không chỉ dựa vào nghĩa đen. Ví dụ, “Khách sạn tuyệt vời thật đấy, mất nước cả buổi!” có từ “tuyệt vời” nhưng toàn câu thể hiện sự không hài lòng về tiện nghi. Cần phân biệt ba việc: khía cạnh (người viết đánh giá điều gì), cảm xúc (thái độ thực sự) và bằng chứng (phần văn bản hỗ trợ cách diễn giải).

### 10.4.1. Ví dụ bình luận mỉa mai trong du lịch

| **Bình luận** | **Khía cạnh** | **Cảm xúc** | **Dấu hiệu** |
|---|---|---|---|
| “Khách sạn tuyệt vời thật, mất nước cả buổi!” | FACILITIES | negative | Khen ngợi mâu thuẫn với sự cố |
| “Phòng sạch sẽ ghê, bụi bám đầy.” | CLEANLINESS | negative | Khen ngược với bằng chứng |
| “Đúng là thiên đường du lịch, bãi biển đông đến mức không nhúc nhích nổi!” | CROWDING | negative | Lời khen trái ngược tình trạng đông đúc |
| “Giá rẻ quá nhỉ, có mỗi đĩa ghẹ mà hết cả triệu!” | PRICE | negative | Mỉa mai về giá |
| “Dịch vụ nhanh thật, gọi nhân viên mãi không thấy.” | SERVICE_QUALITY | negative | Lời khen mâu thuẫn với trải nghiệm |
| “Sa Pa tháng 1 mà, đúng là thiên đường nhiệt đới!” | WEATHER | negative hoặc undetermined | So sánh trái ngược, cần ngữ cảnh |

### 10.4.2. Xử lý khi không chắc chắn có phải mỉa mai hay không

**Trường hợp A — Có bằng chứng mỉa mai rõ:** “Dịch vụ tuyệt vời thật, chờ nhận phòng hai tiếng.” → SERVICE_QUALITY, negative; sarcasm = YES.

**Trường hợp B — Có thể là mỉa mai nhưng thiếu ngữ cảnh:** “Đỉnh cao luôn!” → nếu không xác định được đối tượng, để các mảng rỗng; sarcasm = NO; đánh dấu NEEDS_ADJUDICATION.

**Trường hợp C — Khen thật:** “Khách sạn tuyệt vời, nhân viên hỗ trợ rất nhanh.” → positive cho các khía cạnh tương ứng; sarcasm = NO. Không đánh dấu mỉa mai chỉ vì có từ ngữ cường điệu.

### 10.4.3. Quy tắc xử lý bình luận mỉa mai

1. Gán theo ý nghĩa hàm ý: khi có bằng chứng mỉa mai rõ, gán cảm xúc theo thái độ thực sự thay vì nghĩa đen.
2. Giữ nguyên văn bản: không sửa aspect_text, opinion_spans hoặc evidence_spans để làm ý mỉa mai rõ hơn.
3. Dùng bằng chứng đủ rộng: nếu cần cả hai vế để nhận ra mỉa mai, evidence span bao gồm cả hai vế. Opinion span là vế thể hiện sự việc thực (“mất nước cả buổi”), không phải lời khen bề mặt.
4. Không suy diễn quá mức: “tuyệt vời”, “đỉnh cao”, “quá tốt” không tự động là mỉa mai.
5. Ghi sarcasm = YES trong comments_meta.jsonl; không thêm trường is_sarcastic vào tệp nhãn chính.
6. Xử lý bất đồng: nếu người gán nhãn không thống nhất, chuyển sang phân xử và bổ sung ví dụ chuẩn.

## 10.5. Bình luận có hàm ý

Bình luận có hàm ý là bình luận mà người đọc cần suy ra ý kiến từ thông tin được nói ra, thay vì từ ngữ đánh giá trực tiếp. Hàm ý khác mỉa mai: mỉa mai có sự đối lập giữa nghĩa bề mặt và thái độ thực sự; hàm ý truyền tải thái độ gián tiếp mà không có sự đối lập đó.

| **Bình luận** | **Khía cạnh** | **Cảm xúc** | **Giải thích** |
|---|---|---|---|
| “Lên Sa Pa cuối tuần mà tìm mãi không có chỗ đậu xe.” | TRANSPORT | negative | Hàm ý việc đỗ xe bất tiện |
| “Giá này thì chắc lần sau mình chọn chỗ khác.” | PRICE | negative | Hàm ý không hài lòng với giá |
| “Phòng nhỏ đến mức mở vali cũng khó.” | ACCOMMODATION | negative | Hàm ý phòng không đáp ứng nhu cầu |
| “Khách sạn xa phố cổ, tối muốn đi chơi cũng ngại.” | LOCATION | negative | Hàm ý vị trí gây bất tiện |
| “Mới 9 giờ tối mà hàng quán đã đóng gần hết.” | SERVICE_QUALITY hoặc LOCAL_CULTURE | Có thể negative | Cần phân xử phạm vi danh mục |
| “Đi một lần là đủ rồi.” | Chưa chắc xác định được | Có thể negative | Thiếu đối tượng cụ thể |
| “Đường xa thật, bù lại cảnh đẹp.” | TRANSPORT và SCENERY | negative và positive | Hai ý kiến thuộc hai khía cạnh khác nhau |
| “Nên quy hoạch cảnh quan thêm.” | Không tạo khía cạnh | — | Chỉ đề xuất, không đánh giá hiện trạng |
| “Cảnh bên dưới lộn xộn, nên quy hoạch lại.” | SCENERY | negative | Có đánh giá hiện trạng (“lộn xộn”) |
| “Nên tránh ngày lễ.” | Không tạo khía cạnh | — | Không nêu thuộc tính |
| “Tránh ngày lễ ra, đông kinh khủng.” | CROWDING | negative | Lý do nêu rõ thuộc tính |
| “Món ăn thì không biết vì chưa ăn.” | Không tạo khía cạnh | — | Chưa trải nghiệm, không có thái độ; không phải undetermined (mục 6.6) |
| “Âm thanh rè quá, mua mic đi.” | VIDEO_QUALITY | negative | Có đánh giá hiện trạng của video; opinion “rè quá” |

Ví dụ phân tích: “Đường lên Fansipan xa thật, nhưng cảnh nhìn từ trên cao rất đáng công.” → Khía cạnh 1: TRANSPORT, aspect_text "Đường lên Fansipan", opinion "xa thật", negative. Khía cạnh 2: SCENERY, aspect_text "cảnh nhìn từ trên cao", opinion "rất đáng công", positive. Hai khía cạnh có cảm xúc khác nhau nên không gán mixed.

Quy tắc:

1. Xác định khía cạnh trước: phải có căn cứ để biết người bình luận đang nói về giá, vị trí, phương tiện, cảnh quan hay dịch vụ.
2. Trích nguyên văn: không viết lại hàm ý thành câu không xuất hiện trong bình luận (không thay “chắc lần sau mình chọn chỗ khác” bằng “giá quá đắt”).
3. Gán cảm xúc theo ngữ cảnh khi hàm ý đủ rõ và có bằng chứng hỗ trợ.
4. Không suy diễn quá mức: nếu không xác định được đối tượng thì không tạo khía cạnh.
5. Dùng mixed đúng phạm vi: chỉ khi cùng một khía cạnh có cả ý kiến tích cực và tiêu cực.
6. Không thêm trường implicit_opinion hay is_implicit vào tệp nhãn chính.

| **Tình huống** | **Cách xử lý** |
|---|---|
| Hàm ý rõ, khía cạnh rõ | Gán khía cạnh và cảm xúc theo hàm ý |
| Có thái độ nhưng chưa rõ tích cực hay tiêu cực | undetermined, nếu xác định được khía cạnh |
| Có vẻ không hài lòng nhưng không rõ đối tượng | Các mảng rỗng |
| Cần suy đoán nhiều giả định mới hiểu được | Không suy diễn; chuyển phân xử nếu cần |
| Người gán nhãn bất đồng về hàm ý | Đối chiếu bằng chứng, thống nhất quy tắc, ghi nhận trong phân xử |

## 10.6. Bình luận trích dẫn ý kiến người khác

Người bình luận có thể nhắc lại hoặc thuật lại nhận xét của người khác: “Bạn mình bảo biển Phú Quốc đẹp lắm.”, “Nghe nói khách sạn này phục vụ kém.”, “Mọi người cứ bảo Sa Pa lạnh, nhưng mình thấy dễ chịu.”

Đề tài áp dụng **Phương án A — chỉ gán ý kiến của chính người bình luận** cho toàn bộ bộ dữ liệu:

1. Chỉ đưa vào opinion_spans những ý kiến người viết trực tiếp thể hiện hoặc rõ ràng xác nhận.
2. Không mặc định người bình luận đồng tình với nội dung được trích dẫn.
3. Khi người bình luận phản bác ý kiến được trích dẫn, gán theo thái độ của người bình luận.
4. Nếu bình luận chỉ thuật lại ý kiến người khác mà không thể hiện thái độ của người viết, để các mảng rỗng; comment_type OTHER.
5. Không tự động gán mixed chỉ vì hai người có ý kiến trái chiều.
6. Trường hợp không rõ người phát ngôn được đưa vào quy trình phân xử.

Mô tả danh tiếng (“món nổi tiếng”, “đặc sản ai cũng biết”, “nghe nói đắt”) là ý kiến của người khác hoặc của số đông, không phải ý kiến của người viết: xử lý như thuật lại, không tạo khía cạnh, trừ khi người viết xác nhận (“nổi tiếng thật, ăn rồi mới thấy ngon”).

| **Bình luận** | **Xử lý** |
|---|---|
| “Bạn mình bảo biển Phú Quốc đẹp lắm.” | Các mảng rỗng (chỉ thuật lại) |
| “Bạn mình bảo biển Phú Quốc đẹp lắm, đi rồi mới thấy đúng thật.” | SCENERY, positive (người viết xác nhận); opinion "đúng thật", evidence bao cả hai vế |
| “Mọi người bảo Sa Pa lạnh, nhưng mình thấy dễ chịu.” | WEATHER, positive theo ý người viết; opinion "dễ chịu" |
| “Chủ khách sạn bảo phòng sạch, nhưng mình thấy bụi đầy.” | CLEANLINESS, negative; opinion "bụi đầy" |
| “Bạn mình bảo giá đắt, mình thấy cũng hợp lý.” | PRICE, positive; opinion "cũng hợp lý" |
| “Có người khen, có người chê.” | Các mảng rỗng |

## 10.7. Bình luận spam hoặc không liên quan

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

**Đánh dấu bình luận cần loại khi gán nhãn (v1.4).** Bình luận thuộc các loại trên đôi khi còn sót sau bước làm sạch. Người gán nhãn không tự xóa và không gán nhãn ABSA cho các bình luận này: để các mảng rỗng, comment_type OTHER, sarcasm NO, dialect_markers NONE, chọn NEEDS_ADJUDICATION và ghi chú theo mẫu “LOAI: <mã>”. Người phụ trách dữ liệu quyết định loại và ghi vào nhật ký làm sạch.

| **Mã** | **Khi nào** |
|---|---|
| NGON_NGU | Phần đánh giá không viết bằng tiếng Việt. Câu tiếng Việt có chen từ tiếng Anh (“view”, “chill”, “resort”) vẫn được gán nhãn |
| QUANG_CAO | Rao bán, để lại số điện thoại hoặc Zalo, chủ cơ sở tự giới thiệu hoặc mời khách |
| LAC_DE | Không liên quan đến du lịch, điểm đến hay video |
| CONG_KICH | Xúc phạm cá nhân, kỳ thị vùng miền hoặc dân tộc, phát ngôn chính trị không đánh giá điểm đến |
| VO_NGHIA | Chuỗi ký tự vô nghĩa |

Lời lẽ gay gắt hoặc thô tục nhưng vẫn đánh giá một khía cạnh du lịch không bị loại (dòng “Phàn nàn gay gắt nhưng liên quan” ở bảng trên).

## 10.8. Sử dụng ngữ cảnh tiêu đề và mô tả video

Tiêu đề và mô tả video là ngữ cảnh duy nhất được phép ngoài chính bình luận. Chúng được dùng để:

- Xác định điểm đến mà bình luận đang nói đến khi bình luận không nêu tên (“Ở đây biển đẹp thật” dưới video về Phú Quốc → aspect_text "biển", SCENERY, DESTINATION).
- Xác định đối tượng của khía cạnh ẩn khi thỏa mãn điều kiện ở mục 5.3.
- Phân định target khi bình luận nói “homestay này”, “quán này” dưới video review một cơ sở cụ thể (→ SERVICE).

Khi ngữ cảnh là cần thiết để ra nhãn (không có nó thì nhãn sẽ khác), ghi nguồn đã dùng vào context_used trong comments_meta.jsonl. Nếu chỉ riêng bình luận đã đủ, context_used = [] dù người gán nhãn có đọc tiêu đề. Trường này cho phép đo riêng hiệu quả mô hình trên nhóm bình luận phụ thuộc ngữ cảnh (mục tiêu 2).

Tiêu đề và mô tả **không** được dùng để:

- Suy ra cảm xúc. Tiêu đề “Phú Quốc đắt đỏ?” không làm bình luận “Mình thấy cũng được” trở thành PRICE.
- Tạo opinion span hoặc evidence span (mọi span nằm trong comment_text).
- Gán nhãn cho bình luận trả lời dựa trên bình luận cha. Bình luận trả lời được gán nhãn như bình luận độc lập; nếu không hiểu được khi tách khỏi bình luận cha, để các mảng rỗng.

**Bổ sung (v1.4):**

- Placeholder [USER], [PHONE] thay cho tên người dùng và số điện thoại đã che. Không đưa vào span nào và không đoán người hay vật bị che: “[USER] cái này còn hơn tivi” → các mảng rỗng.
- context_used trong mục tiêu 1 chỉ dùng TITLE và DESCRIPTION; không chọn TRANSCRIPT và không điền transcript_segment_ids (bản chép lời thuộc phần mở rộng, Phần XVIII). Khía cạnh ẩn luôn có TITLE hoặc DESCRIPTION. Khía cạnh tường minh chỉ ghi context_used khi bỏ ngữ cảnh thì nhãn sẽ khác.

## 10.9. Phương ngữ, teencode và cách viết không chuẩn

Dữ liệu ba miền chứa nhiều từ địa phương và cách viết tắt. Người gán nhãn hiểu nghĩa để gán nhãn nhưng **không** sửa văn bản; span vẫn lấy nguyên văn. Bảng tham khảo:

| **Cách viết** | **Nghĩa** | **Ảnh hưởng đến nhãn** |
|---|---|---|
| mắc, mắc dữ | đắt, rất đắt | PRICE, negative |
| rẻ rề, rẻ bèo | rất rẻ | PRICE, thường positive |
| chặt chém, chém, hét giá | bán giá cao bất hợp lý | PRICE negative khi chê giá hoặc nơi chốn; SERVICE_QUALITY negative khi chê người bán; gán cả hai khi bình luận chê cả hai (mục 5.6.12) |
| dữ thần, dữ dằn, quá trời, hết nấc, xỉu | rất (nhấn mạnh) | Giữ trong opinion span, không đổi cực tính |
| hông, hổng, hong, k, ko, hk, kh | không | Lưu ý phủ định: “hông ngon” là negative |
| răng, rứa, mô, tê, chi | sao, thế, đâu, kia, gì (miền Trung) | Thường xuất hiện trong câu hỏi; xác định comment_type |
| dzậy, zị, dị, z | vậy | Không ảnh hưởng nhãn |
| đc, dc, đk | được | “cũng đc” xử lý theo mục 6.9 |
| bt | bình thường hoặc biết | Xác định theo ngữ cảnh; nếu không rõ, không dùng làm opinion span |
| đỉnh, xịn, xịn sò, chill, phê | rất tốt, dễ chịu | Thường positive |
| tệ hại, phèn, xu cà na | kém | Thường negative |
| hoang sơ, yên bình, mộc mạc, trong lành | còn nguyên vẻ tự nhiên, yên tĩnh, giản dị, không khí sạch | Thường positive (trường hợp C4) |
| Bãi chém (chơi chữ từ Bãi Cháy) | nơi hay chặt chém | PRICE negative (mục 10.15) |

Bình luận không dấu (“bien dep qua”) vẫn được gán nhãn nếu hiểu được; aspect_text là "bien", không thêm dấu. Từ không có trong bảng và chưa rõ nghĩa được ghi vào tệp quản trị để bổ sung bảng ở phiên bản sau.

Chữ không dấu có hai cách đọc cho ra nhãn khác nhau (“canh” là “cảnh” hay “canh”) và phần còn lại của câu không giúp phân định: không gán phần đó. Bình luận không giải mã được: các mảng rỗng, OTHER.

## 10.10. Bình luận nhắc nhiều điểm đến hoặc so sánh

- Chỉ gán khía cạnh cho điểm đến thuộc sáu điểm đến của đề tài. Ý kiến về địa điểm ngoài phạm vi (“Đà Nẵng thì đẹp hơn”) không được gán nhãn.
- Câu so sánh: “Biển Phú Quốc sạch hơn biển Vũng Tàu nhiều.” → gán ENVIRONMENT, DESTINATION, positive cho "Biển Phú Quốc"; không gán cho Vũng Tàu (ngoài phạm vi).
- So sánh giữa hai điểm đến trong phạm vi: “Đà Lạt yên bình hơn Sa Pa.” → OVERALL, positive cho "Đà Lạt". Không suy ra negative cho Sa Pa vì “kém yên bình hơn” không đồng nghĩa với đánh giá tiêu cực.
- Bình luận nhắc điểm đến khác với điểm đến của video (“Xem video Hạ Long mà nhớ Sa Pa ghê”) chỉ được gán nhãn nếu có ý kiến rõ về điểm đến đó.

**Bổ sung (v1.4):**

- Vùng chứa điểm đến (“miền Tây” với Cần Thơ, “Tây Bắc” với Sa Pa) được gán khi nói về đặc điểm chung của vùng, như ví dụ “Người dân miền Tây hiếu khách” (mục 5.5.2). Cả nước (“Việt Nam đẹp quá”, “non sông gấm vóc”) không phải một trong sáu điểm đến nên không gán.
- Địa điểm lân cận thuộc tỉnh khác mà tiêu đề hoặc mô tả giới thiệu như một phần chuyến đi tới điểm đến: gán như thuộc điểm đến (trường hợp C1).
- So sánh mà chỉ nêu địa điểm ngoài phạm vi (“[nơi khác] không sánh được”): không gán (mục 6.11).

## 10.11. Nhãn dấu hiệu phương ngữ

Miền của điểm đến không cho biết phương ngữ của người viết: bình luận dưới video Sa Pa có thể dùng từ miền Nam (“homestay mắc quá”). Để đo và bảo đảm tính khái quát hóa theo vùng miền của ngôn ngữ, mỗi bình luận được gán hai trường trong comments_meta.jsonl:

```json
dialect_markers: NORTH, CENTRAL, SOUTH khi các từ phương ngữ trong bình luận thuộc cùng một miền; MIXED khi có từ của từ hai miền trở lên; NONE khi không có dấu hiệu phương ngữ.
dialect_terms: danh sách các từ phương ngữ làm căn cứ, viết thường, đúng như xuất hiện trong bình luận.
```

**Từ điển dấu hiệu phương ngữ** (dùng chung cho người gán nhãn và script validate_absa.py):

| **Miền** | **Từ (nghĩa phổ thông)** | **Lưu ý** |
|---|---|---|
| SOUTH | mắc (đắt), hông / hổng (không), dữ thần / dữ dằn (rất), quá trời (rất nhiều), rẻ rề (rất rẻ), bự (to), vô (vào), thiệt (thật), tui (tôi), nè (này, tiểu từ), ổng / bả (ông ấy / bà ấy), dìa (về) | “vô” trong “vô cùng, vô lý”; “mắc” trong “mắc kẹt, mắc lỗi”; “thiệt” trong “thiệt hại” không tính |
| CENTRAL | răng (sao), rứa (thế, vậy), mô (đâu), tê (kia), ni (này), nớ (đó), chừ (bây giờ), mạ (mẹ), chi (gì), hỉ / hè (nhỉ) | “mô” trong “mô tả, mô hình”; “chi” trong “chi phí, chi tiết”; “hè” trong “mùa hè”; “ni” trong “ni lông” không tính |
| NORTH | nhỉ, thế (tiểu từ cuối câu), đấy, cơ (tiểu từ), giời (trời), chứ lị, dưng mà (nhưng mà) | Tín hiệu yếu hơn vì tiếng Việt phổ thông dựa trên phương ngữ Bắc; “thế” trong “thế giới, như thế, thế nào”, “cơ” trong “cơ hội, cơ sở” không tính |

Quy tắc:

1. Chỉ tính từ **mang tính địa phương rõ** theo từ điển. Teencode (k, đc, j), từ lóng chung (đỉnh, xịn, chill) và lỗi chính tả không phải dấu hiệu phương ngữ.
2. Chỉ tính khi từ được dùng với nghĩa địa phương; không tính khi là một phần của từ ghép phổ thông (cột Lưu ý).
3. Quy trình bán tự động: chạy validate_absa.py --suggest-dialect để nhận gợi ý; người gán nhãn xác nhận hoặc sửa. Từ địa phương chưa có trong từ điển vẫn được ghi vào dialect_terms (script sẽ cảnh báo) và được đề xuất bổ sung vào từ điển ở phiên bản sau.
4. Nhãn phương ngữ không ảnh hưởng đến nhãn ABSA; từ phương ngữ vẫn có thể nằm trong opinion span (mục 10.9).

**Lưu ý:** dialect_markers chỉ mô tả **dấu hiệu ngôn ngữ trong văn bản**, không phải quê quán hay nơi sống của người viết. Không suy đoán, không ghi và không phát hành bất kỳ thông tin nào về nguồn gốc cá nhân của người bình luận. Khi báo cáo, dùng cách gọi “bình luận có dấu hiệu phương ngữ miền Nam”, không dùng “người miền Nam”.

Làm rõ (v1.4): dialect_terms chép đúng như trong bình luận (viết thường), và mỗi từ phải xuất hiện trong comment_text. dialect_markers phải khớp với miền của các từ đã ghi; không có từ nào thì dialect_markers là NONE và dialect_terms rỗng. Khi tạo nhiệm vụ, công cụ điền sẵn gợi ý từ từ điển; người gán nhãn xác nhận hoặc sửa.

## 10.12. Bình luận về người xuất hiện trong video

Mục 4.1 xếp vào VIDEO “cách dẫn của người làm video”; ngoại hình hay đời tư của người trong video không phải video và không phải điểm đến (nguyên tắc 10).

| **Bình luận** | **Xử lý** | **Lý do** |
|---|---|---|
| “Anh dẫn duyên, nói dễ hiểu.” | VIDEO_QUALITY, VIDEO, positive | Cách dẫn |
| “Bạn review kỹ, thông tin chi tiết.” | VIDEO_QUALITY, VIDEO, positive | Nội dung, tính hữu ích |
| “Chị xinh quá.”, “Cả nhà dễ thương ghê.”, “Anh này ăn khỏe thật.” | Các mảng rỗng; OTHER | Ngoại hình, tính cách, thói quen |
| Trêu chọc hoặc xúc phạm người làm video | Các mảng rỗng; OTHER; nếu nặng thì ghi chú “LOAI: CONG_KICH” (mục 10.7) | — |
| “Cô bán hàng trong clip dễ thương ghê.” | SERVICE_QUALITY, SERVICE, positive | Người bán là người cung cấp dịch vụ ở điểm đến (mục 5.6.4) |

## 10.13. Bình luận chỉ ra video sai thông tin

VIDEO_QUALITY gồm nội dung và tính hữu ích của video (mục 5.5.2), nên bình luận nói rõ video sai là đánh giá tiêu cực về video. Bình luận chỉ cập nhật thông tin thì không phải đánh giá video, vì video có thể đúng ở thời điểm quay.

| **Bình luận** | **Xử lý** | **Lý do** |
|---|---|---|
| “MC nói sai rồi, phố này chưa từng có tuyết.” | A1: VIDEO_QUALITY, VIDEO, negative, aspect_text “MC”, opinion “nói sai”<br>A2: WEATHER, DESTINATION, neutral, aspect_text “tuyết”<br>comment_type VIDEO_OPINION (mục 9.2) | Nói rõ video sai; thông tin người viết đưa ra là khía cạnh neutral riêng |
| “Clip nói vé 30k mà giờ 170k rồi.” | PRICE, DESTINATION, neutral, aspect_text “vé”; INFORMATION | Chỉ cập nhật thông tin |

## 10.14. Bình luận dài nhiều chủ đề

Gán từng mệnh đề có đánh giá hoặc thông tin thuộc taxonomy, mỗi mệnh đề một evidence span (mục 7.2). Bỏ qua các mệnh đề lạc đề như chính trị, chuyện riêng, lời chào, lời chúc. Không suy ra đánh giá cho một mệnh đề từ giọng điệu chung của cả bình luận.

## 10.15. Chơi chữ và biệt danh

Chơi chữ hoặc biệt danh mang đánh giá rõ được gán theo nghĩa người viết muốn nói, như với mỉa mai (mục 10.4). “Bãi chém” (chơi chữ từ Bãi Cháy) → PRICE, DESTINATION, negative. Vì cùng một từ vừa chỉ đối tượng vừa thể hiện đánh giá, opinion span là cả từ đó, khía cạnh là khía cạnh ẩn với đối tượng lấy từ tiêu đề, context_used TITLE. Chơi chữ không rõ nghĩa thì không gán (câu hỏi (1) ở mục 5.4).

# PHẦN XI. QUY TẮC TẠO LINKS

## 11.1. Nguyên tắc liên kết

Mỗi phần tử links thể hiện một mối quan hệ giữa một khía cạnh, một ý kiến, một bằng chứng và cảm xúc cụ thể của ý kiến đó. Các ID phải tồn tại trong trường tương ứng. Mỗi opinion span phải xuất hiện trong ít nhất một liên kết.

## 11.2. Phân biệt cảm xúc tổng hợp và cảm xúc của ý kiến

Khi một khía cạnh có hai ý kiến trái chiều: aspect_sentiment.sentiment là mixed; link của ý kiến tích cực là positive; link của ý kiến tiêu cực là negative. Khi các ý kiến cùng cực tính, nhãn tổng hợp là positive hoặc negative tương ứng.

links.sentiment chỉ nhận positive, negative hoặc undetermined (không dùng mixed và neutral ở cấp ý kiến). Đối với neutral, không có opinion span nên không tạo link. Đối với undetermined, chỉ tạo link khi có một biểu hiện thái độ đủ xác định để liên kết; nếu không, để links là [].

## 11.3. Quan hệ giữa cảm xúc tổng hợp và cảm xúc liên kết

| **aspect_sentiment.sentiment** | **links của khía cạnh đó phải thỏa mãn** |
|---|---|
| positive | Có ít nhất một link; mọi link đều positive |
| negative | Có ít nhất một link; mọi link đều negative |
| mixed | Có ít nhất một link positive và ít nhất một link negative |
| neutral | Không có link |
| undetermined | Không có link, hoặc mọi link đều undetermined |

## 11.4. Thao tác trên công cụ gán nhãn

Trên Label Studio (mục 13.6), người gán nhãn đánh dấu các vùng và nối chúng bằng relation; công cụ chuyển đổi tạo aspect_sentiment, opinion_spans, evidence_spans và links từ các vùng và relation này.

| **Vùng** | **Thuộc tính cần chọn** |
|---|---|
| ASPECT | aspect_category, target, sentiment cấp khía cạnh |
| IMPLICIT_ASPECT | Như ASPECT; đặt trùng đúng vùng OPINION của khía cạnh đó |
| OPINION | link_sentiment: positive, negative hoặc undetermined (không có neutral và mixed, mục 11.2) |
| EVIDENCE | Không có thuộc tính |

- Mỗi OPINION nối với ít nhất một ASPECT hoặc IMPLICIT_ASPECT và ít nhất một EVIDENCE.
- Khía cạnh neutral không có OPINION: nối trực tiếp ASPECT với EVIDENCE.
- Khía cạnh ẩn luôn nối với ít nhất một OPINION (mục 15.3).
- Mỗi EVIDENCE phải được nối với ít nhất một vùng.
- Cảm xúc của khía cạnh phải khớp với link_sentiment của các OPINION nối với nó theo bảng 11.3.

# PHẦN XII. VÍ DỤ JSONL HOÀN CHỈNH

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

## 12.1. Ví dụ 1 — Hai khía cạnh, hai cảm xúc, hai đối tượng (Sa Pa, miền Bắc)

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

**Giải thích:** “mắc” là cách nói “đắt” phổ biến ở miền Nam (xem mục 10.9), nên dialect_markers = SOUTH (mục 10.11) — đây là dấu hiệu ngôn ngữ trong văn bản, không phải thông tin về quê quán của người viết, dù video nói về một điểm đến miền Bắc. Giá homestay là giá của một dịch vụ lưu trú nên target là SERVICE; vẻ đẹp của Sa Pa là đặc điểm của điểm đến nên target là DESTINATION.

## 12.2. Ví dụ 2 — Một khía cạnh có cảm xúc hỗn hợp (Đà Lạt, miền Trung)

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
      "text": "Phòng homestay thoáng",
      "start": 0,
      "end": 21
    },
    {
      "evidence_id": "E2",
      "text": "hơi nhỏ",
      "start": 28,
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
      "evidence_id": "E2",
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

## 12.3. Ví dụ 3 — Khía cạnh trung tính, bình luận thông tin (Phú Quốc, miền Nam)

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
      "aspect_text": "Resort này",
      "aspect_category": "LOCATION",
      "target": "SERVICE",
      "sentiment": "neutral"
    }
  ],
  "opinion_spans": [],
  "evidence_spans": [
    {
      "evidence_id": "E1",
      "text": "Resort này cách chợ đêm Dương Đông khoảng 3 km.",
      "start": 0,
      "end": 47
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

## 12.4. Ví dụ 4 — Khía cạnh chưa xác định được cảm xúc (Nha Trang, miền Trung)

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
      "text": "Nha Trang dạo này thật sự không biết nói sao.",
      "start": 0,
      "end": 45
    }
  ],
  "links": []
}
```

Tệp nhãn bổ sung (comments_meta.jsonl):

```json
{"comment_id":"C000004","video_id":"V004","parent_comment_id":"","language":"vi","comment_type":"OPINION","sarcasm":"NO","dialect_markers":"NONE","dialect_terms":[],"question_aspects":[],"context_used":[],"transcript_segment_ids":[]}
```

**Giải thích:** Có dấu hiệu thái độ đối với điểm đến nhưng không đủ căn cứ để xác định cực tính. Bình luận vẫn là OPINION vì có khía cạnh mang nhãn undetermined (xem mục 9.2).

## 12.5. Ví dụ 5 — Câu hỏi thông tin, không gán cực tính (Sa Pa, miền Bắc)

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

## 12.6. Ví dụ 6 — Vừa nhận xét video vừa nhận xét điểm đến (Hạ Long, miền Bắc)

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
      "text": "mê luôn",
      "start": 41,
      "end": 48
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

**Giải thích:** “đẹp” ở vế đầu nói về cách quay (VIDEO), không phải về cảnh. Vì có ý kiến về điểm đến nên comment_type là OPINION theo thứ tự ưu tiên ở mục 9.2, không phải VIDEO_OPINION.

## 12.7. Ví dụ 7 — Bình luận mỉa mai (Phú Quốc, miền Nam)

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

## 12.8. Ví dụ 8 — Khía cạnh ẩn, đối tượng xác định nhờ tiêu đề video (Cần Thơ, miền Nam)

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
      "text": "mê luôn",
      "start": 14,
      "end": 21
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

**Giải thích:** Đối tượng (chợ nổi Cái Răng) không xuất hiện trong bình luận nhưng được xác định duy nhất từ tiêu đề và mô tả video; “đi một lần” cho thấy bình luận nói về việc ghé nơi này chứ không phải về cách quay. Vì vậy aspect_text = "" (khía cạnh ẩn, mục 5.3). Ý kiến và bằng chứng vẫn chỉ lấy trong comment_text.

## 12.9. Ví dụ 9 — Văn hóa địa phương, ẩm thực và phương ngữ (Cần Thơ, miền Nam)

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
      "aspect_text": "đặc sản ở đây",
      "aspect_category": "FOOD",
      "target": "DESTINATION",
      "sentiment": "positive"
    },
    {
      "aspect_id": "A3",
      "aspect_text": "đặc sản ở đây",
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
      "text": "đặc sản ở đây thì ngon",
      "start": 39,
      "end": 61
    },
    {
      "evidence_id": "E3",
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
      "evidence_id": "E3",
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

## 12.10. Ví dụ 10 — Bình luận không có khía cạnh được đánh giá (Nha Trang, miền Trung)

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

## 12.11. Ví dụ 11 — Phần mở rộng: khía cạnh ẩn xác định nhờ bản chép lời (Đà Lạt, miền Trung)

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

**Giải thích:** Chỉ với tiêu đề và mô tả, “đắt” có thể nói về chợ đêm, chỗ ở hay khu du lịch, nên không đủ căn cứ. Mốc 6:12 trỏ tới đoạn V011_S014 (6:05–6:21), trong đó người làm video nói về giá vé khu du lịch thác. Vì vậy khía cạnh ẩn được xác định là PRICE, target DESTINATION (giá vé điểm tham quan, mục 4.3). Người bình luận tự nêu ý kiến “đắt thật”, nên gán nhãn; câu “mình thấy hơi đắt” trong bản chép lời là ý kiến của người làm video và không bao giờ được dùng làm span. Mốc “6:12” được giữ nguyên trong comment_text.

# PHẦN XIII. QUY TRÌNH GÁN NHÃN VÀ PHÂN XỬ

## 13.1. Quy trình cho mỗi bình luận

1. Đọc tiêu đề, mô tả video và toàn bộ bình luận.
2. Kiểm tra bình luận có thuộc tập ABSA không (không phải spam, không lạc đề, là tiếng Việt).
3. Xác định những đối tượng hoặc thuộc tính được đánh giá hoặc được cung cấp thông tin.
4. Chọn aspect_text nguyên văn, hoặc "" nếu là khía cạnh ẩn hợp lệ.
5. Chọn aspect_category theo taxonomy và target theo Phần IV.
6. Xác định ý kiến và cực tính của từng ý kiến.
7. Tổng hợp cảm xúc cấp khía cạnh.
8. Trích xuất opinion_spans và evidence_spans.
9. Tạo các phần tử links.
10. Gán comment_type, sarcasm, dialect_markers và dialect_terms (mục 10.11), question_aspects và ghi context_used (cùng transcript_segment_ids nếu dùng bản chép lời) trong comments_meta.jsonl.
11. Kiểm tra ID, chỉ số ký tự, nhãn và JSONL bằng công cụ kiểm tra tự động.
12. Đánh dấu trường hợp cần phân xử trong annotation_admin.csv, không thêm trường vào bản ghi chính.

**Khi phân vân (v1.4).** Tra theo thứ tự: Phần X (trường hợp đặc biệt) → Phần IV–IX → nguyên tắc ở mục 1.6; quy tắc cụ thể hơn được ưu tiên. Bước 3 thực hiện bằng bốn câu hỏi ở mục 5.4. Khi chọn NEEDS_ADJUDICATION phải ghi chú theo một trong các mẫu: “Mục <số>: <cách hiểu 1> / <cách hiểu 2>”; “LOAI: <mã>” (mục 10.7); “TAXONOMY: <mô tả>” (mục 5.5.2). Bình luận không giải mã được thì để các mảng rỗng; không bắt buộc đánh dấu phân xử.

## 13.2. Tổ chức gán nhãn

**Giai đoạn 1 — Đào tạo:** Tất cả người gán nhãn đọc cùng phiên bản hướng dẫn và thực hành trên một tập ví dụ chung gồm bình luận của cả sáu điểm đến.

**Giai đoạn 2 — Gán nhãn thử:** Mỗi người gán nhãn độc lập trên cùng tập thử (Phần XIV).

**Giai đoạn 3 — So sánh:** Đối chiếu target, khía cạnh, cảm xúc, span, liên kết, comment_type và sarcasm; tính chỉ số đồng thuận.

**Giai đoạn 4 — Phân xử:** Thảo luận bất đồng dựa trên bằng chứng. Nếu không thống nhất, người thứ ba hoặc người phụ trách dữ liệu đưa ra quyết định.

**Giai đoạn 5 — Điều chỉnh:** Xem xét trường hợp bất đồng, khía cạnh khó phân biệt và nhãn có tần suất thấp; cập nhật taxonomy và hướng dẫn trước khi triển khai trên dữ liệu lớn.

**Giai đoạn 6 — Gán nhãn chính thức:** Khóa phiên bản hướng dẫn và triển khai gán nhãn hàng loạt. Ưu tiên kiểm tra các trường hợp phức tạp như mỉa mai, nhiều khía cạnh, khía cạnh ẩn và phương ngữ.

**Giai đoạn 7 — Kiểm tra chất lượng:** Rà soát ngẫu nhiên theo từng điểm đến và kiểm tra tự động trước khi nghiệm thu.

Không dùng nhãn của một người làm đáp án chuẩn mặc định mà không có quy trình đối chiếu. Trong gán nhãn chính thức, tập test được gán nhãn kép 100% và phân xử; với tập train và dev, 10% bình luận của mỗi điểm đến được gán nhãn kép để theo dõi độ đồng thuận liên tục.

Tập test được gán nhãn kép bởi cặp người gán nhãn thuộc hai miền khác nhau, đổi cặp mỗi tuần trong 3 tuần; mỗi lô chèn 5% bình luận có đáp án (mục 13.5). Bất đồng mà cặp không thống nhất được do một người thứ ba thuộc miền không có trong cặp phân xử; người phụ trách dữ liệu quyết định cuối cùng (quyết định của nhóm ngày 16/12/2026).

## 13.3. Quy tắc giải quyết bất đồng

1. Xác định loại bất đồng: target, khía cạnh, danh mục, cảm xúc, span, liên kết, comment_type hoặc sarcasm.
2. Đọc lại bình luận gốc cùng tiêu đề và mô tả video.
3. Đối chiếu với định nghĩa và ví dụ trong hướng dẫn.
4. Xem xét các cách diễn giải có thể dựa trên bằng chứng.
5. Chọn phương án phù hợp nhất với quy tắc đã thống nhất.
6. Ghi lại quyết định trong annotation_admin.csv.
7. Nếu phát hiện vấn đề lặp lại, sửa hướng dẫn, tăng phiên bản và rà soát những bản ghi chịu ảnh hưởng.

## 13.4. Gán nhãn theo vòng cho học chủ động

Để phục vụ mục tiêu 3, việc gán nhãn tập gold được tổ chức theo vòng thay vì một lượt duy nhất:

1. **Cố định tập kiểm thử trước:** tập test (khoảng 500 bình luận) và dev (khoảng 250 bình luận) của mỗi điểm đến được chọn ngẫu nhiên phân tầng theo video_type; tập test được gán nhãn kép 100% và phân xử đầy đủ **trước** khi bắt đầu các vòng học chủ động. Tập này không bao giờ được chọn lại hay sửa nhãn theo kết quả mô hình.
2. **Vòng 0 (tập khởi tạo):** chọn ngẫu nhiên phân tầng một lượng nhỏ bình luận từ phần train của mỗi điểm đến (gợi ý 200–300 bình luận mỗi điểm đến); selection_strategy = STRATIFIED.
3. **Các vòng tiếp theo:** mô hình chọn một lô bình luận từ kho chưa gán nhãn theo chiến lược đang thử nghiệm; người gán nhãn xử lý lô đó theo đúng hướng dẫn này. Kích thước lô cố định trong cả thí nghiệm.
4. Người gán nhãn **không được biết** bình luận được chọn theo chiến lược nào hay mô hình dự đoán gì, để tránh thiên lệch.
5. Ghi annotation_round, selection_strategy và annotation_seconds cho mọi bình luận để vẽ đường cong học theo số nhãn và theo thời gian gán nhãn.
6. Nếu dùng LLM gán nhãn trước để giảm công sức, người gán nhãn phải kiểm tra và sửa toàn bộ; ghi label_source = LLM_CORRECTED. Tập test và dev luôn có label_source = HUMAN.
7. Nhãn giả do mô hình sinh ra (học bán giám sát) **không bao giờ** được ghi vào absa_labels.jsonl; chúng được lưu ở tệp riêng của thí nghiệm.

Một phần lô của mỗi vòng (gợi ý 10%) được gán nhãn kép để theo dõi chất lượng: các bình luận được chọn vì “khó” với mô hình thường cũng khó với người, nên độ đồng thuận có thể giảm so với tập ngẫu nhiên và cần được báo cáo riêng.

## 13.5. Người gán nhãn: lựa chọn, đào tạo và sát hạch

- **Lựa chọn:** 6 người gán nhãn chính, mỗi miền hai người, là người bản ngữ tiếng Việt; **có người đến từ cả ba miền** để hiểu đúng phương ngữ và cách nói địa phương. Ưu tiên người có kiến thức ngôn ngữ học hoặc xử lý ngôn ngữ tự nhiên, và có trải nghiệm du lịch tại ít nhất một điểm đến của đề tài. Người phân xử là thành viên nhóm nghiên cứu nắm vững hướng dẫn.
- **Đào tạo:** đọc toàn bộ hướng dẫn; thực hành trên tập 50 bình luận đã có đáp án (gồm đủ các trường hợp đặc biệt của Phần X), nhận phản hồi từng lỗi.
- **Sát hạch:** gán nhãn độc lập một tập sát hạch 100 bình luận có đáp án; đạt khi Kappa với đáp án cho target, category và polarity từ 0,70 trở lên và F1 span từ 0,70 trở lên. Chưa đạt thì đào tạo lại và sát hạch bằng tập khác.

F1 span trong sát hạch tính theo khớp chồng lấn; bài báo báo cáo cả khớp chính xác và khớp chồng lấn (quyết định ngày 16/12/2026). Sát hạch đợt đầu chấm trên bản gán nhãn thử, vốn làm theo phiên bản 1.3: câu nào chỉ đúng hoặc sai vì một quy tắc mới của phiên bản 1.4 thì chấm theo phiên bản 1.3 hoặc bỏ khỏi bảng sát hạch, và ghi lại trong biên bản.

- **Hiệu chỉnh định kỳ:** họp hiệu chỉnh hằng tuần để thảo luận các trường hợp phân xử; mỗi đợt gán nhãn chèn ngẫu nhiên 5% bình luận có đáp án để theo dõi độ chính xác của từng người.
- **Điều kiện làm việc:** mỗi phiên gán nhãn không quá 2 giờ; ghi nhận thời gian bằng annotation_seconds; thù lao và điều kiện làm việc được ghi trong tài liệu mô tả bộ dữ liệu.
- Thông tin về người gán nhãn (vùng miền, kinh nghiệm) được báo cáo ở dạng tổng hợp, không nêu danh tính.

## 13.6. Công cụ gán nhãn

Chọn **một** công cụ và dùng cố định trong toàn bộ đề tài (ví dụ Label Studio hoặc INCEpTION). Công cụ phải đáp ứng:

1. Gán span theo chỉ số ký tự trên chính comment_text đã chuẩn hóa NFC, không tự tách từ hay chuẩn hóa lại văn bản.
2. Tạo quan hệ (liên kết) giữa khía cạnh, ý kiến và bằng chứng; gán thuộc tính cho khía cạnh (category, target, sentiment) và cho bình luận (comment_type, sarcasm, context_used).
3. Hiển thị tiêu đề, mô tả video và, trong phần mở rộng, các đoạn bản chép lời theo mục 18.5.1, ở dạng chỉ đọc.
4. Hỗ trợ nhiều người gán nhãn độc lập trên cùng bình luận, ẩn nhãn của người khác cho đến khi hoàn thành.
5. Ghi thời gian gán nhãn và xuất dữ liệu đầy đủ để chuyển đổi.

Dữ liệu xuất từ công cụ được chuyển sang schema của Phần III bằng một script chuyển đổi cố định, rồi kiểm tra bằng validate_absa.py (mục 15.7). Không sửa tay tệp JSONL sau khi chuyển đổi; mọi chỉnh sửa thực hiện trong công cụ rồi xuất lại.

Với Label Studio, đề tài dùng script absa_labelstudio.py (phát hành kèm validate_absa.py) gồm ba lệnh:

| **Lệnh** | **Chức năng** |
|---|---|
| config | Tạo label_config.xml: giao diện gán nhãn khớp schema, gồm các vùng ASPECT, IMPLICIT_ASPECT (khía cạnh ẩn, đặt lên chính opinion span), OPINION, EVIDENCE; thuộc tính theo vùng (category, target, sentiment, cảm xúc của ý kiến); nhãn cấp bình luận |
| tasks | Tạo tasks.json từ bình luận đã thu thập và videos.jsonl; chuẩn hóa NFC trước khi gán nhãn |
| export | Chuyển tệp JSON xuất từ Label Studio thành absa_labels.jsonl, comments_meta.jsonl, annotation_admin.csv; đổi chỉ số ký tự UTF-16 của Label Studio sang chỉ số Python; cấp ID theo thứ tự xuất hiện; báo lỗi khi ý kiến chưa được nối với khía cạnh và bằng chứng. Tùy chọn --all-annotators xuất riêng từng người để tính đồng thuận; --ground-truth lấy bản đã phân xử |

Quy ước liên kết trong Label Studio: mỗi ý kiến (OPINION) được nối bằng quan hệ với khía cạnh của nó và với bằng chứng của nó; script tự tạo phần tử links cho mọi cặp khía cạnh – bằng chứng nối với cùng một ý kiến. Khía cạnh neutral hoặc undetermined không có ý kiến thì nối trực tiếp với bằng chứng.

## 13.7. Ghi nhận thời gian và chi phí gán nhãn

Thời gian gán nhãn là số liệu bắt buộc của bài báo dữ liệu (chi phí xây dựng bộ dữ liệu) và là đầu vào của mục tiêu 3 (đường cong hiệu quả theo thời gian gán nhãn, mục 16.6). Việc ghi nhận bắt đầu **ngay từ đợt gán nhãn thử** và áp dụng cho mọi đợt sau.

```json
Nguồn số liệu: với Label Studio, trường lead_time (giây) của mỗi lượt gán nhãn được script absa_labelstudio.py chuyển thành cột annotation_seconds trong annotation_admin.csv. Nếu dùng công cụ khác, phải có cơ chế ghi thời gian tương đương cho từng lượt.
```

- **Thời gian hoạt động:** người gán nhãn không để mở bình luận khi nghỉ. Khi xử lý, lượt có thời gian vượt 15 phút hoặc vượt phân vị 99 được cắt về ngưỡng đó; báo cáo số lượt bị cắt.
- **Tách theo công đoạn:** gán nhãn lần đầu (status DONE), phân xử (status ADJUDICATED, ghi thời gian của người phân xử), xem lại bản ghi do LLM đánh dấu (mục 15.6). Thời gian đào tạo và sát hạch người gán nhãn ghi riêng theo giờ.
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

# PHẦN XIV. ĐO ĐỒNG THUẬN VÀ ĐÁNH GIÁ CHẤT LƯỢNG

## 14.1. Tập gán nhãn thử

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

## 14.2. Chỉ số đồng thuận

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

Báo cáo chỉ số đồng thuận theo từng miền để phát hiện khó khăn riêng của từng vùng (ví dụ phương ngữ). Nếu triển khai phần mở rộng bản chép lời, đo thêm đồng thuận trên tập có và không có bản chép lời theo mục 18.6.

## 14.3. Phân tích bất đồng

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

## 14.4. Tiêu chí nghiệm thu

- Kappa cho target, aspect_category và sentiment đạt mục tiêu tham khảo khoảng 0,80; nếu dưới 0,60, bắt buộc sửa hướng dẫn và gán nhãn thử lại.
- Không còn lỗi schema nghiêm trọng; mọi span khớp chính xác với văn bản gốc; mọi liên kết tham chiếu ID tồn tại.
- Các nhãn ít phổ biến được kiểm tra riêng.
- Những trường hợp bất đồng phổ biến đã có quy tắc giải quyết.
- Không có mã nhãn ngoài taxonomy được phê duyệt.

Mốc 0,80 không phải ngưỡng bắt buộc cho mọi nhiệm vụ. Cần báo cáo chỉ số thực tế và xem xét ảnh hưởng của mất cân bằng nhãn.

## 14.5. Hiệu năng con người trên tập kiểm thử

Hiệu năng con người là mức tham chiếu để diễn giải kết quả mô hình: khoảng cách giữa mô hình tốt nhất và con người cho biết bộ dữ liệu còn bao nhiêu dư địa nghiên cứu. Đo theo quy trình sau:

1. Lấy ngẫu nhiên khoảng **100 bình luận mỗi điểm đến** (khoảng 600 bình luận) từ tập test, phân tầng theo video.
2. Một người gán nhãn **không tham gia** gán nhãn hoặc phân xử tập test, đã qua sát hạch theo mục 13.5, gán nhãn độc lập với cùng giao diện, cùng ngữ cảnh (tiêu đề, mô tả) và cùng phiên bản hướng dẫn.
3. So sánh nhãn của người này với nhãn gold đã phân xử bằng đúng các chỉ số ở mục 16.4 (F1 theo nhiệm vụ, F1 bộ đầy đủ, F1 span khớp chính xác và chồng lấn).
4. Báo cáo theo điểm đến và theo nhóm khó (khía cạnh ẩn, mỉa mai, phương ngữ, bình luận cần ngữ cảnh), kèm khoảng tin cậy bootstrap.
- Không dùng nhãn của người đã tham gia phân xử để tính hiệu năng con người, vì nhãn gold được tạo từ chính nhãn của họ và kết quả sẽ bị đánh giá cao hơn thực tế.
- **Tùy chọn cho mục tiêu 2:** cho người gán nhãn thứ ba gán thêm khoảng 50 bình luận mỗi điểm đến lấy từ tập chẩn đoán ngữ cảnh **không kèm** tiêu đề và mô tả; mức giảm so với khi có ngữ cảnh là bằng chứng về vai trò của ngữ cảnh đối với con người, đối chiếu với mức giảm của mô hình.
- Ghi lại thời gian gán nhãn của bước này theo mục 13.7.

# PHẦN XV. KIỂM TRA TỰ ĐỘNG VÀ QUẢN LÝ DỮ LIỆU

## 15.1. Kiểm tra cấu trúc tệp nhãn chính

1. JSON hợp lệ, mỗi dòng một bản ghi.
2. Có đúng 9 trường, đúng thứ tự, không có trường ngoài danh sách.
3. Mỗi phần tử aspect_sentiment có đúng 5 thuộc tính; opinion_spans, evidence_spans, links có đúng 4 thuộc tính.
4. Các trường danh sách có kiểu mảng; mảng rỗng là [], không phải null.
5. start và end là số nguyên không âm, start < end, span nằm trong giới hạn văn bản.
6. text bằng chính xác comment_text[start:end]; aspect_text là chuỗi con của comment_text hoặc "".
7. ID trong links tồn tại; không có ID trùng lặp trong cùng một trường.
8. aspect_category, target, sentiment thuộc danh mục cho phép.
9. comment_text đã ở dạng Unicode NFC.

## 15.2. Kiểm tra liên kết giữa các tệp

- Mỗi comment_id của tệp nhãn chính có đúng một dòng trong comments_meta.jsonl; mỗi video_id có trong videos.jsonl.
- video_id trong comments_meta.jsonl khớp với tệp nhãn chính.
- dialect_markers thuộc danh mục cho phép; mọi từ trong dialect_terms xuất hiện trong comment_text; nhãn khớp với miền của các từ theo từ điển (mục 10.11); NONE khi và chỉ khi dialect_terms rỗng.
- Mỗi giá trị trong transcript_segment_ids tồn tại trong transcripts.jsonl và thuộc cùng video_id; video có has_transcript = false thì không có đoạn nào được dùng.
- destination, region, video_type, comment_type, sarcasm thuộc danh mục cho phép; region khớp với destination (HALONG, SAPA → NORTH; NHATRANG, DALAT → CENTRAL; PHUQUOC, CANTHO → SOUTH).

## 15.3. Kiểm tra nhất quán nhãn

| **Quy tắc** | **Mô tả** |
|---|---|
| VIDEO_QUALITY ⇔ VIDEO | aspect_category VIDEO_QUALITY khi và chỉ khi target là VIDEO |
| Cảm xúc tổng hợp và links | Theo bảng mục 11.3 |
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
| Vị trí aspect_text | Khía cạnh tường minh: aspect_text nằm trọn trong ít nhất một evidence span (mục 5.2) |
| context_used trong mục tiêu 1 | Chỉ chứa TITLE, DESCRIPTION; transcript_segment_ids là [] |
| Khía cạnh ẩn và cảm xúc | aspect_text = "" thì sentiment khác neutral và aspect_category khác VIDEO_QUALITY (mục 5.3) |

## 15.4. Kiểm tra ngữ nghĩa

- Mỗi nhãn cảm xúc có bằng chứng phù hợp.
- Không tạo khía cạnh từ việc chỉ nhắc tên địa điểm.
- mixed có bằng chứng của cả hai cực tính.
- neutral không bị dùng cho câu hỏi hay trường hợp mơ hồ.
- undetermined không bị dùng cho trường hợp hoàn toàn không có khía cạnh.
- Cảm xúc về video không bị gán cho điểm đến và ngược lại.
- Các link phản ánh đúng quan hệ giữa ý kiến, khía cạnh và bằng chứng.

Các lỗi ngữ nghĩa cần được rà soát thủ công hoặc bằng công cụ hỗ trợ; không thể phát hiện đầy đủ chỉ bằng kiểm tra JSON.

## 15.5. Quản lý phiên bản

Mỗi lần sửa hướng dẫn phải ghi nhận: mã phiên bản, ngày cập nhật, nội dung thay đổi, lý do, nhãn hoặc quy tắc chịu ảnh hưởng, người phê duyệt và quyết định có cần gán nhãn lại dữ liệu cũ hay không. Không trộn quy tắc của nhiều phiên bản trong cùng một đợt gán nhãn chính thức mà không có kế hoạch chuyển đổi rõ ràng.

| **Phiên bản** | **Ngày** | **Nội dung** | **Gán nhãn lại** |
|---|---|---|---|
| 1.0 | 10/2026 | Bản đầu tiên cho Nha Trang và Đà Lạt; schema 9 trường; 15 mã khía cạnh; 5 nhãn cảm xúc. | — |
| 1.1 | 11/2026 | Chỉnh sửa lược đồ nhãn, schema và quy trình kiểm soát chất lượng (xem phần Tóm tắt thay đổi). | Có, nếu đã có dữ liệu v1.0: chuyển đổi theo mục 5.7 |
| 1.2 | 11/2026 | Chốt 6 điểm đến theo mục tiêu đề tài; đính chính nguồn; bổ sung học chủ động, đánh giá LLM, phần mở rộng bản chép lời. | Không với nhãn cốt lõi; bổ sung context_used cho dữ liệu đã gán |
| 1.3 | 11/2026 | Bổ sung nội dung phục vụ công bố bộ dữ liệu: ghi nhận thời gian gán nhãn, hiệu năng con người, bộ mô hình cơ sở của benchmark, hồ sơ công bố (Phần XIX). | Không |
| 1.4 | 22/12/2026 (khóa 24/12/2026) | Bổ sung quy tắc và ví dụ sau đợt gán nhãn thử; duyệt bốn trường hợp C1–C4; đổi tên mã và nhóm trùng với target. Chủ nhiệm dự án duyệt. | Không. Mã SERVICE của đợt gán nhãn thử được đổi tên tự động (mục 5.7) |

## 15.6. Rà soát chất lượng có hỗ trợ LLM

Sau khi phân xử, dùng LLM để **đánh dấu** các bản ghi có thể sai nhãn; con người quyết định có sửa hay không:

1. LLM (cấu hình như mục 16.5) dự đoán nhãn cho từng bình luận; đồng thời được yêu cầu kiểm tra nhãn hiện có và nêu lý do nếu cho là sai.
2. Bản ghi được đánh dấu khi dự đoán của LLM khác nhãn gold về target, category hoặc polarity, hoặc khi LLM nêu lý do cụ thể.
3. Người phân xử xem lại các bản ghi được đánh dấu, đối chiếu với hướng dẫn và chỉ sửa khi xác nhận có lỗi. LLM không bao giờ tự sửa nhãn.
4. Với tập test, chỉ được dùng bước này để đánh dấu; việc xem lại do hai người thực hiện độc lập. Lời nhắc và mô hình dùng ở bước này khác với các mô hình được đánh giá trên benchmark, để tránh thiên lệch có lợi cho mô hình đó.
5. Báo cáo số bản ghi được đánh dấu, tỷ lệ được xác nhận là lỗi và loại lỗi; nếu một loại lỗi lặp lại, cập nhật hướng dẫn.

## 15.7. Script kiểm tra tự động validate_absa.py

Script kiểm tra tự động hiện thực các mục 15.1–15.3 và phát hành kèm bộ dữ liệu. Script chỉ dùng thư viện chuẩn của Python:

```json
python validate_absa.py --labels absa_labels.jsonl --meta comments_meta.jsonl \
    --videos videos.jsonl [--transcripts transcripts.jsonl] [--stats] [--check-sampling] \
    [--suggest-dialect suggestions.jsonl] [--report report.json]
```

- Báo cáo từng lỗi kèm mã bình luận và số mục tương ứng trong hướng dẫn; trả mã thoát 1 nếu còn lỗi.
- Với tùy chọn --check-sampling: cảnh báo khi tập gold chưa đạt các ràng buộc của mục 2.4.5 (số kênh, tỷ lệ kênh, số bình luận mỗi video, số bình luận có dấu hiệu phương ngữ mỗi miền).
- Với tùy chọn --suggest-dialect: ghi gợi ý dialect_markers và dialect_terms theo từ điển phương ngữ để người gán nhãn xác nhận (mục 10.11).
- Với tùy chọn --stats, ngoài các chỉ số dưới đây còn in: phân bố phương ngữ theo điểm đến, bảng chéo miền điểm đến × phương ngữ, mức tập trung theo kênh, phân bố năm và tháng đăng, ma trận độ phân kỳ Jensen–Shannon của phân bố khía cạnh và ma trận tỷ lệ từ ngoài từ vựng giữa các điểm đến.
- Với tùy chọn --stats: in thống kê theo điểm đến gồm số bình luận, số khía cạnh, r, m (mục 2.4.2), tỷ lệ khía cạnh ẩn, tỷ lệ bình luận cần ngữ cảnh, phân bố category, nhóm cấp cao, target, cực tính, comment_type, danh sách mã có dưới 100 khía cạnh và điểm đến đã đạt 2.000 khía cạnh hay chưa.
- Chạy sau mỗi lần xuất dữ liệu từ công cụ gán nhãn và bắt buộc đạt 100% trước khi chia tập hoặc công bố.

# PHẦN XVI. CHUẨN BỊ BỘ DỮ LIỆU CHO MÔ HÌNH TRANSFORMER

## 16.1. Phạm vi mô hình

Mô hình nhận đầu vào và sinh đầu ra đúng như định nghĩa ở mục 1.4: đầu vào gồm comment_text, video_title và video_description; đầu ra gồm các bộ khía cạnh – cực tính – ý kiến – bằng chứng. Bộ dữ liệu hỗ trợ:

- **Nhiệm vụ trích xuất:** phát hiện khía cạnh, trích xuất opinion span và evidence span, tạo liên kết.
- **Nhiệm vụ phân loại:** dự đoán aspect_category và target, phân loại cảm xúc theo khía cạnh, xử lý nhiều ý kiến trên cùng khía cạnh.
- **Nhiệm vụ đầy đủ:** dự đoán đồng thời cả bộ, theo hướng ACOS/ASQP.

Mô hình có thể triển khai theo kiến trúc nhiều bước, đa nhiệm hoặc sinh chuỗi (ví dụ T5). Có thể so sánh hai cấu hình đầu vào: chỉ comment_text và comment_text kèm tiêu đề, mô tả video, để đo đóng góp của ngữ cảnh.

## 16.2. Chia tập dữ liệu

Chia thành tập huấn luyện, xác thực và kiểm thử theo tỷ lệ **70/10/20**, riêng cho từng điểm đến (khoảng 1.750 / 250 / 500 bình luận). Tập kiểm thử được đặt lớn hơn thông lệ vì mỗi điểm đến còn đóng vai trò miền đích trong thí nghiệm thích ứng miền (mục 2.4.3). Việc chia **bắt buộc theo video_id**: mọi bình luận của cùng một video chỉ nằm trong một tập, vì bình luận cùng video có chung ngữ cảnh và chủ đề, chia ngẫu nhiên theo bình luận sẽ gây rò rỉ và làm kết quả lạc quan.

- Phân tầng theo destination và video_type để mỗi tập có đủ sáu điểm đến và các loại video.
- Kiểm tra video gần trùng nội dung (cùng kênh đăng lại) và bình luận đăng lại; xếp chúng vào cùng một tập.
- Tập test và dev lấy ngẫu nhiên theo phân bố tự nhiên, không lọc bớt bình luận ít thông tin.
- **Tập chẩn đoán phương ngữ** (tách riêng, không dùng để huấn luyện): khoảng 150–200 bình luận cho mỗi nhóm NORTH, CENTRAL, SOUTH, lấy dư mẫu từ các video thuộc tập test những bình luận có dấu hiệu phương ngữ, gán nhãn kép đầy đủ. Dùng để đánh giá khái quát hóa theo vùng miền của ngôn ngữ khi các nhóm này quá nhỏ trong tập test tự nhiên.
- **Tập chẩn đoán ngữ cảnh** (tách riêng, không dùng để huấn luyện): khoảng 100–150 bình luận mỗi điểm đến, lấy dư mẫu từ các video thuộc tập test những bình luận có khả năng cần ngữ cảnh (bình luận ngắn, có từ chỉ định như “ở đây”, “quán này”, có mốc thời gian), gán nhãn kép đầy đủ. Tập này dùng để so sánh các cấu hình đầu vào có và không có ngữ cảnh khi tỷ lệ bình luận cần ngữ cảnh trong tập test tự nhiên thấp. Kết quả trên tập này được báo cáo riêng, không gộp vào kết quả tập test.
- Khóa tập kiểm thử sau khi chia; không sửa nhãn kiểm thử chỉ để tăng điểm mô hình.
- Khi báo cáo kết quả, tính khoảng tin cậy 95% bằng bootstrap trên tập kiểm thử của từng điểm đến.

## 16.3. Thực nghiệm

| **Thực nghiệm** | **Cách thực hiện** | **Mục đích** |
|---|---|---|
| ABSA cơ bản | Huấn luyện và kiểm thử trên dữ liệu ba miền theo cách chia ở mục 16.2 | Đánh giá hiệu quả tổng thể |
| Tổng quát hóa vùng miền | Train Bắc + Trung, test Nam; luân phiên ba cấu hình (mỗi miền làm tập test một lần) | Kiểm tra khả năng chuyển miền theo vùng |
| Chuyển loại video | Train trên VLOG và DESTINATION_REVIEW, test trên TRAVEL_GUIDE hoặc FOOD_REVIEW | Đánh giá khả năng thích nghi với loại video |
| Đóng góp ngữ cảnh | So sánh ba cấu hình đầu vào: chỉ comment_text; thêm tiêu đề, mô tả; thêm đoạn bản chép lời (Phần XVIII). Báo cáo riêng trên nhóm bình luận có context_used khác [] | Đánh giá vai trò của ngữ cảnh video (mục tiêu 2) |
| Thích ứng miền với ít nhãn | Xem mục 16.6 | Mục tiêu 3 |
| Khái quát hóa theo phương ngữ | Huấn luyện trên dữ liệu thông thường, đánh giá riêng trên từng nhóm NORTH, CENTRAL, SOUTH của tập test và tập chẩn đoán phương ngữ; so sánh với nhóm NONE. Thêm thiết lập: loại bỏ bình luận có dấu hiệu một miền khỏi tập train rồi đánh giá trên nhóm đó | Đánh giá khái quát hóa theo vùng miền của ngôn ngữ (mục tiêu 1) |
| Phân tích dữ liệu | Bảng chéo miền điểm đến × phương ngữ người viết; độ phân kỳ Jensen–Shannon và tỷ lệ từ ngoài từ vựng giữa các điểm đến; đối chiếu với mức giảm hiệu quả khi chuyển miền | Chứng minh các miền dữ liệu thực sự khác nhau |
| So sánh dữ liệu | So sánh dữ liệu tự gán nhãn với dữ liệu dịch máy như M-ABSA-vi | Đánh giá ảnh hưởng của đặc trưng tiếng Việt tự nhiên |
| Phân tích lỗi | Đánh giá riêng câu hỏi, mỉa mai, khía cạnh ẩn, teencode, phương ngữ | Xác định điểm yếu của mô hình |

Vì mỗi miền chỉ có hai điểm đến, trong thí nghiệm chuyển miền theo vùng cần báo cáo thêm kết quả theo từng điểm đến của miền kiểm thử để tránh kết luận chỉ dựa trên một điểm đến.

## 16.4. Chỉ số đánh giá mô hình

- Precision, Recall, F1 cho trích xuất khía cạnh, opinion span và evidence span (khớp chính xác và khớp chồng lấn).
- F1 và Macro-F1 cho phân loại aspect_category, target và cực tính.
- Exact Match/F1 cho toàn bộ bộ (khía cạnh, target, cực tính, ý kiến), thay vì chỉ đánh giá riêng cực tính.
- F1 cho liên kết khía cạnh – ý kiến – bằng chứng.
- Kết quả theo từng nhãn, từng miền và từng loại video.
- Kết quả theo nhóm dialect_markers (NORTH, CENTRAL, SOUTH, MIXED, NONE) và trên tập chẩn đoán phương ngữ.
- Kết quả riêng trên các nhóm: bình luận cần ngữ cảnh (context_used khác []), khía cạnh ẩn, mỉa mai, bình luận có evidence span khác opinion span, bình luận có phương ngữ hoặc teencode; và trên tập chẩn đoán ngữ cảnh.

Không chỉ báo cáo accuracy tổng thể, vì dữ liệu có thể mất cân bằng giữa các nhãn (ví dụ MEMD-ABSA ghi nhận miền Hotel có tỷ lệ positive trên 95%).

## 16.5. Đánh giá bằng mô hình ngôn ngữ lớn

Bộ dữ liệu được dùng để đánh giá các LLM theo giao thức cố định, để kết quả tái lập được:

- **Cấu hình:** zero-shot và few-shot (k ví dụ cố định, lấy từ tập train, cùng một bộ ví dụ cho mọi mô hình). Có thể bổ sung tinh chỉnh tham số hiệu quả (ví dụ LoRA) với mô hình mở.
- **Lời nhắc:** gồm định nghĩa taxonomy, target, năm nhãn cảm xúc và yêu cầu trả về JSON đúng cấu trúc aspect_sentiment, opinion_spans, evidence_spans, links. Toàn bộ lời nhắc được công bố kèm bộ dữ liệu.
- **Giải mã:** nhiệt độ 0 (hoặc thấp nhất cho phép); ghi tên mô hình, phiên bản, ngày gọi API.
- **Hậu kiểm:** đầu ra được kiểm tra bằng cùng công cụ ở Phần XV. Span không khớp comment_text được ghép lại bằng khớp chuỗi chính xác; nếu không tìm thấy, tính là dự đoán sai. Báo cáo tỷ lệ đầu ra hợp lệ về cấu trúc.
- **Chỉ số:** như mục 16.4, báo cáo theo từng miền và từng loại video, so sánh với mô hình học đa nhiệm của đề tài.
- **LLM như người gán nhãn:** tính độ đồng thuận (Kappa, F1 bộ đầy đủ) giữa LLM và nhãn gold, đặt cạnh độ đồng thuận giữa hai người gán nhãn, để đánh giá khả năng dùng LLM gán nhãn trước trong mục 13.4.
- Không dùng LLM để tạo hoặc sửa nhãn của tập test.

## 16.6. Học chủ động, học bán giám sát và thích ứng miền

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
- Mọi thiết lập dùng cùng tập test cố định ở mục 13.4; lặp lại với nhiều hạt ngẫu nhiên và báo cáo trung bình, độ lệch chuẩn.

## 16.7. Phân tích lỗi mô hình

- Nhầm SCENERY với OVERALL, ATTRACTION với ACTIVITY.
- Gán cảm xúc về video cho điểm đến hoặc ngược lại.
- Không phát hiện ý kiến thứ hai trong khía cạnh mixed.
- Gán negative hoặc neutral cho câu hỏi.
- Bỏ sót phủ định, hiểu sai mỉa mai, phương ngữ hoặc teencode.
- Trích xuất span không chính xác; liên kết ý kiến với sai khía cạnh.

Kết quả phân tích lỗi có thể giúp cải thiện taxonomy hoặc hướng dẫn trong phiên bản sau.

## 16.8. Bộ mô hình cơ sở và giao thức báo cáo benchmark

Một benchmark chỉ có một mô hình cơ sở thường không đủ để công bố. Bộ dữ liệu được đánh giá với các nhóm mô hình sau, trên cùng cách chia và cùng tập test:

| **Nhóm** | **Mô hình gợi ý** | **Cách dùng** | **Vai trò** |
|---|---|---|---|
| Cơ sở đơn giản | Nhãn đa số; TF-IDF kết hợp hồi quy logistic hoặc SVM; CRF cho span | Phân loại category, target, cực tính; gán nhãn chuỗi cho span | Giới hạn dưới |
| Encoder tiếng Việt | PhoBERT (base, large), ViSoBERT | Gán nhãn chuỗi và phân loại; dạng nhiều bước (pipeline) và dạng kết hợp | Baseline chính |
| Encoder đa ngôn ngữ | XLM-R (base, large), mBERT | Như trên | So sánh mô hình riêng tiếng Việt với mô hình đa ngôn ngữ |
| Sinh chuỗi | BARTpho, ViT5 (hoặc mT5) | Sinh trực tiếp bộ đầy đủ dưới dạng chuỗi, theo hướng các mô hình sinh của ACOS/ASQP | Nhiệm vụ đầy đủ |
| LLM | Ít nhất một mô hình đóng và hai mô hình mở có kích thước khác nhau | Zero-shot, few-shot; tinh chỉnh LoRA với mô hình mở (mục 16.5) | So sánh với LLM |
| Mô hình của đề tài | Mô hình học đa nhiệm có xét ngữ cảnh (mục tiêu 2) | Hai cấu hình đầu vào có và không có ngữ cảnh | Đóng góp phương pháp |

Giao thức báo cáo:

- **Siêu tham số** chỉ chọn trên tập dev; công bố không gian tìm kiếm và giá trị được chọn cho từng mô hình.
- **Hạt ngẫu nhiên:** chạy 5 hạt (tối thiểu 3) cho mỗi mô hình tinh chỉnh; báo cáo trung bình ± độ lệch chuẩn và khoảng tin cậy 95% bằng bootstrap.
- **Kiểm định ý nghĩa:** so sánh mô hình của đề tài với baseline mạnh nhất bằng paired bootstrap hoặc approximate randomization; hiệu chỉnh Holm khi so sánh nhiều cặp.
- **Ngữ cảnh:** mọi baseline có thể nhận ngữ cảnh đều được chạy hai cấu hình đầu vào, để đóng góp của ngữ cảnh không bị lẫn với đóng góp của kiến trúc.
- **Tài nguyên:** ghi số tham số, loại GPU, thời gian huấn luyện; với LLM ghi chi phí API và số lượt gọi.
- **Nhiễm dữ liệu (data contamination) với LLM:** ưu tiên dữ liệu đăng sau mốc cắt kiến thức của mô hình khi có thể; báo cáo published_year và so sánh hiệu năng của LLM trên bình luận đăng trước và sau mốc cắt.
- **Công bố:** mã nguồn, tệp cấu hình, dự đoán của từng mô hình trên tập test (để người khác tính lại chỉ số) và checkpoint nếu giấy phép mô hình cho phép.
- Bảng kết quả chính đặt nhãn đa số ở dòng đầu và hiệu năng con người (mục 14.5) ở dòng cuối.

# PHẦN XVII. CHECKLIST TRƯỚC KHI NỘP BẢN GHI

## 17.1. Checklist cho từng bản ghi

- Bản ghi có đúng 9 trường; mỗi khía cạnh có đúng 5 thuộc tính.
- aspect_text được trích nguyên văn từ comment_text, hoặc "" khi khía cạnh ẩn đủ điều kiện.
- aspect_category thuộc taxonomy chính thức; target đúng theo Phần IV.
- sentiment thuộc một trong năm nhãn; câu hỏi không bị gán cực tính.
- Không tạo khía cạnh chỉ vì địa điểm được nhắc đến.
- Không dùng bình luận cha hay hình ảnh video làm căn cứ.
- mixed được gán đúng cấp khía cạnh; neutral và undetermined được phân biệt.
- Opinion span và evidence span được trích chính xác; start và end đúng.
- Các ID trong links tồn tại; không có link giả.
- comments_meta.jsonl có comment_type, sarcasm, dialect_markers, dialect_terms, question_aspects nhất quán với nhãn chính; context_used ghi đúng nguồn ngữ cảnh đã cần đến.
- Các trường hợp mơ hồ đã được đánh dấu phân xử.
- Đã trả lời bốn câu hỏi ở mục 5.4 trước khi tạo khía cạnh.
- Khía cạnh ẩn: opinion span trùng vùng khía cạnh, context_used có TITLE hoặc DESCRIPTION, không phải neutral, không phải VIDEO_QUALITY.
- Span không có khoảng trắng, dấu câu hay emoji ở hai đầu; không chứa placeholder.
- Bình luận cần loại đã được đánh dấu theo mục 10.7; NEEDS_ADJUDICATION có ghi chú theo mẫu ở mục 13.1.
- Không chọn TRANSCRIPT trong mục tiêu 1.

## 17.2. Checklist cho toàn bộ bộ dữ liệu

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
- Đã ghi thời gian gán nhãn từ đợt gán nhãn thử, tách theo công đoạn và nguồn nhãn (mục 13.7).
- Đã đo hiệu năng con người trên khoảng 600 bình luận của tập test (mục 14.5).
- Đã chạy đủ các nhóm mô hình cơ sở với nhiều hạt ngẫu nhiên, có kiểm định ý nghĩa và kiểm tra nhiễm dữ liệu với LLM (mục 16.8).
- Đã hoàn thành datasheet, data statement, giấy phép, DOI, CITATION.cff và changelog (Phần XIX).
- Đã lưu thống kê làm sạch và tài liệu về các quyết định gán nhãn quan trọng.

# PHẦN XVIII. MỞ RỘNG: NGỮ CẢNH TỪ NỘI DUNG VIDEO

## 18.1. Mục đích và phạm vi

Bình luận thường nhắc đến những gì người làm video nói hoặc cho xem (“quán ở phút 5:30”, “đúng như bạn nói”). Tiêu đề và mô tả không chứa các thông tin đó. Phần mở rộng này bổ sung **bản chép lời video** làm ngữ cảnh, phục vụ mục tiêu 2: đo đóng góp của nội dung video và phát triển bước chọn ngữ cảnh cho mô hình học đa nhiệm.

- Phần này là **tùy chọn** và chỉ áp dụng cho các video đủ điều kiện ở mục 18.2.
- Đầu ra của bài toán **không thay đổi**: mọi khía cạnh, ý kiến và bằng chứng vẫn lấy từ comment_text.
- Benchmark chính vẫn dùng đầu vào là bình luận kèm tiêu đề và mô tả video, vì phần này tái lập và công bố được. Bản chép lời là một cấu hình đầu vào bổ sung.
- Hình ảnh trong video (khung hình) không được dùng trong phiên bản này vì chi phí lớn, vướng cùng điều kiện pháp lý, và ít bổ sung cho ABSA văn bản.

## 18.2. Điều kiện pháp lý và đạo đức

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

## 18.3. Tạo bản chép lời

1. **Nguồn ưu tiên:** phụ đề do chủ kênh cung cấp (source = CREATOR_CAPTION). Nếu không có, dùng nhận dạng giọng nói tự động (source = ASR) với một mô hình tiếng Việt cố định trong suốt đề tài, ví dụ PhoWhisper (được huấn luyện trên dữ liệu nhiều giọng vùng miền). Ghi tên và phiên bản mô hình.
```json
Chia đoạn: cắt theo khoảng lặng hoặc dấu câu, mỗi đoạn khoảng 10–30 giây; segment_id có dạng <video_id>_S<số thứ tự ba chữ số>.
```

2. **Chuẩn hóa:** đưa về Unicode NFC; **không** sửa lỗi nhận dạng, không thêm dấu câu bằng tay.
3. **Đo chất lượng:** chép tay một mẫu nhỏ (gợi ý 10 phút mỗi điểm đến, trải đều các giọng vùng miền) để tính tỷ lệ lỗi từ (WER) và báo cáo theo miền.
4. Bỏ các đoạn chỉ có nhạc nền hoặc tiếng ồn.

## 18.4. Tệp transcripts.jsonl

| **Trường** | **Kiểu** | **Mô tả** |
|---|---|---|
| video_id | chuỗi | Mã video, tồn tại trong videos.jsonl với has_transcript = true |
| segment_id | chuỗi | Mã đoạn, duy nhất trong toàn bộ tệp, ví dụ V011_S014 |
| start_sec, end_sec | số thực | Mốc bắt đầu và kết thúc của đoạn, tính bằng giây |
| text | chuỗi | Văn bản của đoạn (chỉ dùng nội bộ, không phát hành) |
| source | chuỗi | CREATOR_CAPTION hoặc ASR |
| asr_model | chuỗi | Tên và phiên bản mô hình nhận dạng; "" nếu source = CREATOR_CAPTION |

## 18.5. Quy tắc sử dụng khi gán nhãn

### 18.5.1. Đoạn nào được hiển thị

Người gán nhãn **không xem video**. Công cụ gán nhãn hiển thị các đoạn bản chép lời theo quy tắc cố định, giống nhau với mọi người gán nhãn:

1. Nếu bình luận có mốc thời gian (dạng “6:12”, “1:05:30”), hiển thị đoạn chứa mốc đó và một đoạn liền trước, một đoạn liền sau.
2. Nếu không có mốc thời gian, hiển thị k đoạn có độ tương đồng cao nhất với bình luận theo một phương pháp truy hồi cố định (ví dụ BM25), với k cố định cho toàn đề tài (gợi ý k = 3).

Người gán nhãn ghi thêm trong tệp quản trị đoạn nào thực sự liên quan (cột segment_relevant). Thông tin này là nhãn chuẩn để đánh giá và huấn luyện bước chọn ngữ cảnh của mô hình.

### 18.5.2. Được dùng bản chép lời để làm gì

- Xác định **đối tượng** mà bình luận nói đến: điểm đến, cơ sở dịch vụ hay video (target), và danh mục khía cạnh.
- Xác định **khía cạnh ẩn** khi thỏa mục 5.3: đối tượng được xác định duy nhất từ đoạn hiển thị.
- Phân biệt bình luận hỏi lại thông tin đã có trong video với câu hỏi mới (không ảnh hưởng nhãn cảm xúc).

### 18.5.3. Không được dùng bản chép lời để làm gì

- **Không suy ra cảm xúc của người bình luận từ ý kiến của người làm video.** Lời nhận xét trong bản chép lời là ý kiến của người khác, xử lý như mục 10.6 (Phương án A).
- Không lấy opinion span, evidence span hoặc aspect_text từ bản chép lời. Mốc thời gian trong bình luận được giữ nguyên trong comment_text nhưng không dùng làm aspect_text.
- Không dựa vào đoạn có lỗi nhận dạng làm sai nghĩa; nếu đoạn hiển thị không đọc hiểu được, coi như không có ngữ cảnh.

| **Bình luận và đoạn hiển thị** | **Xử lý** |
|---|---|
| “Đúng như bạn nói, vé ở đó đắt thật.” — đoạn: người làm video chê giá vé khu du lịch thác | aspect_text "vé ở đó", PRICE, DESTINATION, negative; opinion "đắt thật"; context_used ["TRANSCRIPT"] nếu cần đoạn để biết “ở đó” là điểm tham quan |
| “Đồng ý!” — đoạn: người làm video khen chợ đêm | Các mảng rỗng; người bình luận không tự nêu ý kiến về đối tượng nào |
| “6:12 công nhận đắt thật, lần sau chắc không vào.” — đoạn chứa mốc 6:12 nói về giá vé khu du lịch thác | Khía cạnh ẩn PRICE, DESTINATION, negative (Ví dụ 11) |
| “Quay đoạn 3:40 đẹp ghê.” — đoạn: flycam đồi chè | Không xác định được “đẹp” nói về cảnh hay cách quay → các mảng rỗng (mục 4.4) |

### 18.5.4. Ghi nhận

Khi bản chép lời là cần thiết để ra nhãn, ghi "TRANSCRIPT" vào context_used và mã các đoạn đã dùng vào transcript_segment_ids trong comments_meta.jsonl. Nếu bản chép lời không thay đổi nhãn, không ghi.

## 18.6. Kiểm soát chất lượng

- Chọn một tập con (gợi ý 300 bình luận từ các video có bản chép lời, trải đều sáu điểm đến). Mỗi bình luận được gán nhãn hai lần trong hai điều kiện: **A** chỉ có tiêu đề và mô tả; **B** có thêm đoạn bản chép lời. Hai điều kiện do những người khác nhau thực hiện hoặc cách nhau đủ lâu để không nhớ nhãn.
- Báo cáo: tỷ lệ bình luận có nhãn thay đổi giữa A và B; số khía cạnh ẩn được bổ sung; độ đồng thuận giữa người gán nhãn trong từng điều kiện.
- Nhãn chính thức của các video có bản chép lời là nhãn điều kiện B; nhãn điều kiện A được lưu ở tệp riêng để làm thí nghiệm so sánh.
- Báo cáo WER của bản chép lời (mục 18.3) cạnh kết quả mô hình để phân tích ảnh hưởng của lỗi nhận dạng.

## 18.7. Thực nghiệm cho mục tiêu 2

| **Cấu hình đầu vào** | **Nội dung** | **Câu hỏi nghiên cứu** |
|---|---|---|
| C0 | Chỉ comment_text | Mức cơ sở |
| C1 | comment_text + tiêu đề + mô tả | Ngữ cảnh siêu dữ liệu giúp được bao nhiêu? |
| C2 | C1 + đoạn bản chép lời chọn theo mốc thời gian hoặc truy hồi | Nội dung video giúp thêm được bao nhiêu, nhất là với khía cạnh ẩn? |
| C3 | C1 + đoạn do mô hình tự chọn (học cùng nhiệm vụ ABSA) | Học chọn ngữ cảnh có tốt hơn quy tắc cố định không? |

So sánh trên cùng tập test gồm các video có bản chép lời, báo cáo riêng nhóm bình luận có context_used khác [] và nhóm có mốc thời gian. Với LLM, so sánh thêm việc đưa toàn bộ bản chép lời (nếu vừa độ dài ngữ cảnh) với việc chỉ đưa các đoạn được chọn.

# PHẦN XIX. CHUẨN BỊ CÔNG BỐ BỘ DỮ LIỆU

Phần này quy định các hồ sơ đi kèm bộ dữ liệu khi công bố. Các tạp chí và hội nghị về tài nguyên ngôn ngữ ngày càng yêu cầu, hoặc người phản biện mặc định mong đợi, các hồ sơ này.

## 19.1. Hồ sơ bộ dữ liệu (datasheet)

Hồ sơ được viết theo khung Datasheets for Datasets (Gebru và cộng sự), gồm bảy nhóm câu hỏi. Nội dung tương ứng của bộ dữ liệu này:

| **Nhóm** | **Nội dung cần điền** | **Nguồn trong hướng dẫn** |
|---|---|---|
| Động cơ | Mục đích xây dựng; khoảng trống so với các bộ dữ liệu đã có; đơn vị và nguồn kinh phí | Mục 1.2, 1.7 |
| Thành phần | Đơn vị dữ liệu (bình luận); số bình luận, khía cạnh, video, kênh theo điểm đến; các tệp và trường; nhãn; thông tin bị che; dữ liệu có thể gây khó chịu | Phần II, III; mục 2.4 |
| Quy trình thu thập | Cách chọn video, khoảng thời gian, YouTube Data API, ràng buộc lấy mẫu, tỷ lệ bị loại khi làm sạch | Mục 2.2–2.4 |
| Tiền xử lý và gán nhãn | Chuẩn hóa NFC, che thông tin cá nhân, quy trình gán nhãn và phân xử, IAA, hiệu năng con người, thời gian gán nhãn | Phần XIII, XIV; mục 13.7, 14.5 |
| Mục đích sử dụng | Các nhiệm vụ được hỗ trợ; cách sử dụng không nên có: đánh giá, xếp hạng cá nhân người bình luận; suy đoán quê quán người dùng từ dấu hiệu phương ngữ | Mục 1.5, 16.1 |
| Phân phối | Hình thức phát hành (mã định danh, nhãn, script tải lại), giấy phép, nơi lưu trữ, DOI | Mục 2.6, 19.3 |
| Bảo trì | Người chịu trách nhiệm, cách báo lỗi, chính sách phiên bản, yêu cầu gỡ bình luận | Mục 15.5, 19.3, 19.4 |

## 19.2. Mô tả ngôn ngữ của dữ liệu (data statement)

Bổ sung cho datasheet theo khung Data Statements (Bender và Friedman), tập trung vào đặc điểm ngôn ngữ:

- **Lý do chọn dữ liệu:** bình luận YouTube về sáu điểm đến thuộc ba miền, chọn để kiểm tra khái quát hóa theo địa điểm và vùng miền ngôn ngữ.
- **Biến thể ngôn ngữ:** tiếng Việt (vi-VN), văn bản trực tuyến không trang trọng; có từ ngữ phương ngữ ba miền, teencode, viết không dấu, xen tiếng Anh. Báo cáo tỷ lệ dialect_markers.
- **Người viết:** người dùng YouTube bình luận công khai. Đề tài không thu thập thông tin nhân khẩu; dialect_markers chỉ là dấu hiệu ngôn ngữ trong văn bản, không phải thông tin về quê quán của người viết.
- **Người gán nhãn:** số người, miền xuất thân, trình độ, quá trình đào tạo và sát hạch, hình thức trả công.
- **Tình huống giao tiếp:** bình luận công khai, không đồng bộ, phản hồi một video cụ thể; có thể trả lời bình luận khác; thời gian đăng theo published_year.
- **Đặc điểm văn bản:** phân bố độ dài, tỷ lệ emoji, câu hỏi, mỉa mai; phân bố loại video.

## 19.3. Giấy phép, lưu trữ và quản lý phiên bản

- **Giấy phép:** nhãn và metadata do đề tài tạo theo CC BY 4.0 hoặc CC BY-NC 4.0 (chốt theo ý kiến pháp chế); mã nguồn theo MIT hoặc Apache-2.0. Văn bản bình luận không thuộc phạm vi giấy phép của đề tài và không được phát hành công khai (mục 2.6).
- **Lưu trữ:** mã nguồn và script trên một kho mã công khai; nhãn, tệp chia tập và thẻ bộ dữ liệu (dataset card) trên một nền tảng chia sẻ dữ liệu (ví dụ Hugging Face); mỗi phiên bản phát hành được lưu bản cố định có DOI (ví dụ Zenodo).
- **Phiên bản dữ liệu:** đánh số dạng MAJOR.MINOR.PATCH, tách khỏi phiên bản hướng dẫn nhưng ghi rõ guideline_version tương ứng. Tập test không thay đổi giữa các phiên bản MINOR và PATCH; thay đổi tập test phải tăng MAJOR.
- **Toàn vẹn:** mỗi tệp phát hành kèm mã băm SHA-256; nhật ký thay đổi (changelog) ghi số bản ghi thêm, sửa, gỡ.
- **Trích dẫn:** kèm tệp CITATION.cff và thông tin trích dẫn bài báo dữ liệu.

## 19.4. Đạo đức và sử dụng có trách nhiệm

- Tuân thủ mục 2.5 về quyền riêng tư; không phát hành thông tin nhận diện người bình luận; không tìm cách tái định danh.
- Người gán nhãn được thông báo về nội dung có thể gây khó chịu, tự nguyện tham gia và được trả công; ghi hình thức trả công trong data statement.
- Có kênh tiếp nhận yêu cầu gỡ bình luận; bình luận bị yêu cầu gỡ được loại khỏi phiên bản phát hành kế tiếp và ghi trong changelog.
- Nêu rõ giới hạn đại diện của dữ liệu (mục 1.8): sáu điểm đến, người dùng YouTube, giai đoạn thu thập; không khái quát kết quả cho toàn bộ du khách.

## 19.5. Số liệu cần chuẩn bị cho bài báo dữ liệu

Các bảng và hình dưới đây nên được tạo tự động từ dữ liệu (ví dụ bằng validate_absa.py --stats và các script thực nghiệm) để cập nhật được khi bộ dữ liệu thay đổi:

1. Bảng so sánh với các bộ dữ liệu ABSA đã có theo các tiêu chí: ngôn ngữ, nguồn, ngữ cảnh, span ý kiến và bằng chứng, khía cạnh ẩn, số miền, IAA, hình thức công bố.
2. Thống kê tổng quan: số video, kênh, bình luận, khía cạnh, ý kiến theo điểm đến và theo tập train/dev/test.
3. Phân bố aspect_category, target, cực tính, comment_type, sarcasm, dialect_markers theo điểm đến.
4. IAA theo từng trường (mục 14.2) trước và sau hiệu chỉnh hướng dẫn; các loại bất đồng chính (mục 14.3).
5. Hiệu năng con người (mục 14.5) và thời gian, chi phí gán nhãn (mục 13.7).
6. Độ khác biệt giữa các điểm đến: Jensen–Shannon, tỷ lệ từ ngoài từ vựng, bảng chéo điểm đến × phương ngữ.
7. Kết quả benchmark theo mục 16.8: trong miền, chuyển miền theo vùng, có và không có ngữ cảnh; kết quả trên các tập chẩn đoán.
8. Phân tích lỗi (mục 16.7) kèm ví dụ minh họa đã ẩn danh.

# PHẦN XX. QUY ĐỊNH CUỐI CÙNG

Annotation Guidelines là tài liệu quy chuẩn cho toàn bộ quá trình xây dựng bộ dữ liệu ABSA của đề tài.

Mọi người gán nhãn phải sử dụng cùng một phiên bản hướng dẫn trong mỗi đợt gán nhãn chính thức. Khi phát sinh trường hợp chưa được quy định, cần ghi nhận, phân xử và cập nhật hướng dẫn nếu cần thiết.

Mục tiêu cuối cùng là tạo ra bộ dữ liệu có cấu trúc nhất quán, nhãn cảm xúc có căn cứ, span chính xác, liên kết rõ ràng và có thể kiểm tra lại. Đây là nền tảng để huấn luyện và đánh giá đáng tin cậy các mô hình Transformer phân tích cảm xúc theo khía cạnh cho bình luận YouTube tiếng Việt về sáu điểm đến du lịch thuộc ba miền Bắc, Trung và Nam.
