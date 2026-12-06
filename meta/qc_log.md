# Biên bản thu thập và làm sạch dữ liệu ViTravel-ABSA

Cập nhật tự động lúc 2026-12-03 08:16 (`python scripts/vitravel_collect.py log`).

## 1. Thu thập

- Ngày thu thập bình luận: 2026-12-02 đến 2026-12-03
- Nguồn: YouTube Data API v3

| Điểm đến | Ứng viên | Đã xem | Giữ | GOLD | POOL | Kênh GOLD |
|---|---:|---:|---:|---:|---:|---:|
|  | 3 | 3 | 0 | 0 | 0 | 0 |
| CANTHO | 623 | 242 | 201 | 32 | 169 | 26 |
| DALAT | 992 | 455 | 342 | 31 | 311 | 25 |
| HALONG | 1753 | 476 | 364 | 36 | 328 | 28 |
| NHATRANG | 958 | 433 | 192 | 34 | 158 | 28 |
| PHUQUOC | 521 | 243 | 189 | 36 | 153 | 26 |
| SAPA | 574 | 277 | 201 | 34 | 167 | 26 |

## 2. Sàng lọc kép (người B xem lại)

- Chưa có (chạy `recheck` rồi `recheck --score`).

## 3. Làm sạch

| destination | raw | kept | duplicate | repeat_in_video | repeat_across_videos | link_only | spam_ads | travel_ad_contact | other_language | gibberish | empty | pii_masked |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CANTHO | 33502 | 32745 | 0 | 129 | 38 | 11 | 23 | 11 | 416 | 114 | 15 | 1233 |
| DALAT | 35241 | 34411 | 0 | 140 | 52 | 13 | 48 | 11 | 455 | 71 | 40 | 1226 |
| HALONG | 42132 | 41096 | 0 | 199 | 41 | 50 | 144 | 33 | 469 | 88 | 12 | 1770 |
| NHATRANG | 27043 | 25924 | 0 | 484 | 36 | 11 | 47 | 22 | 469 | 37 | 13 | 1279 |
| PHUQUOC | 23187 | 22483 | 0 | 296 | 51 | 24 | 51 | 18 | 232 | 12 | 20 | 1019 |
| SAPA | 41223 | 40316 | 0 | 127 | 55 | 28 | 161 | 11 | 473 | 39 | 13 | 1140 |
| ALL | 202328 | 196975 | 0 | 1375 | 273 | 137 | 474 | 106 | 2514 | 361 | 113 | 7667 |

- Số bình luận che tay: 0

## 4. Kiểm tra mẫu làm sạch

- Chưa có (chạy `qc` rồi `qc --score`).

## 5. Ràng buộc lấy mẫu (kết quả `report`)

```
Số bình luận: đã làm sạch. Gold tính tối đa 150 bình luận mỗi video.

== HALONG: 36 GOLD / 328 POOL video; 28 kênh gold, kênh lớn nhất 8%; 8 năm, 4 mùa; bình luận gold 3747, pool 30177

== SAPA: 34 GOLD / 167 POOL video; 26 kênh gold, kênh lớn nhất 11%; 9 năm, 4 mùa; bình luận gold 4115, pool 25883

== NHATRANG: 34 GOLD / 158 POOL video; 28 kênh gold, kênh lớn nhất 10%; 7 năm, 4 mùa; bình luận gold 4306, pool 14126

== DALAT: 31 GOLD / 311 POOL video; 25 kênh gold, kênh lớn nhất 9%; 7 năm, 4 mùa; bình luận gold 3882, pool 22777

== PHUQUOC: 36 GOLD / 153 POOL video; 26 kênh gold, kênh lớn nhất 10%; 7 năm, 4 mùa; bình luận gold 2744, pool 19397

== CANTHO: 32 GOLD / 169 POOL video; 26 kênh gold, kênh lớn nhất 9%; 10 năm, 4 mùa; bình luận gold 3484, pool 11913
```

<!-- AUTO-END: phần trên do lệnh log tạo; phần dưới tự điền, script không ghi đè -->
## Ghi chú thủ công

- Quy tắc làm sạch đã sửa và lý do:
- Cảnh báo của report được chấp nhận và lý do:
- Điểm đến dự phòng đã dùng (nếu có):
- Ghi chú khác:

### Kiểm tra ngày 06/12/2026

- Bản dữ liệu 03/12 có 582/196.975 bình luận giữ mang `[PHONE]` hoặc `[EMAIL]`, trên tổng 7.667 dòng được che theo mọi nhóm. Kiểm tra mẫu 50 dòng phát hiện mẫu quảng cáo lọt qua và một bình luận còn hai số dạng `(+84)` trong snapshot cũ. Đã chạy thử quy tắc hiện tại và mở rộng nhóm quảng cáo.
- Lần chạy thử giữ 196.919/202.328 bình luận, loại thêm 56 so với snapshot 03/12. `report` xác nhận cả sáu điểm đến đạt chỉ tiêu GOLD sau cap, Phú Quốc còn 2.744 bình luận. Kết quả này lấy từ bản sao.
- QC của nhóm chưa có bản đã điền tại chỗ. Kiểm tra sơ bộ 25 dòng `kept` mỗi điểm đến phát hiện 1 ca giữ nhầm ở Nha Trang và 1 ở Sa Pa. Chờ nhập kết quả của nhóm, kiểm tra lại dữ liệu sau sửa và ghi số nghiệm thu. [Kế hoạch và kết quả chi tiết](../KE_HOACH_DU_AN.md)
