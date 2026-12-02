# Nhật ký thu thập ViTravel-ABSA

## Tổng kết theo điểm đến — 28/11/2026

| Điểm đến | Video ứng viên | Video có bình luận¹ | Video đánh dấu giữ | Trang tìm kiếm |
|---|---:|---:|---:|---:|
| Hạ Long | 1.753 | 725 | 0 | 48 |
| Cần Thơ | 623 | 338 | 0 | 16 |
| Sa Pa | 574 | 394 | 0 | 16 |
| Nha Trang | 959 | 624 | 0 | 25 |
| Đà Lạt | 994 | 680 | 0 | 25 |
| Phú Quốc | 521 | 370 | 0 | 16 |
| Tổng | 5.424 | 3.131 | 0 | 146 |

¹ Số video có ít nhất một bình luận theo metadata YouTube tại thời điểm tìm kiếm.

Sau mỗi lượt crawl, thêm một mục cuối tệp theo ngày và giờ Việt Nam. Ghi lệnh đã chạy và trạng thái hoàn tất hay tạm dừng. Mỗi lượt có bảng cho đủ sáu điểm đến và một dòng tổng. Với video ứng viên hoặc bình luận, ghi số trước lượt, số thêm trong lượt và tổng sau lượt, kể cả khi số thêm là 0. Nếu dừng do quota, ghi mức đã dùng và điểm cần tiếp tục.

## 28/11/2026 — Thống kê ban đầu

Đợt thu thập hiện tại có **3.624 video ứng viên** (3.624 YouTube ID riêng biệt).

| Điểm đến | Video ứng viên | Trang tìm kiếm đã lưu |
|---|---:|---:|
| Hạ Long | 1.753 | 48 |
| Cần Thơ | 623 | 16 |
| Sa Pa | 574 | 16 |
| Nha Trang | 564 | 16 |
| Đà Lạt | 110 | 3 |
| Phú Quốc | 0 | 0 |
| **Tổng** | **3.624** | **99** |

Đã đánh dấu giữ 0 video trong `meta/candidates.csv`. Thư mục `raw/` có 0 bình luận.

## 28/11/2026, 15:48 — Hoàn tất lượt tìm chính cho 6 điểm đến

Giờ ghi nhận theo lần cập nhật của `meta/candidates.csv`. Tiến độ khớp với lệnh tiếp tục `python vitravel_collect.py search --dest SAPA NHATRANG DALAT PHUQUOC --pages 2`.

| Điểm đến | Video trước lượt | Video thêm mới | Tổng video sau lượt | Trang mới | Tổng trang |
|---|---:|---:|---:|---:|---:|
| Hạ Long | 1.753 | 0 | 1.753 | 0 | 48 |
| Cần Thơ | 623 | 0 | 623 | 0 | 16 |
| Sa Pa | 574 | 0 | 574 | 0 | 16 |
| Nha Trang | 564 | 0 | 564 | 0 | 16 |
| Đà Lạt | 110 | 466 | 576 | 13 | 16 |
| Phú Quốc | 0 | 521 | 521 | 16 | 16 |
| **Tổng** | **3.624** | **987** | **4.611** | **29** | **128** |

Lượt này thêm **987 ứng viên** qua **29 trang**. Lũy kế cả 6 điểm đến có **4.611 YouTube ID riêng biệt** qua **128 trang**. Bộ đếm quota của script trong ngày là **2.929/10.000**. Chưa có video đánh dấu giữ hoặc bình luận thô. Bước tiếp theo là duyệt ứng viên trong `meta/candidates.csv`.

## 28/11/2026, 15:54 — Tìm bổ sung Đà Lạt và Nha Trang giai đoạn 2020–2022

Giờ ghi nhận theo lần lưu danh sách ứng viên. Đã hoàn tất 18 trang tương ứng với lệnh `python vitravel_collect.py search --dest DALAT NHATRANG --keywords "ẩm thực" "homestay" "lịch trình" --by-year 2020 2022 --pages 1`.

| Điểm đến | Video trước lượt | Video thêm mới | Tổng video sau lượt | Trang mới | Tổng trang |
|---|---:|---:|---:|---:|---:|
| Hạ Long | 1.753 | 0 | 1.753 | 0 | 48 |
| Cần Thơ | 623 | 0 | 623 | 0 | 16 |
| Sa Pa | 574 | 0 | 574 | 0 | 16 |
| Nha Trang | 564 | 395 | 959 | 9 | 25 |
| Đà Lạt | 576 | 418 | 994 | 9 | 25 |
| Phú Quốc | 521 | 0 | 521 | 0 | 16 |
| **Tổng** | **4.611** | **813** | **5.424** | **18** | **146** |

Đã đối chiếu 5.424 dòng với 5.424 YouTube ID riêng biệt. Lượt này dùng 1.818 đơn vị theo bộ đếm của script, lũy kế 4.747/10.000 trong ngày. Có 0 video được đánh dấu giữ và 0 bình luận thô.

## 02/12/2026, 21:18 — Hoàn tất sàng lọc video

Ba nhóm đã điền xong file `screening/Tập GOLD ABSA DU LỊCH.xlsx` (bỏ Shorts và video không có bình luận) và đã chạy `python screening_xlsx.py import` vào `meta/candidates.csv`. Chưa chạy `finalize` vì máy chạy lệnh chưa có API key; chưa có bình luận thô.

| Điểm đến | Video đã xem | Giữ (Y) | GOLD | POOL | Kênh GOLD | Tổng `comment_count` GOLD |
|---|---:|---:|---:|---:|---:|---:|
| Hạ Long | 476 | 364 | 36 | 328 | 28 | 14.844 |
| Sa Pa | 277 | 201 | 34 | 167 | 26 | 14.814 |
| Nha Trang | 434 | 192 | 34 | 158 | 28 | 12.074 |
| Đà Lạt | 457 | 342 | 31 | 311 | 25 | 12.093 |
| Phú Quốc | 243 | 189 | 36 | 153 | 26 | 3.198 |
| Cần Thơ | 242 | 201 | 32 | 169 | 26 | 24.648 |
| **Tổng** | **2.129** | **1.489** | **203** | **1.286** | | |

Mọi điểm đến đạt 30–40 video GOLD, ≥ 10 kênh, ≥ 3 năm, đủ 4 mùa, đủ 6 loại video. Còn lại: Phú Quốc có tổng `comment_count` GOLD dưới 4.000, cần đổi thêm video POOL nhiều bình luận sang GOLD trước khi thu bình luận.
