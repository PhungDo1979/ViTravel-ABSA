# Hướng dẫn thu thập và làm sạch dữ liệu ViTravel-ABSA

Việc đầu tiên của kế hoạch (27/11 – 10/12/2026): tìm và chốt video, thu thập bình luận, làm sạch, kiểm tra ràng buộc lấy mẫu và rút 300 bình luận gán nhãn thử, để đợt đào tạo người gán nhãn bắt đầu ngày 11/12. Sau đó (12/2026 – 01/2027), kho POOL được mở rộng song song với đợt gán nhãn (mục 6).

**Mục tiêu số bình luận thô (chưa làm sạch) mỗi miền** (2 điểm đến):

| | Mỗi miền | Mỗi điểm đến (ước tính) | Mốc |
|---|---|---|---|
| Tập vàng thô (GOLD) | 5.000–8.000 | 2.500–4.000, từ 30–40 video, ≥ 10 kênh | 10/12/2026 |
| Tổng kho thô (GOLD + POOL) | 50.000–80.000 | 25.000–40.000, khoảng 100–150 video | 31/01/2027 |

Tập vàng thô 2.500–4.000 mỗi điểm đến còn khoảng 1.700–2.800 bình luận sau làm sạch: đủ cam kết 1.200 và gần mức 2.500 bình luận gán nhãn. Không gán nhãn vượt khoảng 2.500 bình luận mỗi điểm đến, để kịp nộp bài 1 trước 31/03/2027. Trong một miền có thể lệch giữa hai điểm đến (ví dụ Cần Thơ ít hơn Phú Quốc), miễn tổng miền đạt mục tiêu.

Script `vitravel_collect.py` theo Phần II, Phần III và mục 10.7 của hướng dẫn gán nhãn v1.3, chỉ dùng thư viện chuẩn của Python 3.8 trở lên.

## Sản phẩm cần có trước 10/12

| Sản phẩm | Tiêu chí đạt |
|---|---|
| `meta/videos.jsonl` | Mỗi điểm đến 30–40 video GOLD từ **≥ 10 kênh**; không kênh nào quá 20% bình luận GOLD; trải ≥ 3 năm, đủ 4 mùa, đủ 6 loại video; GOLD đạt 5.000–8.000 bình luận thô mỗi miền. POOL chưa cần đủ (mở rộng ở mục 6) |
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
| 11/12/2026 – 31/01/2027 | Mục 6: mở rộng kho POOL lên 50.000–80.000 bình luận thô mỗi miền (song song với đợt gán nhãn) |

## 0. Chuẩn bị (một lần)

1. Vào Google Cloud Console, tạo project, bật **YouTube Data API v3**, tạo **API key**.
2. Đặt key vào biến môi trường (không ghi key vào file, không đưa lên GitHub):
   - macOS/Linux: `export YT_API_KEY=...`
   - Windows (cmd): `set YT_API_KEY=...`
3. Đặt `vitravel_collect.py`, `validate_absa.py`, `absa_labelstudio.py` trong cùng một thư mục làm việc, rồi chạy:

```
python vitravel_collect.py init
```

Lệnh này tạo `config.json` (điểm đến, từ khóa, hạn mức) và các thư mục:

| Thư mục | Nội dung | Ai được xem |
|---|---|---|
| `meta/` | `candidates.csv`, `videos.jsonl`, `cleaning_stats.csv`, `qc_log.md` | Cả nhóm |
| `clean/` | Bình luận đã làm sạch, mẫu kiểm tra, mẫu gán nhãn thử | Cả nhóm |
| `raw/` | Bình luận gốc từ API | Chỉ chủ nhiệm |
| `private/` | Bảng đối chiếu mã nội bộ ↔ mã YouTube, tiêu đề/mô tả video, bản che tay, hạn mức đã dùng | Chỉ chủ nhiệm |

**Hạn mức:** mặc định 10.000 đơn vị/ngày. Một trang tìm kiếm tốn 100 đơn vị; một trang danh sách video của kênh (50 video), một trang bình luận (100 bình luận) hoặc thông tin video tốn 1 đơn vị. Google đặt lại hạn mức lúc 0 giờ giờ Thái Bình Dương, tức khoảng **15:00 giờ Việt Nam**. Script đếm theo mốc này, dừng trước khi vượt và lưu phần đã làm; chạy lại sau 15:00 sẽ tiếp tục từ chỗ dừng. Không tạo thêm API key hay project để lấy thêm hạn mức (chính sách của Google không cho phép).

## 1. Tìm video ứng viên (28/11 – 01/12)

Mỗi điểm đến × 8 từ khóa × 2 trang ≈ 1.600 đơn vị; 6 điểm đến ≈ 9.600, gần hết hạn mức một ngày. Chia hai lượt, làm Hạ Long và Cần Thơ trước vì có nguy cơ thiếu dữ liệu:

```
# Lượt 1 (sau 15:00 ngày thứ nhất)
python vitravel_collect.py search --dest HALONG CANTHO SAPA NHATRANG --pages 2
# Lượt 2 (sau 15:00 ngày thứ hai)
python vitravel_collect.py search --dest DALAT PHUQUOC --pages 2
```

Hạn mức còn lại của lượt 2 dùng để tìm bổ sung cho điểm đến ít kênh:

- **Theo địa danh cụ thể**, ví dụ:

  ```
  python vitravel_collect.py search --dest HALONG --keywords "vịnh Hạ Long" "Bãi Cháy" "Tuần Châu"
  python vitravel_collect.py search --dest CANTHO --keywords "chợ nổi Cái Răng" "bến Ninh Kiều" "ăn gì Cần Thơ"
  ```

  Từ khóa địa danh dễ kéo về toàn video tham quan; cân lại bằng từ khóa ẩm thực, lưu trú.

- **Theo từng năm**, khi video dồn vào 1–2 năm gần đây. Tốn thêm 100 đơn vị mỗi năm cho mỗi từ khóa, nên chỉ dùng 1–2 từ khóa:

  ```
  python vitravel_collect.py search --dest HALONG --keywords "du lịch" --by-year 2019 2026
  ```

Kết quả nằm trong `meta/candidates.csv`. Chạy `search` nhiều lần không tạo dòng trùng.

## 2. Sàng lọc và chốt video (01 – 03/12)

### Mở `candidates.csv` đúng cách

Nhấp đúp mở bằng Excel có thể biến mã video thành số/ngày và làm lỗi tiếng Việt. Dùng một trong hai cách:

- Excel: **Data → From Text/CSV**, chọn mã **65001: Unicode (UTF-8)**, bấm Transform Data và đặt tất cả cột là **Text**. Khi lưu, chọn **CSV UTF-8 (Comma delimited)**.
- Hoặc mở bằng Google Sheets, sau đó File → Download → CSV.

Không đổi tên hay thứ tự cột.

### Các cột cần điền

| Cột | Điền | Quy tắc (mục 2.2, 2.4.5) |
|---|---|---|
| `keep` | `Y` hoặc để trống | Giữ video tiếng Việt, tập trung vào một điểm đến, có bình luận |
| `destination` | Sửa nếu video thực ra nói về điểm đến khác | HALONG, SAPA, NHATRANG, DALAT, PHUQUOC, CANTHO |
| `video_type` | Một trong 6 loại | VLOG, DESTINATION_REVIEW, FOOD_REVIEW, ACCOMMODATION_REVIEW, TRAVEL_GUIDE, CULTURE |
| `data_tier` | `GOLD` hoặc `POOL` | Xem cách chọn GOLD bên dưới |
| `note` | Ghi chú tự do | Ghi lý do khi phân vân hoặc khi hai người bất đồng |

### Cách làm nhanh

1. Sắp xếp theo `destination`, rồi `channel_title`, để thấy video cùng kênh.
2. **Loại trước, xem sau:** để trống `keep` với video không phải tiếng Việt, gộp nhiều tỉnh, có ghi chú "ngắn (Shorts?)", hoặc `comment_count` < 20.
3. Video còn lại: mở `url`, xem lướt khoảng 1 phút để xác nhận nội dung tập trung vào một điểm đến; điền `keep`, `video_type`, `data_tier`.

### Chọn GOLD theo độ đa dạng, không theo độ nổi tiếng

- Mỗi kênh tối đa 3–4 video GOLD; ≥ 10 kênh mỗi điểm đến.
- Video GOLD của mỗi điểm đến phải trải ≥ 3 năm đăng, có đủ 4 mùa (theo tháng đăng: xuân 3–5, hạ 6–8, thu 9–11, đông 12–2) và đủ 6 loại video. Khi chọn, đếm xem các video GOLD đã chọn còn thiếu năm, mùa hay loại nào; giữa hai video tương đương, chọn video lấp được chỗ thiếu đó.

  *Ví dụ (Đà Lạt):* đã chọn 25 video GOLD, tất cả đăng 2024–2025, không có video đăng tháng 6–8, chưa có video về homestay/khách sạn. Còn hai ứng viên: A là vlog đăng 3/2025, B là review homestay đăng 7/2022. Chọn **B**, vì một video bù được cả ba chỗ thiếu (thêm năm 2022, mùa hạ, loại ACCOMMODATION_REVIEW); A không thêm gì mới nên xếp vào POOL.

  Không cần đếm thật chính xác lúc chọn: sau `finalize` → `collect` → `clean`, lệnh `report` sẽ in cụ thể còn thiếu năm, mùa hay loại nào (bước 5).
- Tổng `comment_count` của video GOLD nên ≥ 4.000 mỗi điểm đến, vì làm sạch sẽ loại bớt.
- Video kênh lớn, rất nhiều bình luận: xếp vào POOL.
- Còn lại (đạt yêu cầu nhưng không chọn GOLD): POOL.

### Hai người cùng làm

1. **Người A** sàng lọc toàn bộ `candidates.csv`. Video nào phân vân, A ghi dấu `?` vào cột `note` (ví dụ `? gộp Đà Lạt và Nha Trang`).
2. Rút mẫu cho người B:

   ```
   python vitravel_collect.py recheck
   ```

   Script lấy ngẫu nhiên 20% video mỗi điểm đến cùng mọi video có `?` trong `note`, ghi vào `meta/recheck.csv`. Cột `a_*` là quyết định của A; cột `b_*` để trống.
3. **Người B** mở `meta/recheck.csv` (như cách ở trên), **ẩn các cột `a_*`** để không bị ảnh hưởng, xem từng video và điền:
   - `b_keep`: `Y` (giữ) hoặc `N` (loại) — bắt buộc, kể cả khi loại;
   - `b_video_type`, `b_data_tier`: chỉ điền khi `b_keep` = `Y`;
   - `b_note`: lý do nếu cần.

   Lưu UTF-8, rồi đếm bất đồng:

   ```
   python vitravel_collect.py recheck --score
   ```

   Lệnh in số ca bất đồng về giữ/loại, loại video và GOLD/POOL, và lưu kết quả vào `meta/recheck_score.json` (dùng cho biên bản).
4. A và B cùng xem các dòng bất đồng, thống nhất, rồi sửa lại `candidates.csv` (file `recheck.csv` chỉ để đếm, không được dùng khi chốt).

Không chạy lại `recheck` sau khi B đã điền (script sẽ từ chối; dùng `--force` chỉ khi muốn rút mẫu mới).

### Chốt

```
python vitravel_collect.py finalize
```

Script kiểm tra các cột, báo dòng điền sai, gán mã `V001…` cho video và `CH001…` cho kênh, ghi `meta/videos.jsonl` đúng 11 trường của mục 3.4. Có thể sửa `candidates.csv` và chạy lại `finalize` nhiều lần; mã đã cấp được giữ nguyên.

**Mốc 03/12:** nếu Hạ Long hoặc Cần Thơ vẫn dưới 10 kênh GOLD, dùng điểm dự phòng cùng miền (`NINHBINH` cho miền Bắc, `HCMC` cho miền Nam; miền Trung là `HUE`) và báo để cập nhật hướng dẫn gán nhãn và `validate_absa.py`.

## 3. Thu thập bình luận (03 – 06/12)

```
python vitravel_collect.py collect
```

- Lấy bình luận cấp cao nhất và toàn bộ bình luận trả lời; mặc định tối đa 3.000 bình luận mỗi video (`--max-per-video` để đổi). Khoảng 60.000 bình luận tốn dưới 1.500 đơn vị, thường một lần chạy là xong.
- **Không lưu** tên hiển thị, ảnh đại diện, đường dẫn kênh của người bình luận.
- Lưu tiêu đề, mô tả video vào `private/video_context.jsonl`; ghi `collected_date` vào `videos.jsonl`. Mở `video_context.jsonl` xem nhanh để chắc tiêu đề, mô tả không bị trống hàng loạt.
- Video tắt bình luận hoặc đã bị xóa được bỏ qua và báo trên màn hình. Nếu vì vậy một điểm đến bị thiếu, chuyển thêm video từ POOL lên GOLD, chạy lại `finalize` rồi `collect` (chỉ lấy video mới).

## 4. Làm sạch và kiểm tra (06 – 09/12)

### Làm sạch

```
python vitravel_collect.py clean
```

| Quyết định | Trường hợp |
|---|---|
| Loại | Bình luận thu thập trùng; bình luận dài dán lại trong cùng video; đoạn dài (≥ 30 ký tự) dán ở ≥ 3 video; quảng cáo, rủ đăng ký kênh, kiếm tiền; quảng cáo dịch vụ du lịch kèm liên hệ; chỉ có đường dẫn; chủ yếu bằng ngôn ngữ khác; chuỗi vô nghĩa |
| Giữ | Bình luận ngắn, chỉ có emoji, lời chào, câu hỏi, không dấu, teencode, phương ngữ; bình luận ngắn giống nhau của nhiều người ("Đẹp quá") |
| Giữ, che tự động | Số điện thoại → `[PHONE]`, email → `[EMAIL]` |
| Giữ, cần xem tay | Có thể chứa tên người hoặc địa chỉ → `clean/review_pii.csv` |

Tệp đầu ra:

- `clean/comments_clean.jsonl`: bình luận đã làm sạch, mã `C000001…`, kèm tiêu đề và mô tả video.
- `clean/removed_for_qc.csv`: bình luận bị loại và lý do.
- `clean/review_pii.csv`: bình luận cần xem tay.
- `meta/cleaning_stats.csv`: số bình luận theo từng lý do, từng điểm đến.

### Kiểm tra mẫu

```
python vitravel_collect.py qc
```

Lệnh rút ngẫu nhiên 100 bình luận bị loại và 100 bình luận được giữ mỗi điểm đến vào `clean/qc_sample.csv`. Mở file (như ở bước 2), đánh `x` vào cột `wrong` cho các ca quyết định sai:

- bình luận thật về du lịch bị loại, hoặc
- quảng cáo, rác vẫn được giữ.

Lưu UTF-8, rồi tính tỷ lệ sai:

```
python vitravel_collect.py qc --score
```

Nếu một dòng có dấu `!` (tỷ lệ sai ≥ 5%), xem lý do loại bị sai nhiều nhất ở cuối kết quả, sửa quy tắc tương ứng trong script (`ADS_RE`, `CONTACT_RE`, `SELL_RE` hoặc danh sách từ), chạy lại `clean`, rồi `qc --force` để rút mẫu mới và kiểm tra lại. Mã bình luận và bản che tay được giữ nguyên khi chạy lại `clean`.

### Che thông tin cá nhân

Trong `clean/review_pii.csv`, điền bản đã che vào cột `masked_text`:

- Che tên người thường bằng `[PERSON]`, địa chỉ nhà riêng bằng `[ADDRESS]`.
- **Giữ nguyên** tên quán, khách sạn, địa danh, thương hiệu: đó là khía cạnh cần gán nhãn.
- Dòng không cần che: để trống `masked_text`.

Lưu file, rồi chạy:

```
python vitravel_collect.py apply-review
```

Các bản che tay được lưu vào `private/manual_masks.json` và tự áp dụng lại mỗi lần chạy `clean`.

## 5. Kiểm tra ràng buộc, thống kê và mẫu gán nhãn thử (09 – 10/12)

### Kiểm tra ràng buộc lấy mẫu

```
python vitravel_collect.py report
```

Lệnh in số video GOLD/POOL, số kênh, tỷ lệ kênh lớn nhất, số năm, số mùa, số bình luận và các loại video còn thiếu của từng điểm đến; cuối cùng là bảng số bình luận **thô** theo miền so với mục tiêu. Mỗi dòng `!` là một việc cần xử lý:

| Cảnh báo | Cách xử lý |
|---|---|
| Ít hơn 10 kênh | Tìm thêm theo địa danh hoặc theo năm; đưa video của kênh mới lên GOLD |
| Một kênh chiếm > 20% | Chuyển bớt video của kênh đó sang POOL (lệnh `pilot` cũng tự giới hạn theo kênh) |
| Chưa đủ 3 năm hoặc 4 mùa | Tìm theo năm; chọn video theo tháng đăng |
| Thiếu loại video | Tìm bằng từ khóa đúng loại: "homestay", "resort" cho lưu trú; "ẩm thực", "ăn gì" cho ẩm thực |
| Bình luận GOLD < 2.500 | Thêm video GOLD (vẫn giữ ràng buộc kênh); tối thiểu cần 1.200 |
| POOL < 10.000 bình luận | Thêm video POOL; không cần cân bằng như GOLD (mục 6) |
| Miền: GOLD < 5.000 bình luận thô | Thêm video GOLD cho điểm đến ít hơn trong miền |
| Miền: GOLD vượt xa 8.000 | Chuyển bớt video GOLD nhiều bình luận sang POOL |
| Miền: tổng < 50.000 bình luận thô | Bình thường trước 10/12; mở rộng POOL theo mục 6 |

Sau mỗi thay đổi, chạy lại theo thứ tự: `finalize` → `collect` → `clean` → `report`.

### Thống kê làm sạch

`meta/cleaning_stats.csv` có số bình luận gốc, giữ lại, số bị loại theo từng lý do (trùng, đường dẫn, quảng cáo, spam lặp, ngôn ngữ khác, vô nghĩa, rỗng) và số đã che, theo từng điểm đến. Đây là số liệu cho bảng thống kê ở mục 3 của bài 1.

### Tạo biên bản (lệnh `log`)

Biên bản `meta/qc_log.md` do script tạo, không cần viết tay:

```
python vitravel_collect.py log
```

Lệnh tổng hợp từ các kết quả đã có:

- khoảng ngày thu thập; số video ứng viên, giữ, GOLD, POOL và số kênh GOLD mỗi điểm đến;
- số ca bất đồng giữa hai người sàng lọc (từ `recheck --score`);
- bảng thống kê làm sạch và số bình luận che tay;
- tỷ lệ quyết định sai trong kiểm tra mẫu (từ `qc --score`);
- kết quả `report`.

Phần chưa có dữ liệu được ghi "Chưa có". Có thể chạy `log` bất cứ lúc nào; mỗi lần chạy, phần tự động được cập nhật.

Cuối file có mục **Ghi chú thủ công**, chị tự điền những gì script không biết: quy tắc làm sạch đã sửa và lý do, các cảnh báo `report` được chấp nhận và lý do, điểm đến dự phòng (nếu có). Script không ghi đè mục này khi chạy lại `log`.

### Rút mẫu gán nhãn thử

Rút 300 bình luận, phân tầng theo điểm đến và loại video, tối đa 10 bình luận mỗi video:

```
python vitravel_collect.py pilot --n 300
python absa_labelstudio.py tasks --comments clean/pilot_300.jsonl --videos meta/videos.jsonl --out tasks_pilot.json
```

Import `tasks_pilot.json` vào Label Studio cho đợt đào tạo bắt đầu 11/12.

## 6. Mở rộng kho POOL (11/12/2026 – 31/01/2027)

POOL là kho chưa gán nhãn, phục vụ mục tiêu 2–3. Không cần xem từng video như GOLD, nên phần lớn việc được tự động.

### 6.1. Quét video theo kênh (`channel-scan`)

Lấy danh sách toàn bộ video của một kênh chỉ tốn **1 đơn vị cho 50 video**, rẻ hơn tìm kiếm khoảng 100 lần. Script giữ những video có tên **đúng một** điểm đến trong tiêu đề (nhận cả viết không dấu: "Da Lat", "Phu Quoc", và một số địa danh: "Bãi Cháy", "Tuần Châu", "Fansipan", "Cái Răng", "Ninh Kiều").

```
# quét các kênh đã có ít nhất 2 video ứng viên trong candidates.csv
python vitravel_collect.py channel-scan --from-candidates --min-candidates 2
# thêm kênh chị biết (mã UC... hoặc @handle)
python vitravel_collect.py channel-scan --channels @tenkenh1 @tenkenh2 UCxxxxxxxxxxxxxxxx
# chỉ lấy video của một số điểm đến
python vitravel_collect.py channel-scan --from-candidates --dest CANTHO SAPA
```

- Mỗi kênh xét tối đa 1.000 video gần nhất (`--max-per-channel`).
- Kênh đã quét được ghi trong `private/scanned_channels.json` và bỏ qua ở lần sau (`--rescan` để quét lại).
- Video mới vào `meta/candidates.csv` với cột `queries` = `channel-scan`.
- Để tìm thêm kênh mới, vẫn dùng `search` (mục 1) với từ khóa mới; kênh nào xuất hiện thì lần `channel-scan --from-candidates` sau sẽ quét.

### 6.2. Sàng lọc POOL tự động (`autoscreen`)

```
python vitravel_collect.py autoscreen --dry-run    # chỉ đếm, chưa ghi
python vitravel_collect.py autoscreen
```

Chỉ xét các dòng **chưa ai điền** (`keep`, `data_tier`, `note` đều trống); dòng đã sàng lọc tay không bị đụng tới. Video được giữ vào POOL nếu:

- không tắt bình luận, dài ≥ 60 giây, có ≥ 10 bình luận (`--min-comments` để đổi);
- tiêu đề nêu đúng một điểm đến (sửa cột `destination` theo tiêu đề nếu khác);
- tiêu đề là tiếng Việt.

Video được giữ: `keep` = Y, `data_tier` = POOL, `note` = `auto`, `video_type` đoán từ tiêu đề (homestay/resort → lưu trú; quán/món/ăn gì → ẩm thực; kinh nghiệm/lịch trình → hướng dẫn; lễ hội/chùa/văn hóa → văn hóa; review/đánh giá → review điểm đến; còn lại → vlog). Video bị loại có `note` = `auto-loại: <lý do>`; video có tiêu đề tiếng nước ngoài có thể xem tay rồi giữ lại nếu muốn.

Loại video đoán từ tiêu đề chỉ dùng cho POOL. Muốn đưa một video `auto` lên GOLD: xem video, sửa `data_tier` = GOLD, kiểm tra `video_type`, xóa chữ `auto` trong `note`.

Khi chạy `recheck` (mục 2), mẫu của người B có cả video `auto`, nên số bất đồng cũng cho biết độ chính xác của sàng lọc tự động.

### 6.3. Thu thập và kiểm tra

Sau mỗi đợt mở rộng: `finalize` → `collect` → `clean` → `report` → `log`. Lệnh `collect` chỉ lấy video mới. Theo dõi bảng số bình luận thô theo miền ở cuối `report` cho tới khi mỗi miền đạt 50.000–80.000.

Chi phí ước tính cho 3 miền (khoảng 240.000 bình luận thô): quét kênh vài trăm đơn vị, thu bình luận khoảng 2.500–3.500 đơn vị; tức 1–2 ngày hạn mức. Google có biểu mẫu xin tăng hạn mức YouTube API (thường chờ vài tuần), nhưng với cách trên thì hạn mức mặc định đã đủ.

## Nghiệm thu (10/12)

- [ ] `report` không còn dòng `!`, hoặc các dòng còn lại đã ghi lý do trong `qc_log.md`
- [ ] `qc --score`: tỷ lệ sai < 5% cho mọi điểm đến
- [ ] `review_pii.csv` đã duyệt hết và đã chạy `apply-review`
- [ ] Đã chạy `log` lần cuối; mục Ghi chú thủ công trong `meta/qc_log.md` đã điền
- [ ] `tasks_pilot.json` đã import vào Label Studio
- [ ] `raw/` và `private/` chỉ chủ nhiệm giữ, không chia sẻ
- [ ] Cập nhật trạng thái việc này trong bảng kế hoạch thành "Hoàn thành"

## Lưu ý khi phát hành dữ liệu sau này

- Văn bản đã che (`[PHONE]`, `[EMAIL]` và các bản che tay) khác với văn bản gốc trên YouTube. Script tải lại dữ liệu khi phát hành phải áp dụng lại đúng hàm `mask_pii` và các bản che tay trong `private/manual_masks.json` trước khi so mã băm.
- Không chia sẻ thư mục `raw/` và `private/`. Khi phát hành chỉ dùng mã YouTube gốc của các bình luận trong bộ dữ liệu, theo chính sách ở mục 2.6.
