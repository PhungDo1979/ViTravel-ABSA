# Pilot 300: lỗi schema cần sửa (hạn 17/12 21:00)

Nguồn: `pilot/iaa/issues.csv` (chạy `iaa.py` ngày 16/12). Mở dự án Pilot của mình trên Label Studio, tìm theo `comment_id`, sửa, **Update**. Khi cả nhóm sửa xong, CN export lại và chạy lại `iaa.py` cho tới khi hết ERROR. WARN không bắt buộc sửa.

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

## T2: 62 lỗi trên 47 câu

| comment_id | Lỗi |
|---|---|
| C000055 | comment_type = QUESTION thì aspect_sentiment phải rỗng<br>Có ý kiến về điểm đến/dịch vụ nên comment_type phải là OPINION (đang là QUESTION) |
| C001250 | A1: khía cạnh ẩn nhưng context_used rỗng<br>A1: khía cạnh ẩn phải có ít nhất một link<br>comment_type = QUESTION thì aspect_sentiment phải rỗng |
| C004729 | comment_type = QUESTION thì aspect_sentiment phải rỗng |
| C006066 | A1: khía cạnh ẩn phải có ít nhất một link |
| C006086 | Từ phương ngữ 'nè' không xuất hiện trong comment_text |
| C007939 | comment_type = VIDEO_OPINION thì mọi khía cạnh phải có target VIDEO<br>Có ý kiến về điểm đến/dịch vụ nên comment_type phải là OPINION (đang là VIDEO_OPINION) |
| C008165 | comment_type = INFORMATION thì mọi khía cạnh phải neutral<br>Có ý kiến về điểm đến/dịch vụ nên comment_type phải là OPINION (đang là INFORMATION) |
| C008564 | comment_type = OPINION cần ít nhất một khía cạnh target khác VIDEO, cảm xúc khác neutral |
| C008658 | comment_type = OPINION cần ít nhất một khía cạnh target khác VIDEO, cảm xúc khác neutral |
| C009044 | A1: khía cạnh ẩn nhưng context_used rỗng |
| C009143 | comment_type = OPINION cần ít nhất một khía cạnh target khác VIDEO, cảm xúc khác neutral |
| C010884 | A1: khía cạnh ẩn nhưng context_used rỗng<br>A1: khía cạnh ẩn phải có ít nhất một link<br>comment_type = QUESTION thì aspect_sentiment phải rỗng |
| C012607 | A1: khía cạnh ẩn nhưng context_used rỗng |
| C012819 | A1: khía cạnh ẩn nhưng context_used rỗng |
| C018725 | A1: khía cạnh ẩn nhưng context_used rỗng |
| C018737 | A1: khía cạnh ẩn nhưng context_used rỗng |
| C021433 | A2: khía cạnh ẩn nhưng context_used rỗng |
| C023353 | Từ phương ngữ 'dziiii' không xuất hiện trong comment_text<br>dialect_markers = NONE thì dialect_terms phải rỗng |
| C028064 | A1: khía cạnh ẩn nhưng context_used rỗng |
| C028864 | A1: khía cạnh ẩn nhưng context_used rỗng<br>comment_type = OPINION cần ít nhất một khía cạnh target khác VIDEO, cảm xúc khác neutral |
| C037583 | comment_type = OPINION cần ít nhất một khía cạnh target khác VIDEO, cảm xúc khác neutral |
| C039971 | A1: khía cạnh ẩn nhưng context_used rỗng<br>A1: khía cạnh ẩn phải có ít nhất một link |
| C043611 | A1: khía cạnh ẩn nhưng context_used rỗng |
| C050088 | comment_type = OPINION cần ít nhất một khía cạnh target khác VIDEO, cảm xúc khác neutral |
| C050099 | A1: sentiment tổng hợp 'positive' không khớp links ['undetermined'] |
| C050110 | A2: sentiment tổng hợp 'mixed' không khớp links ['positive']<br>A2: khía cạnh ẩn nhưng context_used rỗng |
| C051308 | A2: VIDEO_QUALITY phải đi với target VIDEO và ngược lại |
| C054178 | A1: VIDEO_QUALITY phải đi với target VIDEO và ngược lại<br>comment_type = OPINION cần ít nhất một khía cạnh target khác VIDEO, cảm xúc khác neutral |
| C055787 | A1: khía cạnh ẩn nhưng context_used rỗng |
| C055999 | A1: khía cạnh ẩn nhưng context_used rỗng |
| C058548 | A1: khía cạnh ẩn nhưng context_used rỗng |
| C058708 | dialect_markers khác NONE thì phải ghi dialect_terms<br>A1: khía cạnh ẩn nhưng context_used rỗng |
| C061776 | comment_type = OPINION cần ít nhất một khía cạnh target khác VIDEO, cảm xúc khác neutral |
| C061836 | comment_type = OPINION cần ít nhất một khía cạnh target khác VIDEO, cảm xúc khác neutral |
| C065303 | A1: sentiment tổng hợp 'negative' không khớp links ['positive']<br>comment_type = OPINION cần ít nhất một khía cạnh target khác VIDEO, cảm xúc khác neutral |
| C067624 | A1: khía cạnh ẩn nhưng context_used rỗng |
| C068374 | A1: sentiment tổng hợp 'positive' không khớp links ['negative'] |
| C068939 | comment_type = OPINION cần ít nhất một khía cạnh target khác VIDEO, cảm xúc khác neutral |
| C068972 | comment_type = OPINION cần ít nhất một khía cạnh target khác VIDEO, cảm xúc khác neutral |
| C068993 | A2: khía cạnh ẩn nhưng context_used rỗng |
| C069023 | comment_type = OPINION cần ít nhất một khía cạnh target khác VIDEO, cảm xúc khác neutral |
| C069226 | A1: khía cạnh ẩn nhưng context_used rỗng |
| C069334 | A1: khía cạnh ẩn nhưng context_used rỗng |
| C069475 | comment_type = OPINION cần ít nhất một khía cạnh target khác VIDEO, cảm xúc khác neutral |
| C070673 | comment_type = VIDEO_OPINION thì mọi khía cạnh phải có target VIDEO |
| C070821 | A1: khía cạnh ẩn nhưng context_used rỗng<br>A1: khía cạnh ẩn phải có ít nhất một link |
| C074388 | A1: khía cạnh ẩn nhưng context_used rỗng |

## T1: 43 lỗi trên 28 câu

| comment_id | Lỗi |
|---|---|
| C000442 | A1: khía cạnh ẩn nhưng context_used rỗng |
| C000872 | A1: khía cạnh ẩn nhưng context_used rỗng |
| C000992 | A1: khía cạnh ẩn nhưng context_used rỗng |
| C001054 | A1: sentiment tổng hợp 'positive' không khớp links []<br>A2: khía cạnh ẩn nhưng context_used rỗng |
| C001250 | A1: sentiment tổng hợp 'positive' không khớp links ['negative']<br>A1: khía cạnh ẩn nhưng context_used rỗng |
| C002593 | A1: sentiment tổng hợp 'neutral' không khớp links ['undetermined']<br>comment_type = OPINION cần ít nhất một khía cạnh target khác VIDEO, cảm xúc khác neutral |
| C005565 | comment_type = INFORMATION thì mọi khía cạnh phải neutral<br>Có ý kiến về điểm đến/dịch vụ nên comment_type phải là OPINION (đang là INFORMATION) |
| C006081 | A1: khía cạnh ẩn nhưng context_used rỗng<br>A2: khía cạnh ẩn nhưng context_used rỗng |
| C006086 | A1: khía cạnh ẩn nhưng context_used rỗng |
| C007939 | comment_type = VIDEO_OPINION thì mọi khía cạnh phải có target VIDEO<br>Có ý kiến về điểm đến/dịch vụ nên comment_type phải là OPINION (đang là VIDEO_OPINION) |
| C008173 | A1: sentiment tổng hợp 'negative' không khớp links ['positive'] |
| C008564 | A1: khía cạnh ẩn nhưng context_used rỗng |
| C008916 | A1: khía cạnh ẩn nhưng context_used rỗng |
| C009274 | A2: sentiment tổng hợp 'neutral' không khớp links ['undetermined']<br>comment_type = INFORMATION thì mọi khía cạnh phải neutral<br>Có ý kiến về điểm đến/dịch vụ nên comment_type phải là OPINION (đang là INFORMATION) |
| C010884 | A1: sentiment tổng hợp 'neutral' không khớp links ['undetermined']<br>comment_type = OPINION cần ít nhất một khía cạnh target khác VIDEO, cảm xúc khác neutral |
| C012733 | A1: sentiment tổng hợp 'neutral' không khớp links ['undetermined']<br>comment_type = OPINION cần ít nhất một khía cạnh target khác VIDEO, cảm xúc khác neutral |
| C013153 | comment_type = INFORMATION thì mọi khía cạnh phải neutral<br>Có ý kiến về điểm đến/dịch vụ nên comment_type phải là OPINION (đang là INFORMATION) |
| C035547 | comment_type = INFORMATION thì mọi khía cạnh phải neutral<br>Có ý kiến về điểm đến/dịch vụ nên comment_type phải là OPINION (đang là INFORMATION) |
| C043611 | A1: khía cạnh ẩn nhưng context_used rỗng |
| C050099 | A1: khía cạnh ẩn nhưng context_used rỗng |
| C055787 | A1: khía cạnh ẩn nhưng context_used rỗng |
| C055999 | A1: khía cạnh ẩn nhưng context_used rỗng |
| C058548 | A1: khía cạnh ẩn nhưng context_used rỗng |
| C061776 | A1: khía cạnh ẩn nhưng context_used rỗng |
| C062510 | A1: sentiment tổng hợp 'negative' không khớp links []<br>comment_type = INFORMATION thì mọi khía cạnh phải neutral<br>Có ý kiến về điểm đến/dịch vụ nên comment_type phải là OPINION (đang là INFORMATION) |
| C068374 | A1: sentiment tổng hợp 'neutral' không khớp links ['undetermined'] |
| C069334 | A1: khía cạnh ẩn nhưng context_used rỗng |
| C074175 | A1: sentiment tổng hợp 'neutral' không khớp links ['undetermined']<br>comment_type = OPINION cần ít nhất một khía cạnh target khác VIDEO, cảm xúc khác neutral |

## B2: 31 lỗi trên 25 câu

| comment_id | Lỗi |
|---|---|
| C000224 | A1: khía cạnh ẩn nhưng context_used rỗng<br>comment_type = VIDEO_OPINION thì mọi khía cạnh phải có target VIDEO<br>Có ý kiến về điểm đến/dịch vụ nên comment_type phải là OPINION (đang là VIDEO_OPINION) |
| C000481 | A1: khía cạnh ẩn nhưng context_used rỗng |
| C001250 | A1: khía cạnh ẩn nhưng context_used rỗng |
| C004729 | comment_type = QUESTION thì aspect_sentiment phải rỗng |
| C006086 | A1: VIDEO_QUALITY phải đi với target VIDEO và ngược lại |
| C007939 | A1: VIDEO_QUALITY phải đi với target VIDEO và ngược lại<br>A3: khía cạnh ẩn nhưng context_used rỗng |
| C008564 | A3: VIDEO_QUALITY phải đi với target VIDEO và ngược lại<br>A3: khía cạnh ẩn nhưng context_used rỗng |
| C008620 | Từ phương ngữ 'ba' không xuất hiện trong comment_text<br>A1: VIDEO_QUALITY phải đi với target VIDEO và ngược lại |
| C009284 | A1: khía cạnh ẩn nhưng context_used rỗng |
| C009534 | A1: VIDEO_QUALITY phải đi với target VIDEO và ngược lại |
| C010884 | comment_type = QUESTION thì aspect_sentiment phải rỗng |
| C018737 | A1: khía cạnh ẩn nhưng context_used rỗng |
| C021831 | A1: VIDEO_QUALITY phải đi với target VIDEO và ngược lại |
| C028864 | A1: khía cạnh ẩn nhưng context_used rỗng |
| C034038 | A1: sentiment tổng hợp 'neutral' không khớp links ['undetermined'] |
| C052230 | A1: VIDEO_QUALITY phải đi với target VIDEO và ngược lại<br>A1: khía cạnh ẩn nhưng context_used rỗng |
| C058690 | A5: khía cạnh ẩn nhưng context_used rỗng |
| C058691 | A2: khía cạnh ẩn nhưng context_used rỗng |
| C061776 | A1: khía cạnh ẩn nhưng context_used rỗng |
| C066738 | A2: khía cạnh ẩn nhưng context_used rỗng |
| C068993 | A2: khía cạnh ẩn nhưng context_used rỗng |
| C069042 | A4: khía cạnh ẩn nhưng context_used rỗng |
| C069988 | A1: VIDEO_QUALITY phải đi với target VIDEO và ngược lại |
| C070673 | comment_type = QUESTION thì aspect_sentiment phải rỗng |
| C074388 | A1: khía cạnh ẩn nhưng context_used rỗng |

## N1: 26 lỗi trên 16 câu

| comment_id | Lỗi |
|---|---|
| C001250 | A1: khía cạnh ẩn nhưng context_used rỗng<br>A1: khía cạnh ẩn phải có ít nhất một link<br>A2: khía cạnh ẩn nhưng context_used rỗng<br>A2: khía cạnh ẩn phải có ít nhất một link<br>comment_type = QUESTION thì aspect_sentiment phải rỗng |
| C007375 | A2: aspect_text ' đời sống người dân' không nằm trong evidence span nào của khía cạnh |
| C008644 | A1: sentiment tổng hợp 'positive' không khớp links []<br>comment_type = INFORMATION thì mọi khía cạnh phải neutral<br>Có ý kiến về điểm đến/dịch vụ nên comment_type phải là OPINION (đang là INFORMATION) |
| C012545 | A1: aspect_text 'khu annam' không nằm trong evidence span nào của khía cạnh |
| C021930 | dialect_markers = NONE không khớp miền của các từ ['hông', 'thiệt'] (phải là SOUTH)<br>dialect_markers = NONE thì dialect_terms phải rỗng |
| C023335 | A1: khía cạnh ẩn nhưng context_used rỗng |
| C035511 | comment_type = OPINION cần ít nhất một khía cạnh target khác VIDEO, cảm xúc khác neutral |
| C036466 | A1: sentiment tổng hợp 'positive' không khớp links []<br>comment_type = INFORMATION thì mọi khía cạnh phải neutral<br>Có ý kiến về điểm đến/dịch vụ nên comment_type phải là OPINION (đang là INFORMATION) |
| C039971 | A1: khía cạnh ẩn phải có ít nhất một link |
| C050088 | A1: sentiment tổng hợp 'neutral' không khớp links ['negative'] |
| C062170 | A1: aspect_text 'cáp treo' không nằm trong evidence span nào của khía cạnh |
| C063674 | A1: khía cạnh ẩn nhưng context_used rỗng |
| C069226 | question_aspects chỉ khác [] khi comment_type = QUESTION |
| C069334 | A1: khía cạnh ẩn nhưng context_used rỗng |
| C069988 | A1: khía cạnh ẩn nhưng context_used rỗng |
| C073058 | dialect_markers = NONE không khớp miền của các từ ['vô'] (phải là SOUTH)<br>dialect_markers = NONE thì dialect_terms phải rỗng |

## N2: 4 lỗi trên 4 câu

| comment_id | Lỗi |
|---|---|
| C008218 | dialect_markers = SOUTH không khớp miền của các từ ['hỉ'] (phải là CENTRAL) |
| C050088 | comment_type = VIDEO_OPINION thì mọi khía cạnh phải có target VIDEO |
| C058691 | A2: khía cạnh ẩn nhưng context_used rỗng |
| C068993 | A2: khía cạnh ẩn nhưng context_used rỗng |

## B1: 2 lỗi trên 2 câu

| comment_id | Lỗi |
|---|---|
| C009284 | A1: khía cạnh ẩn nhưng context_used rỗng |
| C028864 | A1: khía cạnh ẩn nhưng context_used rỗng |
