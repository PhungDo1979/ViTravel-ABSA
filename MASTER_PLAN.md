# ViTravel-ABSA · Kế hoạch và kết quả Paper 1

**23/12/2026 · Chờ nghiệm thu pilot.** Đã khóa ID đánh giá. Chưa có nhãn GOLD hoàn chỉnh hay kết quả benchmark. Mục tiêu nộp *Language Resources and Evaluation* ngày **25/03/2027**, hạn cuối 31/03.

**Điều phối tại đây.** Cập nhật từng dòng kèm ngày và bằng chứng, giữ lịch sử trong Git. Khi có mâu thuẫn, theo v1.4 về quy tắc gán, theo đầu ra đã kiểm tra về số liệu, theo biên bản về nghiệm thu. [Báo cáo 23/12](BaoCaoTienDo/BaoCaoTienDo_ViTravel-ABSA_23-12-2026.docx) dừng ở 21/12. Slide, đề xuất RC và [timeline](https://github.com/tri21723/master-plan-vitravel) chỉ để tham khảo.

## 1. Việc cần làm ngay

| Hạn | Phụ trách | Đầu ra cần có |
|---|---|---|
| 23–24/12 | CN + nhóm gán | Phát [v1.4](docs/huong_dan_gan_nhan/ABSA_Du_Lich_Annotation_Guidelines_version1.4_DoThiMinhPhung.md) và [sổ tay](docs/huong_dan_gan_nhan/v1.4_RC/So_tay.pdf), ôn phát hiện và khoanh khía cạnh với T1, B2. B2 đồng bộ [C008620](pilot/iaa/sua_loi.md) trên Label Studio trước khi xuất lại. Khóa v1.4 và áp [giao diện mới](label_config.xml) vào dự án test. |
| 24/12 | CN + T1 | **T1 chưa đủ điều kiện gán test.** Ôn và thi lại trên 100 câu khác có đáp án (§13.5). Nếu chưa đạt trước 25/12, sửa [lịch](meta/split/test_assignment.csv) gồm 462 lượt gán/tuần và rà 463 lượt phân xử tuần đầu của T1. [Script](scripts/assign_test.py) cố định sáu người. |
| 24/12 | CN + NT | Chốt người nghiệm thu (NT) và người đo hiệu năng (HP). Rà nhãn hiếm, KEY, lịch, ghi kết luận G1–G4 và cổng pilot vào [biên bản](meta/nghiem_thu.md). Chỉ giao test cho người đạt sát hạch. |
| Trước 01/01 | CN, MH hỗ trợ | Song song với test, kiểm tra bộ lọc trên 580 câu độc lập (mục 5). Ghi kết quả vào nhật ký QC, tính lại dự báo Cần Thơ và Phú Quốc. |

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
| 25/12/2026–14/01/2027 | Gán kép 3.953 câu test và chẩn đoán. Theo dõi riêng 207 lượt chèn KEY trong lịch hiện tại. Tính IAA trước phân xử, khóa **nhãn test** ngày 14/01. |
| 01/01–04/02 | Gán train/dev theo tuần. Gán tay từ đầu một mẫu train để đo lệch do gợi ý. Tuần 5–6, HP đã qua sát hạch gán độc lập 600 câu, so với test đã phân xử. |
| Khoảng 22/01 | CN đếm khía cạnh đã phân xử theo từng nơi. Nếu dự kiến dưới 2.000, tăng số câu train theo §2.4.2. Bổ sung video POOL cần quyết định riêng và kiểm tra trùng lại. |
| 04/02 | CN khóa GOLD kèm hash sau kiểm tra 100% bản ghi, xử lý lỗi và ghi rõ mọi thiếu hụt lấy mẫu. |
| 05–25/02 | MH chạy benchmark, lưu cấu hình, dự đoán, chi phí và phân tích khoảng 200 lỗi. CN viết §3–5 song song với gán, §6 khi có kết quả. |
| 04–25/03 | Bản thảo v1.0 ngày 04/03, thầy góp ý 05–18/03, hoàn thiện gói phát hành và nộp 25/03. |

## 5. Bộ lọc train · chưa chốt mô hình hoặc ngưỡng

Mẫu 900 câu ngày 19/12 cho tỷ lệ có khía cạnh ước tính 24–45% tùy nơi. Đã bỏ chỉ tiêu 64–83% trong train.

**Kho thực dùng** theo [script chuẩn bị](scripts/prepare_llm_screening.py) và gói riêng `clean/llm_screening/vitravel_input.json.gz` là **58.375 câu từ 161 video**. Đã cách ly V1133, V203 do nguy cơ trùng với test, loại thêm C069248, pilot, mẫu đo cũ và ID đánh giá. Giữ riêng 960 câu (FILTER 580, IAA 120, CALIBRATE 60, DIAGNOSTIC 200), còn **57.415 ứng viên** trước trần video. Dự báo S9 ở recall 0,85 là 1.910 khía cạnh Cần Thơ và 2.360 Phú Quốc **trước cách ly**, cần tính lại.

**Đo nội bộ** trên 284 câu pilot (105 có khía cạnh, 179 không, bỏ 15 hòa). Cần Thơ chỉ có 13 câu dương. J = recall + specificity − 1.

| Phương án | Precision | Recall | J | Recall Cần Thơ |
|---|---:|---:|---:|---:|
| Từ khóa ≥ 2 điểm ([bảng 3.8](BaoCaoTienDo/BaoCaoTienDo_ViTravel-ABSA_23-12-2026.docx)) | 0,63 | 0,78 | 0,51 | — |
| [Qwen3-32B v1](pilot.zip) · 0,50 | 0,711 | 0,610 | 0,464 | 5/13 |
| [Qwen3-32B v2](pilot_v2.zip) · `binary_text` 0,05 | 0,702 | 0,810 | 0,608 | 11/13 |
| Cùng v2 · `binary_text` 0,01 | 0,637 | 0,886 | 0,590 | 12/13 |
| [Claude](meta/qc_log.md) · đo 19/12 | 0,90 | 0,85 | 0,79 | — |

1. Chọn cấu hình trên pilot, lưu model, revision, prompt và ngưỡng. [V2](notebooks/ViTravel_Pilot_v2.ipynb) chỉ phát hiện có khía cạnh. [Stage 2](notebooks/ViTravel_Stage2_Pilot.ipynb) kiểm tra số lượng, mã và cực tính trên 145 câu giao KEY. Đã có đầu vào, chưa thấy kết quả Stage 2, FILTER hay FULL trong repo. Gói cũ và Stage 2 còn dùng mã `SERVICE`, cần quy đổi category khi đối chiếu v1.4.
2. Gán mù `clean/llm_screening/tasks_filter_580.json` (180 Cần Thơ, 80 mỗi nơi khác). Khóa cấu hình trước khi mở nhãn. Báo precision, recall, J, TP/FP/FN/TN theo nơi. Mục tiêu recall ≥ 0,85, Cần Thơ khoảng 0,90. Nếu chỉnh theo FILTER, cần mẫu mới để xác nhận.
3. Khi chọn được bộ lọc, kiểm tra chế độ [FULL](docs/LLM_SCREENING_COLAB.md) dùng đúng cấu hình đã đo. Notebook FULL hiện có không tự áp prompt v2. Lưu điểm, tầng, seed, xác suất chọn. Ưu tiên mã hiếm, câu chê, nhiều khía cạnh và phương ngữ. Dự kiến dành khoảng 15% cho nhóm dự đoán không có khía cạnh. Kiểm soát tỷ lệ câu chỉ nói về video.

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
