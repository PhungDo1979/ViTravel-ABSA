# Độ đồng thuận giữa người gán nhãn

6 người (B1, B2, N1, N2, T1, T2), 299 bình luận, 299 bình luận có đủ mọi người. Đã loại: C036362.
Thống kê trước phân xử. Cách tính: xem đầu `scripts/iaa.py`. κ `n/a` = mọi phiếu cùng một nhãn.

## Nghiệm thu gán thử (mục 14.4)

Đồng thuận giữa người gán. Sát hạch từng người (mục 13.5: κ và F1 span ≥ 0,70 **so với đáp án**) cần tập đáp án đã phân xử, chạy riêng.

| Chỉ số | Giá trị | Kết luận |
|---|---:|---|
| κ target (Cohen TB theo cặp) | 0.771 | trên mức tối thiểu 0,60 |
| κ aspect_category (Cohen TB theo cặp) | 0.768 | trên mức tối thiểu 0,60 |
| κ sentiment (khía cạnh) (Cohen TB theo cặp) | 0.771 | trên mức tối thiểu 0,60 |
| F1 span khía cạnh, khớp chính xác | 0.465 | báo cáo, mục 14.2 |
| F1 span khía cạnh, chồng lấn | 0.623 | báo cáo, mục 14.2 |
| F1 span ý kiến, chồng lấn | 0.681 | báo cáo, mục 14.2 |
| F1 bộ đầy đủ, khớp chính xác | 0.205 | tham chiếu: ACOS 0,759; MEMD-ABSA 0,685 |

## Trường cấp bình luận

| Trường | Fleiss κ | Cohen κ TB (min–max) | κ gộp cặp | Nhất trí cặp | Nhất trí tuyệt đối |
|---|---:|---:|---:|---:|---:|
| Có khía cạnh | 0.605 | 0.610 (0.429–0.751) | 0.605 | 81.0% | 176/299 |
| comment_type | 0.624 | 0.626 (0.487–0.730) | 0.624 | 75.9% | 148/299 |
| sarcasm | 0.035 | 0.017 (-0.006–0.218) | 0.038 | 98.9% | 290/299 |
| dialect_markers | 0.285 | 0.248 (-0.012–0.482) | 0.285 | 90.5% | 239/299 |
| context_used | 0.216 | 0.193 (-0.018–0.479) | 0.220 | 90.6% | 235/299 |
| question_aspects | 0.662 | 0.662 (0.526–0.763) | 0.662 | 95.9% | 278/299 |
| status (cần phân xử) | 0.058 | 0.068 (-0.046–0.288) | 0.061 | 84.1% | 183/299 |

## Thuộc tính trên khía cạnh / ý kiến đã căn chỉnh

category, nhóm, tường minh/ẩn: ghép theo span chồng lấn. target, sentiment: thêm điều kiện cùng category (mục 14.2). link_sentiment: ghép OPINION chồng lấn. Cặp có giá trị thiếu bị bỏ.

| Trường | Cohen κ TB (min–max) | κ gộp cặp | Nhất trí | Số cặp đã căn chỉnh |
|---|---:|---:|---:|---:|
| aspect_category | 0.768 (0.611–0.853) | 0.780 | 79.4% | 1480 |
| category (nhóm cấp cao) | 0.774 (0.607–0.858) | 0.785 | 80.3% | 1480 |
| target | 0.771 (0.577–0.942) | 0.789 | 84.9% | 1207 |
| sentiment (khía cạnh) | 0.771 (0.534–0.931) | 0.804 | 92.4% | 1207 |
| link_sentiment (ý kiến) | 0.870 (0.667–1.000) | 0.875 | 97.3% | 1425 |
| Tường minh / ẩn | 0.815 (0.556–1.000) | 0.847 | 96.8% | 1480 |

## Span, bộ đầy đủ và liên kết (F1 theo cặp)

| Thành phần | F1 chính xác (TB cặp) | F1 chồng lấn (TB cặp) | F1 chính xác (gộp) | F1 chồng lấn (gộp) |
|---|---:|---:|---:|---:|
| ASPECT (tường minh) | 0.501 | 0.637 | 0.496 | 0.629 |
| IMPLICIT_ASPECT | 0.207 | 0.382 | 0.223 | 0.397 |
| Khía cạnh (cả hai loại) | 0.465 | 0.623 | 0.461 | 0.615 |
| OPINION | 0.414 | 0.681 | 0.423 | 0.683 |
| EVIDENCE | 0.368 | 0.672 | 0.363 | 0.661 |
| Bộ đầy đủ | 0.205 | 0.369 | 0.214 | 0.375 |
| Liên kết | 0.181 | 0.583 | 0.187 | 0.584 |

## Theo điểm đến

| Điểm đến | Câu | Fleiss κ có khía cạnh | Fleiss κ comment_type | κ category | κ target | κ sentiment | F1 khía cạnh chồng lấn | F1 bộ chính xác |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| CANTHO | 49 | 0.503 | 0.579 | 0.795 | 0.625 | 0.880 | 0.576 | 0.230 |
| DALAT | 50 | 0.498 | 0.567 | 0.855 | 0.886 | 0.766 | 0.532 | 0.254 |
| HALONG | 50 | 0.651 | 0.644 | 0.650 | 0.729 | 0.681 | 0.663 | 0.166 |
| NHATRANG | 50 | 0.582 | 0.584 | 0.734 | 0.827 | 0.792 | 0.611 | 0.193 |
| PHUQUOC | 50 | 0.815 | 0.775 | 0.781 | 0.726 | 0.695 | 0.740 | 0.240 |
| SAPA | 50 | 0.553 | 0.544 | 0.718 | 0.740 | 0.766 | 0.585 | 0.149 |

## Theo người gán

Mỗi cột κ/F1 là trung bình của người đó với từng người còn lại. Người lệch hẳn nhóm cần đào tạo lại trước khi gán tập test.

| Người | Câu | Tỷ lệ có khía cạnh | Số khía cạnh | Xin phân xử | Trùng đa số (có khía cạnh) | κ có khía cạnh | κ comment_type | κ category | κ sentiment | F1 khía cạnh chồng lấn | F1 bộ chính xác | Lỗi cấu trúc | Trung vị giây/câu | Tổng giờ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| B1 | 299 | 38.5% | 152 | 59 | 90.6% | 0.661 | 0.682 | 0.763 | 0.810 | 0.669 | 0.232 | 2 | 64.5 | 12.44 |
| B2 | 299 | 57.9% | 293 | 8 | 77.6% | 0.533 | 0.592 | 0.804 | 0.799 | 0.549 | 0.225 | 31 | 32.0 | 4.2 |
| N1 | 299 | 34.1% | 125 | 1 | 88.3% | 0.633 | 0.637 | 0.800 | 0.755 | 0.643 | 0.210 | 26 | 43.4 | 10.55 |
| N2 | 299 | 37.5% | 134 | 72 | 83.9% | 0.600 | 0.649 | 0.795 | 0.837 | 0.636 | 0.218 | 4 | 5.9 | 0.52 |
| T1 | 299 | 28.8% | 100 | 16 | 84.3% | 0.571 | 0.578 | 0.669 | 0.630 | 0.565 | 0.111 | 43 | 16.8 | 15.13 |
| T2 | 299 | 43.1% | 159 | 11 | 90.6% | 0.663 | 0.619 | 0.776 | 0.797 | 0.676 | 0.235 | 62 | 42.8 | 5.97 |

## Nhầm lẫn thường gặp (mục 14.3)

Đếm theo cặp người (6 người = 15 cặp, nên một câu có thể được đếm nhiều lần), sau căn chỉnh.

- **aspect_category**: OVERALL ↔ SCENERY (50); ATTRACTION ↔ SCENERY (40); ACCOMMODATION ↔ SCENERY (32); CLEANLINESS ↔ ENVIRONMENT (13); ATTRACTION ↔ CLEANLINESS (13); ENVIRONMENT ↔ SCENERY (10); ATTRACTION ↔ OVERALL (7); LOCATION ↔ OVERALL (7)
- **target**: DESTINATION ↔ SERVICE (164); DESTINATION ↔ VIDEO (1)
- **sentiment (khía cạnh)**: neutral ↔ positive (36); negative ↔ positive (16); positive ↔ undetermined (9); negative ↔ neutral (9); negative ↔ undetermined (4); mixed ↔ positive (4); neutral ↔ undetermined (3); mixed ↔ negative (2)
- **link_sentiment (ý kiến)**: negative ↔ undetermined (16); positive ↔ undetermined (12); negative ↔ positive (9)
- **comment_type**: OPINION ↔ OTHER (404); OTHER ↔ VIDEO_OPINION (216); INFORMATION ↔ OTHER (206); OTHER ↔ QUESTION (93); OPINION ↔ VIDEO_OPINION (70); INFORMATION ↔ OPINION (34); OPINION ↔ QUESTION (30); INFORMATION ↔ QUESTION (14)
- **Tường minh / ẩn**: ASPECT ↔ IMPLICIT_ASPECT (42)

## Lỗi cấu trúc

Chi tiết trong `issues.csv`. Sửa trong Label Studio rồi xuất lại; `absa_labelstudio.py export` sẽ từ chối các lượt còn lỗi thiếu thuộc tính hoặc liên kết.

`export_that_bai` là lỗi đầu tiên mà export gặp (lượt đó chưa chạy được validator); các mã khác liệt kê đủ từng vùng. `validator_<mục>` là lỗi của validate_absa.py theo mục trong hướng dẫn.

| Mức | Mã lỗi | Số lần | Số lượt gán | Theo người |
|---|---|---:|---:|---|
| ERROR | validator_15.3 | 125 | 108 | B1 2, B2 28, N1 14, N2 3, T1 27, T2 51 |
| ERROR | validator_11.3 | 18 | 18 | B2 1, N1 3, T1 10, T2 4 |
| ERROR | validator_9.2 | 12 | 12 | B2 1, N1 2, T1 6, T2 3 |
| ERROR | validator_10.11 | 10 | 7 | B2 1, N1 4, N2 1, T2 4 |
| ERROR | validator_5.2 | 3 | 3 | N1 3 |
| WARN | validator_warn | 75 | 75 | B1 14, B2 17, N1 7, N2 5, T1 1, T2 31 |
| WARN | phan_xu_thieu_ghi_chu | 15 | 15 | T1 15 |
| WARN | question_thieu_question_aspects | 12 | 12 | B1 8, N1 1, N2 1, T2 2 |
| WARN | thuoc_tinh_sai_vung | 5 | 2 | B1 1, T2 4 |
| WARN | evidence_khong_lien_ket | 1 | 1 | T1 1 |

Ưu tiên phân xử: `disagreements.csv` xếp theo điểm bất đồng (chia đôi có/không khía cạnh, lệch category, lệch comment_type, số người xin phân xử).
