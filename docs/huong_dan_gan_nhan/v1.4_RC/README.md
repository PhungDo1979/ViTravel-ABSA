# ViTravel-ABSA · Rà soát v1.4 và kế hoạch làm giàu dữ liệu

> 22/12: v1.4 đã chốt. Từ báo cáo này, bản chốt đã nhận việc sửa điều kiện `VIDEO_OPINION` và cập nhật công cụ; bản vá `tuong_thich.patch` đã đưa vào `scripts/` nên đã xóa. Các đề xuất khác ở §2 chưa được đưa vào. Sổ tay là bản rút gọn, khác nhau thì theo bản đầy đủ. Phần dưới giữ nguyên như ngày 21/12.

## Material Passport

**21/12/2026 · experiment-agent / plan · RC1**. Phân tích mô tả từ [bản dài v1.4](../ABSA_Du_Lich_Annotation_Guidelines_version1.4_DoThiMinhPhung.md), [kế hoạch hiện hành](../../../MASTER_PLAN.md), [IAA](../../../pilot/iaa/report.md), [sát hạch](../../../pilot/sat_hach/report.md), KEY và split sau [S9](../../../meta/qc_log.md). Đã chạy kiểm kê cục bộ. Hiệu quả hướng dẫn mới, nhãn của mẫu mới và điều kiện phát hành đều chưa được xác nhận. Đây là đề xuất để nhóm duyệt, không thay đổi các mốc đã khóa.

**Khuyến nghị** · Giữ 18 mã. Phát [sổ tay 8 trang](So_tay.pdf) cho người gán, dùng [Word](So_tay.docx) để duyệt và [Markdown](So_tay.md) để so thay đổi. Giữ phần thu thập, lược đồ, đo lường và benchmark trong bản dài cho người điều phối. Ưu tiên sửa cách phát hiện và liên kết khía cạnh trước khi tăng khối lượng gán. Chỉ làm giàu train. Xử lý quyền công khai ngay từ bây giờ.

## 1 · Vấn đề nằm ở đâu?

Tính trên 299 bình luận sau loại C036362, sáu người gán độc lập trước phân xử. Không dùng báo cáo cũ 300 câu để trộn mẫu số. Đây là chẩn đoán cho v1.4, chưa phải phép đo sau khi sử dụng v1.4.

| Dấu hiệu | Diễn giải và việc nên làm |
|---|---|
| 116 câu cùng bỏ, 61 cùng gán, 122/299 bất đồng, trong đó 15 câu chia 3–3 | Fleiss κ có khía cạnh 0,605. Sửa quyết định có gán theo từng vế trước. Không loại 15 ca khó khi đánh giá người gán. |
| OPINION ↔ OTHER 392, INFORMATION ↔ OTHER 210, VIDEO_OPINION ↔ OTHER 210 | Số cặp bất đồng, mỗi câu có 15 cặp. Dùng cây quyết định ở §1 sổ tay sau khi hoàn tất mọi vế. |
| F1 chính xác / chồng lấn của A 0,471 / 0,627, O 0,414 / 0,682, E 0,372 / 0,674 | Chênh lệch lớn nhất ở E. Huấn luyện bằng cách yêu cầu chỉ đúng ký tự đầu, cuối và chủ thể dùng chung. |
| F1 chính xác bộ 0,211, liên kết 0,185 | Trong iaa.py, bộ có loại A, vùng A, mã, target, cảm xúc và O. Liên kết xét thêm E và cảm xúc liên kết nhưng không dùng mã, target. Hai thước đo khác nhau. Cần chấm cả hai. |
| κ category 0,778 trên 1.451 cặp đã căn chỉnh. κ target 0,772 và sentiment 0,842 trên 1.191 cặp còn lại sau điều kiện cùng mã | Không diễn giải 0,842 như độ tin cậy đầu cuối. DESTINATION ↔ SERVICE có 162 cặp lệch. Ba cặp nhầm lớn với SCENERY là OVERALL 50, ATTRACTION 42 và ACCOMMODATION 32. |
| F1 khía cạnh ẩn chính xác 0,212. Fleiss κ context_used 0,278, phương ngữ 0,304, mỉa mai 0,035 | Bắt buộc thử che ngữ cảnh. Đo riêng các ca có dấu hiệu, báo số dương, bảng chéo và đồng thuận dương. 98,9% đồng ý theo cặp ở mỉa mai có thể chủ yếu do cùng chọn NO. |
| κ phát hiện Cần Thơ 0,480, Đà Lạt 0,517. F1 bộ chính xác Sa Pa 0,151, Hạ Long 0,170 | Dùng các ca này khi tập huấn. Mỗi nơi mới 49–50 câu, không xếp hạng chất lượng theo miền. |

### KEY cần rà lại trước khi dùng để sát hạch

KEY 150 câu được chọn cho đào tạo và sát hạch. 83 câu có A, 24 có ít nhất hai A, 20 chỉ có VIDEO_QUALITY. Trong 116 A có 30 video, 86 du lịch. Theo cực tính có 88 positive, 16 negative, 12 neutral, **0 mixed và 0 undetermined**. Không suy rộng tỷ lệ này lên train. Thêm bài tập riêng cho hai cực tính thiếu và các mã hiếm. Không đổi đáp án đã dùng âm thầm.

- Kiểm tra lại 5 A, 1 O và 2 E có khoảng trắng đầu hoặc cuối. Ví dụ C000349 và C069198. Không tự strip rồi để nguyên offset. Khoanh lại trên văn bản NFC hoặc tính lại vị trí, ghi bảng thay đổi.
- Đối chiếu C050099 với quy tắc so sánh ngoài phạm vi, C049731 với lời khen cả nước, C051308 với hai đối tượng chung một O, C036364 với từ chỉ định. Đây là danh sách cần xét lại theo phiên bản, chưa kết luận người gán cũ sai.
- 5/6 người đạt theo ngưỡng F1 chồng lấn, 2/6 theo khớp chính xác. T1 có κ category 0,605 và F1 chồng lấn 0,662. Ôn phát hiện và mã rồi sát hạch bằng tập mới. KEY có đóng góp phiếu của chính người được chấm. Không dùng KEY để chứng minh sổ tay mới làm tăng đồng thuận.

## 2 · Các quyết định cần đưa vào bản dài khi khóa

| Điểm trong v1.4 | Quy tắc đề xuất và hệ quả |
|---|---|
| §5.4 dừng ở câu trả lời “không”, §10.14 gán từng vế | Dừng ở **vế** không đạt, giữ tất cả vế hợp lệ. C039971 thiếu loại dịch vụ cụ thể, không suy ra khách sạn hay đông người chỉ từ hết chỗ. C006086 khen chung nên OTHER. |
| C1 và §10.10 | Giữ địa điểm lân cận chỉ với bằng chứng hành trình trong nguồn được phép. Đánh dấu ROUTE, REGION, CROSS trong note. Tách địa điểm video khỏi nơi được đánh giá khi làm thống kê, báo độ nhạy sau khi loại các ca này. |
| C2, §5.3, §10.8 | Từ trỏ thuần túy không làm A. Chỉ ẩn khi nguồn xác định duy nhất, có O và thuộc tính rõ. “Biển” vẫn là A nếu bình luận có “ở đây”. Ẩn có nhiều O thì một vùng ẩn ở O đầu. |
| C3 và §4.4 | “Hay quá, cảm ơn bạn chia sẻ” là OTHER. “Bạn chia sẻ rất chi tiết” có đánh giá hành vi làm video, là VIDEO_OPINION. Tránh lấy người được gọi làm A. |
| C4, §6.9–10 | Đọc nghĩa tại chỗ. Không gán positive máy móc cho mọi “mộc mạc”. Tách neutral là thông tin và undetermined là thái độ chưa rõ chiều. |
| §5.4, §5.6.1 và §5.6.13 | “Bản Cát Cát đẹp nhất” là SCENERY khi khen thị giác, “đáng ghé” là ATTRACTION. Kế hoạch trở lại không đổi “đẹp” thành OVERALL. Có khen tổng thể độc lập mới thêm A. |
| §5.5.2 và §5.6 | “Đáng tiền” ưu tiên PRICE, “đường nguy hiểm” ưu tiên SAFETY. Tách TRANSPORT khi còn nhận định độc lập về di chuyển. “Quán bẩn” thuộc FOOD. Tiện nghi quán thiếu mã thì TAXONOMY. |
| §7.1 so với §10.6 | Bỏ “cũng” trong “cũng hợp lý”, giữ thành ngữ đánh giá “cũng được”. E dùng chung cho cấu trúc lược chủ ngữ. Không tạo E mới cho mỗi O nếu cùng một mệnh đề. |
| §8 và §11 | Đếm theo đối tượng cụ thể × thuộc tính × target trong bình luận. Một ý kiến chung chỉ nối một E đủ chứa các A. Nối O với hai A và hai E sẽ xuất **bốn** links do tích Descartes trong convert_task. Kết hợp ý rõ với ý chưa rõ mà bảng 11.3 không biểu diễn được thì đưa POLARITY vào sổ phân xử. |
| §9.2, §10.13, §15.3 | Có sự kiện neutral độc lập kèm câu hỏi thì INFORMATION, chỉ hỏi mới QUESTION. Có ý kiến video kèm sự kiện neutral du lịch thì VIDEO_OPINION và giữ sự kiện. Trước đây ví dụ MC đính chính tuyết xung đột với điều kiện mọi A đều VIDEO. Chỉ OPINION mới có ý kiến du lịch khác neutral. |
| §10.11 và công cụ | Cái Răng là địa danh. “Răng” riêng trong từ điển không đủ. make_tasks chưa điền sẵn phương ngữ như bản dài mô tả. Gợi ý có thể gây neo, nên để trống ở lô đo IAA. |
| §13.5 và §15 | Ghi đích danh F1 khía cạnh chồng lấn ≥0,70 khi sát hạch, báo cả exact. Export đang ghi cứng 1.3. Lưu phiên bản theo lô, không xuất lại lô cũ dưới phiên bản mới. Không gộp KEY vào IAA sáu người. |

**Công cụ đi kèm.** Bản vá tùy chọn (`tuong_thich.patch`) cho lô RC thay điều kiện VIDEO_OPINION, chặn VIDEO_QUALITY ẩn, INFORMATION rỗng và đổi phiên bản xuất. Chỉ áp dụng trên bản riêng dùng cho RC sau khi nhóm duyệt. [16 ca kiểm tra](vi_du.py) áp bản vá trong thư mục tạm và chạy check_label_record, check_meta, check_consistency. Bản đang dùng từ chối 2/11 ca hợp lệ và cho qua 2/5 ca sai theo RC. Bản vá qua 16/16. Đây là kiểm tra lược đồ trên ca tự soạn, chưa kiểm thử giao diện, độ đúng ngữ nghĩa hay toàn bộ lô thật.

**Giới hạn còn lại.** JSONL không lưu offset A và không giữ cạnh A–E neutral trực tiếp. Giữ export gốc nội bộ, tạo bảng phụ comment_id, aspect_id, start, end, evidence_id khi chuyển đổi, để trống offset A ẩn. Kiểm tra round-trip bằng văn bản lặp, emoji, hai A chung vùng và hai sự kiện neutral. Phải kiểm tra O nằm trong đúng E, vùng thừa khoảng trắng, nguồn ẩn, edge mồ côi và từ phương ngữ có thật. Không coi 0 ERROR là xong. Không đổi 9 trường lõi.

## 3 · Nguồn train thực sự còn bao nhiêu?

Dùng [audit.py](audit.py) đọc split S9 và chạy lại groups của split_gold.py trên toàn bộ video GOLD. Nhánh --add-new gán group riêng cho video mới. Dù cột group không giao nhau, kiểm tra lại văn bản phát hiện hai cặp cùng kênh CH017 có chuỗi dài từ 30 ký tự trùng sau viết thường và gộp khoảng trắng.

| Train | Test | Trùng trong kho | Trong test đã rút |
|---|---|---:|---|
| V1133 Phú Quốc | V1158 | 2 | C096338 trùng C006726. C096340 trùng C006727 ngoài mẫu. |
| V203 Cần Thơ | V189 | 1 | C126088 trùng C026384 ngoài mẫu. |

Đây là **nguy cơ** rò nếu lấy vào train, chưa phải bằng chứng mô hình đã thấy test hay video là bản đăng lại. Đề nghị cách ly hai video phía train theo quy tắc hiện hành. Nếu xét lại bằng tay thấy câu mẫu phổ biến, ghi rõ ngoại lệ trước khi lấy train và vẫn loại các bản sao. Không đổi test/dev. Khi thêm video, chạy lại kiểm tra theo nhóm và dò câu trùng cả khác điểm đến.

| Điểm đến | Sau bỏ pilot | Giữ riêng mẫu đo cũ | Cách ly | Kho xét | Video | Sức chứa sau trần 150 |
|---|---:|---:|---:|---:|---:|---:|
| Hạ Long | 9.950 | 150 | 0 | 9.800 | 29 | 2.976 |
| Sa Pa | 13.101 | 150 | 0 | 12.951 | 31 | 3.551 |
| Nha Trang | 8.231 | 150 | 0 | 8.081 | 26 | 3.018 |
| Đà Lạt | 9.178 | 150 | 0 | 9.028 | 23 | 2.584 |
| Cần Thơ | 13.902 | 129 | 116 | 13.657 | 27 | 3.036 |
| Phú Quốc | 5.872 | 140 | 873 | 4.859 | 25 | 2.611 |
| **Tổng** | **60.234** | **869** | **989** | **58.376** | **161** | **17.776** |

869/900 mã từ mẫu đo cũ còn nằm trong train S9. Giữ riêng theo mục đích ban đầu của do_ty_le.py. Sức chứa bằng tổng min(150, số câu còn lại của video), trước giới hạn kênh, kiểm tra chất lượng và lựa chọn cuối. Không dùng sức chứa làm số khía cạnh. Sáu nơi đều đủ chỗ cho 1.750 câu về mặt trần video. Chưa chứng minh đủ 2.000 A.

### Mã nào cần tìm trước?

[Tín hiệu 108 ô](tin_hieu.csv) là số bình luận chạm biểu thức trong audit.py, mỗi mã tối đa một lượt mỗi câu. Một câu có thể chạm nhiều mã. Riêng CLEANLINESS còn dò từ vệ sinh trong video lưu trú. Gợi ý phương ngữ trong [kho train](kho_train.csv) cũng chưa được xác nhận. Cột key_global là số A của KEY toàn bộ, lặp theo điểm đến, không cộng sáu lần.

| Mã | KEY | Hạ Long | Sa Pa | Nha Trang | Đà Lạt | Cần Thơ | Phú Quốc |
|---|---:|---:|---:|---:|---:|---:|---:|
| CLEANLINESS | 0 | 38 | 3 | 2 | 1 | 17 | 28 |
| WEATHER | 0 | 96 | 244 | 61 | 164 | 52 | 46 |
| SAFETY | 1 | 67 | 52 | 19 | 28 | 37 | 27 |
| FACILITIES | 2 | 27 | 8 | 11 | 5 | 9 | 13 |
| CROWDING | 2 | 33 | 20 | 23 | 46 | 17 | 27 |
| FOOD | 10 | 454 | 1.483 | 639 | 590 | 751 | 224 |

- **Bắc** · Sa Pa có 244 tín hiệu WEATHER ở 28 video. Hạ Long có 37/38 tín hiệu CLEANLINESS từ riêng V355. Lấy thêm kênh khác trước khi tuyên bố có độ phủ. Ưu tiên mẫu tự nhiên đối chiếu câu hỏi thời tiết với lời mô tả.
- **Trung** · Nha Trang không có video train loại ACCOMMODATION_REVIEW. Rà POOL V886, V824, V897, lưu ý hai video đầu chung kênh. Đà Lạt rà V1097 và V1081 khác kênh. Tìm ngữ cảnh lưu trú kèm tiện nghi, vệ sinh, trải nghiệm bị phàn nàn. Kiểm tra trùng và chất lượng trước khi đưa lên GOLD.
- **Nam** · Cần Thơ ưu tiên rà V217, V220, V192 về vệ sinh và mở rộng truy hồi dịch vụ, chợ, giao thông đường thủy. V169 và V184 cùng kênh, không để hai video chi phối. Phú Quốc đo lại sản lượng sau cách ly V1133. Cả hai cần dự phòng nguồn.
- **Sai dương thật khi đọc mẫu** · “nắng” trong lời khen nụ cười, “Tuyết” là tên người, “cướp đi” nghĩa ẩn dụ. Hỏi hồ bơi chưa chứng minh nhãn FACILITIES. Không dùng số khớp làm nhãn bạc hay phỏng đoán số A. Thêm truy hồi ngữ nghĩa, câu không dấu, biến thể vùng, hàm ý, truy vấn phủ định. Duy trì mẫu không trúng từ để đo bỏ sót.

## 4 · Quy trình đề xuất cho nhóm

### Đo xem sổ tay có giúp người gán nhất quán hơn không

1. Chủ nhiệm và một người phân xử chốt các dòng §2, ghi phiên bản và ID bị ảnh hưởng. Tập bằng 18 ca ở §8 và 50 câu đào tạo đã có. Đối chiếu từng A, O, E và quan hệ. Tách ca biết đáp án khỏi mọi phép đo mới.
2. **Vòng thử trước khi khóa** dùng 60 ca khác chưa có đáp án từ nhóm chẩn đoán ở dưới, 10 mỗi điểm đến, cả sáu người làm độc lập, không gợi ý. Ưu tiên cặp dễ nhầm. Chấm trước thảo luận. Sau phân xử, mỗi bất đồng được ghi một nguyên nhân chính gồm phạm vi, phát hiện, biên, category, target, cảm xúc, nối, ngữ cảnh, metadata hoặc giao diện. Ghi ID, hai phương án, quyết định, điều khoản, người duyệt và phiên bản. Không tính mẫu khó này như mẫu tự nhiên.
3. **Xác nhận trên câu mới** dùng 120 câu ngẫu nhiên, 20 mỗi nơi, lấy theo thứ tự đã rút trong nhóm RANDOM. Sáu người gán kín, không LLM. Chấm riêng trên mẫu này bằng iaa.py, không tính người lập KEY như người thứ bảy. Nếu sửa quy tắc, dùng lô mới để xác nhận. Không so chênh lệch hai lô khác cấu thành như hiệu ứng nhân quả. Nếu cần ước lượng tác động riêng của hướng dẫn, phân ngẫu nhiên phiên bản theo người và khối câu tương đương trước đào tạo, tránh cùng người gặp lại câu. Với sáu người chỉ coi là thăm dò.
4. Giữ ngưỡng dự án cho sát hạch trên **100 câu mới có đáp án độc lập** với người được chấm, κ target/category/polarity và F1 khía cạnh chồng lấn từng người ≥0,70. Với IAA, dưới 0,60 ở ba κ thuộc tính thì sửa và thử lại theo §14.4, mục tiêu 0,80. Đề nghị thêm cảnh báo vận hành khi κ phát hiện <0,70, F1 A chính xác <0,60 hoặc F1 E chính xác <0,50. Đây là mốc cải tiến nội bộ cần duyệt, không phải chuẩn tạp chí. Vẫn báo cáo F1 liên kết, F1 bộ, số cặp căn chỉnh và chỉ số hiếm không tính được. Báo khoảng bất định bằng lấy mẫu lại cụm video trong từng điểm đến, giữ mọi phiếu của cùng câu.
5. **Lô chính** giữ test 100% gán kép, cặp khác miền, người thứ ba phân xử. Train/dev 10% gán kép mỗi nơi. Dev/test HUMAN từ đầu. Phần đo IAA độc lập không cho hai người xem cùng một nhãn gợi ý. Lưu riêng HUMAN và LLM_CORRECTED. Chèn 5% KEY chưa gặp theo kế hoạch, kiểm tra số KEY đủ điều kiện trước khi xếp. Nếu không đủ, tạo thêm đáp án độc lập, không lặp câu quen. Khi sửa luật, truy hồi và gán lại toàn bộ ca cùng điều kiện, lưu nhãn trước phân xử.

### Đo bộ lọc và mua thêm độ phủ bằng đúng bình luận

**Câu hỏi đo được** · Với cùng ngân sách và trần, chiến lược nào cho nhiều A du lịch được người xác nhận hơn trên mỗi 100 bình luận và trên mỗi giờ, đồng thời tăng số mã hiếm xuất hiện ở nhiều video? Theo dõi cả tỷ lệ không A, neutral, negative, mixed, undetermined, ẩn, nhiều A, câu hỏi, READ và TAXONOMY. Không giao chỉ tiêu A cho cá nhân.

Đã tạo [danh sách mù](../../../clean/kiem_tra_rc/mu.csv) và [bảng thiết kế riêng](../../../clean/kiem_tra_rc/thiet_ke.csv) trong clean, không chứa văn bản. Có **960 ID duy nhất**, chưa phải GOLD và không thay đổi split.

- **700 RANDOM** lấy đều xác suất trong từng điểm đến trước trần video, 200 Cần Thơ và 100 mỗi nơi khác. Xác suất n/N trong từng nơi. Đo có/không A, số A, số A ngoài video, đúng/sai của bộ lọc và loại câu. Không cho người gán thấy điểm. Cố định mô hình, prompt và ngưỡng trước khi mở nhãn xác nhận. Nếu dùng 120 câu để sửa sổ tay hay chọn mô hình, đánh dấu chúng là phát triển và giữ 580 câu còn lại làm kiểm tra mới. Khi tính gộp, dùng trọng số theo quy mô kho mỗi nơi và số câu thực sự đưa vào ước lượng. Đây là tỷ lệ kho train chưa áp trần, khác với phân phối test và mẫu cũ đã áp trần.
- **260 chẩn đoán** lấy theo 8 mã KEY có ≤3 A, tối đa sáu video khác nhau cho mỗi mã và điểm đến, bỏ ID đã lấy. Mã là lý do tìm, không hiện cho người gán. Một số ví dụ trong nhánh chẩn đoán đã được xem trong lúc rà từ khóa nên không dùng chúng để kiểm định độc lập. Chỉ dùng chẩn đoán độ chính xác gợi ý, thu ca khó, huấn luyện và hiệu chuẩn. Không gộp vào tỷ lệ tự nhiên. Nếu đã dùng làm ví dụ, loại khỏi đo mù sau này.
- Đây là đề xuất theo ngân sách, chưa phải tính cỡ mẫu đảm bảo ngưỡng. Với 100 và 200 phép thử độc lập, sai số biên xấp xỉ 95% ở tỷ lệ 0,5 là ±9,8 và ±6,9 điểm phần trăm. Độ phủ chỉ tính trên các câu thật sự có A nên mẫu số nhỏ hơn. Báo TP, FP, FN, TN, precision, recall, khoảng Wilson và kiểm tra dao động theo video. Nếu thiếu mẫu dương, tăng mẫu xác suất mới. Không dùng 260 ca để nâng recall. Có thể sàng lọc nhanh trước rồi chỉ gán đầy đủ những câu vào train và lô IAA. 60 + 120 câu cho sáu người đã là 1.080 lượt trước phân xử, cần dự toán riêng.
- Mẫu trên dùng để đánh giá. Không tự động đưa cả 960 vào GOLD. Nếu tách riêng hoàn toàn, sức chứa sau trần 150 vẫn còn 2.938 ở Hạ Long, 3.536 ở Sa Pa, 2.986 ở Nha Trang, 2.563 ở Đà Lạt, 2.996 ở Cần Thơ và 2.548 ở Phú Quốc. Nếu tận dụng trong train, chỉ giữ câu được quy trình rút train độc lập chọn, không dùng nhãn kiểm tra để tăng cơ hội chọn. Ghi rõ phần nào được tái sử dụng.

**Lấy train theo đợt**

1. Khóa danh sách hợp lệ sau QC, loại pilot, ca kiểm tra đã dành riêng, bản sao, spam, rò dữ liệu và thông tin cá nhân còn sót. Chạy mô hình đã duyệt trên toàn kho hợp lệ. Lưu xác suất có A, dự kiến số A, mã, khả năng chỉ nói video, có chê, ẩn, dấu hiệu vùng. Dùng tìm từ và ngữ nghĩa để cứu ứng viên hiếm kể cả khi mô hình cho điểm thấp. Chỉ dùng mô hình và hạ tầng có quyền xử lý dữ liệu. Không gửi văn bản thô đi mặc định.
2. Mỗi nơi lập bảng thiếu hụt theo mã × cực tính × video/kênh sau phân xử. Đề xuất cảnh báo nếu một mã du lịch của một nơi có <20 A hoặc <3 video hoặc <2 kênh. Không xem đây là quota cứng. Ưu tiên ô chưa có rồi đến ô lệ thuộc một video. Mã quá hiếm báo đúng số, kèm kết quả nhóm cha khi phù hợp. Không ép mỗi miền có đủ mọi tổ hợp.
3. Thử một đợt 300 câu mỗi nơi trong ngân sách 1.750. Đề xuất 180 suất cho số A du lịch kỳ vọng cao, 75 cho thiếu hụt, chê, đa khía cạnh, phương ngữ, 45 rút từ tầng còn lại kể cả điểm thấp và câu không dấu. Ấn định tầng loại trừ nhau trước khi rút theo ưu tiên hiếm → sản lượng → phần còn lại. Đây là **thử nghiệm đợt đầu**, không buộc toàn train theo 85/15 hay 70/30. Sau mỗi đợt, cập nhật theo số A thật trên 100 câu và số phút mỗi A, cộng dồn đến 1.750. Không để VIDEO_QUALITY-only vượt tỷ lệ nền ước lượng từ mẫu xác suất một cách không giải trình được. Không loại câu đánh giá cả video và du lịch.
4. Chia tầng tiếp theo video và khoảng điểm. Ấn định số suất mỗi tầng trước khi bốc ngẫu nhiên không hoàn lại. Nếu có tầng rỗng, phân bổ lại trước bốc, lưu lý do. Kiểm soát 150 câu/video, ≥10 kênh, kênh lớn nhất ≤20% tổng câu GOLD từng nơi tính cả dev/test, ≥3 năm, đủ bốn mùa và theo dõi 300 câu có dấu hiệu mỗi miền trên GOLD. Mục tiêu phương ngữ theo chữ viết, độc lập miền video. Lưu selection_strategy=STRATIFIED, model, prompt, seed, batch, video, tầng, điểm, N, n, xác suất có điều kiện n/N. Nếu chọn top-k tất định thì ghi rõ xác suất 0 hoặc 1. Không coi n/N từng đợt thích nghi là xác suất bao hàm toàn thiết kế. Báo thống kê tự nhiên từ test theo đúng thiết kế mẫu, không lấy train đã làm giàu đại diện YouTube.
5. Đếm A theo ID sau phân xử, không đếm số O, E, links hoặc số người gán. Báo song song tổng A theo cam kết dự án và A bỏ VIDEO_QUALITY. Báo cả số câu chứa từng mã, số mã khác nhau mỗi câu, số video, kênh, mức tập trung, cực tính. Khóa test/dev và các tập chẩn đoán gốc, không điều chỉnh prompt hay chọn nguồn theo lỗi test.

**Định lượng thiếu hụt** · Gọi B là số A trong 750 câu dev và test của một nơi, chỉ dùng số tổng hợp được phép cho kiểm kê. Train cần trung bình (2.000 − B)/1.750 A mỗi câu. Nếu chưa có B, dùng các kịch bản. Với B = 300, 400, 500 cần tương ứng 0,971, 0,914, 0,857 A/câu. Nếu m = 1,34 A trên một câu có A như ước lượng pilot và B = 400 thì cần khoảng 68,2% câu train có A. Không nhầm tỷ lệ đó với recall bộ lọc. Ước lượng trực tiếp tổng A sau khi chọn, vì trần và mẫu nhiều A làm thay đổi m.

Ở S9, Cần Thơ dự kiến 1.910 A khi recall 85%, 2.110 khi 100%. Nội suy tuyến tính thô đạt 2.000 ở khoảng **91,8%**, nên 90% chưa an toàn. Đây là kịch bản cũ trước khi cách ly, giữ mẫu đo riêng và kiểm soát video-only. Không lấy 1.910 làm số đã gán. Cập nhật dự báo bằng tổng A đã xác nhận cộng số suất còn lại mỗi tầng nhân sản lượng A/câu quan sát cùng tầng. Mô phỏng lại theo video để có khoảng dự kiến. Nếu cận thấp dưới mục tiêu thì chuẩn bị dự phòng sớm.

Tại mốc tuần 6, thiếu Δ A thì dự trù thêm làm tròn lên Δ/y câu train, y là sản lượng thận trọng đo trên **phần còn lại**. Ví dụ thiếu 90 A và y = 0,45 cần 200 câu. Nếu y bằng 0 hoặc cạn nguồn, đổi nguồn. Với Cần Thơ, xem trước V232, V178, V288, V216, V317, V270 trong POOL theo S9. Rà mù 20 câu/video, xem số A ngoài video, số mã hiếm, phần câu trùng, kênh và giá trị biên dưới trần. Việc vượt 40 video hoặc tăng 1.750 cần ghi quyết định thiết kế. Nếu không khả thi, công bố thiếu hụt. Không sinh câu, tách vụn khía cạnh hoặc chuyển câu hỏi thành neutral để đủ số.

**Khi nào mới sửa taxonomy?** Gom note TAXONOMY theo hiện tượng, chẳng hạn tiện nghi ngoài lưu trú hoặc mua sắm. Đề xuất chỉ mở xem xét khi có ≥30 câu thật riêng biệt, ≥3 video, ≥2 kênh và hai người mô tả được ranh giới với mã gần nhất. Dùng mẫu dương và phản ví dụ mù, yêu cầu thử lại độ đồng thuận, báo số mẫu. Nếu duyệt, tạo phiên bản mới, cập nhật giao diện, ánh xạ, validator, đáp án và gán lại các bản ghi chịu ảnh hưởng ở mọi tập, không xem lỗi mô hình trên test. Nếu chỉ một địa điểm có đặc thù, giữ note cho nghiên cứu tiếp theo.

## 5 · Điều kiện để hướng tới Data in Brief

**Quyết định sớm nhất là gói nào được phép công khai.** [Hướng dẫn của Elsevier, tr. 4–5](https://researcheracademy.elsevier.com/uploads/2024-07/Quick_guide_Data_in_brief.pdf) nêu dữ liệu được mô tả cần công khai, quy mô có thể rất khác nhau và có đường cho phản biện xem dữ liệu trước khi phát hành. Không thấy căn cứ từ tài liệu này cho một mốc 2.000 A/điểm đến bắt buộc của tạp chí. Kế hoạch Zenodo hạn chế cho phản biện chỉ là bước chuẩn bị. Chưa truy cập được toàn văn [Guide for Authors hiện hành](https://www.sciencedirect.com/journal/data-in-brief/publish/guide-for-authors), cần xác nhận mẫu và thời điểm mở kho trước khi nộp.

**Rủi ro cụ thể** · Repo thu bằng YouTube Data API. [YouTube Developer Policies, III.E.4](https://developers.google.com/youtube/terms/developer-policies/) giới hạn việc lưu và tạo dữ liệu dẫn xuất. [Điều khoản bổ sung, mục Viewer Sentiment Analysis và Data Storage](https://developers.google.com/youtube/terms/derived-metrics-policy?hl=en) đề cập phân tích cảm xúc tổng hợp khi đáp ứng điều kiện bổ sung, một số chỉ số có thể lưu tới 36 tháng với trường hợp được chấp nhận, nhưng nội dung bình luận, tiêu đề và mô tả vẫn theo chu kỳ làm mới hoặc xóa 30 ngày. Chưa xác minh dự án thuộc diện nào. Quyền phân tích tổng hợp không mặc nhiên cấp quyền phát hành nhãn từng bình luận, ID hay văn bản vĩnh viễn.

- Kiểm tra ngay ngày thu và lần refresh từng lô cho cả raw, clean, bản sao, export, kho Git và máy gán. Đối chiếu bản đã sửa, xóa, thu hồi và nhật ký xử lý trước khi đến hạn. Nhờ đơn vị phụ trách pháp chế và đạo đức của trường xác định phạm vi sử dụng, quyền tác giả, thông tin cá nhân, xử lý bằng LLM, đồng thuận hoặc miễn trừ, người được truy cập và thời hạn lưu. Không tự tuyên bố được miễn.
- §2.6 dự kiến không phát hành văn bản nhưng nhãn chính có comment_text, video_title, video_description, aspect_text và text của O/E. Một E có thể chứa nguyên câu. ID thật và hash có thể cho phép liên kết lại. Dùng danh sách trường được duyệt khi xuất. Kiểm tra cả ghi chú, notebook, ảnh, ví dụ, lịch sử Git và tệp pilot trước khi mở kho.
- **Phương án A, khi được phép** · Công khai gói dữ liệu đã được cấp quyền với DOI, phiên bản, giấy phép đúng từng thành phần, mô tả nguồn và phạm vi xóa. Nếu chỉ được phát hành nhãn và offset, thử khôi phục độc lập bằng ID được phép, cùng phiên bản che PII và NFC, báo tỷ lệ tải lại, khớp hash và tái tạo span theo nơi. Hỏi biên tập trước xem gói này đáp ứng phạm vi bài không. Không mặc định ID + script là đủ.
- **Phương án B, khi không thể mở dữ liệu cấp câu** · Tách nghiên cứu YouTube khỏi nguồn dữ liệu mở. Thu nhận xét mới do người tham gia tự viết với chấp thuận phù hợp cho công khai và tái sử dụng, cùng sáu địa điểm và sổ tay. Công khai tập được phép dưới nguồn riêng, mô tả thiên lệch do cách thu, không nhập chung hay gọi là bình luận YouTube. Nếu chỉ có thống kê tổng hợp được phép, giới hạn tuyên bố tái sử dụng tương ứng và xác nhận với tòa soạn trước khi đầu tư nộp.
- Chuẩn bị bài dữ liệu theo template chính thức gồm giá trị sử dụng, mô tả từng tệp, sơ đồ từ thu thập qua loại trừ tới split, phương pháp gán và QC, hạn chế, đạo đức, vai trò tác giả, tài trợ, xung đột lợi ích và trích dẫn dữ liệu. Kèm README song ngữ, từ điển dữ liệu, bảng phân bố và độ phủ, nhật ký phiên bản, mã kiểm tra, checksum, ví dụ tự soạn và bài thử tái tạo từ máy sạch. Mô tả rõ quan hệ với bài LRE dự kiến, tránh lặp nội dung hoặc tuyên bố mới chưa được chứng minh.
- Đối chiếu [Nguyen và cộng sự, PACLIC 2021](https://aclanthology.org/2021.paclic-1.34/) khi trình bày giá trị của span ABSA tiếng Việt. Nêu riêng đối tượng, liên kết bằng chứng, sáu điểm đến và hai phân phối lấy mẫu của ViTravel. Không so trực tiếp F1 giữa các lược đồ khác nhau. Sáu điểm đến không đại diện toàn bộ ba miền hay người bình luận.

## 6 · Tái tạo và bàn giao

Từ thư mục dự án, chạy hai lệnh dưới đây. Lệnh đầu đọc dữ liệu cục bộ và ghi lại hai bảng tổng hợp cùng bốn danh sách nội bộ. Seed dùng chuỗi RC-20261221/ cộng ID, xếp theo SHA-256. Lệnh sau chỉ áp dụng bản vá vào bản sao tạm. Cần Python và Git, không cần khóa API.

```sh
python3 docs/huong_dan_gan_nhan/v1.4_RC/audit.py
python3 docs/huong_dan_gan_nhan/v1.4_RC/vi_du.py
```

Trong clean/kiem_tra_rc, mu.csv chỉ có ID bình luận và video đã xáo thứ tự, dùng để nối nội bộ với bản sạch theo cả hai ID. Không gửi thiet_ke.csv cho người gán. Điều phối viên dùng cột batch để chia CALIBRATE (60), IAA (120), FILTER (580) và DIAGNOSTIC (200). Không đưa tên lô hoặc lý do chọn vào giao diện. nguon.csv ghi tối đa ba video có nhiều tín hiệu mỗi ô. pool_luu_tru.csv là nguồn dự phòng chưa duyệt, đếm câu trúng ít nhất một trong hai nhóm vệ sinh hoặc tiện nghi. Không commit bốn danh sách nội bộ. Chạy lại trên cùng snapshot cho ra cùng checksum. Các số thay đổi khi refresh hoặc đổi dữ liệu nguồn, lưu phiên bản riêng khi được phép.

**Trước khi tuyên bố đã khóa** · Chủ nhiệm ký bảng quyết định §2, xác nhận phiên bản công cụ và đáp án, nhóm hoàn tất kiểm tra mù, người phụ trách dữ liệu duyệt cách xử lý V1133/V203, nhóm xuất bản xác nhận quyền phát hành. Chưa thay MASTER_PLAN, timeline, KEY hoặc split.
