# Độ đồng thuận giữa người gán nhãn

7 người (B1, B2, KEY, N1, N2, T1, T2), 100 bình luận, 100 bình luận có đủ mọi người.
Thống kê trước phân xử. Cách tính: xem đầu `scripts/iaa.py`. κ `n/a` = mọi phiếu cùng một nhãn.

## Sát hạch so với đáp án (mục 13.5)

Đạt khi κ target, category, polarity ≥ 0,70 và F1 span khía cạnh ≥ 0,70 tính theo **khớp chồng lấn** (chốt 16/12). Cột khớp chính xác để tham khảo.

| Người | Câu | κ target | κ category | κ polarity | F1 span chính xác | F1 span chồng lấn | Đạt (chính xác) | Đạt (chồng lấn) |
|---|---:|---:|---:|---:|---:|---:|---|---|
| B1 | 100 | 0.926 | 0.882 | 0.884 | 0.712 | 0.883 | đạt | đạt |
| B2 | 100 | 0.955 | 0.839 | 1.000 | 0.683 | 0.792 | **chưa** | đạt |
| N1 | 100 | 0.940 | 0.855 | 1.000 | 0.662 | 0.781 | **chưa** | đạt |
| N2 | 100 | 0.770 | 0.872 | 1.000 | 0.631 | 0.765 | **chưa** | đạt |
| T1 | 100 | 0.759 | 0.605 | 0.722 | 0.412 | 0.662 | **chưa** | **chưa** |
| T2 | 100 | 0.921 | 0.894 | 0.919 | 0.725 | 0.838 | đạt | đạt |

## Nghiệm thu gán thử (mục 14.4)

Đồng thuận giữa người gán. Sát hạch từng người (mục 13.5: κ và F1 span ≥ 0,70 **so với đáp án**) cần tập đáp án đã phân xử, chạy riêng.

| Chỉ số | Giá trị | Kết luận |
|---|---:|---|
| κ target (Cohen TB theo cặp) | 0.847 | đạt mục tiêu 0,80 |
| κ aspect_category (Cohen TB theo cặp) | 0.780 | trên mức tối thiểu 0,60 |
| κ sentiment (khía cạnh) (Cohen TB theo cặp) | 0.882 | đạt mục tiêu 0,80 |
| F1 span khía cạnh, khớp chính xác | 0.572 | báo cáo, mục 14.2 |
| F1 span khía cạnh, chồng lấn | 0.738 | báo cáo, mục 14.2 |
| F1 span ý kiến, chồng lấn | 0.742 | báo cáo, mục 14.2 |
| F1 bộ đầy đủ, khớp chính xác | 0.296 | tham chiếu: ACOS 0,759; MEMD-ABSA 0,685 |

## Trường cấp bình luận

| Trường | Fleiss κ | Cohen κ TB (min–max) | κ gộp cặp | Nhất trí cặp | Nhất trí tuyệt đối |
|---|---:|---:|---:|---:|---:|
| Có khía cạnh | 0.691 | 0.695 (0.430–0.959) | 0.692 | 85.0% | 63/100 |
| comment_type | 0.736 | 0.736 (0.506–0.896) | 0.736 | 82.1% | 58/100 |
| sarcasm | -0.004 | 0.000 (0.000–0.000) | 0.000 | 99.1% | 97/100 |
| dialect_markers | 0.298 | 0.249 (0.000–0.524) | 0.298 | 94.2% | 86/100 |
| context_used | 0.125 | 0.128 (-0.044–0.426) | 0.127 | 88.9% | 71/100 |
| question_aspects | -0.001 | 0.000 (0.000–0.000) | -0.001 | 99.7% | 99/100 |
| status (cần phân xử) | 0.042 | 0.026 (-0.038–0.399) | 0.044 | 88.0% | 67/100 |

## Thuộc tính trên khía cạnh / ý kiến đã căn chỉnh

category, nhóm, tường minh/ẩn: ghép theo span chồng lấn. target, sentiment: thêm điều kiện cùng category (mục 14.2). link_sentiment: ghép OPINION chồng lấn. Cặp có giá trị thiếu bị bỏ.

| Trường | Cohen κ TB (min–max) | κ gộp cặp | Nhất trí | Số cặp đã căn chỉnh |
|---|---:|---:|---:|---:|
| aspect_category | 0.780 (0.595–0.894) | 0.790 | 81.1% | 1189 |
| category (nhóm cấp cao) | 0.782 (0.587–0.908) | 0.793 | 81.7% | 1189 |
| target | 0.847 (0.717–0.972) | 0.862 | 90.0% | 993 |
| sentiment (khía cạnh) | 0.882 (0.610–1.000) | 0.900 | 95.9% | 993 |
| link_sentiment (ý kiến) | 0.970 (0.843–1.000) | 0.981 | 99.5% | 1113 |
| Tường minh / ẩn | 0.194 (-0.025–0.660) | 0.237 | 96.6% | 1189 |

## Span, bộ đầy đủ và liên kết (F1 theo cặp)

| Thành phần | F1 chính xác (TB cặp) | F1 chồng lấn (TB cặp) | F1 chính xác (gộp) | F1 chồng lấn (gộp) |
|---|---:|---:|---:|---:|
| ASPECT (tường minh) | 0.598 | 0.745 | 0.605 | 0.751 |
| IMPLICIT_ASPECT | 0.006 | 0.056 | 0.012 | 0.074 |
| Khía cạnh (cả hai loại) | 0.572 | 0.738 | 0.577 | 0.739 |
| OPINION | 0.487 | 0.742 | 0.502 | 0.748 |
| EVIDENCE | 0.439 | 0.766 | 0.444 | 0.765 |
| Bộ đầy đủ | 0.296 | 0.501 | 0.309 | 0.513 |
| Liên kết | 0.233 | 0.678 | 0.244 | 0.686 |

## Theo điểm đến

| Điểm đến | Câu | Fleiss κ có khía cạnh | Fleiss κ comment_type | κ category | κ target | κ sentiment | F1 khía cạnh chồng lấn | F1 bộ chính xác |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| CANTHO | 17 | 0.395 | 0.538 | 0.864 | 0.729 | 1.000 | 0.699 | 0.356 |
| DALAT | 17 | 0.817 | 0.786 | 0.887 | 0.913 | 0.831 | 0.803 | 0.402 |
| HALONG | 17 | 0.853 | 0.833 | 0.553 | 0.818 | 0.781 | 0.812 | 0.234 |
| NHATRANG | 17 | 0.458 | 0.585 | 0.702 | 0.859 | 0.927 | 0.615 | 0.249 |
| PHUQUOC | 16 | 0.924 | 0.945 | 0.817 | 0.785 | -0.015 | 0.817 | 0.291 |
| SAPA | 16 | 0.715 | 0.733 | 0.714 | 0.756 | 0.915 | 0.646 | 0.231 |

## Theo người gán

Mỗi cột κ/F1 là trung bình của người đó với từng người còn lại. Người lệch hẳn nhóm cần đào tạo lại trước khi gán tập test.

| Người | Câu | Tỷ lệ có khía cạnh | Số khía cạnh | Xin phân xử | Trùng đa số (có khía cạnh) | κ có khía cạnh | κ comment_type | κ category | κ sentiment | F1 khía cạnh chồng lấn | F1 bộ chính xác | Lỗi cấu trúc | Trung vị giây/câu | Tổng giờ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| B1 | 100 | 59.0% | 78 | 19 | 96.9% | 0.757 | 0.766 | 0.771 | 0.881 | 0.779 | 0.312 | 0 | 78.0 | 4.48 |
| B2 | 100 | 72.0% | 117 | 1 | 85.9% | 0.627 | 0.706 | 0.794 | 0.883 | 0.695 | 0.320 | 0 | 33.7 | 1.72 |
| KEY | 100 | 59.0% | 85 | 0 | 99.0% | 0.785 | 0.811 | 0.824 | 0.921 | 0.787 | 0.387 | 0 | 24.1 | 1.97 |
| N1 | 100 | 56.0% | 66 | 0 | 90.0% | 0.708 | 0.764 | 0.819 | 0.891 | 0.749 | 0.276 | 0 | 71.6 | 4.06 |
| N2 | 100 | 53.0% | 64 | 23 | 86.6% | 0.646 | 0.717 | 0.796 | 0.967 | 0.732 | 0.284 | 0 | 6.1 | 0.19 |
| T1 | 100 | 44.0% | 51 | 2 | 83.5% | 0.591 | 0.611 | 0.662 | 0.745 | 0.645 | 0.152 | 0 | 39.3 | 7.31 |
| T2 | 100 | 63.0% | 75 | 2 | 94.9% | 0.749 | 0.777 | 0.792 | 0.882 | 0.776 | 0.341 | 0 | 56.3 | 2.2 |

## Nhầm lẫn thường gặp (mục 14.3)

Đếm theo cặp người (6 người = 15 cặp, nên một câu có thể được đếm nhiều lần), sau căn chỉnh.

- **aspect_category**: OVERALL ↔ SCENERY (63); ATTRACTION ↔ SCENERY (28); ACCOMMODATION ↔ SCENERY (22); CLEANLINESS ↔ ENVIRONMENT (18); CLEANLINESS ↔ FOOD (8); ENVIRONMENT ↔ SCENERY (8); LOCATION ↔ OVERALL (8); ACCOMMODATION ↔ TRANSPORT (6)
- **target**: DESTINATION ↔ SERVICE (88)
- **sentiment (khía cạnh)**: neutral ↔ positive (23); negative ↔ positive (6); negative ↔ neutral (4); mixed ↔ positive (2)
- **link_sentiment (ý kiến)**: negative ↔ positive (4)
- **comment_type**: OPINION ↔ OTHER (162); OTHER ↔ VIDEO_OPINION (88); INFORMATION ↔ OTHER (62); INFORMATION ↔ OPINION (23); OTHER ↔ QUESTION (20); OPINION ↔ VIDEO_OPINION (9); INFORMATION ↔ VIDEO_OPINION (7); QUESTION ↔ VIDEO_OPINION (4)
- **Tường minh / ẩn**: ASPECT ↔ IMPLICIT_ASPECT (36)

## Lỗi cấu trúc

Chi tiết trong `issues.csv`. Sửa trong Label Studio rồi xuất lại; `absa_labelstudio.py export` sẽ từ chối các lượt còn lỗi thiếu thuộc tính hoặc liên kết.

`export_that_bai` là lỗi đầu tiên mà export gặp (lượt đó chưa chạy được validator); các mã khác liệt kê đủ từng vùng. `validator_<mục>` là lỗi của validate_absa.py theo mục trong hướng dẫn.

| Mức | Mã lỗi | Số lần | Số lượt gán | Theo người |
|---|---|---:|---:|---|
| WARN | validator_warn | 17 | 17 | B1 5, B2 3, N1 3, T1 1, T2 5 |
| WARN | question_thieu_question_aspects | 3 | 3 | B1 2, T2 1 |
| WARN | phan_xu_thieu_ghi_chu | 2 | 2 | T1 2 |

Ưu tiên phân xử: `disagreements.csv` xếp theo điểm bất đồng (chia đôi có/không khía cạnh, lệch category, lệch comment_type, số người xin phân xử).
