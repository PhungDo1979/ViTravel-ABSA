# Độ đồng thuận giữa người gán nhãn

6 người (B1, B2, N1, N2, T1, T2), 299 bình luận, 299 bình luận có đủ mọi người. Đã loại: C036362.
Thống kê trước phân xử. Cách tính: xem đầu `scripts/iaa.py`. κ `n/a` = mọi phiếu cùng một nhãn.

## Nghiệm thu gán thử (mục 14.4)

Đồng thuận giữa người gán. Sát hạch từng người (mục 13.5: κ và F1 span ≥ 0,70 **so với đáp án**) cần tập đáp án đã phân xử, chạy riêng.

| Chỉ số | Giá trị | Kết luận |
|---|---:|---|
| κ target (Cohen TB theo cặp) | 0.772 | trên mức tối thiểu 0,60 |
| κ aspect_category (Cohen TB theo cặp) | 0.779 | trên mức tối thiểu 0,60 |
| κ sentiment (khía cạnh) (Cohen TB theo cặp) | 0.842 | đạt mục tiêu 0,80 |
| F1 span khía cạnh, khớp chính xác | 0.471 | báo cáo, mục 14.2 |
| F1 span khía cạnh, chồng lấn | 0.627 | báo cáo, mục 14.2 |
| F1 span ý kiến, chồng lấn | 0.682 | báo cáo, mục 14.2 |
| F1 bộ đầy đủ, khớp chính xác | 0.211 | tham chiếu: ACOS 0,759; MEMD-ABSA 0,685 |

## Trường cấp bình luận

| Trường | Fleiss κ | Cohen κ TB (min–max) | κ gộp cặp | Nhất trí cặp | Nhất trí tuyệt đối |
|---|---:|---:|---:|---:|---:|
| Có khía cạnh | 0.603 | 0.610 (0.424–0.742) | 0.604 | 81.1% | 177/299 |
| comment_type | 0.648 | 0.651 (0.489–0.748) | 0.648 | 77.6% | 158/299 |
| sarcasm | 0.035 | 0.017 (-0.006–0.218) | 0.038 | 98.9% | 290/299 |
| dialect_markers | 0.304 | 0.268 (-0.011–0.492) | 0.304 | 90.6% | 239/299 |
| context_used | 0.278 | 0.290 (0.097–0.427) | 0.279 | 88.0% | 221/299 |
| question_aspects | 0.659 | 0.659 (0.558–0.717) | 0.659 | 95.9% | 279/299 |
| status (cần phân xử) | 0.057 | 0.067 (-0.046–0.282) | 0.060 | 84.0% | 182/299 |

## Thuộc tính trên khía cạnh / ý kiến đã căn chỉnh

category, nhóm, tường minh/ẩn: ghép theo span chồng lấn. target, sentiment: thêm điều kiện cùng category (mục 14.2). link_sentiment: ghép OPINION chồng lấn. Cặp có giá trị thiếu bị bỏ.

| Trường | Cohen κ TB (min–max) | κ gộp cặp | Nhất trí | Số cặp đã căn chỉnh |
|---|---:|---:|---:|---:|
| aspect_category | 0.779 (0.642–0.853) | 0.790 | 80.4% | 1455 |
| category (nhóm cấp cao) | 0.786 (0.643–0.858) | 0.796 | 81.3% | 1455 |
| target | 0.772 (0.570–0.941) | 0.792 | 85.0% | 1195 |
| sentiment (khía cạnh) | 0.842 (0.659–0.931) | 0.859 | 94.6% | 1194 |
| link_sentiment (ý kiến) | 0.913 (0.842–1.000) | 0.908 | 98.1% | 1397 |
| Tường minh / ẩn | 0.823 (0.581–1.000) | 0.849 | 97.3% | 1455 |

## Span, bộ đầy đủ và liên kết (F1 theo cặp)

| Thành phần | F1 chính xác (TB cặp) | F1 chồng lấn (TB cặp) | F1 chính xác (gộp) | F1 chồng lấn (gộp) |
|---|---:|---:|---:|---:|
| ASPECT (tường minh) | 0.499 | 0.638 | 0.496 | 0.631 |
| IMPLICIT_ASPECT | 0.212 | 0.385 | 0.225 | 0.389 |
| Khía cạnh (cả hai loại) | 0.471 | 0.627 | 0.466 | 0.617 |
| OPINION | 0.414 | 0.682 | 0.424 | 0.683 |
| EVIDENCE | 0.372 | 0.674 | 0.366 | 0.662 |
| Bộ đầy đủ | 0.211 | 0.386 | 0.219 | 0.390 |
| Liên kết | 0.185 | 0.592 | 0.191 | 0.592 |

## Theo điểm đến

| Điểm đến | Câu | Fleiss κ có khía cạnh | Fleiss κ comment_type | κ category | κ target | κ sentiment | F1 khía cạnh chồng lấn | F1 bộ chính xác |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| CANTHO | 49 | 0.480 | 0.570 | 0.799 | 0.619 | 0.893 | 0.570 | 0.228 |
| DALAT | 50 | 0.509 | 0.573 | 0.865 | 0.906 | 0.828 | 0.548 | 0.285 |
| HALONG | 50 | 0.650 | 0.652 | 0.643 | 0.725 | 0.744 | 0.672 | 0.170 |
| NHATRANG | 50 | 0.589 | 0.657 | 0.736 | 0.827 | 0.790 | 0.618 | 0.197 |
| PHUQUOC | 50 | 0.815 | 0.836 | 0.821 | 0.724 | 0.873 | 0.741 | 0.243 |
| SAPA | 50 | 0.544 | 0.547 | 0.724 | 0.746 | 0.880 | 0.579 | 0.151 |

## Theo người gán

Mỗi cột κ/F1 là trung bình của người đó với từng người còn lại. Người lệch hẳn nhóm cần đào tạo lại trước khi gán tập test.

| Người | Câu | Tỷ lệ có khía cạnh | Số khía cạnh | Xin phân xử | Trùng đa số (có khía cạnh) | κ có khía cạnh | κ comment_type | κ category | κ sentiment | F1 khía cạnh chồng lấn | F1 bộ chính xác | Lỗi cấu trúc | Trung vị giây/câu | Tổng giờ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| B1 | 299 | 38.5% | 152 | 60 | 90.3% | 0.662 | 0.700 | 0.775 | 0.845 | 0.674 | 0.237 | 0 | 64.5 | 13.0 |
| B2 | 299 | 57.9% | 290 | 8 | 75.9% | 0.521 | 0.598 | 0.816 | 0.853 | 0.548 | 0.229 | 6 | 32.6 | 4.75 |
| N1 | 299 | 33.4% | 121 | 1 | 88.3% | 0.640 | 0.662 | 0.802 | 0.841 | 0.647 | 0.217 | 0 | 43.4 | 11.7 |
| N2 | 299 | 37.5% | 134 | 72 | 83.9% | 0.604 | 0.659 | 0.800 | 0.893 | 0.640 | 0.219 | 0 | 5.9 | 0.54 |
| T1 | 299 | 28.4% | 98 | 16 | 83.9% | 0.574 | 0.604 | 0.695 | 0.751 | 0.574 | 0.122 | 1 | 16.8 | 15.55 |
| T2 | 299 | 40.1% | 148 | 11 | 89.3% | 0.657 | 0.681 | 0.787 | 0.868 | 0.678 | 0.243 | 3 | 44.0 | 6.25 |

## Nhầm lẫn thường gặp (mục 14.3)

Đếm theo cặp người (6 người = 15 cặp, nên một câu có thể được đếm nhiều lần), sau căn chỉnh.

- **aspect_category**: OVERALL ↔ SCENERY (50); ATTRACTION ↔ SCENERY (42); ACCOMMODATION ↔ SCENERY (32); ATTRACTION ↔ CLEANLINESS (13); CLEANLINESS ↔ ENVIRONMENT (12); ENVIRONMENT ↔ SCENERY (10); ATTRACTION ↔ OVERALL (7); LOCATION ↔ OVERALL (7)
- **target**: DESTINATION ↔ SERVICE (162)
- **sentiment (khía cạnh)**: neutral ↔ positive (28); negative ↔ positive (7); negative ↔ neutral (7); negative ↔ undetermined (6); positive ↔ undetermined (5); mixed ↔ positive (4); mixed ↔ negative (2); neutral ↔ undetermined (1)
- **link_sentiment (ý kiến)**: positive ↔ undetermined (10); negative ↔ undetermined (10); negative ↔ positive (7)
- **comment_type**: OPINION ↔ OTHER (398); OTHER ↔ VIDEO_OPINION (208); INFORMATION ↔ OTHER (206); OTHER ↔ QUESTION (94); OPINION ↔ QUESTION (30); INFORMATION ↔ OPINION (26); OPINION ↔ VIDEO_OPINION (16); INFORMATION ↔ QUESTION (11)
- **Tường minh / ẩn**: ASPECT ↔ IMPLICIT_ASPECT (35)

## Lỗi cấu trúc

Chi tiết trong `issues.csv`. Sửa trong Label Studio rồi xuất lại; `absa_labelstudio.py export` sẽ từ chối các lượt còn lỗi thiếu thuộc tính hoặc liên kết.

`export_that_bai` là lỗi đầu tiên mà export gặp (lượt đó chưa chạy được validator); các mã khác liệt kê đủ từng vùng. `validator_<mục>` là lỗi của validate_absa.py theo mục trong hướng dẫn.

| Mức | Mã lỗi | Số lần | Số lượt gán | Theo người |
|---|---|---:|---:|---|
| ERROR | validator_15.3 | 5 | 5 | B2 3, T1 1, T2 1 |
| ERROR | validator_10.11 | 3 | 3 | B2 1, T2 2 |
| ERROR | thieu_aspect_sentiment | 1 | 1 | B2 1 |
| ERROR | export_that_bai | 1 | 1 | B2 1 |
| WARN | validator_warn | 75 | 75 | B1 14, B2 17, N1 7, N2 5, T1 1, T2 31 |
| WARN | phan_xu_thieu_ghi_chu | 15 | 15 | T1 15 |
| WARN | question_thieu_question_aspects | 11 | 11 | B1 8, N2 1, T2 2 |
| WARN | thuoc_tinh_sai_vung | 5 | 2 | B1 1, T2 4 |
| WARN | evidence_khong_lien_ket | 2 | 2 | T1 1, T2 1 |

Ưu tiên phân xử: `disagreements.csv` xếp theo điểm bất đồng (chia đôi có/không khía cạnh, lệch category, lệch comment_type, số người xin phân xử).
