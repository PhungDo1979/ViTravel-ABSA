# Kế hoạch ViTravel-ABSA · cập nhật 06/12/2026

> **Đã thay bằng [MASTER_PLAN.md](MASTER_PLAN.md) từ 16/12/2026.** File này chỉ để tra cứu, không cập nhật.

**Mục tiêu 1** là hoàn thành bộ dữ liệu GOLD, benchmark và Paper 1 cho *Language Resources and Evaluation*. Ngày nộp dự kiến **25/03/2027**, hạn cứng **31/03/2027**. [Bảng tiến độ và phân công](docs/K%E1%BA%BF%20ho%E1%BA%A1ch%204%20th%C3%A1ng.xlsx)

[Kế hoạch đến 10/12](KE_HOACH_DEN_10-12.md) tiếp tục điều phối công việc hằng ngày, phân công S1–S7 và nghiệm thu G1–G4. Kết quả dưới đây bổ sung bằng chứng cho O1–O6. Từ 11/12, chạy song song ba luồng **gán nhãn GOLD**, **chuẩn bị benchmark và viết bài**, **mở rộng POOL có mục tiêu**.

## 1. Kiểm tra dữ liệu trước ngày 10/12

### GOLD và POOL theo điểm đến

Đã chạy `python3 scripts/vitravel_collect.py report` trên dữ liệu hiện hành và chạy lại trên bản sao sau khi sửa lọc quảng cáo. Cả hai lượt đều đạt **30–40 video GOLD, ≥10 kênh, ≤20% bình luận từ kênh lớn nhất sau khi tính tối đa 150 bình luận/video, ≥3 năm, 4 mùa và 6 loại video** ở cả sáu điểm đến. POOL sạch của mỗi điểm đến đều trên 10.000. Phú Quốc có biên **244 bình luận** trên ngưỡng GOLD 2.500.

| Điểm đến | Video GOLD | Kênh GOLD | Kênh lớn nhất | GOLD sạch sau cap, hiện hành → thử | POOL sạch sau sửa thử |
|---|---:|---:|---:|---:|---:|
| Hạ Long | 36 | 28 | 8% | 3.747 → 3.744 | 30.172 |
| Sa Pa | 34 | 26 | 11% | 4.115 → 4.115 | 25.879 |
| Nha Trang | 34 | 28 | 10% | 4.306 → 4.306 | 14.099 |
| Đà Lạt | 31 | 25 | 9% | 3.882 → 3.882 | 22.774 |
| Phú Quốc | 36 | 26 | 10% | 2.744 → 2.744 | 19.396 |
| Cần Thơ | 32 | 26 | 9% | 3.484 → 3.484 | 11.904 |

Kiểm tra sau gán nhãn còn phải đo **≥2.000 khía cạnh mỗi điểm đến**, độ phủ dấu hiệu phương ngữ, giới hạn theo kênh/video và nhóm video trong từng split. Dùng kết quả S6 của Phú Quốc và `ceil(2.000/(r×m))` sau pilot, với `r` là tỷ lệ bình luận có khía cạnh và `m` là số khía cạnh trung bình trên một bình luận có khía cạnh. Nếu dung lượng sau cap thiếu, ưu tiên video POOL đủ chuẩn đã được xem tay và đo lại. [Nhật ký QC](meta/qc_log.md)

### Quy mô khía cạnh và cách lấy mẫu, chốt 09/12

Lấy mẫu tự nhiên không đạt ≥2.000 khía cạnh/điểm đến. `r` lấy từ cột `aspect` của QC tập `kept` (100 mẫu/điểm đến, KTC khoảng ±8 điểm, người chấm chưa qua đào tạo gán nhãn); pilot sẽ đo lại `r` và `m`.

| Điểm đến | GOLD sạch sau cap | Kho GOLD chưa cap | r (QC) | Bình luận có khía cạnh trong kho | m cần nếu gán hết GOLD sau cap |
|---|---:|---:|---:|---:|---:|
| Hạ Long | 3.761 | 10.970 | 20% | ~2.200 | 2,7 |
| Sa Pa | 3.517 | 10.981 | 29% | ~3.200 | 2,0 |
| Nha Trang | 4.181 | 11.661 | 14% | ~1.600 | 3,4 |
| Đà Lạt | 3.766 | 10.933 | 13% | ~1.400 | 4,1 |
| Phú Quốc | 2.577 | **3.641** | 20% | **~730** | 3,9 |
| Cần Thơ | 3.184 | 19.367 | 20% | ~3.900 | 3,1 |

`m` thường khoảng 1,3–2. CN đã chốt:

1. **Dev và test lấy mẫu tự nhiên**, phân tầng theo video, trần 150/video. Đúng với bản thảo §3: *"Development and test comments are sampled from the natural distribution; only the training split is filtered to reduce uninformative comments."*
2. **Train làm giàu khía cạnh.** MH làm bộ lọc "có khía cạnh" (LLM hoặc bộ phân loại) trong tuần 1–2, đo độ chính xác/độ phủ trên pilot 300 đã gán. Train chọn từ kho chưa cap của các video thuộc split train, lấy dư câu được đoán có khía cạnh nhưng giữ một phần câu không có để học lớp âm; trần 150/video áp cho câu được chọn. Lưu điểm của bộ lọc, tỷ lệ chọn từng tầng và trọng số lấy mẫu để báo trong §3.4 và `--check-sampling`.
3. **Phú Quốc thêm video POOL lên GOLD** trước khi rút test (25/12). Kho hiện chỉ ~730 câu có khía cạnh. POOL Phú Quốc có 28 video ≥100 bình luận, 85 video thuộc kênh chưa có trong GOLD; 10 video nhiều bình luận nhất cho thêm ~12.600 bình luận vào kho (tối đa 1.500 câu được chọn sau trần). Ước tính khoảng 10 video, chốt số sau khi có `r, m` từ pilot. Ưu tiên kênh chưa có trong GOLD và giữ kênh lớn nhất ≤20%. Phú Quốc sẽ vượt mức 40 video GOLD: ghi ngoại lệ vào `meta/qc_log.md`. Sau khi đổi tier: `finalize`, `clean`, `report`, `log`, ghi hash mới; pilot 300 không đổi.
4. Đà Lạt (r 13%) sát ngưỡng ngay cả khi làm giàu. Nếu pilot cho `r` hoặc `m` thấp hơn, áp cách 3 cho Đà Lạt.

### Lọc rác và tỷ lệ giữ nhầm

- Snapshot 03/12 có **202.328 thô → 196.975 giữ → 5.353 loại (2,65%)** khi tính cả GOLD và POOL. Riêng GOLD trong lượt này có **1.697/74.399 bị loại (2,28%)**. Nhóm `spam_ads` và `travel_ad_contact` có **580/202.328 (0,29%)** theo quy tắc. Trong các lý do khác có 2.514 dòng ngôn ngữ khác và 1.648 dòng lặp. Các tỷ lệ này mô tả quyết định của script. [Thống kê làm sạch](meta/cleaning_stats.csv)
- Đã chạy `qc` và `qc --score` trên bản sao. File chính và workbook kiểm tra tại chỗ đều có **0/1.200 dòng QC được chấm**, **0/1.104 dòng PII đã duyệt**, **0/426 video có quyết định B**. Kết quả của nhóm có thể đã có ở Sheet đang dùng. Import bản mới nhất trước khi chốt D2/G2.
- Để kiểm tra nhanh, Codex đọc 25 dòng đầu của tầng `kept` đã rút ngẫu nhiên tại từng điểm đến và chạy `qc --score` cho kết quả thử. Bảng chỉ tính lỗi giữ rõ ràng. Mỗi điểm còn 75 dòng `kept` và 100 dòng `removed` chưa chấm trong mẫu thử. Các cột khía cạnh và PII chưa được chấm cho phép đo này.

| Điểm đến | Giữ nhầm sơ bộ | KTC Wilson 95% |
|---|---:|---:|
| Hạ Long | 0/25 | 0–13,3% |
| Sa Pa | 1/25, ngôn ngữ ngoài phạm vi | 0,7–19,5% |
| Nha Trang | 1/25, mẫu quảng cáo tư vấn | 0,7–19,5% |
| Đà Lạt | 0/25 | 0–13,3% |
| Phú Quốc | 0/25 | 0–13,3% |
| Cần Thơ | 0/25 | 0–13,3% |

Vòng QC dùng quy tắc S2 với đủ `done`, `wrong`, `aspect` và `pii`. Chấm cả hai tập cho từng điểm đến, xử lý tỷ lệ sai ≥5% theo D2. Dùng lý do của ca giữ nhầm để tách quảng cáo, rác khác và ngôn ngữ ngoài phạm vi. Giữ lời chào, emoji, cảm thán và khen chung hợp lệ cho lớp không có khía cạnh. Câu ngắn vẫn có thể mang khía cạnh, chẳng hạn nhận xét về nước biển hoặc giá.

### Che thông tin và sửa quy tắc

- Đếm trực tiếp trên `comments_clean.jsonl` hiện hành. **7.667/196.975 (3,89%)** dòng có thay đổi do che, gồm **7.144** dòng mang `[USER]`. Có **582/196.975 (0,30%)** dòng mang `[PHONE]` hoặc `[EMAIL]`, trong đó 566 có `[PHONE]`, 34 có `[EMAIL]` và 18 có cả hai. Số **3.219** nêu trong ghi chú cần đối chiếu lại snapshot và mẫu số trước khi dùng.
- Đã xem 50 dòng rút ngẫu nhiên từ 582 dòng có dấu che liên hệ, seed `20261206`, gồm 15 GOLD và 35 POOL. Gặp cả liên hệ hợp lệ, quảng cáo bán phòng/tour hoặc tư vấn qua Zalo, và ca cần duyệt thêm. Trong mẫu này chưa thấy giá tiền bị che nhầm. Có một dòng cũ vẫn lộ hai số dạng `(+84)`, được regex hiện tại che khi chạy lại. Ca có dấu hiệu lộ số tài khoản cần đưa vào lượt duyệt tay. Mẫu này nhắm vào dòng đã có dấu che, nên cần QC `kept` để kiểm tra PII còn lọt.
- Đã bổ sung các dấu hiệu quảng cáo có căn cứ trong mẫu. Lượt `clean` thử trên cùng 202.328 bình luận giữ **196.919**, loại **5.409 (2,67%)**, thêm 56 dòng vào nhóm loại do quảng cáo theo quy tắc, gồm 7 GOLD và 49 POOL. Hàng đợi duyệt PII còn **1.094 dòng** trên bản sao. Bản che tay cũng đi qua quy tắc che tự động hiện tại khi xuất lại văn bản. Đã kiểm thử số dạng `(+84)`, giá `1.500.000.000 đồng` và lời giới thiệu dịch vụ hợp lệ. [Script làm sạch](scripts/vitravel_collect.py)

### Bàn giao cho đợt gán nhãn thử

**Trạng thái 09/12.** Đã nhập kết quả nhóm, QC đạt dưới 5% ở mọi điểm đến, hàng đợi `review_pii.csv` trống, S5 đã chốt, pilot 300 và `tasks_pilot.json` đã tạo. Hash snapshot ghi trong `meta/qc_log.md`. `qc --score` nay đếm cả dòng chưa chấm ở dòng ALL; 9 dòng `removed` bị sót trước đó đã được CN chấm ngày 09/12, cả 9 loại đúng, `removed` ALL sai 12/552 = 2,2%. G3 còn bản sao lưu 3.

**Label Studio (P4), 09/12.** Đã chạy thử đầu-cuối trên Label Studio 1.23.0: tạo dự án từ `label_config.xml`, import, gán thử, export, `absa_labelstudio.py export`, `validate_absa.py` ĐẠT. Phát hiện và sửa lỗi span chạm emoji cuối câu bị lệch chỉ số UTF-16 (có test). Mỗi người gán một dự án riêng 300 task để κ đo độc lập; tạo bằng `scripts/labelstudio_pilot_projects.py`. Partner dựng trên VM theo [hướng dẫn deploy](docs/DEPLOY_LABEL_STUDIO.md). Đặt trên VM đám mây là đổi R8: CN ghi quyết định này và sửa câu về nơi đặt Label Studio trong hồ sơ P2 trước khi nộp.

Việc G4 còn mở: partner dựng VM, chạy script, gửi link mời; 9 người đăng ký và nhắn "đăng nhập OK"; CN nộp P2, gửi P3 (bản nháp đã cập nhật số liệu 09/12 trong `docs/ban_nhap_02-12.md`); MH chạy P5; CN xác nhận P6. Việc nào chưa xong đến buổi họp 10/12 thì ghi người làm và hạn mới tại đây, không chặn đào tạo 11/12. `meta/nghiem_thu.md` do NT điền.

1. CN tải workbook/Sheet mới nhất về, nhập bằng `scripts/kiem_tra_xlsx.py import`, chạy `qc --score` và `recheck --score`, rồi lưu kết quả của snapshot đang giao nhóm. Áp kết quả S5/S6 theo runbook. Duyệt hoàn tất `review_pii.csv` và kiểm tra các ca lộ PII phát hiện khi chấm QC.
2. Chạy `clean` hoặc `apply-review` sau khi nhập bản che tay, rồi `report`. Lưu mẫu và kết quả QC cũ trước khi rút lại bằng `qc --force` cho bản đã sửa. Chấm lại trên dữ liệu sẽ nghiệm thu, chạy `log`, lưu phiên bản quy tắc và xác nhận GOLD trước khi khóa. Kết quả thử trong tài liệu này vẫn dùng bản sao.
3. Rút bằng `python3 scripts/vitravel_collect.py pilot --n 300 --max-per-channel 10`. Trên bản sao đã xác nhận **300 dòng GOLD, 50/điểm đến**, đủ 36 tầng điểm đến × loại video, tối đa **9/video, 10/kênh tại mỗi điểm đến**. Seed 42 cho **41/300 (13,7%)** dòng có tối đa ba token chữ/số, so với **9.940/72.702 (13,7%)** ở nguồn GOLD trước sửa. Tạm giữ cách lấy mẫu hiện hành theo độ dài. Nếu một tầng có quá nhiều câu ngắn vô khía cạnh, CN có thể chốt trần riêng cho pilot và ghi tỷ lệ trước/sau. Dùng mẫu tự nhiên hoặc trọng số lấy mẫu để tính quy mô từ `r×m` nếu thay đổi cách rút.
4. Import pilot vào Label Studio sau nghiệm thu. CN chốt P1–P6 theo runbook, thử import/export và lưu snapshot văn bản, bộ quy tắc che, cấu hình và seed trước khi nhóm bắt đầu gán span.

## 2. Lịch tổng Mục tiêu 1

| Thời gian | Dữ liệu và gán nhãn | Benchmark | Paper 1 và phát hành |
|---|---|---|---|
| Đến **10/12** | CN và nhóm hoàn thành O1–O8, P1–P6, G1–G4. Khóa dữ liệu đầu vào pilot. | MH thử tách split theo video, chỉ số, bootstrap và baseline trên dữ liệu giả. | CN chốt người, lịch góp ý, hồ sơ đạo đức và tài nguyên. |
| **11–24/12**, tuần 1–2 | Sáu người cùng gán pilot 300. Sát hạch κ và F1 span ≥0,70 theo lịch; đo IAA và `r,m` theo điểm đến. Nếu κ pilot <0,60, sửa hướng dẫn và chạy pilot lại, dự trù lùi khoảng hai tuần. CN đưa khoảng 10 video POOL Phú Quốc lên GOLD trước **24/12**. | Chạy thử toàn quy trình trên pilot. Làm bộ lọc "có khía cạnh" cho train và đo trên pilot. | Cập nhật Related Work và §3. Đưa funnel lớp dữ liệu và kết quả QC đã chốt vào §3.3. |
| **25–31/12**, tuần 3 | Khóa hướng dẫn v1.4 sau hiệu chỉnh. Ba người phân xử độc lập 50 ca rồi thống nhất quy tắc. Chốt split theo video, mục tiêu 70/10/20. Rút test/dev tự nhiên, train làm giàu theo bộ lọc. | Chốt nhiệm vụ, baseline, cấu hình và protocol giữ test. Seed: 5 cho bảng chính trong miền, 3 cho phần còn lại. | Viết §4.1–4.3, datasheet và data statement. |
| **25/12–14/01**, tuần 3–5 | Gán tay kép ~3.000 test, khoảng 500/điểm đến. Phân xử trong 1–2 ngày và khóa test cuối tuần 5. | Chạy thử trên phần đã khóa. Dùng dev để chọn mô hình và siêu tham số. | Cập nhật thiết kế lấy mẫu theo quy mô đã chốt sau pilot. |
| **01/01–04/02**, tuần 4–8 | Gán train/dev ~12.000: LLM gán trước một phần train, người sửa toàn bộ (`LLM_CORRECTED`); dev gán tay từ đầu; gán kép 10% train/dev và đối chứng bằng mẫu train gán từ đầu. Người thứ sáu gán độc lập 600 test trong tuần 5–6. Đến **04/02** chạy validator với `--stats --check-sampling`, lưu IAA, thống kê phương ngữ và khóa toàn bộ GOLD. | Chạy xu hướng với khoảng 50% train ở tuần 6. Kiểm tra không dùng trùng video giữa train/dev/test và giữa miền nguồn/miền đích. | Viết §4.4–5 bằng số IAA, hiệu năng người, thời gian, nguồn nhãn và thống kê cuối. |
| **05–25/02**, tuần 9–11 | Bảo toàn snapshot GOLD đã gán và chuẩn bị gói tái tạo. | Chạy baseline đơn giản, encoder Việt/đa ngữ, seq2seq và LLM. Đánh giá trong miền, ma trận 6×6, bỏ một miền, phương ngữ và có/không ngữ cảnh. Báo kết quả theo seed, bootstrap 95%, kiểm định cặp có hiệu chỉnh và khoảng 200 lỗi. | Điền §6 và bảng phụ lục. |
| **19/02–04/03**, tuần 11–12 | Chuẩn bị DOI, kiểm thử tải lại và đối chiếu hash trên mẫu. | Chạy thí nghiệm bổ sung đã chốt. | Hoàn thành bản thảo v1.0, thảo luận, giới hạn, đạo đức, công bố sử dụng LLM và phụ lục. |
| **05–18/03**, tuần 13–14 | Hoàn thiện gói Paper 1 lưu hạn chế truy cập, giữ trước DOI. | Bàn giao cấu hình, mã, phiên bản mô hình, prompt và bảng chạy. | Thầy góp ý. Đối chiếu số liệu, nội dung đạo đức, đơn vị Faculty of Information Science and Engineering và mục Data/Code availability. |
| **19–31/03**, tuần 15–16 | Sẵn sàng chia sẻ link kín nếu tạp chí yêu cầu. | Phục hồi kết quả từ artifact khi cần rà soát. | Sửa và nộp mục tiêu **25/03**, hạn cứng **31/03**. |
| Sau nộp | Giữ gói ở chế độ hạn chế. Sau khi bài được chấp nhận và có xác nhận đạo đức/pháp chế, mở DOI và công bố phiên bản Paper 1, gồm mã định danh, nhãn, split, hash, hướng dẫn và mã tái tạo. | Chuẩn bị chạy lại theo thư quyết định. | Theo dõi và xử lý phản biện theo hạn thực tế. Các tuần 16–35 trong Excel là dự kiến. |

**Quyết định đã chốt 09/12.** (1) Nguồn nhãn theo bản thảo: LLM gán trước một phần train, người gán sửa toàn bộ và ghi `label_source = LLM_CORRECTED`; dev và test gán tay từ đầu. (2) Seed: 5 cho bảng chính trong miền, 3 cho ma trận 6×6, bỏ một miền, phương ngữ, ngữ cảnh và ablation. (3) Gán kép 10% train/dev. (4) Lấy mẫu theo mục 1 "Quy mô khía cạnh". Còn phải sửa cho khớp:

- **Bảng Excel** `docs/Kế hoạch 4 tháng.xlsx`: dòng "Chốt nguồn nhãn train/dev và LLM gán trước…" đổi thành LLM chỉ cho train, dev gán tay; dòng "Chạy chính thức: 3 lần mỗi mô hình" đổi thành 5/3 seed; dòng "Khóa tỷ lệ gán kép…" ghi 10%; xóa các ghi chú "đồng bộ với CN".
- **Bản thảo** [Paper1 v0.1](docs/Paper1_draft_v0.1_LRE.docx): §4 "10–15% of training and development comments" → 10% (cả phần Quality control trong phụ lục); §6.1 "averaged over five random seeds" và mục cài đặt "run with three seeds" → 5 seed cho bảng chính, 3 seed cho các thiết lập còn lại; ESM_4 ghi rõ số seed theo bảng; §3.4 mô tả bộ lọc train, tỷ lệ chọn và trọng số.

## 3. POOL song song và bàn giao Mục tiêu 2–3

| Miền | Tổng thô hiện tại | GOLD thô | So với hướng dẫn 06/12 |
|---|---:|---:|---|
| Bắc | 83.355 | 26.017 | Tổng đã vượt 80.000 |
| Trung | 62.284 | 24.007 | Tổng trong dải 50.000–80.000 |
| Nam | 56.689 | 24.375 | Tổng trong dải, Phú Quốc có 23.187 thô |

Đếm từ trạng thái thu thành công của các video đang được chọn, tách theo tier. Dải **5.000–8.000 GOLD thô/miền** trong bản hướng dẫn mới thấp hơn số đã thu ở cả ba miền. Ghi chênh lệch này khi nghiệm thu, dùng ngưỡng GOLD sạch sau cap để đánh giá khả năng gán nhãn và giữ danh sách video hiện hành khi chưa có lý do lấy mẫu để đổi.

- **11/12–31/01**. Sau khi khóa snapshot GOLD, CN ưu tiên lấp thiếu hụt theo điểm đến, kênh hoặc loại video cho POOL, bắt đầu với Phú Quốc. Ba miền đã vượt minimum 50.000 tổng thô, nên khối lượng bổ sung phụ thuộc độ phủ cần cho các thí nghiệm sau. Sau mỗi đợt, ghi lượng thô/sạch theo miền và điểm đến, nguồn tuyển video, tỷ lệ loại và QC riêng cho phần auto.
- **Tích hợp trước khi quét POOL.** Bản ZIP có `channel-scan` và `autoscreen`, dùng `raw/V*.jsonl` cùng sơ đồ ID và cột CSV khác repo. Port hai lệnh vào script hiện hành hoặc thử chuyển đổi trên bản sao. Kiểm tra `autoscreen --dry-run`, giữ quyết định tay và mã video/kênh/bình luận đã cấp, kiểm tra định dạng raw và khóa GOLD trước khi chạy thật. `report` hiện hành kiểm ràng buộc theo điểm đến, bảng theo miền có thể tổng hợp từ `private/collected.json` và `meta/videos.jsonl`.
- **Mục tiêu 2.** Sau khi có GOLD và benchmark tái lập, dùng các split đã khóa cho thí nghiệm học đa nhiệm có ngữ cảnh, so sánh bình luận đơn lẻ, tiêu đề/mô tả và bản chép lời trên tập chẩn đoán. Chuẩn bị manifest bản chép lời theo video và ghi phiên bản, khả dụng và quyền sử dụng.
- **Mục tiêu 3.** Giữ POOL tách video với GOLD, snapshot theo miền và cố định test trước các lượt học chủ động. So sánh chọn mẫu, bán giám sát và thích ứng miền theo hiệu năng và thời gian gán nhãn. Lưu `label_source`, `annotation_round`, `selection_strategy` và `annotation_seconds`. Các tài liệu 06/12 chưa đặt lịch cho thí nghiệm Mục tiêu 2–3, ngoài mốc chuẩn bị POOL.

Nguồn cập nhật: [Hướng dẫn thu thập, mục 6](GUIDE_CRAWLING.md), [Bảng lịch](docs/K%E1%BA%BF%20ho%E1%BA%A1ch%204%20th%C3%A1ng.xlsx), [script bản 05/12 có `channel-scan`, `autoscreen`](docs/ViTravel_thu_thap_du_lieu_0512.zip). Thay đổi của bản thảo 06/12 ghi ở mục Nguồn của [lộ trình tổng](docs/TIMELINE_MASTER.html).

## 4. Số liệu cần đưa vào Paper 1

- **§3.3 Cleaning and privacy.** Dùng snapshot GOLD làm phạm vi chính, ghi mẫu số và ngày khóa. Nếu báo cáo cả GOLD + POOL để mô tả bước thu thập, ghi rõ phạm vi và tách khỏi số mẫu phát hành. Trình bày tổng thô, số loại theo lý do, tổng giữ, nhóm có `[USER]`, nhóm có `[PHONE]`/`[EMAIL]`, số cần duyệt và số che tay. Dùng cùng hàm che và phiên bản khi tái tạo để đối chiếu hash.
- **Hiệu quả lọc.** Báo trực tiếp tỷ lệ bị loại tự động và tỷ lệ giữ nhầm/loại nhầm của QC với tử số, mẫu số và KTC95% theo điểm đến. Nếu cần ước lượng tỷ lệ spam/quảng cáo trong thô, ghi nhãn spam cụ thể trong các tầng giữ và loại, rồi nhân tỷ lệ audit từng tầng với kích thước tầng. Lấy mẫu riêng trong nhóm lặp nếu muốn suy rộng sang toàn bộ dữ liệu thô vì `qc` hiện loại nhóm lặp khỏi tầng `removed`. Dùng số đã chấm chính thức và ghi phương pháp lấy mẫu.
- **§3.4, §4 và §5.** Báo bộ lọc "có khía cạnh" của train (độ chính xác/độ phủ trên pilot, tỷ lệ chọn mỗi tầng, trọng số), video POOL đưa lên GOLD ở Phú Quốc và lý do. Báo quy mô GOLD thực tế sau giới hạn, số khía cạnh mỗi điểm đến, tỷ lệ bình luận không có khía cạnh, IAA, hiệu năng người, thời gian gán nhãn và độ phủ phương ngữ. Ghi dữ liệu dùng cho Paper 1, gói DOI hạn chế lúc phản biện và phần POOL hoặc bản chép lời giữ cho Mục tiêu 2–3 theo bản thảo cập nhật.
