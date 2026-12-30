# ViTravel-ABSA · Kế hoạch và kết quả Paper 1

**23/12/2026 · Chờ nghiệm thu pilot.** Đã khóa ID đánh giá. Chưa có nhãn GOLD hoàn chỉnh hay kết quả benchmark. Mục tiêu nộp *Language Resources and Evaluation* ngày **25/03/2027**, hạn cuối 31/03.

**Điều phối tại đây.** Cập nhật từng dòng kèm ngày và bằng chứng, giữ lịch sử trong Git. Khi có mâu thuẫn, theo v1.4 về quy tắc gán, theo đầu ra đã kiểm tra về số liệu, theo biên bản về nghiệm thu. [Báo cáo 23/12](BaoCaoTienDo/BaoCaoTienDo_ViTravel-ABSA_23-12-2026.docx) dừng ở 21/12. Slide, đề xuất RC và [timeline](https://github.com/tri21723/master-plan-vitravel) chỉ để tham khảo.

## 1. Việc cần làm ngay

| Hạn | Phụ trách | Đầu ra cần có |
|---|---|---|
| 23–24/12 | CN + nhóm gán | Nội dung v1.4 đã thống nhất 24/12, thêm bảng điểm khác v1.3 và sửa mục 10.9 cho khớp 5.6.12. Cùng ngày tách bản gộp thành [Hướng dẫn gán nhãn](docs/huong_dan_gan_nhan/Huong_dan_gan_nhan_v1.4.docx) cho người gán và [Tài liệu kỹ thuật](docs/huong_dan_gan_nhan/Tai_lieu_ky_thuat_v1.4.docx) cho CN và người viết bài, số mục cũ tra ở Phụ lục A của tài liệu kỹ thuật. CN duyệt rồi chỉ phát Hướng dẫn gán nhãn, không phát sổ tay 21/12 vì có quy tắc trái v1.4. CN quyết định 24/12: chê đường sá, xe cộ nguy hiểm (kể cả “chạy ẩu”) là SAFETY, chê đường xấu, xa, khó đi là TRANSPORT (mục 4.7). Cùng ngày CN duyệt làm rõ bốn chỗ, đã sửa trên Google Docs và bản trong repo: “Ở đây đẹp quá” là SCENERY, DESTINATION, positive (2.4); ý muốn quay lại chỉ là ý kiến khi đi kèm lời khen (2.3); cách chọn cảm xúc cho “ok”, “ổn” (5.2); “Đỉnh cao luôn!” chỉ chuyển phân xử khi có dấu hiệu mỉa mai (6.2). Nhóm ôn phát hiện và khoanh khía cạnh với T1, B2. B2 đồng bộ [C008620](pilot/iaa/sua_loi.md) trên Label Studio trước khi xuất lại. Khóa v1.4 và áp [giao diện mới](label_config.xml) vào dự án test. |
| 24/12 | CN + T1 | **T1 chưa đạt sát hạch 20/12.** Ngày 24/12 CN đã xử lý với T1 và quyết định T1 tham gia bình thường, giữ nguyên [lịch test](meta/split/test_assignment.csv) và gán cả FILTER. Repo chưa có bảng điểm thi lại. |
| 24/12 | CN + NT | Chốt người nghiệm thu (NT) và người đo hiệu năng (HP). Rà nhãn hiếm, KEY, lịch, ghi kết luận G1–G4 và cổng pilot vào [biên bản](meta/nghiem_thu.md). Chỉ giao test cho người đạt sát hạch. |
| Trước 01/01 | CN, MH hỗ trợ | Theo [quy trình lọc đã chốt 24/12](docs/BO_LOC_TRAIN.md), điền phiếu đọc lại 284 câu pilot theo v1.4, chạy [notebook duy nhất](notebooks/ViTravel_Train_Filter.ipynb) trên Colab L4 để so ba mô hình, khóa cấu hình chậm nhất 28/12 và quét kho đến 30/12, kiểm tra trên 580 câu độc lập song song với test, rồi rút lô train đầu tiên. Ghi kết quả vào nhật ký QC và chạy lại dự báo sáu nơi. |

## 2. Phạm vi và quy mô

Paper 1 công bố bộ dữ liệu ABSA bình luận YouTube tiếng Việt và benchmark. Đo khoảng cách với con người, khả năng chuyển giữa điểm đến, vùng và phương ngữ, cùng lợi ích của ngữ cảnh video. Mô hình đa nhiệm mới dành cho bài sau.

Sáu điểm đến gồm Hạ Long, Sa Pa (Bắc), Nha Trang, Đà Lạt (Trung), Phú Quốc, Cần Thơ (Nam). **15.000 bình luận là mục tiêu ban đầu.** Chia theo video, phân tầng theo điểm đến và loại video, seed `20261339`. Giữ nguyên ID đánh giá, không chạy lại bước chia tập.

| Tập | Mỗi nơi | Tổng | Trạng thái và cách gán |
|---|---:|---:|---|
| Test | 500 | 3.000 | Đã rút tự nhiên theo loại video. Gán tay độc lập 100% theo cặp, phân xử. |
| Dev | 250 | 1.500 | Đã rút tự nhiên. Gán tay, gán kép 10% mỗi nơi. |
| Train | 1.750 | 10.500 | Chờ lọc và chọn theo đợt. Gán kép 10% mỗi nơi. Chỉ một phần được LLM gán trước, người kiểm và sửa toàn bộ. |

Ngoài 15.000 câu có **834** câu chẩn đoán ngữ cảnh và **119** câu chẩn đoán phương ngữ từ video test, gán kép và báo riêng. Gợi ý Bắc/Trung/Nam là 36/38/45, cần người xác nhận, dưới mục tiêu 150–200 mỗi miền. Mẫu [hiệu năng người](meta/split/human_perf.csv) gồm **600 câu nằm trong test**, 100 mỗi nơi.

## 3. Kết quả đã có

| Nguồn kiểm chứng | Kết quả dùng để lập kế hoạch và viết bài |
|---|---|
| [Làm sạch 09/12](meta/cleaning_stats.csv) · [QC và S9](meta/qc_log.md) | 202.556 thô → **197.531 sạch**. QC sai 15/599 câu giữ và 12/552 câu loại. Sau S9 ngày 19/12 có **227 video GOLD, 1.268 POOL**. 196 GOLD là mốc 09/12. |
| [Danh sách video](meta/split/videos_split.csv) · [hash](meta/split/README.md) | 163 train, 24 dev, 40 test. Dùng hash cuối mục S9 cho video và split. Các mẫu đánh giá giữ nguyên từ 16/12. |
| [IAA pilot v1.3](pilot/iaa/report.md) · [lỗi](pilot/iaa/issues.csv) | 300 câu × 6 người. Loại ví dụ C036362 còn **299 câu, 1.794 lượt** trước phân xử. 0 ERROR, 109 WARN. Cohen κ trung bình cặp trên khía cạnh căn chỉnh, theo thứ tự target / category / sentiment là **0,772 / 0,778 / 0,842**. Tối thiểu 0,60, mục tiêu 0,80. |
| Phát hiện và ranh giới | Fleiss κ có khía cạnh 0,605. F1 span khía cạnh chính xác / chồng lấn **0,471 / 0,627**. F1 bộ đầy đủ chính xác **0,211**. Chưa đo hiệu quả v1.4. |
| [KEY](pilot/key/key_plan.csv) · [sát hạch 20/12](pilot/sat_hach/report.md) | 50 câu đào tạo + 100 sát hạch. **5/6 đạt** gồm B1, B2, N1, N2, T2. T1 thiếu κ category (0,605) và F1 chồng lấn (0,662). Ba κ và F1 chồng lấn từng người đều phải ≥ 0,70 so với KEY. CN sửa 61/150 gợi ý, người được chấm đã góp phiếu tạo KEY. |

## 4. Lịch thực hiện

| Mốc | Việc và điều kiện hoàn thành |
|---|---|
| 01/01–21/01/2027 | Gán kép 3.953 câu test và chẩn đoán, dời từ 25/12–14/01 vì đến 30/12 test chưa được giao. Theo dõi riêng 207 câu KEY chèn trong lịch. Tính IAA trước phân xử, khóa **nhãn test** ngày 21/01. |
| 01/01–04/02 | Gán train/dev theo tuần. Gán tay từ đầu một mẫu train để đo lệch do gợi ý. Tuần 5–6, HP đã qua sát hạch gán độc lập 600 câu, so với test đã phân xử. |
| Khoảng 08/01 | CN so tỷ lệ có khía cạnh của lô train 1 với dự kiến và quyết định có thêm câu hay thêm video POOL không, theo [mục 11B](docs/BO_LOC_TRAIN.md). |
| Khoảng 22/01 | CN đếm khía cạnh đã phân xử theo từng nơi. Nếu dự kiến vẫn dưới 2.000, tăng số câu train theo §2.4.2 hoặc ghi số thật. |
| 04/02 | CN khóa GOLD kèm hash sau kiểm tra 100% bản ghi, xử lý lỗi và ghi rõ mọi thiếu hụt lấy mẫu. |
| 05–25/02 | MH chạy benchmark, lưu cấu hình, dự đoán, chi phí và phân tích khoảng 200 lỗi. CN viết §3–5 song song với gán, §6 khi có kết quả. |
| 04–25/03 | Bản thảo v1.0 ngày 04/03, thầy góp ý 05–18/03, hoàn thiện gói phát hành và nộp 25/03. |

## 5. Bộ lọc train · đã chốt 24/12, CN duyệt

**Mô tả đầy đủ nằm ở [docs/BO_LOC_TRAIN.md](docs/BO_LOC_TRAIN.md)**, gồm mô hình, prompt, ngưỡng, cách kiểm tra, cách rút câu, cổng quyết định và phương án dự phòng khi bộ lọc không đạt, khi thiếu khía cạnh hoặc thiếu GPU. Mục này chỉ giữ tóm tắt. Từ 24/12 bộ lọc chỉ còn một phiên bản, gồm một [mã nguồn](scripts/llm_screening.py) và một [notebook](notebooks/ViTravel_Train_Filter.ipynb) sinh từ mã đó, chạy trên L4. [Script đối chiếu FILTER và rút câu](scripts/draw_train.py) đã dựng 24/12, mới chạy thử trên điểm và nhãn giả.

Mẫu 900 câu ngày 19/12 cho tỷ lệ có khía cạnh ước tính 24–45% tùy nơi, nên đã bỏ chỉ tiêu 64–83% trong train. Kho thực dùng là **58.375 câu từ 161 video**, giữ riêng 960 câu, còn **57.415 ứng viên**.

1. So Qwen3-32B đã đo với gemma-4-31B-it và Qwen-SEA-LION-v5-27B trên 284 câu pilot, theo nhãn có hay không do CN đọc lại theo v1.4. Cả ba nạp NF4 trong cùng một môi trường. Đến 28/12 chưa xong thì chọn trong các cấu hình đã chấm.
2. Điểm là trung bình logit của lượt chỉ đọc bình luận và lượt có tiêu đề, mô tả. Ngưỡng cho phép bỏ sót 15%, riêng Cần Thơ 10%.
3. Khóa cấu hình vào nhật ký QC rồi quét kho, tối đa 400 câu mỗi video trước, phần còn lại sau.
4. Từ 25/12 đến hết 30/12, ba cặp khác miền gán mù 580 câu FILTER (B1+N2 194 câu, B2+T1 193, N1+T2 193), mỗi câu hai người. Recall gộp từ 0,85 thì đạt, từ 0,75 đến 0,85 thì hạ ngưỡng, dưới 0,75 thì chuyển phương án dự phòng.
5. Mỗi nơi rút 1.400 câu điểm cao, 175 câu ở giữa và 175 câu dưới ngưỡng, tối đa 150 câu một video và 20% GOLD một kênh. Chia năm lô tuần, người gán không thấy điểm hay tầng.
6. Sau lô 1, khoảng 08/01, so tỷ lệ có khía cạnh từng tầng với dự kiến rồi quyết định thêm câu hay thêm video.

**24/12 · Kiểm tra lỗi Colab phần B.** Phiếu đọc lại cục bộ có đủ 284 ID pilot, cả 284 ô `label` còn trống. Đã cập nhật thông báo để phân biệt ô trống, giá trị sai và ID thiếu, cùng cách chạy tiếp từ các gói pilot đã lưu. [Mã kiểm tra phiếu](scripts/llm_screening.py) · [Hướng dẫn chạy, mục 6](docs/BO_LOC_TRAIN.md#6-các-bước-chạy).

**24/12 · Kết quả pilot theo v1.4.** CN đã điền đủ 284 câu, 31 câu đổi nhãn so với v1.3. gemma-4-31B-it với prompt v2 dẫn đầu, AUC 0,954, precision 0,869, recall 0,861, còn Qwen3-32B v2 có AUC 0,913. Qwen-SEA-LION-v5-27B v2 có AUC 0,962, hơn Gemma dưới 0,01, nên theo quy tắc đã chốt chọn Gemma vì precision cao hơn (0,869 so với 0,853). Dự báo GOLD còn thiếu ở Cần Thơ (khoảng 1.620) và Phú Quốc (khoảng 1.870). Đã chấm đủ ba mô hình và **khóa cấu hình Gemma v2 ngày 24/12**. Đã quét đủ 58.375 câu. Rút thử cho thấy bốn nơi thiếu câu so với mục tiêu 1.750, nhiều nhất là Phú Quốc (khoảng 1.390). Xem S11. [Nhật ký S10](meta/qc_log.md).

**30/12 · Nhãn FILTER đã đủ.** Sáu người gán xong 580 câu, κ trước phân xử là 0,870 (B1+N2), 0,794 (B2+T1) và 0,607 (N1+T2), lệch 53 câu. CN đã phân xử xong. **Recall gộp 0,870, bộ lọc đạt** (khoảng 95% 0,818–0,918), precision 0,60. Đà Lạt chỉ 0,44 trên 16 câu dương, vì bộ lọc hay bỏ sót lời khen ngắn như “Đà Lạt đẹp quá”. [Nhật ký S12, S13](meta/qc_log.md).

**30/12 · Đã rút câu train và chia lô 1.** 9.545 câu trên mục tiêu 10.500, năm lô khoảng 1.910 câu. [Lô 1](meta/split/train_batch_1.csv) có 1.911 câu, gán kép 191, mỗi người khoảng 350 lượt, gán tay hoàn toàn. Chưa import lên Label Studio. **Dự báo mới khoảng 9.410 khía cạnh (8.570–10.230), dưới mục tiêu 12.000**, chỉ Sa Pa có khả năng đạt 2.000. Thêm câu gần như không giúp ở bốn nơi, muốn bù phải thêm video, quyết định khoảng 08/01. Tuần 01–21/01 mỗi người có khoảng 810 lượt mỗi tuần gồm test và train, dev dời sang sau 21/01. Mốc 04/02 và các mốc sau giữ nguyên. [Nhật ký S14, S15](meta/qc_log.md).

**30/12 · Thay video nhiễu trước khi gán.** Đã thay bốn video test, một video dev, bỏ hai video train, che thêm thông tin riêng và tạo lại các tệp gán. Số câu test và dev không đổi, 2.400/3.000 câu test giữ nguyên. Train Cần Thơ chỉ còn 1.393/1.750 câu. Các số ở đoạn trên đã tính theo bản mới. Test không thay nữa. [Nhật ký S16](meta/qc_log.md).

**30/12 · Chuẩn bị bù khía cạnh.** Đã đọc thử 64 video dự phòng, 20 câu mỗi video, và chọn sẵn 29 video cho Hạ Long, Nha Trang, Đà Lạt, Phú Quốc. Nếu thêm cả 29, ước lượng tổng lên khoảng 11.130 khía cạnh, tốn khoảng 10 giờ mỗi người. Cần Thơ không còn video dự phòng tốt nên ghi số thật. Chưa thêm video nào, quyết định khoảng 08/01 theo số thật của lô 1. [Nhật ký S17](meta/qc_log.md).

**Dự báo khía cạnh GOLD cũ, đã được S14 thay ngày 30/12,** tính ngày 24/12 bằng [script](scripts/forecast_aspects.py), với điểm gemma-4-31B-it và nhãn v1.4 của CN trên pilot ([S10](meta/qc_log.md)). Trung vị là Cần Thơ 1.620, Phú Quốc 1.870, Nha Trang 2.110, Sa Pa 2.200, Đà Lạt 2.210, Hạ Long 2.380, khoảng 90% rộng chừng ±400. Đây là ước lượng mô phỏng và thay dự báo S9 (Cần Thơ 1.910, Phú Quốc 2.360), vốn chưa trừ câu bị cách ly và câu chọn nhầm. Các mức bù dưới đây tính theo Qwen3-32B, chưa tính lại theo Gemma. Nếu thiếu, thêm 500 câu ở Sa Pa, thêm video POOL và 500 câu ở Phú Quốc, Nha Trang và Đà Lạt, dự kiến đưa bốn nơi này lên khoảng 2.100–2.490. Riêng Cần Thơ, kể cả thêm 37 video POOL cũng chỉ khoảng 1.840–2.000, nên phải thu thập video mới hoặc ghi đúng số thiếu.

**Stage 2.** [Notebook](notebooks/ViTravel_Stage2_Pilot.ipynb) kiểm tra số lượng, mã và cực tính trên 145 câu giao KEY, dùng cho phần LLM gán trước. Đã có đầu vào, chưa có kết quả Stage 2, FILTER hay FULL trong repo. Gói cũ và Stage 2 còn dùng mã `SERVICE`, cần quy đổi category khi đối chiếu v1.4.

## 6. Gán nhãn và kiểm tra GOLD

- **v1.4** đã duyệt C1–C4 ngày 22/12, dự kiến khóa 24/12 cho test, dev, train. Khi sổ tay khác bản đầy đủ, theo bản đầy đủ. Pilot và sát hạch đầu giữ v1.3.
- 3 target, 18 mã, 13 nhóm, 5 cực tính. Gắn khía cạnh tường minh hoặc ẩn, ý kiến, bằng chứng và liên kết. Chỉ dùng tiêu đề, mô tả để giải nghĩa. Đổi mã `SERVICE` thành `SERVICE_QUALITY`, giữ target `SERVICE`. Cho phép `VIDEO_OPINION` kèm thông tin du lịch neutral.
- Test/dev dùng `HUMAN`. Train có gợi ý đã sửa dùng `LLM_CORRECTED`, chọn theo điểm ghi `selection_strategy=STRATIFIED`. Lưu `annotation_seconds`, phiên ≤ 2 giờ. Chèn 5% KEY mỗi lô để theo dõi, họp hằng tuần.
- Mỗi nơi ≥ 2.000 khía cạnh kể cả `VIDEO_QUALITY`, báo thêm tổng sau khi loại mã này. ≥ 10 kênh, mỗi kênh ≤ 20%, ≤ 150 câu/video, ≥ 3 năm và đủ 4 mùa. Mục tiêu toàn GOLD ≥ 300 câu có dấu hiệu phương ngữ mỗi miền. Chỉ lấy dư ở train, ghi số thật nếu thiếu.
- [Kiểm tra GOLD](scripts/validate_absa.py) với `--labels`, `--meta`, `--videos`, `--stats --check-sampling`. Khi tính [IAA](scripts/iaa.py) pilot, dùng sáu export người gán và `--exclude C036362`. Chỉ thêm KEY khi sát hạch với `--only pilot/key/sat_hach_ids.txt`. Dùng `--videos meta/videos.jsonl` và `--out` riêng mỗi lần chạy IAA.

## 7. Paper 1 và benchmark

Theo [dàn ý](docs/paper/Dan_y_paper1.md) khi viết [bản thảo v0.1](docs/paper/Paper1_draft_v0.1_LRE.docx). Bản thảo còn chỗ trống, tham chiếu v1.3 và mức gán kép 10–15% cần sửa cho giai đoạn chính.

| Mục | Bằng chứng và việc cần bổ sung |
|---|---|
| §3 | Phễu làm sạch, QC, split S9, cách ly, quy tắc lọc, trọng số và tỷ lệ có khía cạnh ở test tự nhiên so với train đã lọc. |
| §4–5 | IAA pilot và test trước phân xử, hạn chế KEY, hiệu năng người, trung vị và IQR thời gian. Thống kê GOLD, phương ngữ, độ phân kỳ Jensen–Shannon và từ ngoài từ vựng. |
| §6 | Nhận diện mã và target, trích khía cạnh, cực tính, đoạn ý kiến và bằng chứng, bộ đầy đủ. Báo Macro-F1, F1 span chính xác và chồng lấn, F1 bộ chính xác. |
| §7 và phụ lục | Giới hạn, đạo đức, datasheet, data statement, prompt, chi phí, bảng kết quả. Giữ DOI Zenodo hạn chế trước nộp. Công khai khi bài được nhận và có ý kiến pháp chế (P2). Phát hành ID, nhãn, hash, mã tải lại và mã nguồn, giữ kín văn bản. |

Benchmark theo §16.8 v1.4 gồm baseline đơn giản, encoder Việt và đa ngữ, mô hình sinh, ≥ 1 LLM đóng và 2 mở. Chọn siêu tham số trên dev, **5 seed cho mỗi thiết lập tinh chỉnh**, trung bình ± độ lệch chuẩn, bootstrap 95%, paired bootstrap và hiệu chỉnh Holm. So sánh có/không ngữ cảnh, ma trận 6×6, bỏ một miền, phương ngữ, tập chẩn đoán và nhiễm dữ liệu theo năm đăng.

## 8. Phối hợp

### Vai trò

- **CN** (chủ nhiệm) chốt mẫu, duyệt nhãn, viết bài, tạm lo bộ lọc và xác nhận GPU trước 05/02 (P6). **MH** phụ trách mô hình, cần chốt người và chạy thử benchmark trên dữ liệu giả (P5).
- **B1/B2** Nguyễn Thành Đức, Định · **T1/T2** Thái Dương, Ngọc Bích · **N1/N2** Hùng Võ, Nghiệp. Cặp test khác miền, đổi mỗi tuần trong ba tuần. Bất đồng qua thảo luận, người thứ ba miền còn lại, cuối cùng CN quyết.
- **HP** ngoài nhóm, qua sát hạch, không gán hay phân xử test chính. **NT** nghiệm thu độc lập, không sửa dữ liệu. Chưa có tên HP và NT trong biên bản.
- **Thầy (P3)** cần xác nhận lịch góp ý ngắn quanh 24/12 về lấy mẫu, KEY, phân xử và lịch duyệt bản thảo tháng 3.

### Quy tắc làm việc

Báo trước 21h mỗi ngày theo bốn dòng Xong (số đếm), Đang làm, Vướng, Ngày mai. CN kiểm việc người gán, NT kiểm việc CN và MH. Chỉ qua cổng khi đạt hoặc NT ghi ngoại lệ. Ghi bằng chứng, người xử lý và hạn sửa vào biên bản. Chỉ CN chạy thu thập, sửa metadata và bảng sàng lọc. Giữ `.env`, `raw/`, `private/`, `clean/`, task và văn bản bình luận ngoài Git. Khi đổi mốc, đồng bộ timeline.
