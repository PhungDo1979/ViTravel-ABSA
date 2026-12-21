# ViTravel-ABSA · Tổng quan Pilot 300

**Cập nhật ngày 16/12/2026 · Mục tiêu 1 (Paper 1) · Trước phân xử**

Sáu người đã gán cùng 300 bình luận và hoàn tất 1.800 lượt gán. Nhóm đã sửa 29 lượt thiếu thuộc tính hoặc liên kết và lưu bản sao trước, sau chỉnh sửa. **Việc tiếp theo là rà soát các quy tắc kiểm tra và đo độ đồng thuận trên bản gán độc lập trước khi phân xử.** Chưa đủ căn cứ để kết luận pilot đạt tiêu chí sát hạch.

## 1. Kết quả gán nhãn

| Người gán | Đã nộp | DONE | Đề nghị phân xử | Câu có khía cạnh | Tỷ lệ | Số khía cạnh |
|---|---:|---:|---:|---:|---:|---:|
| B1 | 300 | 241 | 59 | 116 | 38,67% | 153 |
| B2 | 300 | 292 | 8 | 174 | 58,00% | 294 |
| T1 | 300 | 284 | 16 | 87 | 29,00% | 101 |
| T2 | 300 | 289 | 11 | 130 | 43,33% | 160 |
| N1 | 300 | 299 | 1 | 103 | 34,33% | 126 |
| N2 | 300 | 228 | 72 | 113 | 37,67% | 135 |
| **Tổng theo lượt** | **1.800** | **1.633** | **167** | **723** | **40,17%** | **969** |

Một lượt có khía cạnh khi người gán khoanh ít nhất một vùng `ASPECT` hoặc `IMPLICIT_ASPECT`. Tổng 969 vùng bao gồm các lần gán độc lập trên cùng bình luận. Số khía cạnh GOLD sẽ được xác định sau phân xử.

### Có bao nhiêu bình luận chứa khía cạnh?

| Số người xác định có khía cạnh | Bình luận | Tỷ lệ |
|---|---:|---:|
| 4–6 người | 111 | 37,00% |
| 3 người, chia đều | 14 | 4,67% |
| 0–2 người | 175 | 58,33% |
| **Tổng** | **300** | **100%** |

Theo đa số, **111/300 bình luận có khía cạnh**. Cả sáu người cùng xác định có ở 62 câu và cùng xác định không có ở 115 câu. Có 116 bình luận được ít nhất một người đề nghị phân xử, tương ứng 167 lượt đánh dấu.

### Theo điểm đến

Mỗi điểm đến có 50 bình luận và 300 lượt gán. Tỷ lệ `r` bằng số lượt có khía cạnh chia cho tổng lượt gán. Giá trị `m` bằng số vùng khía cạnh chia cho số lượt có khía cạnh.

| Điểm đến | Lượt có khía cạnh | r | m | Số vùng khía cạnh |
|---|---:|---:|---:|---:|
| Hạ Long | 128 | 42,67% | 1,19 | 152 |
| Sa Pa | 128 | 42,67% | 1,30 | 167 |
| Nha Trang | 121 | 40,33% | 1,34 | 162 |
| Đà Lạt | 112 | 37,33% | 1,53 | 171 |
| Phú Quốc | 128 | 42,67% | 1,45 | 185 |
| Cần Thơ | 106 | 35,33% | 1,25 | 132 |
| **Toàn bộ** | **723** | **40,17%** | **1,34** | **969** |

## 2. Kiểm tra chất lượng

Đợt sửa đầu tiên đã xử lý đủ 29/29 lượt thiếu relation, thuộc tính khía cạnh hoặc cảm xúc ý kiến. Sau khi chuyển đổi đủ 1.800 lượt bằng [absa_labelstudio.py](../scripts/absa_labelstudio.py), nhóm chạy [validate_absa.py](../scripts/validate_absa.py) riêng cho từng người để kiểm tra thêm tính nhất quán giữa các trường.

| Người gán | Lượt đã sửa đợt đầu | Báo lỗi ERROR | Lượt có ERROR | Cảnh báo WARN |
|---|---:|---:|---:|---:|
| B1 | 0 | 2 | 2 | 14 |
| B2 | 3 | 31 | 25 | 17 |
| T1 | 1 | 43 | 28 | 1 |
| T2 | 12 | 62 | 47 | 31 |
| N1 | 13 | 26 | 16 | 7 |
| N2 | 0 | 4 | 4 | 5 |
| **Tổng** | **29** | **168** | **122** | **75** |

**122/1.800 lượt (6,78%) trên 86 bình luận riêng biệt** có ít nhất một báo lỗi. Một lượt có thể vi phạm nhiều quy tắc. Cần đối chiếu với hướng dẫn v1.3 trước khi gửi danh sách sửa cho từng người.

- Ưu tiên rà 66 báo lỗi về khía cạnh ẩn có `context_used` trống. Xác định trường hợp nào suy ra được từ chính bình luận và trường hợp nào cần ngữ cảnh bên ngoài.
- Kiểm tra sự phù hợp giữa loại bình luận, đối tượng, danh mục và cảm xúc. Ví dụ, với `C034038` của B2, cần xem lại sự nhất quán giữa `neutral` ở khía cạnh và `undetermined` ở liên kết.
- Tách 75 cảnh báo để xem xét riêng, tránh yêu cầu sửa đồng loạt.

### Quy ước transcript của Mục tiêu 1

Theo thống nhất của nhóm trong pilot, để trống `transcript_segment_ids` và không chọn `TRANSCRIPT`. Chỉ chọn `TITLE` hoặc `DESCRIPTION` khi nguồn đó làm thay đổi cách gán nhãn. Cả 6 bản xuất đều không sử dụng transcript. Danh sách QC không có báo lỗi hoặc cảnh báo về transcript. Không yêu cầu điền mã đoạn transcript để xử lý 66 báo lỗi trên.

## 3. Độ đồng thuận giữa người gán (IAA)

Fleiss’ κ được tính trên **1.800 lượt gán của cả 6 người** (B1, B2, T1, T2, N1, N2) trước phân xử. Mỗi bình luận trong bộ 300 câu có đủ 6 phiếu cho từng tiêu chí.

| Tiêu chí | Fleiss’ κ (6 người) |
|---|---:|
| Có hoặc không có khía cạnh | 0,607 |
| Phân loại bình luận (`comment_type`) | 0,626 |

Hai chỉ số sơ bộ đều dưới mục tiêu sát hạch 0,70. Cần thống nhất chỉ số κ dùng để quyết định chạy lại pilot và đo thêm F1 span. Theo kế hoạch, nếu κ pilot dưới 0,60 thì hiệu chỉnh hướng dẫn và chạy lại pilot.

## 4. Việc cần làm tiếp theo

### Từ 16 đến 24/12/2026 · QC, IAA và chuẩn bị dữ liệu

- [ ] Đối chiếu [danh sách QC](./pilot-qc-20261216.csv) với [hướng dẫn v1.3](../docs/huong_dan_gan_nhan/ABSA_Du_Lich_Annotation_Guidelines_version1.3_DoThiMinhPhung.docx). Phân loại từng trường hợp cần sửa nhãn, làm rõ hướng dẫn hoặc điều chỉnh validator.
- [ ] Ghi nhận cách N2 nhập lại nhãn vào Label Studio trong nhật ký QC. So sánh các câu B2 và T1 bất đồng về việc có khía cạnh để tìm quy tắc cần làm rõ.
- [ ] Chốt cách ghép vùng, cách tính κ và F1 span. Lưu kết quả của cả 6 người trước phân xử cho ASPECT, IMPLICIT_ASPECT, OPINION, EVIDENCE và đánh giá thêm category, target, sentiment, relation. Nếu sửa nhãn tiếp, lưu phiên bản riêng.
- [ ] Đối chiếu kết quả với tiêu chí sát hạch. Ghi quyết định tiếp tục, hiệu chỉnh hoặc chạy lại pilot.
- [ ] Ước tính số câu cần cho từng điểm đến bằng `ceil(2000 / (r × m))` với số liệu chưa làm tròn. Kiểm tra dung lượng sau giới hạn video và kênh. Rà khoảng 10 video POOL Phú Quốc để bổ sung GOLD trước 24/12 và kiểm tra lại Đà Lạt.
- [ ] Thử bộ lọc câu có khía cạnh trên pilot, đo precision và recall trước khi dùng để chọn tập train.

### Các mốc tiếp theo theo kế hoạch

| Thời gian | Đầu việc và kết quả cần có |
|---|---|
| 25–31/12/2026 | Chọn 50 ca để ba người phân xử độc lập, thống nhất quy tắc và khóa hướng dẫn v1.4. Chốt chia theo video với tỷ lệ train/dev/test mục tiêu 70/10/20. |
| 25/12/2026–14/01/2027 | Gán kép khoảng 3.000 câu test, khoảng 500 câu mỗi điểm đến. Phân xử và khóa test. |
| 01/01–04/02/2027 | Gán khoảng 12.000 câu train/dev, gán kép 10%, kiểm tra lấy mẫu và độ phủ phương ngữ, lưu IAA và khóa GOLD. |

## 5. Dữ liệu đối chiếu

- Kế hoạch dự án (`git show 4b95e28:KE_HOACH_DU_AN.md`, dòng 85–88) và [cấu hình Label Studio](../label_config.xml).
- [Sáu bản xuất](./exports/) khớp từng byte với [bản sao sau chỉnh sửa](../../backups/pilot-20261215-after-fixes.zip) khi kiểm tra ngày 16/12/2026.
- [Bản sao trước chỉnh sửa](../../backups/pilot-20261215-final.zip) và báo cáo trước chỉnh sửa (`git show 4b95e28:THONG_KE_PILOT.md`) dùng để đối chiếu. Sau khi bỏ một vùng khoanh thừa ở T2, tổng giảm từ 970 xuống 969 vùng khía cạnh.
- Các liên kết tới thư mục `../../backups/` chỉ hoạt động trên máy có lưu thư mục sao lưu cạnh thư mục dự án.
