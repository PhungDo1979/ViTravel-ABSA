# Hướng dẫn chạy script thu thập dữ liệu ViTravel-ABSA

Script `vitravel_collect.py` thực hiện công việc đầu tiên của kế hoạch (27/11 – 10/12/2026): tìm và chốt video, thu thập bình luận, làm sạch, kiểm tra ràng buộc lấy mẫu và rút 300 bình luận gán nhãn thử. Script theo Phần II, Phần III và mục 10.7 của hướng dẫn gán nhãn v1.3, chỉ dùng thư viện chuẩn của Python 3.8 trở lên.

## 0\. Chuẩn bị (một lần)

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
| :---- | :---- | :---- |
| `meta/` | `candidates.csv`, `videos.jsonl`, `cleaning_stats.csv` | Cả nhóm |
| `clean/` | Bình luận đã làm sạch, mẫu gán nhãn thử, các tệp để kiểm tra | Cả nhóm |
| `raw/` | Bình luận gốc từ API | Chỉ chủ nhiệm |
| `private/` | Bảng đối chiếu mã nội bộ ↔ mã YouTube, tiêu đề/mô tả video, hạn mức đã dùng | Chỉ chủ nhiệm |

**Hạn mức:** mặc định 10.000 đơn vị/ngày. Một trang tìm kiếm tốn 100 đơn vị; một trang bình luận hoặc thông tin video tốn 1 đơn vị. Script tự đếm và dừng trước khi vượt; chạy lại hôm sau sẽ tiếp tục từ chỗ dừng.

## 1\. Tìm video ứng viên (28/11 – 01/12)

Làm Hạ Long và Cần Thơ trước vì có nguy cơ thiếu dữ liệu:

```
python vitravel_collect.py search --dest HALONG CANTHO --pages 2
python vitravel_collect.py search --dest SAPA NHATRANG DALAT PHUQUOC --pages 2
```

Mỗi điểm đến × 8 từ khóa × 2 trang ≈ 1.600 đơn vị. Nếu video dồn vào 1–2 năm gần đây, tìm thêm theo từng năm (tốn hạn mức gấp số năm, nên giới hạn từ khóa):

```
python vitravel_collect.py search --dest HALONG --keywords "du lịch" review --by-year 2019 2026
```

Kết quả nằm trong `meta/candidates.csv` (mở được bằng Excel, giữ định dạng UTF-8). Chạy `search` nhiều lần không tạo dòng trùng.

Nếu đến 03/12 Hạ Long hoặc Cần Thơ vẫn không đủ video, dùng điểm dự phòng cùng miền (`NINHBINH`, `HUE`, `HCMC`) và báo để cập nhật hướng dẫn gán nhãn và `validate_absa.py`.

## 2\. Sàng lọc và chốt video (01 – 03/12)

Hai người cùng xem từng video (cột `url`) và điền vào `candidates.csv`:

| Cột | Điền | Quy tắc (mục 2.2, 2.4.5) |
| :---- | :---- | :---- |
| `keep` | `Y` hoặc để trống | Giữ video tiếng Việt, tập trung vào một điểm đến, có bình luận; bỏ video gộp nhiều tỉnh, Shorts (cột `note` ghi "ngắn") |
| `destination` | Sửa nếu video thực ra nói về điểm đến khác | Mã: HALONG, SAPA, NHATRANG, DALAT, PHUQUOC, CANTHO |
| `video_type` | Một trong 6 loại | VLOG, DESTINATION\_REVIEW, FOOD\_REVIEW, ACCOMMODATION\_REVIEW, TRAVEL\_GUIDE, CULTURE |
| `data_tier` | `GOLD` hoặc `POOL` | GOLD khoảng 30–40 video mỗi điểm đến, ≥ 10 kênh, trải ≥ 3 năm và đủ 4 mùa, có đủ 6 loại video; còn lại là POOL |
| `note` | Ghi chú tự do |  |

Lưu file rồi chạy:

```
python vitravel_collect.py finalize
```

Script kiểm tra các cột, gán mã `V001…` cho video và `CH001…` cho kênh, ghi `meta/videos.jsonl` đúng 11 trường của mục 3.4. Có thể sửa `candidates.csv` và chạy lại `finalize` nhiều lần; mã đã cấp được giữ nguyên.

## 3\. Thu thập bình luận (03 – 06/12)

```
python vitravel_collect.py collect
```

- Lấy bình luận cấp cao nhất và toàn bộ bình luận trả lời; mặc định tối đa 3.000 bình luận mỗi video (`--max-per-video` để đổi).  
- **Không lưu** tên hiển thị, ảnh đại diện, đường dẫn kênh của người bình luận.  
- Lưu tiêu đề, mô tả video vào `private/video_context.jsonl`; ghi `collected_date` vào `videos.jsonl`.  
- Video tắt bình luận hoặc đã bị xóa được bỏ qua và báo trên màn hình.  
- Hết hạn mức: chạy lại hôm sau, script bỏ qua các video đã thu thập.

## 4\. Làm sạch (06 – 09/12)

```
python vitravel_collect.py clean
```

&nbsp;

| Quyết định | Trường hợp |
| :---- | :---- |
| Loại | Bình luận thu thập trùng; bình luận dài dán lại trong cùng video; đoạn dài (≥ 30 ký tự) dán ở ≥ 3 video; quảng cáo, rủ đăng ký kênh, kiếm tiền; quảng cáo dịch vụ du lịch kèm liên hệ; bình luận chỉ có đường dẫn; bình luận chủ yếu bằng ngôn ngữ khác; chuỗi vô nghĩa |
| Giữ | Bình luận ngắn, chỉ có emoji, lời chào, câu hỏi, không dấu, teencode, phương ngữ; bình luận ngắn giống nhau của nhiều người ("Đẹp quá") |
| Giữ, che tự động | Số điện thoại → `[PHONE]`, email → `[EMAIL]` |
| Giữ, cần xem tay | Có thể chứa tên người hoặc địa chỉ → `clean/review_pii.csv` |

Tệp đầu ra:

- `clean/comments_clean.jsonl`: bình luận đã làm sạch, mã `C000001…`, kèm tiêu đề và mô tả video (dùng trực tiếp cho `absa_labelstudio.py tasks`).  
- `clean/removed_for_qc.csv`: bình luận bị loại và lý do.  
- `clean/review_pii.csv`: bình luận cần xem tay. Nếu cần che, điền bản đã che vào cột `masked_text` (ví dụ thay tên bằng `[PERSON]`, địa chỉ bằng `[ADDRESS]`), lưu file, rồi chạy `python vitravel_collect.py apply-review`.  
- `meta/cleaning_stats.csv`: số bình luận theo từng lý do, từng điểm đến (dùng cho bảng thống kê trong bài báo).

Nếu thấy quy tắc loại nhầm nhiều, sửa các biểu thức `ADS_RE`, `CONTACT_RE`, `SELL_RE` hoặc danh sách từ trong script rồi chạy lại `clean` (mã bình luận đã cấp được giữ nguyên).

## 5\. Kiểm tra và bàn giao (09 – 10/12)

1. Đọc khoảng 100 dòng của `removed_for_qc.csv` và 100 dòng của `comments_clean.jsonl` mỗi điểm đến. Tỷ lệ quyết định sai nên dưới khoảng 5%.

2. Kiểm tra ràng buộc lấy mẫu:

```
python vitravel_collect.py report
```

   Lệnh in số video GOLD/POOL, số kênh, tỷ lệ kênh lớn nhất, số năm, số mùa, số bình luận và các loại video còn thiếu của từng điểm đến. Mỗi dòng `!` là một việc cần bổ sung (tìm thêm video, đổi GOLD/POOL…).

3. Rút 300 bình luận gán nhãn thử, phân tầng theo điểm đến và loại video, tối đa 10 bình luận mỗi video:

```
python vitravel_collect.py pilot --n 300
python absa_labelstudio.py tasks --comments clean/pilot_300.jsonl --videos meta/videos.jsonl --out tasks_pilot.json
```

   Import `tasks_pilot.json` vào Label Studio cho đợt đào tạo người gán nhãn bắt đầu 11/12.

4. Cập nhật trạng thái việc này trong bảng kế hoạch thành "Hoàn thành".

## Lưu ý khi phát hành dữ liệu sau này

- Văn bản đã che (`[PHONE]`, `[EMAIL]` và các bản che tay) khác với văn bản gốc trên YouTube. Script tải lại dữ liệu khi phát hành phải áp dụng lại đúng hàm `mask_pii` và các bản che tay trong `private/manual_masks.json` trước khi so mã băm.  
- Không chia sẻ thư mục `raw/` và `private/`. Khi phát hành chỉ dùng mã YouTube gốc của các bình luận trong bộ dữ liệu, theo chính sách ở mục 2.6.