# Pilot 300: lỗi schema còn lại sau lần sửa 18/12 (hạn 19/12, trước họp)

Nguồn: `pilot/iaa/issues.csv` (chạy lại `iaa.py` ngày 18/12 trên export đã sửa). Từ 168 ERROR (16/12) còn **10 ERROR trên 9 câu**, chỉ ở B2, T1, T2. Mở dự án Pilot của mình trên Label Studio, tìm theo `comment_id`, sửa, **Update**. CN export lại và chạy lại `iaa.py` cho tới khi hết ERROR. WARN không bắt buộc sửa.

Một số lỗi là mâu thuẫn giữa hai trường (ví dụ comment_type và khía cạnh): sửa trường nào là quyết định gán nhãn, đọc lại mục hướng dẫn được ghi.

## Cách sửa theo loại lỗi

- Khía cạnh ẩn: tick `context_used` là **TITLE** và/hoặc **DESCRIPTION**, tùy đã dựa vào tiêu đề hay mô tả để biết đối tượng (5.3, 10.8, 15.3). **Không tick TRANSCRIPT**: Mục tiêu 1 không dùng bản chép lời. Nếu không chỉ ra được tiêu đề hay mô tả nào cho biết đối tượng, thì câu đó không phải khía cạnh ẩn theo 5.3: xóa khía cạnh ẩn đó.
- comment_type = OPINION nhưng không có khía cạnh nào về điểm đến/dịch vụ: hoặc thêm khía cạnh, hoặc đổi comment_type (VIDEO_OPINION/OTHER…) (9.2).
- Đã có khía cạnh về điểm đến/dịch vụ có cảm xúc: đổi comment_type thành OPINION (9.2).
- Câu hỏi: bỏ aspect_sentiment, ghi khía cạnh được hỏi vào `question_aspects` (15.3).
- VIDEO_QUALITY ↔ target VIDEO: sửa cho khớp một trong hai (15.3).
- comment_type = INFORMATION: mọi khía cạnh neutral; nếu có khen/chê thì đổi sang OPINION (15.3).
- Khía cạnh ẩn: nối relation tới OPINION hoặc EVIDENCE (15.3).
- Cảm xúc của khía cạnh phải khớp link_sentiment của các OPINION nối với nó (11.3): sửa sentiment hoặc link.
- comment_type = VIDEO_OPINION: mọi khía cạnh target VIDEO (15.3).
- dialect_markers và dialect_terms phải khớp nhau và khớp miền của từ; từ ghi trong dialect_terms phải chép đúng như trong bình luận (10.11).
- Khía cạnh ẩn: aspect_text phải nằm trong một vùng EVIDENCE (5.2).
- question_aspects chỉ điền khi comment_type = QUESTION (15.3).


## B2: 6 lỗi trên 5 câu

| comment_id | Lỗi |
|---|---|
| C000224 | context_used chứa TRANSCRIPT khi và chỉ khi transcript_segment_ids khác [] |
| C004729 | Khía cạnh ASPECT 'cach phat am cua nguoi dalat' thiếu aspect_sentiment |
| C008620 | Từ phương ngữ 'ba' không xuất hiện trong comment_text |
| C010884 | comment_type = OPINION cần ít nhất một khía cạnh target khác VIDEO, cảm xúc khác neutral |
| C070673 | comment_type = OPINION cần ít nhất một khía cạnh target khác VIDEO, cảm xúc khác neutral |

## T2: 3 lỗi trên 3 câu

| comment_id | Lỗi |
|---|---|
| C006086 | Từ phương ngữ 'nè' không xuất hiện trong comment_text |
| C023353 | Từ phương ngữ 'dziiii' không xuất hiện trong comment_text |
| C054178 | comment_type = OPINION cần ít nhất một khía cạnh target khác VIDEO, cảm xúc khác neutral |

## T1: 1 lỗi trên 1 câu

| comment_id | Lỗi |
|---|---|
| C001054 | comment_type = OPINION cần ít nhất một khía cạnh target khác VIDEO, cảm xúc khác neutral |
