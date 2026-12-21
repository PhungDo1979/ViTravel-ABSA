# Báo cáo tiến độ ViTravel-ABSA, ngày 19/12/2026

## 1. Tình hình chung

Nhóm đã xong phần thu thập dữ liệu và đợt gán thử 300 câu. Hiện đang chuẩn bị cho cổng pilot ngày 24/12, là bước kiểm tra cuối trước khi gán tập test thật từ 25/12.

Nhìn chung dự án vẫn bám lịch. Độ đồng thuận của pilot vượt mức tối thiểu, lỗi nhãn đã sửa hết, tập test đã rút. Trong ngày 19/12 nhóm cũng đo lại lượng khía cạnh trong kho train và thấy thấp hơn dự tính, nhất là Cần Thơ; đã bổ sung và đổi video để bù (mục 3). Vướng chủ yếu ở hai chỗ:

- Đáp án 150 câu chưa xong (trễ một ngày so với hạn 18/12). Đây là việc nghẽn nhất, vì chưa có đáp án thì chưa sát hạch được từng người, và chưa sát hạch thì chưa ai được gán test (ĐANG LÀM).

Tuần này cần ưu tiên: 

- Xong đáp án, chốt hướng dẫn gán nhãn v1.4.
- Chọn mô hình cho bộ lọc train.

## 2. Mục tiêu và mốc thời gian

Bộ dữ liệu gồm khoảng 15.000 bình luận YouTube về du lịch, gán nhãn ABSA (cảm xúc theo khía cạnh), cho 6 điểm đến: Hạ Long, Sa Pa, Đà Lạt, Nha Trang, Phú Quốc, Cần Thơ. Mỗi điểm đến có 1.750 câu train, 250 câu dev, 500 câu test và phải đạt ít nhất 2.000 khía cạnh. Bài báo dự kiến nộp *Language Resources and Evaluation* ngày 25/03/2027, hạn cứng 31/03.


| Mốc                              | Thời gian     | Trạng thái    |
| -------------------------------- | ------------- | ------------- |
| Thu thập, làm sạch, khóa dữ liệu | 26/11 – 09/12 | Xong          |
| Gán thử pilot 300 câu            | 09 – 15/12    | Xong          |
| Đo đồng thuận, sửa lỗi, chia tập | 16 – 19/12    | Xong          |
| Cổng pilot                       | 24/12         | Đang chuẩn bị |
| Gán kép tập test, khóa test      | 25/12 – 14/01 |               |
| Gán train và dev                 | 01/01 – 04/02 |               |
| Kiểm số khía cạnh (tuần 6)       | khoảng 22/01  |               |
| Khóa GOLD                        | 04/02         |               |
| Benchmark                        | 05 – 25/02    |               |
| Bản thảo v1.0                    | 04/03         |               |
| Góp ý                            | 05 – 18/03    |               |
| Nộp bài                          | 25/03/2027    |               |


## 3. Những việc đã làm

### Thu thập và làm sạch dữ liệu (26/11 – 09/12)

Nhóm viết công cụ thu bình luận YouTube (`scripts/vitravel_collect.py`), chọn video cho từng điểm đến và chia làm hai loại: video GOLD để gán nhãn và video POOL để dự trữ. Bình luận được lọc bỏ các trường hợp lặp lại, chỉ chứa link, quảng cáo, không phải tiếng Việt, vô nghĩa hoặc rỗng, đồng thời che thông tin cá nhân (thống kê trong `meta/cleaning_stats.csv`). Sáu thành viên cùng chấm mẫu kiểm tra chất lượng. Dữ liệu khóa ngày 09/12 và có ghi mã hash.

Kết quả: 202.556 bình luận thô, giữ lại 197.531; 196 video GOLD và 1.299 video POOL. Video GOLD có 67.553 câu, còn 20.986 câu sau khi giới hạn mỗi video tối đa 150 câu, đủ cho 15.000 câu cần gán. Tỷ lệ sai khi kiểm tra là 2,2% ở phần bị loại và 2,5% ở phần được giữ.

### Gán thử pilot (09 – 15/12)

Nhóm dựng Label Studio và tạo 6 dự án riêng, mỗi người một dự án để không ai thấy nhãn của người khác. Mỗi người gán 300 câu (50 câu mỗi điểm đến), tổng cộng đủ 1.800 lượt.

Pilot cho thấy 39% câu có khía cạnh, và câu có khía cạnh thì trung bình có 1,34 khía cạnh. Với tỷ lệ này, nếu lấy ngẫu nhiên thì mỗi điểm đến chỉ được khoảng 1.100–1.550 khía cạnh, không tới 2.000. Vì thế nhóm quyết định giữ test và dev ngẫu nhiên như cũ, còn train sẽ lọc bớt những câu ít thông tin.

### Đo lại lượng khía cạnh trong kho train (19/12)

Số 39% ở pilot chỉ dựa trên 50 câu mỗi điểm đến, nên nhóm đo lại cho chắc. Rút ngẫu nhiên 150 câu mỗi điểm đến, chỉ lấy từ video train và bỏ các câu pilot (`scripts/do_ty_le.py`). Mẫu này không đưa vào GOLD nên không làm rò dữ liệu sang test.

Lúc đầu nhóm thử cho Qwen2.5-7B chấm trên Colab (`notebooks/aspect_rate_estimation_llm.ipynb`). So với nhãn đa số của pilot thì mô hình này quá yếu (chỉ số J chỉ 0,31–0,37, J = độ nhạy + độ đặc hiệu − 1), sai số sau hiệu chỉnh rộng tới mức không dùng được. Sau đó nhóm cho Claude chấm theo mục 5.4 của hướng dẫn. Trên pilot, Claude đạt J 0,79, ngang người chấm tốt trong nhóm (J của từng người so với đa số 5 người còn lại là 0,62–0,81). Dùng Claude chấm 900 câu mẫu rồi hiệu chỉnh theo sai số đo trên pilot.


| Điểm đến  | Tỷ lệ câu có khía cạnh trong kho train |
| --------- | --------------------------------------: |
| Cần Thơ   | 24%                                    |
| Sa Pa     | 36%                                    |
| Nha Trang | 38%                                    |
| Đà Lạt    | 41%                                    |
| Hạ Long   | 44%                                    |
| Phú Quốc  | 45%                                    |


Hai hệ quả. Thứ nhất, mục tiêu cũ "64–83% câu train có khía cạnh" không đạt được ở điểm đến nào, vì cả kho train cũng không có đủ 1.750 câu có khía cạnh; mục tiêu mới là bộ lọc bắt được càng nhiều câu có khía cạnh càng tốt. Thứ hai, Cần Thơ thấp hẳn vì có nhiều video thử thách, giải trí mà bình luận gần như chỉ nói về người trong video (ví dụ V204: 0/50 câu có khía cạnh).

### Bổ sung và đổi video GOLD (19/12)

Nhóm chọn thêm video theo **sản lượng khía cạnh**: số câu có khía cạnh trên 20 bình luận rút ngẫu nhiên, nhân với số câu video góp được (tối đa 150). Tiêu chí này khác đợt Phú Quốc trước đó (đếm câu nhắc đến điểm đến), vì cái cần là câu gán được khía cạnh chứ không phải câu nhắc tên nơi chốn.

- S7: thêm 10 video Cần Thơ, 10 video Sa Pa, 3 video Hạ Long. Cả ba điểm đến đủ 40/40 video. Ba video Sa Pa của kênh CH369 quay chợ phiên ngoài thị trấn Sa Pa (Bắc Hà…); vẫn nhận vì GOLD đã có video cùng kênh, liên quan điểm C1 của v1.4.
- S8: tính lại theo cách chọn câu train. Hướng dẫn chỉ giới hạn mỗi video tối đa 150 câu, không bắt rút ngẫu nhiên ở train (test và dev thì vẫn ngẫu nhiên). Vậy bộ lọc có thể chấm hết bình luận của một video lớn rồi giữ 150 câu tốt nhất. Nhờ vậy video lớn đóng góp nhiều hơn hẳn so với ước tính cũ.
- S9: train chưa gán nên đổi được 9 video train ít khía cạnh lấy video POOL tốt hơn: Phú Quốc 4 video (lên V1150, V1133, V1203, V1132), Cần Thơ 5 video (lên V341, V182, V348, V157, V161). Không đụng test, dev và các video có câu pilot.

Ước lượng tổng khía cạnh GOLD sau các đợt này (train cộng test, dev), tùy theo bộ lọc bắt được bao nhiêu phần câu có khía cạnh:


| Bộ lọc bắt được | Cần Thơ | Phú Quốc | Sa Pa | Hạ Long | Nha Trang | Đà Lạt |
| --------------- | -------: | --------: | -----: | -------: | ---------: | ------: |
| 100%            | 2.110   | 2.610    | 2.630 | 2.470   | 2.590     | 3.060  |
| 85%             | 1.910   | 2.360    | 2.630 | 2.280   | 2.350     | 2.830  |


Năm điểm đến đạt 2.000 nếu bộ lọc bắt được 85%. Cần Thơ cần khoảng 90%. Đây vẫn là ước lượng: tỷ lệ từng video lấy từ mẫu nhỏ, và chưa trừ phần trần dành cho câu chỉ khen chê video (VIDEO_QUALITY). Chi tiết và mã hash mới ở `meta/qc_log.md` (các mục S7, S8, S9).

Có cân nhắc cào thêm, kể cả TikTok, nhưng không làm: bài báo là về bình luận YouTube, tập test đã khóa là YouTube, và TikTok cấm cào dữ liệu. 381 ứng viên Cần Thơ chưa sàng lọc trong danh sách cũ gần như toàn video shorts dưới 50 bình luận.

### Đo đồng thuận và sửa lỗi (16 – 19/12)

Script `scripts/iaa.py` đo mức đồng thuận giữa 6 người theo mục 14.2 của hướng dẫn và kiểm tra lỗi kỹ thuật trong từng lượt gán. Lần chạy đầu ngày 16/12 phát hiện 168 lỗi trên 122 lượt. Mỗi người nhận danh sách lỗi của mình (`pilot/iaa/sua_loi.md`) để sửa trên Label Studio. Sau ba vòng, số lỗi giảm còn 10 (sáng 18/12), rồi 1 (tối 18/12), và về 0 vào sáng nay.


| Chỉ số                            | 16/12 | 19/12 | Yêu cầu tối thiểu | Mục tiêu |
| --------------------------------- | -----: | -----: | -----------------: | --------: |
| κ target                          | 0,771 | 0,772 | 0,60              | 0,80     |
| κ category                        | 0,768 | 0,778 | 0,60              | 0,80     |
| κ sentiment                       | 0,771 | 0,842 | 0,60              | 0,80     |
| F1 span khía cạnh, khớp chính xác | 0,465 | 0,471 |                   |          |
| F1 span khía cạnh, khớp chồng lấn | 0,623 | 0,627 |                   |          |


Cả ba hệ số κ đều trên 0,60 nên theo mục 14.4 không phải gán thử lại. Riêng sentiment đã đạt mục tiêu 0,80. κ sentiment tăng rõ sau khi sửa lỗi; một trong các loại lỗi được sửa là cảm xúc của khía cạnh không khớp với cảm xúc của ý kiến nối với nó.

F1 span vẫn thấp. Nghĩa là mọi người thường đồng ý bình luận đang nói về cái gì, nhưng khoanh đoạn chữ dài ngắn khác nhau, ví dụ "phòng" so với "phòng khách sạn". Hướng dẫn v1.4 bổ sung quy tắc ranh giới span cho chuyện này.

### Chia tập (16/12)

Tập dữ liệu được chia theo video, tức là mỗi video chỉ nằm trong một tập, và phân tầng theo điểm đến và loại video. Seed cố định là 20261339, mã hash ghi ở `meta/split/README.md`. Đã rút 3.000 câu test, 1.500 câu dev, 834 câu cho tập chẩn đoán ngữ cảnh, 119 câu cho tập chẩn đoán phương ngữ, và 600 câu trong test để đo hiệu năng của con người. Lịch gán test cũng đã chia sẵn: mỗi cặp gồm hai người ở hai miền khác nhau, xoay vòng trong 3 tuần, mỗi lô chèn 5% câu có đáp án.

Rút test trước khi gán giúp tập test không bị chỉnh theo kết quả mô hình về sau. Tập phương ngữ ít hơn mong muốn (Bắc 36, Trung 38, Nam 45 câu, trong khi hướng dẫn đặt mức 150–200). Bài báo sẽ ghi đúng số thật thay vì nới tiêu chí.

### Đáp án 150 câu (16 – 19/12)

Script `scripts/key_draft.py` chọn 150 câu từ pilot: 100 câu dùng để sát hạch và 50 câu dùng để đào tạo. Với mỗi câu, script lấy lượt gán giống những người còn lại nhất làm gợi ý. Câu nào 6 người chia đôi, hoặc gợi ý chưa đủ chắc, được đánh dấu tranh chấp để CN quyết.

Sáng 19/12, gợi ý được làm mới theo nhãn đã sửa lỗi và giữ nguyên 150 câu cũ. Số câu tranh chấp giảm từ 41 xuống 39 (Cần Thơ 11, Nha Trang 9, Đà Lạt 6, Sa Pa 6, Hạ Long 5, Phú Quốc 2). CN đang duyệt trên Label Studio. Chạy thử với bản nháp thì nếu tính F1 span theo khớp chồng lấn, 5 trên 6 người đạt sát hạch; theo khớp chính xác chỉ 2 người đạt.

### Các quyết định đã chốt

Ngày 09/12:

- LLM chỉ gán trước cho một phần train, người sửa lại toàn bộ; dev và test gán tay từ đầu.
- Gán kép 10% train và dev.

Ngày 16/12:

- Quy mô cố định 1.750 / 250 / 500 câu mỗi điểm đến.
- Train lọc bớt câu ít thông tin. Đến tuần 6, điểm đến nào chưa chắc đủ 2.000 khía cạnh thì tăng số câu train của điểm đến đó (mục 2.4.2).
- VIDEO_QUALITY được tính vào mốc 2.000; phần thống kê báo thêm con số không tính VIDEO_QUALITY.
- Mọi mô hình và mọi thiết lập chạy 5 seed.
- Phú Quốc thêm khoảng 8 video POOL lên GOLD, vì video train hiện có quá nhỏ: với 5 video chỉ ước được khoảng 1.900 khía cạnh.
- Ngưỡng F1 span khi sát hạch tính theo khớp chồng lấn; bài báo báo cáo cả hai cách.
- Cặp gán test là hai người khác miền, người phân xử thứ ba thuộc miền còn lại.
- Trước khi nộp, dữ liệu đưa lên Zenodo ở chế độ hạn chế truy cập, công khai khi bài được nhận.

Ngày 19/12:

- Bỏ mục tiêu 64–83% câu train có khía cạnh; bộ lọc nhắm bắt được nhiều câu có khía cạnh nhất (ít nhất 85%, Cần Thơ khoảng 90%).
- Bộ lọc chấm hết bình luận của video train (khoảng 58.000 câu) rồi chọn tối đa 150 câu mỗi video.
- Chọn và đổi video GOLD theo sản lượng khía cạnh (S7, S9). Hai video Phú Quốc sát ngưỡng V1209, V1153 không còn là ngoại lệ: tính theo sản lượng khía cạnh thì vẫn hơn các video thay thế.
- Không cào thêm, không dùng TikTok hay nguồn khác.

### Hướng dẫn gán nhãn v1.4

Dự thảo đã xong ngày 18/12 (`docs/huong_dan_gan_nhan/ABSA_Du_Lich_Annotation_Guidelines_version1.4_DoThiMinhPhung.docx`). Bản này thêm quy tắc ranh giới span, thêm ví dụ cho các cặp nhãn hay nhầm, quy định gán kép 10% và cặp gán khác miền. Còn 4 điểm cần nhóm duyệt ở buổi họp hôm nay:

- C1: địa điểm thuộc tỉnh khác nhưng nằm trong chuyến đi (ví dụ một điểm ở Lai Châu trong video Sa Pa). Đề xuất tính là thuộc điểm đến nếu tiêu đề hoặc mô tả nhắc đến.
- C2: câu chỉ có từ trỏ nơi chốn như "Ở đây đẹp quá". Đề xuất gán khía cạnh ẩn, đối tượng lấy từ tiêu đề.
- C3: "Hay quá, cảm ơn bạn chia sẻ". Đề xuất không gán (OTHER); chỉ gán VIDEO_QUALITY khi câu nhắc đến video hoặc kênh.
- C4: thêm "hoang sơ, yên bình, mộc mạc, trong lành" vào bảng từ thường mang nghĩa tích cực.

## 4. Chất lượng pilot, nhìn kỹ hơn

Về các chỉ số: κ đo mức hai người gán giống nhau sau khi đã trừ phần trùng do ngẫu nhiên (0 là như đoán bừa, 1 là giống hệt). F1 span khớp chính xác yêu cầu hai người khoanh trùng từng ký tự; khớp chồng lấn chỉ cần hai đoạn đè lên nhau.

Theo điểm đến:


| Điểm đến  | κ category | κ target | κ sentiment | F1 khía cạnh (chồng lấn) |
| --------- | ----------: | --------: | -----------: | ------------------------: |
| Phú Quốc  | 0,821      | 0,724    | 0,873       | 0,741                    |
| Đà Lạt    | 0,861      | 0,906    | 0,833       | 0,547                    |
| Nha Trang | 0,736      | 0,827    | 0,790       | 0,618                    |
| Cần Thơ   | 0,799      | 0,619    | 0,893       | 0,570                    |
| Sa Pa     | 0,724      | 0,746    | 0,880       | 0,579                    |
| Hạ Long   | 0,643      | 0,725    | 0,744       | 0,672                    |


Phú Quốc đồng thuận tốt nhất. Đà Lạt có κ cao nhưng span lệch nhiều. Cần Thơ hay nhầm giữa "điểm đến" và "dịch vụ". Hạ Long hay nhầm giữa các loại cảnh quan, tổng thể và điểm tham quan.

Theo người gán (mỗi số là trung bình của người đó so với 5 người còn lại):


| Người | Câu có khía cạnh | κ category | κ sentiment | F1 khía cạnh (chồng lấn) | Số câu xin phân xử | Trung vị giây/câu |
| ----- | ----------------: | ----------: | -----------: | ------------------------: | ------------------: | -----------------: |
| B1    | 38,5%            | 0,774      | 0,845       | 0,674                    | 60                 | 64,5              |
| B2    | 56,9%            | 0,814      | 0,855       | 0,548                    | 8                  | 32,6              |
| N1    | 33,4%            | 0,801      | 0,838       | 0,646                    | 1                  | 43,4              |
| N2    | 37,5%            | 0,800      | 0,893       | 0,641                    | 72                 | 5,9               |
| T1    | 28,4%            | 0,694      | 0,755       | 0,574                    | 16                 | 16,8              |
| T2    | 40,1%            | 0,787      | 0,868       | 0,679                    | 11                 | 44,0              |


B2 thấy khía cạnh ở 57% số câu, cao hơn hẳn những người khác (28–40%). T1 thì ngược lại, thấp nhất nhóm và κ category cũng thấp nhất. Kế hoạch đã có buổi CN gặp riêng hai bạn này. Thời gian gán của N2 thấp bất thường (trung vị 5,9 giây/câu, tổng 0,54 giờ), có lẽ do cách Label Studio ghi thời gian, cần kiểm tra lại vì số này sẽ dùng cho phần chi phí gán nhãn trong bài. B1 và N2 xin phân xử nhiều, đây cũng là nguồn ca khó để đem ra buổi họp.

Những cặp nhãn cả nhóm hay nhầm nhất (đếm theo từng cặp người): comment_type OPINION với OTHER 392 lần; target DESTINATION với SERVICE 162 lần; category OVERALL với SCENERY 50 lần, ATTRACTION với SCENERY 42 lần; sentiment neutral với positive 28 lần; khía cạnh tường minh với ẩn 35 lần. Một ví dụ cụ thể là câu C008620: năm người gán OTHER, B2 gán VIDEO_QUALITY negative. Cần chốt quy tắc cho kiểu câu này.

## 5. Việc còn lại

### Trước cổng 24/12


| #   | Việc                                                                                 | Người làm        | Hạn         | Tình trạng                                                   |
| --- | ------------------------------------------------------------------------------------ | ---------------- | ----------- | ------------------------------------------------------------ |
| 1   | Sửa câu C008620 trên Label Studio cho khớp file export                               | B2               | 19/12       | Chưa                                                         |
| 2   | Gặp riêng T1 và B2 về cách xác định khía cạnh                                        | CN               | 17/12       | Chưa rõ đã gặp chưa                                          |
| 3   | Duyệt đáp án 150 câu (39 câu tranh chấp), xuất `pilot/exports/KEY.json`              | CN               | 18/12       | Đang làm, trễ                                                |
| 4   | Duyệt 14 video Phú Quốc, nhận tới 8 video vào GOLD                                   | CN giao người    | 18/12       | Xong 19/12; thêm S7–S9 cho Cần Thơ, Sa Pa, Hạ Long, Phú Quốc |
| 5   | Họp chốt v1.4 (C1–C4 và các ca khó)                                                  | CN, 6 người gán  | 19/12       | Hôm nay                                                      |
| 6   | Sát hạch từng người so với đáp án                                                    | CN               | 20/12       | Chờ 3 và 5                                                   |
| 7   | Gửi bản tóm tắt cho thầy (`docs/bao_cao/tom_tat_gui_thay.md`)                                | CN               | 20/12       | Chờ 5                                                        |
| 8   | Chọn 5 video POOL Phú Quốc                                                           | CN               | 20/12       | Xong 19/12 (gộp vào việc 4)                                  |
| 9   | Khóa v1.4, tạo dự án Label Studio cho tập test                                       | CN               | 22/12       | Chờ 3 và 5                                                   |
| 10  | Có tên người đo hiệu năng và người nghiệm thu                                        | CN               | 22/12       | Chưa có                                                      |
| 11  | Cổng pilot: NT điền `meta/nghiem_thu.md`                                             | NT               | 24/12       | Chờ 6, 9, 10                                                 |
| 12  | Bộ lọc train bằng LLM: chọn mô hình, đo trên pilot (bắt được ≥ 85% câu có khía cạnh) | CN (tạm thay MH) | trước 01/01 | Qwen2.5-7B không đạt; cần mô hình mạnh hơn                   |


Chuỗi việc quyết định có kịp ngày 24/12 hay không là: đáp án → sát hạch → cổng → gán test. Đáp án trễ bao nhiêu thì cả chuỗi trễ bấy nhiêu. Bộ lọc LLM không chặn cổng 24/12 nhưng phải xong trước khi gán train ngày 01/01.

Về Phú Quốc: ngày 19/12 đã chấm ba đợt theo tiêu chí S6 (ít nhất 10/20 bình luận mẫu nói về Phú Quốc) và nhận đủ 8 video (V1305, V1213, V1209, V1202, V1178, V1153, V1222, V1199), Phú Quốc đủ 40 video GOLD. Sau khi đo lại thì vấn đề của Phú Quốc là video train quá nhỏ, bộ lọc không có gì để chọn; vì vậy ở đợt S9 đã đổi 4 video train nhỏ nhất lấy 4 video POOL lớn. Hiện Phú Quốc ước được khoảng 2.360 khía cạnh nếu bộ lọc bắt được 85%. Lưu ý: các đợt chấm đều dựa trên 20–40 bình luận mẫu mỗi video, chưa ai xem video.

### Sau cổng

Từ 25/12 đến 14/01, nhóm gán kép 3.000 câu test và hai tập chẩn đoán, phân xử trong vòng 1–2 ngày; chỉ người đã đạt sát hạch mới được gán. Test khóa ngày 14/01. Song song, từ 01/01 bắt đầu gán 12.000 câu train và dev theo đợt hằng tuần, có họp hiệu chỉnh mỗi tuần. Khoảng 22/01 (tuần 6) sẽ đếm số khía cạnh từng điểm đến; nơi nào thiếu thì tăng câu train. Người đo hiệu năng gán độc lập 600 câu test trong tuần 5–6.

GOLD khóa ngày 04/02, sau khi `validate_absa.py --stats --check-sampling` chạy hợp lệ hoàn toàn. Benchmark chạy từ 05 đến 25/02 (nhiều nhóm mô hình, LLM ít nhất 1 mô hình đóng và 2 mô hình mở, 5 seed, có kiểm định thống kê), tiếp theo là phân tích khoảng 200 lỗi. Phần viết bài làm song song suốt quá trình, bản thảo v1.0 xong ngày 04/03, thầy góp ý từ 05 đến 18/03, nộp 