# Hướng dẫn thu thập và làm sạch dữ liệu ViTravel-ABSA

> Hướng dẫn duy nhất cho việc thu thập, đã hợp nhất bản `HUONG_DAN_THU_THAP.md` của nhóm (02/12/2026) và bản cập nhật 06/12 (mục tiêu theo miền, mục 6).

Việc đầu tiên của kế hoạch (27/11 – 10/12/2026): tìm và chốt video, thu thập bình luận, làm sạch, kiểm tra ràng buộc lấy mẫu và rút 300 bình luận gán nhãn thử, để đợt đào tạo người gán nhãn bắt đầu ngày 11/12. Sau đó (11/12/2026 – 31/01/2027), kho POOL được mở rộng song song với đợt gán nhãn (mục 6).

**Mục tiêu số bình luận thô (chưa làm sạch) mỗi miền** (2 điểm đến), theo bản 06/12:

| | Mỗi miền | Mỗi điểm đến (ước tính) | Mốc |
|---|---|---|---|
| Tập vàng thô (GOLD) | 5.000–8.000 | 2.500–4.000, từ 30–40 video, ≥ 10 kênh | 10/12/2026 |
| Tổng kho thô (GOLD + POOL) | 50.000–80.000 | 25.000–40.000, khoảng 100–150 video | 31/01/2027 |

Ngày 06/12 cả ba miền đã thu 24.000–26.000 GOLD thô, cao hơn dải trên; nghiệm thu GOLD theo ngưỡng GOLD sạch sau cap ở bảng dưới, không theo dải này (`git show 4b95e28:KE_HOACH_DU_AN.md`, mục 3).

Script `scripts/vitravel_collect.py` theo Phần II, Phần III và mục 10.7 của hướng dẫn gán nhãn v1.3, chỉ dùng thư viện chuẩn của Python 3.8 trở lên.

## Sản phẩm cần có trước 10/12

| Sản phẩm | Tiêu chí đạt |
|---|---|
| `meta/videos.jsonl` | Mỗi điểm đến 30–40 video GOLD từ **≥ 10 kênh**; không kênh nào quá 20% bình luận GOLD; trải ≥ 3 năm, đủ 4 mùa, đủ 6 loại video; POOL đủ cho ≥ 10.000 bình luận sạch |
| `clean/comments_clean.jsonl` | Đã làm sạch, che thông tin cá nhân, duyệt hết `review_pii.csv`; tỷ lệ quyết định sai trong kiểm tra mẫu < 5%; mỗi điểm đến ≥ 2.500 bình luận sạch trong GOLD (tối thiểu 1.200) |
| Thống kê làm sạch | `meta/cleaning_stats.csv`, lệnh `report` không còn cảnh báo (hoặc có lý do ghi lại), biên bản `meta/qc_log.md` |

## Lịch

| Ngày | Việc |
|---|---|
| 28/11 – 01/12 | Bước 1: tìm video ứng viên |
| 01 – 03/12 | Bước 2: sàng lọc, chốt video, tìm bổ sung cho điểm đến thiếu |
| 03 – 06/12 | Bước 3: thu thập bình luận |
| 06 – 09/12 | Bước 4: làm sạch, kiểm tra mẫu, che thông tin cá nhân |
| 09 – 10/12 | Bước 5: `report`, bổ sung chỗ thiếu, rút mẫu gán nhãn thử; nghiệm thu, bàn giao |
| 11/12/2026 – 31/01/2027 | Mục 6: mở rộng kho POOL lên 50.000–80.000 bình luận thô mỗi miền, song song với đợt gán nhãn |

## 0. Chuẩn bị (một lần)

1. Vào Google Cloud Console, tạo project, bật **YouTube Data API v3**, tạo **API key**.
2. Đặt key vào biến môi trường, hoặc dòng `YT_API_KEY=...` trong tệp `.env` của thư mục làm việc (`.env` đã nằm trong `.gitignore`, không đưa lên GitHub):
   - macOS/Linux: `export YT_API_KEY=...`
   - Windows (cmd): `set YT_API_KEY=...`
3. Mọi script nằm trong `scripts/` và phải ở cùng nhau (`scripts/vitravel_collect.py` dùng `scripts/validate_absa.py`). Chạy mọi lệnh **từ thư mục gốc của repo**: các thư mục dữ liệu `meta/`, `raw/`, `clean/`, `private/` và `config.json` được tạo ở thư mục đang đứng:

```
python scripts/vitravel_collect.py init
```

Lệnh này tạo `config.json` (điểm đến, từ khóa, hạn mức) và các thư mục:

| Thư mục | Nội dung | Ai được xem |
|---|---|---|
| `meta/` | `candidates.csv`, `videos.jsonl`, `cleaning_stats.csv`, `qc_log.md` | Cả nhóm |
| `clean/` | Bình luận đã làm sạch, mẫu kiểm tra, mẫu gán nhãn thử | Cả nhóm |
| `raw/` | Bình luận gốc từ API | Chỉ chủ nhiệm |
| `private/` | Bảng đối chiếu mã nội bộ ↔ mã YouTube, tiêu đề/mô tả video, bản che tay, hạn mức đã dùng | Chỉ chủ nhiệm |

**Hạn mức:** mặc định 10.000 đơn vị/ngày. Một trang tìm kiếm tốn 100 đơn vị; một trang bình luận (100 bình luận) hoặc thông tin video tốn 1 đơn vị. Google đặt lại hạn mức lúc 0 giờ giờ Thái Bình Dương, tức khoảng **15:00 giờ Việt Nam**. Script đếm theo mốc này, dừng trước khi vượt và lưu phần đã làm; chạy lại sau 15:00 sẽ tiếp tục từ chỗ dừng. Không tạo thêm API key hay project để lấy thêm hạn mức (chính sách của Google không cho phép).

## 1. Tìm video ứng viên (28/11 – 01/12)

Mỗi điểm đến × 8 từ khóa × 2 trang ≈ 1.600 đơn vị; 6 điểm đến ≈ 9.600, gần hết hạn mức một ngày. Chia hai lượt, làm Hạ Long và Cần Thơ trước vì có nguy cơ thiếu dữ liệu:

```
# Lượt 1 (sau 15:00 ngày thứ nhất)
python scripts/vitravel_collect.py search --dest HALONG CANTHO SAPA NHATRANG --pages 2
# Lượt 2 (sau 15:00 ngày thứ hai)
python scripts/vitravel_collect.py search --dest DALAT PHUQUOC --pages 2
```

Hạn mức còn lại của lượt 2 dùng để tìm bổ sung cho điểm đến ít kênh:

- **Theo địa danh cụ thể**, ví dụ:

  ```
  python scripts/vitravel_collect.py search --dest HALONG --keywords "vịnh Hạ Long" "Bãi Cháy" "Tuần Châu"
  python scripts/vitravel_collect.py search --dest CANTHO --keywords "chợ nổi Cái Răng" "bến Ninh Kiều" "ăn gì Cần Thơ"
  ```

  Từ khóa địa danh dễ kéo về toàn video tham quan; cân lại bằng từ khóa ẩm thực, lưu trú.

- **Theo từng năm**, khi video dồn vào 1–2 năm gần đây. Tốn thêm 100 đơn vị mỗi năm cho mỗi từ khóa, nên chỉ dùng 1–2 từ khóa:

  ```
  python scripts/vitravel_collect.py search --dest HALONG --keywords "du lịch" --by-year 2019 2026
  ```

Kết quả nằm trong `meta/candidates.csv`. Chạy `search` nhiều lần không tạo dòng trùng.

## 2. Sàng lọc và chốt video (01 – 03/12)

### Mở `candidates.csv` đúng cách

**Cách làm của nhóm (chia 3 nhóm theo miền, cần `pip install openpyxl`):**

```
python scripts/screening_xlsx.py export     # tạo screening/sang_loc_video.xlsx, đã bỏ Shorts và video không có bình luận
```

File có trang Hướng dẫn, trang Tiến độ (tự kiểm tiêu chí GOLD cho cả 6 điểm đến) và một trang cho mỗi điểm đến, kèm danh sách thả xuống. Mỗi nhóm chỉ điền 2 trang của mình, **không sửa cột `url`, `youtube_id`, `destination`** (trừ khi video thực ra thuộc điểm đến khác). Khi nhận lại các bản sao, chép hết vào `screening/` rồi chạy:

```
python scripts/screening_xlsx.py import     # ghi keep/destination/video_type/data_tier/note về meta/candidates.csv
```

Dòng chưa xem không ghi đè bản khác. Nếu sửa trực tiếp `candidates.csv` thay vì dùng file xlsx, mở đúng cách như dưới đây.

Nhấp đúp mở bằng Excel có thể biến mã video thành số/ngày và làm lỗi tiếng Việt. Dùng một trong hai cách:

- Excel: **Data → From Text/CSV**, chọn mã **65001: Unicode (UTF-8)**, bấm Transform Data và đặt tất cả cột là **Text**. Khi lưu, chọn **CSV UTF-8 (Comma delimited)**.
- Hoặc mở bằng Google Sheets, sau đó File → Download → CSV.

Không đổi tên hay thứ tự cột.

### Các cột cần điền

| Cột | Điền | Quy tắc (mục 2.2, 2.4.5) |
|---|---|---|
| `keep` | `Y` (giữ) hoặc `N`/để trống (loại) | Giữ video tiếng Việt, tập trung vào một điểm đến, có bình luận |
| `destination` | Sửa nếu video thực ra nói về điểm đến khác | HALONG, SAPA, NHATRANG, DALAT, PHUQUOC, CANTHO |
| `video_type` | Một trong 6 loại | VLOG, DESTINATION_REVIEW, FOOD_REVIEW, ACCOMMODATION_REVIEW, TRAVEL_GUIDE, CULTURE |
| `data_tier` | `GOLD` hoặc `POOL` | Xem cách chọn GOLD bên dưới |
| `note` | Lý do loại hoặc chỗ phân vân | Bắt đầu bằng mã lý do để đếm được: `OFF_TOPIC`, `NOT_VI`, `WRONG_DEST`, `MULTI_DEST`, `NO_SPEECH`, `NO_COMMENTS`, `DUPLICATE`, `UNSURE`; sau đó ghi tự do |

### Cách làm nhanh

1. Sắp xếp theo `destination`, rồi `channel`, để thấy video cùng kênh.
2. **Loại trước, xem sau:** để trống `keep` với video không phải tiếng Việt, gộp nhiều tỉnh, có ghi chú "ngắn (Shorts?)", hoặc `comment_count` < 20.
3. Video còn lại: mở `url`, xem lướt khoảng 1 phút để xác nhận nội dung tập trung vào một điểm đến; điền `keep`, `video_type`, `data_tier`.

### Chọn GOLD theo độ đa dạng, không theo độ nổi tiếng

- Mỗi kênh tối đa 3–4 video GOLD; ≥ 10 kênh mỗi điểm đến.
- Video GOLD của mỗi điểm đến phải trải ≥ 3 năm đăng, có đủ 4 mùa (theo tháng đăng: xuân 3–5, hạ 6–8, thu 9–11, đông 12–2) và đủ 6 loại video. Khi chọn, đếm xem các video GOLD đã chọn còn thiếu năm, mùa hay loại nào; giữa hai video tương đương, chọn video lấp được chỗ thiếu đó.

  *Ví dụ (Đà Lạt):* đã chọn 25 video GOLD, tất cả đăng 2024–2025, không có video đăng tháng 6–8, chưa có video về homestay/khách sạn. Còn hai ứng viên: A là vlog đăng 3/2025, B là review homestay đăng 7/2022. Chọn **B**, vì một video bù được cả ba chỗ thiếu (thêm năm 2022, mùa hạ, loại ACCOMMODATION_REVIEW); A không thêm gì mới nên xếp vào POOL.

  Không cần đếm thật chính xác lúc chọn: trang Tiến độ của file sàng lọc đếm sẵn; sau `finalize`, lệnh `report` sẽ in cụ thể còn thiếu năm, mùa hay loại nào (bước 5).
- Tổng `comment_count` của video GOLD nên ≥ 4.000 mỗi điểm đến, vì làm sạch sẽ loại bớt.
- Video kênh lớn, rất nhiều bình luận: xếp vào POOL.
- Còn lại (đạt yêu cầu nhưng không chọn GOLD): POOL.

### Hai người cùng làm

Người A là nhóm đã sàng lọc điểm đến đó. Người B xem lại khoảng 20% video mà A đã xem, cùng mọi video A ghi phân vân (`?` hoặc mã `UNSURE` trong `note`). Số ca bất đồng được đưa vào `qc_log.md`.

1. Rút mẫu cho người B:

   ```
   python scripts/vitravel_collect.py recheck
   ```

   Script chỉ rút từ video đã được xem (`keep` = Y hoặc N), ghi vào `meta/recheck.csv` theo từng điểm đến. Cột `a_*` là quyết định của A; cột `b_*` để trống.
2. **Người B là người của nhóm khác:** nhóm Bắc xem lại phần của nhóm Trung, Trung xem lại phần của Nam, Nam xem lại phần của Bắc. Mở `meta/recheck.csv` (như cách ở trên), **ẩn các cột `a_*`** để không bị ảnh hưởng, rồi điền:
   - `b_keep`: `Y` hoặc `N`. Bắt buộc, kể cả khi loại.
   - `b_video_type`, `b_data_tier`: chỉ điền khi `b_keep` = `Y`.
   - `b_note`: lý do, nếu cần.
3. Lưu UTF-8, rồi đếm bất đồng:

   ```
   python scripts/vitravel_collect.py recheck --score
   ```

   Lệnh in số ca bất đồng về giữ/loại, loại video và GOLD/POOL, rồi lưu vào `meta/recheck_score.json` cho lệnh `log`.
4. A và B cùng xem các dòng bất đồng và thống nhất. Sửa lại file sàng lọc rồi chạy `scripts/screening_xlsx.py import`, hoặc sửa thẳng `candidates.csv`. Sau đó chạy lại `finalize`. Tệp `recheck.csv` chỉ dùng để đếm, không dùng khi chốt.

Không chạy lại `recheck` sau khi B đã điền: script sẽ từ chối. Chỉ dùng `--force` khi muốn rút mẫu mới.

### Chốt

```
python scripts/vitravel_collect.py finalize
```

`finalize` dùng thông tin video trong `private/video_info.json` do lệnh `search` tạo ra. Nếu chạy trên máy khác hoặc thư mục `private/` trống, script tự lấy lại thông tin cho các video `keep` = Y qua API, tốn 1 đơn vị cho mỗi 50 video. Vì vậy cần có API key.

Script kiểm tra các cột, báo dòng điền sai, gán mã `V001…` cho video và `CH001…` cho kênh, ghi `meta/videos.jsonl` đúng 11 trường của mục 3.4. Có thể sửa `candidates.csv` và chạy lại `finalize` nhiều lần; mã đã cấp được giữ nguyên.

**Mốc 03/12:** nếu Hạ Long hoặc Cần Thơ vẫn dưới 10 kênh GOLD, dùng điểm dự phòng cùng miền (`NINHBINH` cho miền Bắc, `HCMC` cho miền Nam; miền Trung là `HUE`) và báo để cập nhật hướng dẫn gán nhãn và `scripts/validate_absa.py`.

## 3. Thu thập bình luận (03 – 06/12)

```
python scripts/vitravel_collect.py collect --tier GOLD    # thu GOLD trước (khoảng 850–3.400 đơn vị), chạy clean + report để đo sớm
python scripts/vitravel_collect.py collect                # sau đó thu phần còn lại (POOL)
```

- Lấy bình luận cấp cao nhất và toàn bộ bình luận trả lời; mặc định tối đa 3.000 bình luận mỗi video (`--max-per-video` để đổi). Mỗi trang 100 bình luận tốn 1 đơn vị, thêm 1 đơn vị cho mỗi bình luận có hơn 5 trả lời. Với danh sách đã chốt (203 GOLD, 1.286 POOL, khoảng 200.000 bình luận theo `comment_count`) ước tính 3.000–11.600 đơn vị, tức 1–2 ngày hạn mức.
- **Không lưu** tên hiển thị, ảnh đại diện, đường dẫn kênh của người bình luận.
- Lưu tiêu đề, mô tả video vào `private/video_context.jsonl`; ghi `collected_date` vào `videos.jsonl`.
- Hết hạn mức giữa chừng: chạy lại sau 15:00, script bỏ qua video đã thu (video đang thu dở được thu lại từ đầu).
- Video tắt bình luận hoặc đã bị xóa được bỏ qua và báo trên màn hình. Nếu vì vậy một điểm đến bị thiếu, chuyển thêm video từ POOL lên GOLD, chạy lại `finalize` rồi `collect` (chỉ lấy video mới).

## 4. Làm sạch và kiểm tra (06 – 09/12)

### Làm sạch

```
python scripts/vitravel_collect.py clean
```

| Quyết định | Trường hợp |
|---|---|
| Loại | Bình luận thu thập trùng; bình luận dài dán lại trong cùng video; đoạn dài (≥ 30 ký tự) dán ở ≥ 3 video; quảng cáo, rủ đăng ký kênh, kiếm tiền; quảng cáo dịch vụ du lịch kèm liên hệ; chỉ có đường dẫn; chủ yếu bằng ngôn ngữ khác; chuỗi vô nghĩa |
| Giữ | Bình luận ngắn, chỉ có emoji, lời chào, câu hỏi, không dấu, teencode, phương ngữ; bình luận ngắn giống nhau của nhiều người ("Đẹp quá") |
| Giữ, che tự động | Số điện thoại → `[PHONE]`, email → `[EMAIL]`, `@tên_người_dùng` ở đầu bình luận trả lời → `[USER]` |
| Giữ, cần xem tay | Có thể chứa tên người hoặc địa chỉ → `clean/review_pii.csv` |

Tệp đầu ra:

- `clean/comments_clean.jsonl`: bình luận đã làm sạch, mã `C000001…`, kèm tiêu đề và mô tả video.
- `clean/removed_for_qc.csv`: bình luận bị loại và lý do (`duplicate`, `repeat_in_video`, `repeat_across_videos`, `link_only`, `spam_ads`, `travel_ad_contact`, `other_language`, `gibberish`, `empty`).
- `clean/review_pii.csv`: bình luận cần xem tay.
- `meta/cleaning_stats.csv`: số bình luận gốc, giữ lại, bị loại theo từng lý do và số đã che (`pii_masked`), theo từng điểm đến.

**Bình luận "vô tri" không bị loại.** Bình luận ngắn, emoji, điểm danh, nói về vlogger vẫn được giữ (mục 10.7) và gán nhãn là không có khía cạnh. Chúng không làm giảm số bình luận sạch mà làm giảm tỷ lệ bình luận có khía cạnh (r). Không thêm luật để xóa chúng: tập kiểm tra phải giữ đúng phân bố thật. Để biết sớm r, sau khi `clean` mỗi nhóm đọc nhanh 100 bình luận GOLD của điểm đến mình và đếm số bình luận có khía cạnh; video mà phần lớn bình luận chỉ nói về vlogger thì đổi xuống POOL, lấy video POOL có bình luận trải nghiệm lên thay.

### Kiểm tra mẫu

```
python scripts/vitravel_collect.py qc
```

Lệnh rút ngẫu nhiên 100 bình luận bị loại và 100 bình luận được giữ mỗi điểm đến vào `clean/qc_sample.csv`. Nhóm thường làm trên Google Sheet chung (`git show 4b95e28:KE_HOACH_DEN_10-12.md`, quy trình S1–S2). Với mỗi dòng:

- Đánh `x` vào cột **`done`** cho **mọi** dòng đã đọc. Dòng thiếu `done` không được tính và bị `qc --score` báo "chưa chấm".
- Với dòng `kept`, đánh `x` vào cột **`aspect`** nếu bình luận nhắc ít nhất một khía cạnh của điểm đến. `qc --score` dùng cột này để in tỷ lệ r.
- Đánh `x` vào cột **`wrong`** cho các ca quyết định sai:

- bình luận thật về du lịch bị loại, hoặc
- quảng cáo, rác vẫn được giữ.

Lưu UTF-8, rồi tính tỷ lệ sai:

```
python scripts/vitravel_collect.py qc --score
```

Nếu một dòng có dấu `!` (tỷ lệ sai ≥ 5%), xem lý do loại bị sai nhiều nhất ở cuối kết quả, sửa quy tắc tương ứng trong script (`ADS_RE`, `CONTACT_RE`, `SELL_RE` hoặc danh sách từ), chạy lại `clean`, rồi `qc --force` để rút mẫu mới và kiểm tra lại. Mã bình luận và bản che tay được giữ nguyên khi chạy lại `clean`.

### Che thông tin cá nhân

Trong `clean/review_pii.csv`, đánh `x` vào cột **`done`** cho **mọi** dòng đã xem, rồi điền bản đã che vào cột `masked_text` nếu cần. Dòng có `done` mà `masked_text` để trống nghĩa là "đã xem, không cần che". Dòng này không quay lại `review_pii.csv` ở lần chạy sau. Đã duyệt hết khi `apply-review` báo **0 bình luận cần xem tay**.

- Che tên người thường bằng `[PERSON]`, địa chỉ nhà riêng bằng `[ADDRESS]`.
- **Giữ nguyên** tên quán, khách sạn, địa danh, thương hiệu: đó là khía cạnh cần gán nhãn.
- Dòng không cần che: để trống `masked_text` nhưng vẫn đánh `x` vào `done`.

Lưu file, rồi chạy:

```
python scripts/vitravel_collect.py apply-review
```

Các bản che tay được lưu vào `private/manual_masks.json` và tự áp dụng lại mỗi lần chạy `clean` (`apply-review` chính là chạy lại `clean`).

## 5. Kiểm tra ràng buộc, thống kê và mẫu gán nhãn thử (09 – 10/12)

### Kiểm tra ràng buộc lấy mẫu

```
python scripts/vitravel_collect.py report
```

Lệnh in số video GOLD/POOL, số kênh, tỷ lệ kênh lớn nhất, số năm, số mùa, số bình luận và các loại video còn thiếu của từng điểm đến. Mỗi dòng `!` là một việc cần xử lý:

| Cảnh báo | Cách xử lý |
|---|---|
| Ít hơn 10 kênh | Tìm thêm theo địa danh hoặc theo năm; đưa video của kênh mới lên GOLD |
| Một kênh chiếm > 20% | Chuyển bớt video của kênh đó sang POOL (`report` đã tính mỗi video tối đa 150 bình luận GOLD) |
| Chưa đủ 3 năm hoặc 4 mùa | Tìm theo năm; chọn video theo tháng đăng |
| Thiếu loại video | Tìm bằng từ khóa đúng loại: "homestay", "resort" cho lưu trú; "ẩm thực", "ăn gì" cho ẩm thực |
| Bình luận GOLD < 2.500 | Làm lần lượt: (1) xem `qc` có loại nhầm không, sửa quy tắc rồi chạy lại `clean`; (2) đổi video POOL nhiều bình luận sang GOLD, tối đa 40 video, giữ ràng buộc kênh/năm/mùa/loại (bình luận đã thu, không tốn hạn mức); (3) tìm thêm video theo năm hoặc địa danh; (4) dùng điểm dự phòng hoặc ghi lý do trong `qc_log.md`. Không nâng mức 150 bình luận/video. Tối thiểu cần 1.200 |
| POOL < 10.000 bình luận | Thêm video POOL; không cần cân bằng như GOLD |

Sau mỗi thay đổi, chạy lại theo thứ tự: `finalize` → `collect` → `clean` → `report`.

### Thống kê làm sạch và biên bản

`meta/cleaning_stats.csv` có số bình luận gốc, giữ lại, số bị loại theo từng lý do (trùng, đường dẫn, quảng cáo, spam lặp, ngôn ngữ khác, vô nghĩa, rỗng) và số đã che, theo từng điểm đến. Đây là số liệu cho bảng thống kê ở mục 3 của bài 1.

Biên bản `meta/qc_log.md` do script tạo. Bài báo cần các thông tin trong đó để mô tả quy trình:

```
python scripts/vitravel_collect.py log
```

Lệnh tổng hợp từ các kết quả đã có:

- khoảng ngày thu thập;
- số video ứng viên, đã xem, được giữ, GOLD, POOL và số kênh GOLD mỗi điểm đến;
- số ca bất đồng giữa hai người sàng lọc (từ `recheck --score`);
- bảng thống kê làm sạch và số bình luận che tay;
- tỷ lệ quyết định sai trong kiểm tra mẫu (từ `qc --score`);
- kết quả `report`.

Phần nào chưa có dữ liệu sẽ ghi "Chưa có". Có thể chạy `log` bất cứ lúc nào; mỗi lần chạy, phần tự động được cập nhật.

Cuối tệp có mục **Ghi chú thủ công** để tự điền những gì script không biết: quy tắc làm sạch đã sửa và lý do, các cảnh báo `report` được chấp nhận và lý do, điểm đến dự phòng (nếu có). Chạy lại `log` không ghi đè mục này.

### Rút mẫu gán nhãn thử

Rút 300 bình luận **từ video GOLD** (cùng phân bố với tập kiểm tra), phân tầng theo điểm đến và loại video, tối đa 10 bình luận mỗi video (`--seed` mặc định 42):

```
python scripts/vitravel_collect.py pilot --n 300
python scripts/absa_labelstudio.py tasks --comments clean/pilot_300.jsonl --videos meta/videos.jsonl --out tasks_pilot.json
```

Import `tasks_pilot.json` vào Label Studio cho đợt đào tạo bắt đầu 11/12.

## 6. Mở rộng kho POOL (11/12/2026 – 31/01/2027)

> **Chưa chạy được trên repo.** `channel-scan` và `autoscreen` chỉ có trong script bản 05/12 (đã xóa khỏi repo 21/12; lấy lại bằng `git show 2fd14e5:docs/ViTravel_thu_thap_du_lieu_0512.zip > bk.zip`), bản đó dùng `raw/V*.jsonl`, sơ đồ ID và cột CSV khác repo. Port hai lệnh vào `scripts/vitravel_collect.py`, thử `autoscreen --dry-run` trên bản sao và khóa GOLD trước khi chạy thật (xem `git show 4b95e28:KE_HOACH_DU_AN.md`, mục 3).

POOL là kho chưa gán nhãn, phục vụ mục tiêu 2–3. Không cần xem từng video như GOLD, nên phần lớn việc được tự động.

### 6.1. Quét video theo kênh (`channel-scan`)

Lấy danh sách toàn bộ video của một kênh chỉ tốn **1 đơn vị cho 50 video**, rẻ hơn tìm kiếm khoảng 100 lần. Script giữ những video có tên **đúng một** điểm đến trong tiêu đề (nhận cả viết không dấu: "Da Lat", "Phu Quoc", và một số địa danh: "Bãi Cháy", "Tuần Châu", "Fansipan", "Cái Răng", "Ninh Kiều").

```
# quét các kênh đã có ít nhất 2 video ứng viên trong candidates.csv
python scripts/vitravel_collect.py channel-scan --from-candidates --min-candidates 2
# thêm kênh chị biết (mã UC... hoặc @handle)
python scripts/vitravel_collect.py channel-scan --channels @tenkenh1 @tenkenh2 UCxxxxxxxxxxxxxxxx
# chỉ lấy video của một số điểm đến
python scripts/vitravel_collect.py channel-scan --from-candidates --dest CANTHO SAPA
```

- Mỗi kênh xét tối đa 1.000 video gần nhất (`--max-per-channel`).
- Kênh đã quét được ghi trong `private/scanned_channels.json` và bỏ qua ở lần sau (`--rescan` để quét lại).
- Video mới vào `meta/candidates.csv` với cột `queries` = `channel-scan`.
- Để tìm thêm kênh mới, vẫn dùng `search` (mục 1) với từ khóa mới; kênh nào xuất hiện thì lần `channel-scan --from-candidates` sau sẽ quét.

### 6.2. Sàng lọc POOL tự động (`autoscreen`)

```
python scripts/vitravel_collect.py autoscreen --dry-run    # chỉ đếm, chưa ghi
python scripts/vitravel_collect.py autoscreen
```

Chỉ xét các dòng **chưa ai điền** (`keep`, `data_tier`, `note` đều trống); dòng đã sàng lọc tay không bị đụng tới. Video được giữ vào POOL nếu:

- không tắt bình luận, dài ≥ 60 giây, có ≥ 10 bình luận (`--min-comments` để đổi);
- tiêu đề nêu đúng một điểm đến (sửa cột `destination` theo tiêu đề nếu khác);
- tiêu đề là tiếng Việt.

Video được giữ: `keep` = Y, `data_tier` = POOL, `note` = `auto`, `video_type` đoán từ tiêu đề (homestay/resort → lưu trú; quán/món/ăn gì → ẩm thực; kinh nghiệm/lịch trình → hướng dẫn; lễ hội/chùa/văn hóa → văn hóa; review/đánh giá → review điểm đến; còn lại → vlog). Video bị loại có `note` = `auto-loại: <lý do>`; video có tiêu đề tiếng nước ngoài có thể xem tay rồi giữ lại nếu muốn.

Loại video đoán từ tiêu đề chỉ dùng cho POOL. Muốn đưa một video `auto` lên GOLD: xem video, sửa `data_tier` = GOLD, kiểm tra `video_type`, xóa chữ `auto` trong `note`.

Khi chạy `recheck` (mục 2), mẫu của người B có cả video `auto`, nên số bất đồng cũng cho biết độ chính xác của sàng lọc tự động.

### 6.3. Thu thập và kiểm tra

Sau mỗi đợt mở rộng: `finalize` → `collect` → `clean` → `report` → `log`. Lệnh `collect` chỉ lấy video mới. Theo dõi số bình luận thô theo miền cho tới khi mỗi miền đạt 50.000–80.000 (`report` hiện hành chỉ báo theo điểm đến: cộng hai điểm đến của miền).

Chi phí ước tính cho 3 miền (khoảng 240.000 bình luận thô): quét kênh vài trăm đơn vị, thu bình luận khoảng 2.500–3.500 đơn vị; tức 1–2 ngày hạn mức. Google có biểu mẫu xin tăng hạn mức YouTube API (thường chờ vài tuần), nhưng với cách trên thì hạn mức mặc định đã đủ.

## Nghiệm thu (10/12)

- [ ] `report` không còn dòng `!`, hoặc các dòng còn lại đã ghi lý do trong `qc_log.md`
- [ ] `qc --score`: tỷ lệ sai < 5% cho mọi điểm đến
- [ ] `review_pii.csv` đã duyệt hết và đã chạy `apply-review`
- [ ] `recheck --score` đã chạy; các ca bất đồng đã thống nhất
- [ ] Có `meta/cleaning_stats.csv`; đã chạy `log` lần cuối và điền mục Ghi chú thủ công trong `meta/qc_log.md`
- [ ] `tasks_pilot.json` đã import vào Label Studio
- [ ] `raw/` và `private/` chỉ chủ nhiệm giữ, không chia sẻ
- [ ] Cập nhật trạng thái việc này trong bảng kế hoạch thành "Hoàn thành"

## Lưu ý khi phát hành dữ liệu sau này

- Văn bản đã che (`[PHONE]`, `[EMAIL]`, `[USER]` và các bản che tay) khác với văn bản gốc trên YouTube. Script tải lại dữ liệu khi phát hành phải áp dụng lại đúng hàm `mask_pii` và các bản che tay trong `private/manual_masks.json` trước khi so mã băm.
- Không chia sẻ thư mục `raw/` và `private/`. Khi phát hành chỉ dùng mã YouTube gốc của các bình luận trong bộ dữ liệu, theo chính sách ở mục 2.6.
