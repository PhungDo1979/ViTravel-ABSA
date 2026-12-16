# Master plan giai đoạn chuẩn bị: 02/12 → 10/12/2026

> **Đã thay bằng [MASTER_PLAN.md](MASTER_PLAN.md) từ 16/12/2026.** File này chỉ để tra cứu, không cập nhật.

Ứng với tuần −1 đến tuần 0 trong `docs/Kế hoạch 4 tháng.xlsx` (dòng 7–13). Hạn cứng: **10/12 (thứ Năm)**. Ngày 11/12, đợt đào tạo và gán nhãn thử (tuần 1) bắt đầu.

Cách đọc tệp này:

- **Mục 1**: ai giữ vị trí nào.
- **Mục 4**: việc của từng người theo ngày.
- **Mục 5**: cách làm từng việc, gọi là quy trình S1–S7.
- **Mục 6**: nếu không đạt thì làm gì.
- **Mục 8**: nghiệm thu: ai kiểm, kiểm bằng gì, khi nào, không đạt thì sao.
- **Mục 9**: quy tắc dùng repo GitHub và dữ liệu riêng tư.
- Lệnh của script giải thích chi tiết trong `GUIDE_CRAWLING.md`.

---

## 1. Phân công người

Điền tên vào cột **Tên** trước 03/12. **Sàng lọc video (vai A) do cả nhóm miền làm chung:** hai bạn cùng nhóm sàng lọc cả 2 điểm đến của miền mình. Cột "Điểm đến chính" chỉ dùng để chia việc S2, S3 (mỗi người chấm QC và che thông tin cho một điểm đến). Ở bước sàng lọc kép, mỗi người xem lại **một điểm đến của nhóm khác** (vai B), gọi là điểm đến **xem lại**.

| Mã | Tên | Nhóm | Điểm đến chính (S2, S3) | Điểm đến xem lại (người B) |
|---|---|---|---|---|
| CN | | Chủ nhiệm | — | — |
| B1 | Nguyễn Thành Đức | Bắc | Hạ Long (HALONG) | Nha Trang (NHATRANG) |
| B2 | Định | Bắc | Sa Pa (SAPA) | Đà Lạt (DALAT) |
| T1 | Thái Dương | Trung | Nha Trang (NHATRANG) | Phú Quốc (PHUQUOC) |
| T2 | Ngọc Bích | Trung | Đà Lạt (DALAT) | Cần Thơ (CANTHO) |
| N1 | Hùng Võ | Nam | Phú Quốc (PHUQUOC) | Sa Pa (SAPA) |
| N2 | Nghiệp | Nam | Cần Thơ (CANTHO) | Hạ Long (HALONG) |
| MH | | Mô hình | — | — |
| NT | | Nghiệm thu | — | — |

Ghi chú:

- Ghi nhận 07/12: thực tế mỗi miền do cả 2 bạn trong nhóm sàng lọc chung (Bắc: Đức và Định; Trung: Thái Dương và Ngọc Bích; Nam: Hùng Võ và Nghiệp), nên người A của một điểm đến là cả nhóm miền. Tính độc lập của sàng lọc kép không đổi, vì mọi người B thuộc miền khác.
- Xem lại theo vòng: Bắc xem phần của Trung, Trung xem phần của Nam, Nam xem phần của Bắc. Không ai xem lại điểm đến do chính nhóm mình sàng lọc.
- **Không ai xem lại điểm đến mà mình từng phụ sàng lọc.** 03/12: Hùng Võ đã phụ lọc Hạ Long nên N1 và N2 đổi điểm đến xem lại (N1 → Sa Pa, N2 → Hạ Long).
- Nếu nhóm nào chỉ có 1 người, người đó nhận cả 2 điểm đến chính và 2 điểm đến xem lại của nhóm.
- MH là người phụ trách code benchmark (việc P5). Nếu CN kiêm luôn thì ghi "CN".
- NT là người nghiệm thu, **không phải CN**: thầy hướng dẫn hoặc một thành viên không chạy script. NT chỉ đọc bằng chứng và ghi kết quả vào `meta/nghiem_thu.md`, không sửa dữ liệu. Mục 8 nói rõ cách làm.

### Quyền với dữ liệu

| Dữ liệu | CN | B1–N2 | MH |
|---|---|---|---|
| API key, `raw/`, `private/` | Giữ, chạy lệnh | **Không** được nhận | **Không** được nhận |
| Google Sheet QC, PII, recheck | Tạo, chia sẻ, tải về | Sửa phần điểm đến của mình | Không cần |
| `clean/pilot_300.jsonl`, Label Studio | Tạo | Gán nhãn từ 11/12 | Dùng để chạy thử pipeline |

### Liên lạc

- **Kênh chung:** nhóm chat của dự án. Điền tên kênh: ______
- **Báo cáo hằng ngày trước 21:00**, theo quy trình S7. Ai không có việc trong ngày thì không cần báo.
- **Bị vướng quá 2 giờ:** nhắn CN ngay, không chờ đến giờ báo cáo.
- **CN trả lời câu hỏi** trong ngày. Câu hỏi về quy tắc (ví dụ một bình luận có nên che không) thì CN trả lời trong kênh chung để cả nhóm áp dụng giống nhau.

---

## 2. Hiện trạng (cập nhật 03/12, 15:20)

| Hạng mục | Trạng thái |
|---|---|
| Script thu thập, làm sạch, QC, recheck, log, pilot | Xong (`scripts/vitravel_collect.py`, có kiểm thử offline). Đã push lên GitHub |
| Tìm video ứng viên | Xong: 5.424 video |
| Sàng lọc video (lượt A) | Xong: 2.129 video đã xem; 1.489 giữ (203 GOLD, 1.286 POOL) |
| `finalize` | ✅ 02/12 22:51: 1.489 video, không video nào bị xóa hay chuyển riêng tư. Ràng buộc GOLD đạt ở cả 6 điểm đến |
| Thu bình luận GOLD | ✅ 203/203 video, 74.399 bình luận thô. Tốn 1.042/10.000 đơn vị hạn mức |
| `clean` lần 1 (chỉ GOLD) | ✅ Giữ 72.735 (97,8%); loại 1.664; 444 dòng cần xem tay (PII) |
| Mốc D1 | ✅ **Đạt cả 6 điểm đến** (bảng dưới) |
| Thu bình luận POOL | ✅ 03/12: 1.286/1.286 video, không video nào tắt bình luận hay bị xóa. Tốn ~1.300 đơn vị |
| `clean` lần 2 (GOLD + POOL) | ✅ 202.328 thô → giữ 196.975; loại 5.353; 1.104 dòng PII cần xem tay. GOLD giảm 1–4 bình luận/điểm đến (lọc trùng tính cả POOL); POOL mỗi điểm đến 11.913–30.177 |
| `qc` | ✅ `clean/qc_sample.csv`: 1.200 dòng (200/điểm đến), chờ đưa lên Sheet |
| Sàng lọc kép (`recheck`) | ✅ Đã rút 426 video (20% tất cả) vào `meta/recheck.csv`; ⏳ chờ đưa lên Sheet |
| S6 | ✅ Đã in 20 bình luận đầu (bản đã che PII) của 7 ứng viên vào `clean/s6_phuquoc.md`; ⏳ gửi N1 |
| Sao lưu | ✅ 3 bản: sau `finalize`, sau khi thu GOLD, sau khi thu POOL (đã thử mở lại), tại `~/UIT_Thesis/vitravel_backups/`. **Cần chép thêm ra ổ ngoài hoặc Drive cá nhân** |
| Việc P1–P3 | Đã soạn nháp ở `docs/ban_nhap_02-12.md`, chưa gửi |
| Việc P4–P6 | Chưa bắt đầu |

**Kết quả D1: bình luận GOLD sạch**, mỗi video tính tối đa 150 bình luận:

| Điểm đến | Video GOLD | Bình luận GOLD sạch | So với mức 2.500 | Kênh GOLD | Kênh lớn nhất | Số năm | Số mùa |
|---|---:|---:|---|---:|---:|---:|---:|
| Hạ Long | 36 | 3.749 | ✅ | 28 | 8% | 8 | 4 |
| Sa Pa | 34 | 4.115 | ✅ | 26 | 11% | 9 | 4 |
| Nha Trang | 34 | 4.306 | ✅ | 28 | 10% | 7 | 4 |
| Đà Lạt | 31 | 3.886 | ✅ | 25 | 9% | 7 | 4 |
| Phú Quốc | 36 | **2.745** | ✅ biên chỉ 245 | 26 | 10% | 7 | 4 |
| Cần Thơ | 32 | 3.484 | ✅ | 26 | 9% | 10 | 4 |

Làm sạch giữ lại 97,8%, cao hơn nhiều so với mức 70% giả định trước đây. Phú Quốc đạt mức bình luận nhưng biên mỏng. Hướng dẫn v1.3 còn đặt mục tiêu **≥ 2.000 khía cạnh** mỗi điểm đến; nếu bình luận Phú Quốc nói nhiều về vlogger thì chỉ tiêu này có thể hụt. Vì vậy vẫn làm S6, nhưng không còn gấp: hạn dời sang 04/12.

**Ba quyết định CN cần chốt trước 03/12 12:00:**

1. **Phạm vi recheck (S4–S5):** chỉ video GOLD (khoảng 41 video, đề xuất), bỏ hẳn, hay 20% tất cả (khoảng 425 video). Plan hiện ghi phương án 20% tất cả.
2. **Phạm vi duyệt PII (S3):** chỉ GOLD bây giờ (444 dòng, đề xuất), hay cả POOL (ước tính khoảng 1.500 dòng).
3. **Thời điểm thu POOL:** ngay khi CN đồng ý (hạn mức hôm nay còn khoảng 8.950 đơn vị đến 15:00 ngày 03/12), hay sau 15:00 ngày 03/12.

---

## 3. Sản phẩm phải có ngày 10/12

### Luồng dữ liệu (dòng 7)

| # | Sản phẩm | Người chịu trách nhiệm | Tiêu chí đạt | Mức tối thiểu chấp nhận |
|---|---|---|---|---|
| O1 | `meta/videos.jsonl` | CN | 30–40 video GOLD mỗi điểm đến, ≥ 10 kênh, không kênh nào > 20%, ≥ 3 năm, đủ 4 mùa, đủ 6 loại video | Như tiêu chí, không giảm |
| O2 | `clean/comments_clean.jsonl` | CN | ≥ 2.500 bình luận GOLD sạch mỗi điểm đến; POOL ≥ 10.000 | GOLD ≥ 1.200, có ghi lý do trong `qc_log.md` |
| O3 | Kết quả `qc --score` | CN; B1–N2 chấm | Tỷ lệ sai < 5% ở mọi điểm đến, cả tập bị loại lẫn tập được giữ | Không chấp nhận ≥ 5% mà không ghi lý do |
| O4 | `review_pii.csv` đã duyệt | CN; B1–N2 che | Duyệt 100%, đã chạy `apply-review` | Không có mức thấp hơn |
| O5 | `meta/cleaning_stats.csv`, `meta/qc_log.md` | CN | `qc_log.md` do lệnh `log` tạo, không còn mục "Chưa có"; đã điền mục Ghi chú thủ công | Không có mức thấp hơn |
| O6 | `clean/pilot_300.jsonl`, `tasks_pilot.json` | CN | 300 bình luận GOLD, phân tầng theo điểm đến × loại video, ≤ 10 bình luận/video; đã import vào Label Studio | Không có mức thấp hơn |
| O7 | Bản sao lưu | CN | 3 bản sao `raw/`, `private/`, `meta/`, `clean/`, `config.json`, đã kiểm tra mở lại được | Không có mức thấp hơn |
| O8 | `meta/recheck_score.json` | CN; B1–N2 xem lại | ~20% video đã sàng lọc (~430 video) được người nhóm khác xem lại; bất đồng đã thống nhất và cập nhật vào candidates | Không có mức thấp hơn |

### Luồng chuẩn bị (dòng 8–13)

| # | Sản phẩm | Người chịu trách nhiệm | Tiêu chí đạt |
|---|---|---|---|
| P1 | Danh sách nhóm gán nhãn | CN | 6 người gán nhãn (2 Bắc, 2 Trung, 2 Nam) và 3 người phân xử đã cam kết giờ làm (~25 giờ/tuần với người gán nhãn, ~10 giờ/tuần với người phân xử); chỉ định người thứ 6 không gán tập kiểm tra; đã gửi hướng dẫn v1.3 và 11 ví dụ |
| P2 | Hồ sơ pháp chế/đạo đức | CN | Đã nộp, lưu bản gửi và ngày gửi |
| P3 | Lịch góp ý của thầy hướng dẫn | CN | Đã xác nhận tuần 13–14 (05/03 – 18/03/2027) |
| P4 | Label Studio | CN | Dự án tạo từ `label_config.xml`, có tài khoản cho 9 người; đã thử import, gán vài mẫu, export rồi chạy `scripts/absa_labelstudio.py export` không lỗi |
| P5 | Code benchmark | MH | Chạy hết pipeline trên dữ liệu giả: chia tập theo video, baseline, lời nhắc LLM, chỉ số, bootstrap |
| P6 | Tài nguyên tính toán | CN | Đã xác nhận ≥ 4 GPU cho tuần 9–11 (05/02 – 25/02/2027) và ngân sách API LLM |

---

## 4. Việc của từng người theo ngày

### 4.1. Lịch tổng

Ô trống nghĩa là không có việc trong ngày đó. Sau mỗi việc là hạn chót (HC).

| Ngày | CN | B1, B2, T1, T2, N2 | N1 | MH |
|---|---|---|---|---|
| 02/12 (T4) | ✅ API key; ✅ `finalize`; ✅ sao lưu 1; ✅ `collect --tier GOLD`; ✅ D1 | Nhận plan, đọc mục 1 và mục 5 | Nhận plan, đọc mục 1 và mục 5 | Bắt đầu P5 |
| 03/12 (T5) | Chốt 3 quyết định ở mục 2; `collect` POOL; `recheck` → tạo Sheet recheck (S1); G1 | Bắt đầu S4 khi có Sheet | Bắt đầu S4 khi có Sheet | P5 |
| 04/12 (T6) | Thu xong; `clean` → `qc`; tạo Sheet QC và PII (S1); sao lưu 2; in 20 bình luận đầu của 7 video ứng viên cho N1 (S6); áp danh sách S6 | S4; bắt đầu S2, S3 | S4; **S6 (HC 18:00)**; bắt đầu S2, S3 | P5 |
| 05/12 (T7) | Trả lời câu hỏi trong kênh chung; theo dõi tiến độ Sheet | S2 (QC), S3 (PII), S4 | S2, S3, S4 | P5 |
| 06/12 (CN) | 12:00 tải Sheet về; `qc --score` (D2); `apply-review`; `recheck --score`; đánh dấu bất đồng | S2–S4 xong (HC 12:00); S5 thống nhất (HC 18:00) | S2–S4 xong (HC 12:00); S5 (HC 18:00) | P5 (mốc kiểm tra 07/12) |
| 07/12 (T2) | Áp kết quả S5; vòng sửa nếu cần; `log` bản nháp | Chấm lại QC nếu CN yêu cầu (HC 21:00) | Chấm lại QC nếu CN yêu cầu (HC 21:00) | Mốc: chia tập + baseline chạy được |
| 08/12 (T3) | D3; **khóa dữ liệu**; sao lưu 3; cập nhật `THONG_KE_CRAWL.md` | | | P5 |
| 09/12 (T4) | `pilot`; Label Studio; gửi tài khoản | Đăng nhập thử Label Studio (HC 21:00) | Đăng nhập thử Label Studio (HC 21:00) | P5 |
| 10/12 (T5) | Nghiệm thu; cập nhật bảng kế hoạch; họp | Họp 30 phút | Họp 30 phút | P5 xong; báo ở buổi họp |

**NT** nghiệm thu theo 4 cổng (mục 8):

- G1: tối 03/12;
- G2: tối 06/12;
- G3: tối 08/12;
- G4: trong buổi họp 10/12.

Mỗi lần mất khoảng 20–30 phút.

**Ước tính thời gian của mỗi người B1–N2:** khoảng 2–4 giờ, rải trong 03–06/12, tùy các quyết định ở mục 2:

| Việc | Khối lượng | Thời gian |
|---|---|---|
| S2 | 200 dòng QC | ~40 phút |
| S3 | Chỉ GOLD: khoảng 75 dòng (444 dòng chia 6 người); cả POOL: khoảng 250 dòng | ~20 phút; cả POOL thì ~1 giờ |
| S4 | Chỉ GOLD: khoảng 7 video; 20% tất cả: 48–95 video (xem bảng ở S4) | 10–15 phút; 20% tất cả thì 1–2 giờ |
| S5 | Các ca bất đồng | ~20 phút |

### 4.2. CN: runbook từng ngày

Mọi lệnh chạy **từ thư mục gốc của repo**. Viết tắt `VC` = `python scripts/vitravel_collect.py`.

**02/12 (T4): đã xong**

1. ✅ Key đã có trong `.env` (biến `YT_API_KEY`). Đã chạy `VC init`.
2. ✅ `VC finalize`: 1.489 video, tốn 30 đơn vị.
3. ✅ Sao lưu lần 1 và 1b (sau khi thu GOLD), tại `~/UIT_Thesis/vitravel_backups/`. ⏳ Chép ra ổ ngoài hoặc Drive cá nhân.
4. ✅ `VC collect --tier GOLD`: 203/203 video. 4 video bị lỗi tạm thời `processingFailure`, chạy lại là được; script nay tự thử lại khi gặp lỗi này.
5. ✅ `VC clean` → `VC report`: D1 đạt (mục 2).
6. ⏳ Điền bảng tên ở mục 1, chọn NT, gửi plan vào kênh chung.
7. ⏳ Gửi email P3 và đăng tin P1 (bản nháp ở `docs/ban_nhap_02-12.md`).

**03/12 (T5)**

1. Chốt 3 quyết định ở mục 2.
2. Chạy `VC recheck` **trước** khi đổi bất kỳ video nào giữa GOLD và POOL, để cột `a_*` giữ đúng quyết định gốc. Nếu chọn "chỉ GOLD" thì cần thêm tùy chọn `--tier GOLD` cho lệnh này trước. Đưa `meta/recheck.csv` lên Google Sheet theo S1, **ẩn các cột `a_*`**, chia sẻ cho B1–N2.
3. Chạy `VC collect` để thu POOL. Nếu hết hạn mức giữa chừng, chạy tiếp sau 15:00.
4. **Cổng G1**: chạy `VC log`, commit `meta/`, gửi bằng chứng G1 (mục 8.2) cho NT. Mọi video GOLD đã thu nên G1 chỉ còn chờ commit.
5. Việc song song: P3 (gửi email), P1 (chốt người), P2 (bắt đầu hồ sơ).

**04/12 (T6)**

1. Chạy tiếp `VC collect` nếu còn dở. Video báo `comments_disabled` hoặc `not_found` thì xử lý theo R4.
1b. In 20 bình luận đầu của 7 video ứng viên Phú Quốc từ `raw/` gửi N1 (S6). Nhận danh sách lúc 18:00, sửa trang PHUQUOC trong `screening/Tập GOLD ABSA DU LỊCH.xlsx`, chạy `python scripts/screening_xlsx.py import`, rồi `VC finalize` và `VC clean`. Không cần thu lại, vì bình luận POOL đã có.
2. Chạy `VC clean`, rồi `VC qc`. Đưa `clean/qc_sample.csv` và `clean/review_pii.csv` lên Google Sheet theo S1. Các cột cần điền (`wrong`, `aspect`, `masked_text`, `done`) script đã tạo sẵn.
3. Đăng thông báo trong kênh chung: link 3 Sheet, hạn **12:00 ngày 06/12**.
4. Sao lưu lần 2.
5. Việc song song: cài Label Studio, chạy `python scripts/absa_labelstudio.py config --out label_config.xml`, tạo dự án, gán thử dữ liệu giả (P4). Chốt được ≥ 4 người gán nhãn (P1).

**05/12 (T7)**

1. Mỗi tối kiểm tra tiến độ trên Sheet (đếm số dòng đã điền theo điểm đến). Ai chậm thì nhắc.
2. Trả lời câu hỏi quy tắc trong kênh chung.
3. Việc song song: gửi bản nháp P2 cho thầy góp ý.

**06/12 (CN)**

1. 12:00: tải 3 Sheet về dạng CSV theo S1, đè lên `clean/qc_sample.csv`, `clean/review_pii.csv`, `meta/recheck.csv`.
2. Chạy `VC qc --score`. Không được còn dòng báo "chưa chấm". Sau đó làm **D2** theo R3.
3. Đọc r của từng điểm đến ở cuối output `qc --score`. Nếu r < 30% thì xử lý theo R2.
4. Chạy `VC apply-review`. Dòng cuối output phải báo **0 bình luận cần xem tay**. Nếu còn, các dòng đó chưa có `done`: nhắc người phụ trách.
5. Chạy `VC recheck --score`. Trên Sheet recheck, tô vàng các dòng bất đồng, tức `a_*` khác `b_*`. Thêm cột `chot`. Báo trong kênh chung để các cặp làm S5 (HC 18:00).
6. Sau 18:00: áp các dòng `chot` vào file sàng lọc, chạy `screening_xlsx.py import`, `VC finalize`, `VC collect` (chỉ video mới), `VC clean`.
7. **Kiểm tra mẫu** phần việc của từng người (mục 8.3), rồi gửi kết quả cho NT (**cổng G2**).
8. Chốt danh sách P1.

**07/12 (T2)**

1. Nếu D1, D2 hoặc R2 còn thiếu, chạy vòng sửa:
   - Thiếu video: `VC search` bổ sung (sau 15:00) → người phụ trách điểm đến đó sàng lọc ngay tối đó → `finalize` → `collect` → `clean`.
   - Sửa quy tắc làm sạch: `clean` → `qc --force` → tải Sheet QC mới lên → nhóm chấm lại (HC 21:00).
2. Chạy `VC log`, bắt đầu điền mục Ghi chú thủ công trong `meta/qc_log.md`.

**08/12 (T3)**

1. Chạy `VC clean` → `VC report` → `VC log`.
2. **D3**: mỗi dòng `!` còn lại phải có lý do trong Ghi chú thủ công.
3. **Khóa dữ liệu**: commit `meta/` với thông điệp "freeze data 08/12". Sao lưu lần 3.
4. Thêm mục 08/12 vào `THONG_KE_CRAWL.md`.
5. **Cổng G3**: giải nén thử bản sao lưu 3 vào thư mục tạm và chạy `report` từ đó. Gửi bằng chứng G3 cho NT.
6. Gửi yêu cầu GPU và ngân sách API (P6). Nộp hồ sơ P2 nếu thầy đã góp ý.

**09/12 (T4)**

1. Chạy `VC pilot --n 300`, rồi `python scripts/absa_labelstudio.py tasks --comments clean/pilot_300.jsonl --videos meta/videos.jsonl --out tasks_pilot.json`.
2. Import vào Label Studio. Gán thử 3–5 mẫu, export, rồi chạy `python scripts/absa_labelstudio.py export` để kiểm tra (P4).
3. Tạo 9 tài khoản. Gửi tài khoản, hướng dẫn v1.3 và 11 ví dụ cho từng người.

**10/12 (T5)**

1. Chuẩn bị bằng chứng cổng G4 (mục 8.2). NT nghiệm thu trong buổi họp.
2. Cập nhật `docs/Kế hoạch 4 tháng.xlsx`: dòng 7 → Hoàn thành; dòng 8–13 theo thực tế.
3. Chủ trì họp 30 phút: rà từng sản phẩm, chốt giờ đào tạo 11/12.

### 4.3. B1, B2, T1, T2, N1, N2

Mỗi người làm cùng một bộ việc, cho **điểm đến chính** và **điểm đến xem lại** ở mục 1.

| Khi nào | Việc | Làm thế nào | Gửi gì, cho ai | HC |
|---|---|---|---|---|
| 02–03/12 | Đọc quy trình | Đọc mục 1 và S1–S5, S7 | — | 03/12 |
| 03–06/12 | Xem lại video của nhóm khác (48–95 video, xem bảng giao việc ở S4) | S4, trên Sheet recheck, chỉ các dòng của **điểm đến xem lại** | Điền xong cột `b_*` | **06/12 12:00** |
| 04–06/12 | Chấm QC | S2, trên Sheet QC, chỉ các dòng của **điểm đến chính** | Điền xong cột `wrong`, `aspect` | **06/12 12:00** |
| 04–06/12 | Che thông tin cá nhân | S3, trên Sheet PII, chỉ các dòng của **điểm đến chính** | Điền xong cột `masked_text` | **06/12 12:00** |
| 06/12 chiều | Thống nhất bất đồng | S5, cùng người còn lại của cặp | Điền cột `chot` | **06/12 18:00** |
| 07/12 | Chấm lại QC (chỉ khi CN yêu cầu) | S2 trên mẫu mới | Điền xong cột `wrong` | 07/12 21:00 |
| 09/12 | Đăng nhập Label Studio | Dùng tài khoản CN gửi; mở dự án, thấy được task | Nhắn "đăng nhập OK" trong kênh chung | 09/12 21:00 |
| 10/12 | Họp nghiệm thu | Báo việc của mình xong chưa, vướng gì | — | 10/12 |
| Mỗi ngày có việc | Báo cáo | S7 | Kênh chung | 21:00 |

### 4.4. N1: việc riêng cho Phú Quốc

| Khi nào | Việc | Làm thế nào | Gửi gì, cho ai | HC |
|---|---|---|---|---|
| 04/12 | Chọn video bổ sung GOLD cho Phú Quốc | S6, dùng 20 bình luận đầu CN in sẵn từ dữ liệu đã thu (không cần mở YouTube) | Danh sách video cho CN | **04/12 18:00** |

### 4.5. MH: code benchmark (P5)

| Khi nào | Việc | Đầu ra |
|---|---|---|
| 02–04/12 | Đọc mục 3 (schema) của hướng dẫn v1.3 và `scripts/validate_absa.py`. Tạo dữ liệu giả khoảng 200 bình luận đúng schema, chia theo nhiều `video_id` | Dữ liệu giả hợp lệ với `validate_absa.py` |
| 04–07/12 | Chia tập theo video (một video chỉ nằm trong một tập), chạy một baseline | **Mốc 07/12:** chia tập và baseline chạy được |
| 07–09/12 | Thêm lời nhắc LLM, chỉ số (F1 theo từng tác vụ), bootstrap khoảng tin cậy | Pipeline chạy hết trên dữ liệu giả |
| 10/12 | Báo ở buổi họp: chạy được gì, thiếu gì | Ghi trạng thái P5 vào bảng kế hoạch |

---

## 5. Quy trình chi tiết

### S1. Làm việc chung trên Google Sheet (CN tạo; mọi người làm theo)

**CN đưa CSV lên Sheet:**

1. Tạo một thư mục trên Google Drive **của tài khoản trường**. Chia sẻ **đích danh** cho B1–N2. **Tắt** "Bất kỳ ai có đường liên kết".
2. Tạo một Google Sheet trống. Chọn **Tệp → Nhập → Tải lên**, chọn tệp CSV, chọn "Thay thế bảng tính".
3. **Bỏ chọn "Chuyển đổi văn bản thành số, ngày tháng và công thức".** Bước này bắt buộc:
   - Nếu không bỏ chọn, mã video có thể bị đổi thành số.
   - Bình luận mở đầu bằng `=` hoặc `+` sẽ thành công thức.
4. Sheet recheck: **ẩn các cột `a_*`** (chọn cột → chuột phải → Ẩn cột).
5. Khóa các cột không cho sửa: **Dữ liệu → Trang tính và dải ô được bảo vệ**. Chỉ để mở các cột cần điền:
   - QC: `wrong`, `aspect`, `done`;
   - PII: `masked_text`, `done`;
   - recheck: `b_*`, `chot`.
6. Thêm trang **Tiến độ**, đếm số dòng còn trống theo điểm đến để ai cũng thấy:
   - QC: `=COUNTIFS(qc_sample!B:B;"HALONG";qc_sample!H:H;"")`. Cột B là `destination`, cột H là `done`.
   - PII: cột C là `destination`, cột F là `done`.
   - recheck: cột B là `destination`, cột J là `b_keep`.

   Viết công thức cho mỗi điểm đến; ô bằng 0 nghĩa là xong. Nếu Google Sheet để ngôn ngữ tiếng Anh, thay dấu `;` bằng dấu `,`.

**Mọi người điền:**

- Dùng **Chế độ xem bộ lọc** (Dữ liệu → Tạo chế độ xem bộ lọc), lọc cột `destination` theo điểm đến của mình. **Không** dùng bộ lọc thường và **không** sắp xếp cả trang tính, vì làm vậy đổi giao diện của người khác.
- Chỉ điền vào cột được phép. Không xóa dòng, không thêm dòng, không đổi tên cột.
- Phân vân thì để bình luận vào ô (Chèn → Nhận xét), gắn @CN.

**CN tải về:**

- Chọn **Tệp → Tải xuống → Giá trị được phân tách bằng dấu phẩy (.csv)**, rồi lưu đè lên đúng đường dẫn cũ.
- Sau đó chạy lệnh `--score` hoặc `apply-review` tương ứng.

### S2. Chấm QC (Sheet `qc_sample`)

Mỗi điểm đến có 100 dòng `removed` (bị loại) và 100 dòng `kept` (được giữ).

Mẫu `removed` không gồm bình luận bị loại vì trùng lặp: luật này so khớp chính xác và đã có kiểm thử, còn người chấm không thấy bản trùng nên không chấm được. `qc --score` báo tỷ lệ sai kèm khoảng tin cậy 95% (Wilson), cả theo điểm đến và gộp 6 điểm đến (ALL); 100 mẫu chỉ chứng minh được < 5% khi có tối đa 1 lỗi, nên con số đưa vào bài báo là dòng ALL.

**Cột `pii`** (chỉ dòng `kept`): đánh `x` nếu bình luận còn lộ tên người thường hoặc địa chỉ nhà riêng. Cột này đo tỷ lệ thông tin cá nhân lọt qua bước S3, vì S3 chỉ duyệt các dòng máy gắn cờ.

**Cột `wrong`**: đánh `x` khi script quyết định sai, để trống khi đúng.

| Tập | Đánh `x` khi | Ví dụ đánh `x` | Ví dụ **không** đánh `x` |
|---|---|---|---|
| `removed` | Bình luận tiếng Việt thật bị loại nhầm | "Tour Phú Quốc bao nhiêu tiền vậy ạ" bị loại `travel_ad_contact`; "dep qua di" bị loại `other_language` | "Bên mình nhận đặt tour giá tốt, lh 09xx" bị loại; "Nice video bro" bị loại `other_language` |
| `kept` | Rác vẫn được giữ: quảng cáo, rủ đăng ký kênh, chỉ có đường dẫn, phần lớn bằng tiếng nước ngoài, chuỗi vô nghĩa | "Ghé kênh em xem vlog Đà Lạt nha" vẫn được giữ | "Đẹp quá", "😍😍", "Anh quay bằng máy gì vậy", "Chúc kênh 1 triệu sub" |

Những bình luận "vô tri" (ngắn, chỉ có emoji, khen người làm video) vẫn là bình luận thật. Được giữ là **đúng**, không đánh `x`.

**Cột `aspect`**: chỉ điền ở các dòng `kept`. Đánh `x` nếu bình luận nhắc ít nhất một khía cạnh của điểm đến, ví dụ:

- cảnh quan, đồ ăn, giá cả;
- dịch vụ, khách sạn hoặc homestay;
- đi lại, thời tiết, con người, an ninh, vệ sinh.

Để trống nếu chỉ nói về người làm video, về video, hoặc chào hỏi. Cột này dùng để ước lượng r (R2).

**Cột `done`**: đánh `x` vào **mọi** dòng đã đọc xong, kể cả dòng quyết định đúng. Script chỉ tính những dòng có `done`; dòng thiếu `done` bị báo "chưa chấm" và chặn nghiệm thu.

**Mất khoảng 40 phút cho 200 dòng.** Đọc mỗi dòng một lần; dòng nào phân vân quá 30 giây thì để nhận xét cho CN rồi làm tiếp.

### S3. Che thông tin cá nhân (Sheet `review_pii`)

Script đã tự che số điện thoại, email, `@tên`. Những dòng còn lại trong Sheet *có thể* chứa tên người thường hoặc địa chỉ nhà.

- **Cần che:** chép **toàn bộ** bình luận vào cột `masked_text`, chỉ thay đúng đoạn cần che. Giữ nguyên phần còn lại, kể cả lỗi chính tả và emoji.
  - Tên người thường (người bình luận tự xưng, người thân, bạn bè, người được nhắc tên) → `[PERSON]`.
  - Địa chỉ nhà riêng: số nhà, hẻm, ngõ, tổ, ấp gắn với một người → `[ADDRESS]`.
- **Không che, để trống `masked_text`:**
  - tên quán, khách sạn, homestay, địa danh, thương hiệu (đó là khía cạnh cần gán nhãn);
  - tên vlogger, tên kênh, người nổi tiếng;
  - địa chỉ của cơ sở kinh doanh.

- **Cột `done`**: đánh `x` vào **mọi** dòng đã xem, dù có che hay không. Dòng có `done` mà `masked_text` trống nghĩa là "đã xem, không cần che". Dòng không có `done` vẫn bị coi là chưa duyệt.

| `comment_text` | `masked_text` |
|---|---|
| Mình tên là Lan, nhà ở hẻm 12 Trần Phú, ai qua ghé chơi | Mình tên là [PERSON], nhà ở [ADDRESS], ai qua ghé chơi |
| Quán bà Tư ở chợ đêm ngon lắm | *(để trống: tên quán)* |
| Chị Hằng quay đẹp quá | *(để trống: tên vlogger)* |

Mọi dòng trong bảng ví dụ trên đều có `done` = x.

### S4. Xem lại video của nhóm khác (Sheet `recheck`)

**Mục đích:**

1. Đo độ tin cậy của bước sàng lọc: hai người độc lập quyết định giống nhau đến mức nào. Bài báo cần số này để mô tả quy trình.
2. Bắt các video giữ nhầm hoặc phân loại nhầm trước khi khóa dữ liệu ngày 08/12.

**Giao việc** (mẫu ngẫu nhiên 20% số video đã xem của mỗi điểm đến, `seed` cố định):

| Người (vai B) | Xem lại điểm đến | Số video | Thời gian ước tính |
|---|---|---:|---|
| B1 | Nha Trang | 87 | ~1 giờ 45 phút |
| B2 | Đà Lạt | 91 | ~1 giờ 50 phút |
| T1 | Phú Quốc | 49 | ~1 giờ |
| T2 | Cần Thơ | 48 | ~1 giờ |
| N1 | Sa Pa | 55 | ~1 giờ 5 phút |
| N2 | Hạ Long | 95 | ~1 giờ 55 phút |

Nhận Sheet: trưa 03/12. **Hạn: 12:00 ngày 06/12.** Nên chia làm 2–3 buổi, mỗi buổi không quá 45 phút để giữ tập trung.

**Các cột trên Sheet:**

- Chỉ xem: `youtube_id`, `destination`, `url`, `title`, `channel`.
- Cần điền: `b_keep`, `b_video_type`, `b_data_tier`, `b_note`.
- Các cột `a_*` (quyết định của người A) đã bị ẩn. **Không bỏ ẩn** trước khi điền xong. Thấy quyết định của A thì kết quả đo không còn ý nghĩa.

**Các bước cho mỗi video (khoảng 1 phút):**

1. Mở `url`. Đọc tiêu đề và mô tả.
2. Tua lướt 3–4 đoạn trong video, khoảng 40 giây, để biết video nói tiếng Việt và nội dung xoay quanh điểm đến nào.
3. Cuộn xuống, đọc khoảng 10 bình luận đầu.
4. Điền 4 cột theo các quy tắc dưới đây.

**`b_keep`**: bắt buộc với mọi dòng.

| Điền | Khi nào | Mã lý do ghi ở đầu `b_note` |
|---|---|---|
| `Y` | Đạt **cả 4**: (1) nói tiếng Việt; (2) tập trung vào điểm đến ở cột `destination`; (3) có bình luận tiếng Việt; (4) dài hơn 3 phút. Video về hai điểm liền kề (ví dụ "Hạ Long – Cát Bà") vẫn được nếu tiêu đề hoặc mô tả xác định rõ điểm chính là `destination` | — |
| `N` | Không phải tiếng Việt | `NOT_VI` |
| `N` | Không phải nội dung du lịch (ca nhạc, tin tức, quảng cáo…) | `OFF_TOPIC` |
| `N` | Nội dung chính là điểm đến khác | `WRONG_DEST` |
| `N` | Tổng hợp nhiều tỉnh, nhiều nước, không có điểm đến chính | `MULTI_DEST` |
| `N` | Không có lời nói hoặc phụ đề, chỉ có nhạc và hình | `NO_SPEECH` |
| `N` | Không có hoặc gần như không có bình luận tiếng Việt | `NO_COMMENTS` |
| `N` | Bản đăng lại (reup) của một video khác | `DUPLICATE` |
| `N` | Video đã bị xóa, chuyển riêng tư hoặc không mở được | `UNAVAILABLE` |

**`b_video_type`**: chỉ điền khi `b_keep` = Y. Chọn theo nội dung chiếm **hơn nửa thời lượng**. Nếu không có nội dung nào chiếm hơn nửa thì chọn `VLOG`.

| Loại | Nội dung chính | Dấu hiệu nhận biết |
|---|---|---|
| `VLOG` | Người quay kể trải nghiệm theo hành trình của mình | "Một ngày ở…", "Đi … cùng gia đình", nhiều cảnh di chuyển và sinh hoạt |
| `DESTINATION_REVIEW` | Đánh giá, giới thiệu tổng quan điểm đến | "Có nên đi…", "Top địa điểm…", "Review … sau 3 ngày" |
| `FOOD_REVIEW` | Món ăn, quán ăn, đặc sản | Phần lớn thời lượng ăn uống, nói giá món |
| `ACCOMMODATION_REVIEW` | Khách sạn, homestay, resort | Đi xem phòng, tiện nghi, giá phòng |
| `TRAVEL_GUIDE` | Lịch trình, phương tiện, chi phí cụ thể | "Lịch trình 3N2Đ", "Chi phí đi…", "Đi … bằng gì" |
| `CULTURE` | Lễ hội, phong tục, đời sống người dân | Lễ hội, chợ phiên, làng nghề, dân tộc |

**`b_data_tier`**: chỉ điền khi `b_keep` = Y. Chỉ đánh giá **riêng video này**. Không cần cân nhắc cân bằng kênh, năm, mùa: việc đó CN lo.

- `GOLD`: nội dung rõ ràng về điểm đến **và** trong khoảng 10 bình luận đã đọc, ít nhất một nửa nói về điểm đến (cảnh, ăn uống, giá, dịch vụ, chỗ ở, đi lại, con người).
- `POOL`: đạt yêu cầu giữ, nhưng bình luận chủ yếu nói về người làm video (khen giọng, hỏi thăm, fan trò chuyện), hoặc kênh rất lớn mà bình luận lạc khỏi chủ đề du lịch.

**`b_note`**: bắt buộc khi `b_keep` = N (ghi mã lý do trước, rồi mô tả ngắn) hoặc khi phân vân. Phân vân thì ghi `UNSURE` kèm lý do, nhưng **vẫn điền** quyết định mình nghiêng về.

| Ví dụ | `b_keep` | `b_video_type` | `b_data_tier` | `b_note` |
|---|---|---|---|---|
| "Lịch trình Sa Pa 3N2Đ chi tiết, chi phí 2 triệu" | Y | TRAVEL_GUIDE | GOLD | |
| "Vlog 24h ăn sập chợ đêm Nha Trang", bình luận chủ yếu khen vlogger dễ thương | Y | FOOD_REVIEW | POOL | bình luận chủ yếu về vlogger |
| "Top 10 bãi biển đẹp nhất Việt Nam" | N | | | `MULTI_DEST` tổng hợp 10 tỉnh |
| "Hạ Long – Cát Bà 2N1Đ", mô tả ghi "khám phá vịnh Hạ Long" | Y | VLOG | GOLD | `UNSURE` có một phần Cát Bà |

**Không làm:** bỏ ẩn cột `a_*`; hỏi người nhóm A trước 12:00 ngày 06/12; sửa các cột khác; sắp xếp cả trang tính.

**Đầu ra và nghiệm thu:**

- Mọi dòng của điểm đến mình có `b_keep`; trang Tiến độ bằng 0.
- Ở cổng G2, CN chọn ngẫu nhiên 10 dòng của mỗi người để kiểm tra (mục 8.3).
- Số bất đồng và Cohen's kappa (giữ/loại; loại video) do `recheck --score` tính sẽ được ghi vào `qc_log.md`. Kappa của GOLD/POOL không tính, vì người A còn cân nhắc cân bằng kênh, năm, mùa.

Bất đồng về GOLD/POOL là chuyện bình thường. Người A đã tính cả cân bằng kênh, năm, mùa khi chọn GOLD, còn người B chỉ nhìn từng video. Ở bước S5, ca đáng xử lý là ca B ghi `POOL` vì lý do nội dung cho một video đang là GOLD.

### S5. Thống nhất bất đồng (06/12, 13:00 – 18:00)

CN tô vàng các dòng bất đồng trên Sheet recheck. Mỗi điểm đến có một cặp: **A** là cả nhóm miền đã sàng lọc điểm đến đó, **B** là người có điểm đến đó là điểm đến xem lại. Ví dụ Hạ Long: A = B1 và B2 (nhóm Bắc), B = N2. Dùng file `screening/ViTravel_S5.xlsx` (`python scripts/kiem_tra_xlsx.py s5`); xong thì chạy `s5-import`.

1. A bỏ ẩn cột `a_*` trong chế độ xem bộ lọc của mình. Lúc này B đã điền xong nên không còn ảnh hưởng.
2. A và B trao đổi bằng nhận xét trên dòng đó. Nếu trên 10 dòng bất đồng thì gọi nhau 15 phút.
3. A điền cột `chot` theo dạng `Y/VLOG/GOLD` hoặc `N`.
4. Đến 18:00 vẫn không thống nhất thì ghi `?`; CN quyết định.

### S6. Chọn video bổ sung GOLD cho Phú Quốc (N1, hạn 04/12 18:00)

Mục tiêu: tăng biên an toàn cho Phú Quốc. Hiện có 2.745 bình luận GOLD sạch; nhắm khoảng 3.300–3.500 để đủ mục tiêu ≥ 2.000 khía cạnh.

1. CN gửi 20 bình luận đầu của 7 video ứng viên trong bảng ở R1. Với mỗi video, đếm số bình luận nói về Phú Quốc: cảnh, đồ ăn, giá, dịch vụ, chỗ ở, đi lại.
2. **Chọn tối đa 4 video có từ 10/20 bình luận trở lên nói về Phú Quốc**, ưu tiên video nhiều bình luận. Bỏ video mà bình luận chủ yếu nói về người làm video.
3. Thêm nếu được: chọn tối đa 4 video GOLD có ít bình luận nhất (dưới 30) để đưa xuống POOL. Thay bằng video POOL có 300–900 bình luận, **cùng loại video**.
4. Kiểm tra không vượt các ràng buộc:
   - tổng không quá 40 video GOLD;
   - mỗi kênh không quá 4 video GOLD;
   - vẫn đủ 6 loại video, ≥ 3 năm, đủ 4 mùa.
5. Gửi CN danh sách theo mẫu: `mã YouTube | lên GOLD hoặc xuống POOL | loại video | số bình luận nói về Phú Quốc trên 20`.

### S7. Báo cáo hằng ngày (trước 21:00, kênh chung)

```
[B1] 05/12
- Xong: QC Hạ Long 200/200; recheck Nha Trang 40/75
- Đang làm: PII Hạ Long 30/110
- Vướng: (không) | hoặc: không mở được video X, cần CN xem
- Ngày mai: xong PII, xong recheck
```

---

## 6. Rủi ro, ngưỡng kích hoạt và phương án xử lý

Mỗi rủi ro có các phương án làm theo thứ tự. Phương án sau chỉ dùng khi phương án trước không đủ. Trừ khi ghi khác, **CN** là người quyết định và thực hiện.

### R1. Thiếu bình luận GOLD (D1 ngày 02/12 đạt cả 6 điểm đến; Phú Quốc biên mỏng)

**Kích hoạt:** D1 hoặc D3 có điểm đến dưới 2.500 bình luận GOLD sạch.

1. **Kiểm tra loại nhầm.** Xem `qc` có loại nhầm bình luận thật không; nếu có, sửa quy tắc rồi chạy lại `clean`. Không tốn hạn mức.
2. **Đưa video POOL lên GOLD**, tối đa 40 video mỗi điểm đến. Người phụ trách điểm đến chọn theo S6, CN áp vào file sàng lọc. Bình luận đã thu sẵn nên không tốn hạn mức.
   - Ứng viên POOL nhiều bình luận nhất của Phú Quốc:

     | Kênh | Bình luận | Loại | Năm |
     |---|---:|---|---|
     | Lâm Vlog | 2.980 | VLOG | 2023 |
     | MixiGaming | 2.743 | VLOG | 2022 |
     | Khoa Pug | 2.035 | ACCOMMODATION_REVIEW | 2023 |
     | LIOLEO KIDS | 1.809 | VLOG | 2020 |
     | Phong Cận Tv | 966 | VLOG | 2026 |
     | Toro Pan | 897 | TRAVEL_GUIDE | 2022 |
     | Khoai Lang Thang | 890 | VLOG | 2023 |

   - Video của người nổi tiếng hay có bình luận nói về người làm video, nên phải đọc bình luận trước khi chọn (S6, bước 1–2).
3. **Tìm thêm video**, khoảng 100 đơn vị mỗi trang:
   - theo địa danh, ví dụ Phú Quốc: "Bãi Sao", "Hòn Thơm", "Grand World", "chợ đêm Phú Quốc", "ăn gì Phú Quốc";
   - hoặc theo năm: `--by-year 2019 2022`.

   Người phụ trách điểm đến sàng lọc kết quả mới ngay tối đó. Phải xong trước 07/12.
4. **Chấp nhận mức tối thiểu** ≥ 1.200, ghi lý do trong `qc_log.md`.
5. **Dưới 1.200 sau cả 4 bước:** dùng điểm dự phòng cùng miền (Sài Gòn cho miền Nam), ghi nhận phiên bản theo mục 2.1 của hướng dẫn v1.3. Báo thầy trước khi làm.

**Không làm:** nâng mức 150 bình luận/video; thêm API key hoặc project khác để lấy thêm hạn mức.

### R2. Tỷ lệ bình luận có khía cạnh (r) thấp

**Kích hoạt:** ngày 06/12, r của một điểm đến (từ cột `aspect` của S2) dưới khoảng 30%.

1. Người phụ trách điểm đến chỉ ra các video GOLD có bình luận chủ yếu nói về người làm video. CN đưa chúng xuống POOL và đưa video POOL có bình luận trải nghiệm lên thay (07/12).
2. Không thêm luật xóa bình luận "vô tri": tập kiểm tra phải giữ đúng phân bố thật. Ghi r vào `qc_log.md` để tính lại quy mô ở tuần 2.

### R3. QC sai ≥ 5%

**Kích hoạt:** D2, `qc --score` có dòng `!`.

1. CN xem lý do loại bị sai nhiều nhất. Sửa đúng biểu thức tương ứng (`ADS_RE`, `SELL_RE`, `CONTACT_RE`, danh sách từ của `other_language`). Chạy `clean` → `qc --force` → đưa Sheet mới lên → người phụ trách các điểm đến bị ảnh hưởng chấm lại (HC 07/12 21:00).
2. Tối đa **2 vòng**. Nếu vẫn ≥ 5%, CN lọc thủ công các bình luận bị loại vì lý do có vấn đề đó và ghi số lượng vào `qc_log.md`.
3. Ưu tiên sửa tập bị loại trước. Rác lọt vào tập được giữ ít nguy hiểm hơn, vì người gán nhãn vẫn đánh được "không khía cạnh".

### R4. Video tắt bình luận hoặc đã bị xóa

**Kích hoạt:** `collect` báo `comments_disabled` hoặc `not_found`.

1. Đổi `keep` của video đó thành N.
2. Người phụ trách điểm đến chọn một video POOL cùng loại, khác kênh, để đưa lên GOLD.
3. Chạy `finalize` → `collect`.

### R5. Hạn mức API

| Tình huống | Xử lý |
|---|---|
| Hết hạn mức giữa chừng | Chạy lại sau 15:00; script tự tiếp tục. Lịch đã chừa 03–04/12 cho việc này |
| Ngày 04/12 vẫn chưa thu xong POOL | Thu GOLD là ưu tiên. POOL thu tiếp đến 07/12. POOL không cần cho pilot nên không chặn 11/12 |
| Lỗi 403 sai key hoặc API chưa bật | Kiểm tra trong Google Cloud Console: đã bật YouTube Data API v3, key không bị giới hạn sai |

### R6. API key bị khóa hoặc hết hiệu lực

Đã gỡ ngày 02/12: key có sẵn trong `.env`. Nếu key bị khóa hoặc thu hồi giữa chừng: CN tạo key mới **trong cùng project** Google Cloud. Không tạo project mới để lấy thêm hạn mức.

### R7. Mất dữ liệu `private/` hoặc `raw/`

`private/id_map.json` là bảng đối chiếu mã nội bộ (V001, C000001) với mã YouTube. Mất tệp này thì mã đã cấp không khôi phục được. Toàn bộ nhãn về sau gắn vào các mã đó.

- Sao lưu tại 3 mốc: sau `finalize`, sau `collect`, sau khi khóa. Lưu vào một nơi riêng tư của CN (ổ ngoài hoặc Drive cá nhân không chia sẻ), **không** đưa lên GitHub:
  ```
  tar czf vitravel_backup_$(date +%Y%m%d_%H%M).tgz raw private meta clean config.json
  sha256sum vitravel_backup_*.tgz > backup_checksums.txt
  ```
- Kiểm tra mỗi bản sao: giải nén ra thư mục tạm, chạy `python scripts/vitravel_collect.py report` từ thư mục đó.
- Không xóa hay ghi đè `private/` trên máy chính. `init` an toàn: lệnh này không ghi đè gì.
- Thư mục `private/` một mình **không đủ** để dựng lại dữ liệu: thiếu `raw/` thì `clean` không chạy được. Luôn sao lưu và gửi **cả gói `.tgz`**. Người giữ bản sao lưu thứ hai: ______ (đề xuất: thầy hướng dẫn). Chỉ gửi qua kênh riêng, không qua nhóm chat chung.

### R8. Label Studio chưa sẵn sàng ngày 09/12

1. **Phương án chính:** một máy chủ chung do CN dựng.
2. **Dự phòng:** mỗi người cài Label Studio trên máy mình (`pip install label-studio`), import cùng `tasks_pilot.json`, gán xong thì gửi file export. CN gộp bằng `scripts/absa_labelstudio.py export`. Cách này không cần máy chủ và vẫn đo được Kappa.
3. Dữ liệu bình luận chỉ để trên máy của nhóm hoặc Google Drive tài khoản trường, chia sẻ đích danh. Không đưa lên dịch vụ đám mây khác khi chưa có ý kiến pháp chế (P2).

### R9. Thiếu người

| Tình huống | Xử lý |
|---|---|
| Một người B1–N2 không làm kịp S2–S4 trước 06/12 12:00 | Người cùng nhóm nhận phần còn lại; CN dời hạn S5 của điểm đến đó sang 07/12 12:00 |
| Có 4–5 người gán nhãn | Vẫn đào tạo 11/12. Gán thử với số người hiện có (≥ 2 cặp). Tuyển bù trước tuần 3 |
| Dưới 4 người gán nhãn | Báo thầy. Tập kiểm tra 3.000 bình luận gán nhãn kép cần 2 cặp, nên ít hơn thì lịch tuần 3–5 phải kéo dài |
| Thiếu người phân xử | CN phân xử tạm; cần ≥ 2 người cho bước 50 ca chung ở tuần 3 |

### R10. Code benchmark hoặc GPU chưa sẵn sàng

- Không chặn 11/12. Việc chạy thử trên 300 mẫu pilot nằm ở tuần 1–2 (dòng 27).
- Nếu ngày 07/12 MH chưa có chia tập và baseline, CN cùng MH cắt phạm vi: bỏ bootstrap và LLM khỏi mốc 10/12, làm tiếp ở tuần 1.
- GPU bắt buộc phải có trước tuần 9 (05/02/2027). Dự phòng: Kaggle, Colab Pro; giảm số lần chạy từ 3 xuống 2 seed cho mô hình lớn.

---

## 7. Thứ tự lệnh chuẩn sau mỗi thay đổi (CN)

```
finalize → collect → clean → report               # đổi GOLD/POOL hoặc thêm video
clean → qc --force → (nhóm chấm, S2) → qc --score  # sửa quy tắc làm sạch
apply-review                                       # sau khi tải Sheet PII về
recheck → (S4) → recheck --score → (S5)            # sàng lọc kép
log                                                # cập nhật qc_log.md, chạy bất cứ lúc nào
```

Chạy lại các lệnh trên không làm đổi mã V/C đã cấp, cũng không mất bản che tay. Sau 08/12 (đã khóa), không chạy các lệnh làm đổi dữ liệu, trừ khi CN mở khóa và ghi lý do.

---

## 8. Cơ chế nghiệm thu

### 8.1. Nguyên tắc

1. **Người làm không tự nghiệm thu.**
   - Phần việc của B1–N2 do CN kiểm (mục 8.3).
   - Sản phẩm của CN và MH do NT kiểm (mục 8.2).
2. **"Đạt" phải có bằng chứng cụ thể**: output của lệnh, commit, tệp, ảnh chụp màn hình hoặc email. Câu "đã làm xong" không được tính là bằng chứng.
3. **Nghiệm thu theo cổng.** Có 4 cổng (G1–G4). Không qua cổng trước thì không làm việc của cổng sau, trừ khi NT ghi rõ là chấp nhận ngoại lệ.
4. **Không đạt thì ghi ngay 3 thứ:** việc phải làm lại, người làm, hạn mới. Đến hạn mới, NT kiểm lại.
5. **Kết quả ghi vào `meta/nghiem_thu.md`** và commit cùng `meta/`. Đây là biên bản để cập nhật bảng kế hoạch và để ghi vào bài báo nếu cần.

### 8.2. Bốn cổng nghiệm thu

CN gửi bằng chứng vào kênh chung, gắn tên NT. NT đọc, đối chiếu với tiêu chí, rồi ghi Đạt hoặc Không đạt.

Phần lớn số liệu nằm trong `meta/qc_log.md`, do lệnh `log` tự tổng hợp từ `report`, `qc --score` và `recheck --score`. Vì vậy NT không cần chạy script hay truy cập `raw/` hoặc `private/`.

| Cổng | Thời điểm | Hạng mục | Bằng chứng CN gửi | Tiêu chí đạt | Không đạt thì |
|---|---|---|---|---|---|
| **G1**: video đã chốt, GOLD đã thu | 03/12, 21:00 | O1 (bước đầu), danh sách S6 | Commit `meta/videos.jsonl`; `meta/qc_log.md` mục 1 và 5; dòng checksum của bản sao lưu 1 | Mọi video GOLD đã thu (`report` không còn "chưa thu thập" ở GOLD); danh sách S6 đã áp; có bản sao lưu 1 | Xử lý theo R4, R5, R6; kiểm lại 04/12 21:00 |
| **G2**: phần việc của nhóm | 06/12, 21:00 | S2, S3, S4, S5 của B1–N2 | Output `qc --score` (không có "chưa chấm"); dòng cuối `apply-review` ("0 bình luận cần xem tay"); output `recheck --score` (không có "chưa điền"); trang Tiến độ của 3 Sheet đều bằng 0; mọi dòng bất đồng có `chot`; kết quả kiểm tra mẫu (8.3) | Đủ 100% dòng và mọi người qua kiểm tra mẫu | Người chưa đạt làm lại theo 8.3, hạn 07/12 21:00; kiểm lại 07/12 |
| **G3**: khóa dữ liệu | 08/12, 21:00 | O1, O2, O3, O4, O5, O7, O8 | Mã commit "freeze data 08/12"; `meta/qc_log.md` (đủ 5 mục, mục Ghi chú thủ công đã điền); `meta/cleaning_stats.csv`; output kiểm tra mở lại bản sao lưu 3 | Mọi tiêu chí ở mục 3 đạt, hoặc đạt mức tối thiểu và có lý do trong Ghi chú thủ công | Chưa khóa. Sáng 09/12 xử lý theo R1–R3; G3 kiểm lại 09/12 12:00; pilot dời sang chiều 09/12. Vẫn không đạt thì báo thầy, quyết định chấp nhận mức tối thiểu hay lùi lịch |
| **G4**: bàn giao | 10/12, buổi họp | O6, P1–P6, bảng việc từng người (8.4) | `tasks_pilot.json` đã import (ảnh màn hình dự án có 300 task); 9 tin "đăng nhập OK"; email nộp P2; email xác nhận P3; MH chạy thử pipeline P5 trực tiếp hoặc gửi output; xác nhận P6 | Đủ mục 8.4 | Ghi việc còn thiếu vào bảng kế hoạch, kèm người và hạn mới. Dòng 7 chỉ chuyển "Hoàn thành" khi G3 và O6 đạt |

### 8.3. Nghiệm thu phần việc của từng người (CN kiểm, 06/12)

**Đủ:** trang Tiến độ bằng 0 ở các điểm đến của người đó. Script cũng xác nhận: không còn "chưa chấm", "chưa điền", hay "cần xem tay".

**Đúng (kiểm tra mẫu):** với mỗi người, CN chọn ngẫu nhiên 10 dòng ở mỗi Sheet người đó làm (QC, PII, recheck). CN tự quyết định lại các dòng đó mà không nhìn câu trả lời của người làm, rồi so sánh.

| Số dòng lệch trên 10 | Kết quả |
|---|---|
| 0–2 | Đạt |
| 3–4 | Đạt có điều kiện. CN giải thích các dòng lệch; người làm tự rà lại phần của mình theo góp ý (HC 07/12 21:00) |
| ≥ 5 | Không đạt. Người làm chấm lại toàn bộ phần đó sau khi CN giải thích (HC 07/12 21:00). CN kiểm lại 10 dòng mới |

Các dòng lệch là dữ liệu để sửa quy tắc trong S2–S4. Nếu nhiều người cùng lệch ở một kiểu bình luận, CN sửa quy tắc trong tệp này và báo cả nhóm.

CN ghi kết quả từng người vào `meta/nghiem_thu.md`, theo dạng `B1 | QC 1/10 | PII 0/10 | recheck 2/10 | Đạt`.

### 8.4. Checklist của cổng G4 (NT đánh dấu trong buổi họp)

**Dữ liệu (đã qua G3)**
- [ ] `report`: không còn `!`, hoặc mỗi `!` có lý do trong `qc_log.md`
- [ ] GOLD sạch ≥ 2.500 mỗi điểm đến (tối thiểu 1.200, có lý do); POOL ≥ 10.000
- [ ] `qc --score` < 5% ở mọi điểm đến; r mỗi điểm đến đã ghi vào `qc_log.md`
- [ ] `review_pii.csv` đã duyệt hết, đã chạy `apply-review`
- [ ] `recheck --score` đã chạy; mọi dòng bất đồng có `chot` và đã áp vào candidates
- [ ] Có `meta/cleaning_stats.csv`; đã chạy `log` lần cuối, đã điền Ghi chú thủ công trong `meta/qc_log.md`; `THONG_KE_CRAWL.md` đã cập nhật
- [ ] Đã commit `meta/` bản khóa; có 3 bản sao lưu, đã kiểm tra mở lại được
- [ ] `raw/` và `private/` chỉ CN giữ; đã gỡ quyền chia sẻ các Sheet PII của người ngoài nhóm

**Từng người**

| Người | Việc phải xong |
|---|---|
| B1 | S2 + S3 Hạ Long; S4 Nha Trang; S5 Hạ Long và Sa Pa (vai A, cùng bạn trong nhóm) và Nha Trang (vai B); đăng nhập Label Studio |
| B2 | S2 + S3 Sa Pa; S4 Đà Lạt; S5 Sa Pa và Hạ Long (vai A, cùng bạn trong nhóm) và Đà Lạt (vai B); đăng nhập Label Studio |
| T1 | S2 + S3 Nha Trang; S4 Phú Quốc; S5 Nha Trang và Đà Lạt (vai A, cùng bạn trong nhóm) và Phú Quốc (vai B); đăng nhập Label Studio |
| T2 | S2 + S3 Đà Lạt; S4 Cần Thơ; S5 Đà Lạt và Nha Trang (vai A, cùng bạn trong nhóm) và Cần Thơ (vai B); đăng nhập Label Studio |
| N1 | S6; S2 + S3 Phú Quốc; S4 Sa Pa; S5 Phú Quốc và Cần Thơ (vai A, cùng bạn trong nhóm) và Sa Pa (vai B); đăng nhập Label Studio |
| N2 | S2 + S3 Cần Thơ; S4 Hạ Long; S5 Cần Thơ và Phú Quốc (vai A, cùng bạn trong nhóm) và Hạ Long (vai B); đăng nhập Label Studio |
| MH | P5: pipeline chạy hết trên dữ liệu giả, hoặc đã ghi rõ phần còn thiếu |

**Chuẩn bị**
- [ ] P1: danh sách 6 người gán nhãn + 3 người phân xử; đã gửi hướng dẫn v1.3 và 11 ví dụ
- [ ] P2: hồ sơ pháp chế/đạo đức đã nộp
- [ ] P3: lịch thầy tuần 13–14 đã xác nhận
- [ ] P4: `tasks_pilot.json` đã import; 9 tài khoản đăng nhập được; thử export thành công
- [ ] P6: GPU và ngân sách API đã xác nhận, hoặc ghi rõ ngày sẽ có
- [ ] `docs/Kế hoạch 4 tháng.xlsx` cập nhật trạng thái dòng 7–13

---

## 9. Quy tắc dùng repo GitHub và dữ liệu riêng tư

**Trên GitHub có:** code (`scripts/`), tài liệu, `meta/` (danh sách video, thống kê, biên bản), `screening/`.

**Không bao giờ có:** `.env`, `raw/`, `private/`, `clean/`, `tasks_*.json`. Các thư mục này đã nằm trong `.gitignore`.

| Ai | Được làm | Không được làm |
|---|---|---|
| CN | Chạy mọi lệnh của `scripts/vitravel_collect.py` và `scripts/screening_xlsx.py`; commit `meta/`, `screening/`, `docs/Kế hoạch 4 tháng.xlsx` | Commit `clean/` hoặc file tải về từ Sheet PII |
| B1–N2 | Pull để đọc plan và hướng dẫn. Làm việc trên Google Sheet | Chạy `vitravel_collect.py` (`init`, `search`, `finalize`, `collect`, `clean`…) bằng key riêng; sửa và push `meta/`, `screening/`, các file `.xlsx` |
| MH | Pull; dùng `scripts/validate_absa.py`; viết code benchmark trong thư mục riêng (ví dụ `benchmark/`) hoặc trên nhánh riêng, mở pull request cho CN duyệt | Sửa `scripts/` hay `meta/` khi chưa báo CN |

Lý do:

- Chạy `vitravel_collect.py` ở máy khác sẽ tạo bộ mã V/C khác, rồi push đè lên `meta/videos.jsonl` của CN.
- Git không gộp được file Excel. Hai người cùng sửa thì một bản bị mất.
- Bảng đối chiếu sang mã YouTube (`private/`) chỉ CN giữ, theo mục 2.5 của hướng dẫn v1.3.

Trước khi push, CN chạy `git status` và kiểm tra không có `raw/`, `private/`, `clean/`, `.env` trong danh sách.

