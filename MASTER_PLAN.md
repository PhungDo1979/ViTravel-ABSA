# MASTER PLAN ViTravel-ABSA · Paper 1 · cập nhật 16/12/2026

Mục tiêu 1: bộ dữ liệu GOLD, benchmark và Paper 1 nộp *Language Resources and Evaluation* ngày **25/03/2027**, hạn cứng **31/03/2027**. Đây là kế hoạch duy nhất còn hiệu lực. Mọi việc phải khớp với hai nguồn quy định ở mục 0. Gặp chỗ lệch thì ghi vào mục 7, không tự đặt quy trình mới.

Master timeline (sơ đồ phụ thuộc, lịch tuần, mốc): repo [`master-plan-vitravel`](https://github.com/tri21723/master-plan-vitravel), chỉ giữ một bản ở đó. Trang giải thích (mô phỏng số khía cạnh): https://claude.ai/artifact/MEsbKi16phSmGhECrdrgxE

## 0. Nguồn chuẩn

| Thứ tự | Nguồn | Quy định điều gì |
|---|---|---|
| 1 | [Dàn ý Paper 1](docs/Dan_y_paper1.md) | Nội dung bài, bảng, chỉ số, nơi đăng |
| 2 | Hướng dẫn gán nhãn v1.3 (`docs/ABSA_Du_Lich_Annotation_Guidelines_version1.3_DoThiMinhPhung.docx`), sắp thành v1.4 | Quy mô, lấy mẫu, quy trình gán, IAA, benchmark, phát hành. Dàn ý dẫn về các mục này |
| 3 | Bản thảo `docs/Paper1_draft_v0.1_LRE.docx` | Câu chữ của bài; sửa theo 1 và 2 |

Số liệu: chỉ dùng snapshot khóa **09/12** (`meta/qc_log.md` có hash, `meta/cleaning_stats.csv`) và kết quả chạy script (`pilot/iaa/`, `validate_absa.py --stats`).

Tài liệu cũ, chỉ để tra cứu và không cập nhật nữa: `KE_HOACH_DU_AN.md` (còn số snapshot 03/12), `KE_HOACH_DEN_10-12.md`, `docs/Kế hoạch 4 tháng.xlsx`, `docs/ban_nhap_02-12.md`. Khi sửa file này thì sửa luôn master timeline cho khớp.

## Vai trò

| Mã | Người | Việc trong giai đoạn gán nhãn | Ràng buộc |
|---|---|---|---|
| CN | Chủ nhiệm | Chạy script, giữ `raw/` và `private/`, rút mẫu, chốt quyết định, viết bài | Không tự nghiệm thu |
| B1, B2 | Nguyễn Thành Đức, Định (Bắc) | Gán nhãn | Chỉ gán test sau khi đạt sát hạch (13.5) |
| T1, T2 | Thái Dương, Ngọc Bích (Trung) | Gán nhãn | Như trên |
| N1, N2 | Hùng Võ, Nghiệp (Nam) | Gán nhãn | Như trên |
| Phân xử | Không có người riêng. Theo 13.2 giai đoạn 4: cặp gán thảo luận; không thống nhất thì một người **nhóm miền khác** làm người thứ ba; vẫn không được thì CN quyết | Phân xử test, train/dev; họp hiệu chỉnh hằng tuần | Người thứ ba không thuộc cặp đã gán câu đó |
| Đáp án KEY | CN lập từ nhãn đa số của 6 người; ca không có đa số đưa ra buổi họp cả nhóm, CN quyết cuối | 150 câu đáp án (100 sát hạch, 50 đào tạo) | Ghi hạn chế trong §4: người được sát hạch cũng góp phiếu vào đáp án |
| HP | Người ngoài 6 người gán, *chưa có tên* (cần trước 22/12) | Học 50 câu đào tạo, làm 100 câu sát hạch, rồi gán 600 câu test (14.5) | Không gán và không phân xử test; đã đạt sát hạch |
| MH | *chưa có người*; CN tạm làm bộ lọc train | Bộ lọc train, code benchmark (P5), chạy thí nghiệm | Code benchmark cần chạy được trước tuần 3 (benchmark sơ bộ) |
| NT | *chưa có tên* (cần trước 24/12) | Nghiệm thu các cổng, ghi `meta/nghiem_thu.md` | Không phải CN, không sửa dữ liệu |

Quyền với dữ liệu: API key, `raw/`, `private/` chỉ CN giữ. Người gán chỉ làm việc trên Label Studio. Liên lạc và báo cáo hằng ngày theo `KE_HOACH_DEN_10-12.md` mục 1 và S7.

## 1. Quyết định đã chốt

| Ngày | Quyết định | Căn cứ |
|---|---|---|
| 09/12 | LLM gán trước chỉ cho một phần train, người sửa toàn bộ (`LLM_CORRECTED`); dev và test gán tay từ đầu (`HUMAN`) | v1.3 mục 2.4.4, 13.4 |
| 09/12 | Gán kép 10% train/dev cho mỗi điểm đến | v1.3 mục 13.2 (10–15%) |
| 16/12 | Quy mô cố định **1.750 / 250 / 500** mỗi điểm đến (10.500 / 1.500 / 3.000) | v1.3 mục 2.4.1, 16.2; dàn ý §3.4 |
| 16/12 | Train "lọc bớt bình luận ít thông tin", ghi `selection_strategy`. Nếu đến mốc tuần 6 điểm đến nào chưa chắc đạt 2.000 khía cạnh thì áp mục 2.4.2: **tăng số câu train của điểm đến đó** | v1.3 mục 2.4.1–2.4.3; bản thảo §3.4 |
| 16/12 | VIDEO_QUALITY được tính vào mốc ≥ 2.000 khía cạnh; §5 báo thêm số khía cạnh không tính VIDEO_QUALITY | Taxonomy v1.3 (18 mã) |
| 16/12 | **5 seed cho mọi mô hình tinh chỉnh, mọi thiết lập** (thay quyết định 5/3 ngày 09/12) | Dàn ý §6.3; v1.3 mục 16.8 |
| 16/12 | Phú Quốc đưa khoảng 5 video POOL lên GOLD trước khi rút test (tổng 37 video); không cào mới cho GOLD | v1.3 mục 2.4.1 (30–40 video), 2.4.5 |
| 16/12 | Phát hành: trước khi nộp, tạo bản Zenodo hạn chế truy cập, giữ DOI, kèm datasheet; phản biện truy cập qua link riêng. Công khai khi bài được nhận và đã có ý kiến pháp chế (P2) | Dàn ý "Lộ trình"; v1.3 mục 2.6 |

## 2. Quy mô và lấy mẫu (mỗi điểm đến)

| Tập | Số câu | Cách lấy | Gán | Ghi chú |
|---|---:|---|---|---|
| Test | 500 | Ngẫu nhiên tự nhiên, **phân tầng theo video_type** | Kép 100%, phân xử | Khóa trước khi gán train; không bao giờ sửa theo kết quả mô hình |
| Dev | 250 | Ngẫu nhiên tự nhiên | Tay; kép 10% | `HUMAN` |
| Train | 1.750 | Lọc bớt câu ít thông tin; lấy dư câu có dấu hiệu phương ngữ (`STRATIFIED`) | LLM gán trước, người sửa; kép 10% | Lưu điểm lọc, tầng, xác suất chọn |
| Chẩn đoán ngữ cảnh | 100–150 | Lấy dư từ **video test**: câu ngắn, có "ở đây", "quán này", mốc thời gian | Kép đầy đủ | Không dùng để huấn luyện; báo cáo riêng |
| Chẩn đoán phương ngữ | 150–200 **mỗi miền** (cả bộ) | Lấy dư từ **video test**: câu có dấu hiệu phương ngữ | Kép đầy đủ | Miền Trung gần như chắc không đủ: ghi số thật |
| Hiệu năng người | 100 (trong test) | Phân tầng theo video | 1 người không gán và không phân xử test, đã qua sát hạch | §4.6 |

Ràng buộc trên toàn GOLD (v1.3 mục 2.4.5; kiểm bằng `validate_absa.py --check-sampling`):
- ≥ 2.000 khía cạnh mỗi điểm đến.
- ≥ 10 kênh mỗi điểm đến, kênh lớn nhất ≤ 20%, mỗi video ≤ 150 câu, video trải ≥ 3 năm và đủ 4 mùa.
- ≥ 300 câu có dấu hiệu phương ngữ mỗi miền. Theo pilot, lấy tự nhiên chỉ được khoảng 60 câu miền Trung và 190 câu miền Bắc. Bù bằng lấy dư cho train; nếu vẫn thiếu thì ghi con số thật.
- Chia theo video_id, phân tầng theo destination × video_type; video gần trùng (cùng kênh đăng lại) xếp vào cùng một tập.

Quy tắc lọc train (MH làm, CN duyệt):
- LLM chấm từng câu trong video train: có khía cạnh không, dự đoán category, cực tính, số khía cạnh.
- Khoảng 85% số câu lấy từ nhóm được đoán có khía cạnh, khoảng 15% từ nhóm được đoán không có.
- Trong nhóm có khía cạnh: đặt trần cho câu chỉ có VIDEO_QUALITY ở gần tỷ lệ tự nhiên; ưu tiên câu negative, câu có mã hiếm, câu có nhiều khía cạnh.
- Tỷ lệ câu train có khía cạnh cần đạt (đã cộng 5 điểm dự phòng): Đà Lạt 64%, Phú Quốc 66%, Nha Trang 72%, Sa Pa 75%, Cần Thơ 81%, Hạ Long 83%.

## 3. Hiện trạng ngày 16/12

- Dữ liệu khóa 09/12: **202.556** câu thô, **197.531** câu sạch; **196** video GOLD (kho 67.553 câu, còn 20.986 sau trần 150/video) và 1.299 video POOL. QC sai 2,2% ở phần bị loại, 2,5% ở phần được giữ.
- Pilot 300 câu: đủ 1.794 lượt gán (không tính câu ví dụ C036362).
  - r = 40%, m = 1,34.
  - κ target / category / sentiment = 0,771 / 0,768 / 0,771: trên mức tối thiểu 0,60 nhưng chưa tới mục tiêu 0,80 (mục 14.4).
  - F1 span khía cạnh 0,465 (chính xác) và 0,623 (chồng lấn): lệch chủ yếu ở ranh giới span.
  - Có 165 lỗi schema. Chi tiết trong `pilot/iaa/`.
- Chưa có: tập đáp án và sát hạch từng người (mục 13.5), bộ lọc train, code benchmark (P5), split.

## 4. Lịch

### Việc 17–24/12 (làm song song, cập nhật 16/12)

| # | Việc | Ai | Hạn | Phụ thuộc |
|---|---|---|---|---|
| 1 | Sửa 165 lỗi schema theo `pilot/iaa/issues.csv` (T2 60, T1 43, B2 30, N1 26, N2 4, B1 2; phần lớn là `context_used` trống ở khía cạnh ẩn), export lại | 6 người gán | 17/12 21:00 | — |
| 2 | Gặp T1 (ít khía cạnh, 29%) và B2 (nhiều, 58%) | CN | 17/12 | — |
| 3 | Lập bản nháp đáp án từ nhãn đa số **trên export hiện tại** (lỗi ở bước 1 chủ yếu là `context_used`, không đổi đa số category/sentiment), liệt kê ca không có đa số | CN | 18/12 | — |
| 4 | Chọn 5 video POOL Phú Quốc, đưa lên GOLD, ghi hash | CN | 18/12 | — |
| 5 | Chia split và rút test, dev, 2 tập chẩn đoán, 600 câu đo hiệu năng người (việc rút mẫu không phụ thuộc v1.4) | CN | 19/12 | 4 |
| 6 | Họp cả nhóm: chốt ca khó của đáp án, quy tắc ranh giới span, các cặp nhãn hay nhầm | CN, 6 người gán | 19/12 | 1, 3 |
| 7 | Sát hạch: chạy `iaa.py` có KEY.json; người chưa đạt học lại 50 câu đào tạo | CN | 20/12 | 6 |
| 8 | Bộ lọc train đo trên pilot | CN (tạm thay MH) | 20/12 | 3 |
| 9 | Gửi thầy tóm tắt thiết kế (mục 8), hỏi lịch 05–18/03 | CN | 20/12 | 6 |
| 10 | Khóa v1.4; tạo dự án Label Studio cho test, chèn 5% câu có đáp án | CN | 22/12 | 5, 6 |
| 11 | Có tên người đo hiệu năng (ngoài nhóm) và NT | CN | 22/12 | — |
| 12 | Cổng pilot, NT ghi `meta/nghiem_thu.md` | NT | 24/12 | 7, 10, 11 |

Rút mẫu sớm (bước 5 vào 19/12 thay vì 22–23/12) tạo thêm 3 ngày dự phòng trước cổng 24/12.

### Lịch tổng

| Hạn | Việc | Người | Đầu ra | Căn cứ |
|---|---|---|---|---|
| 17/12 | Sửa lỗi trong `pilot/iaa/issues.csv` trên Label Studio, export lại, chạy lại `iaa.py` cho tới khi hết ERROR | 6 người gán | `pilot/exports/` mới | 14.4 |
| 17/12 | Gặp riêng T1 và B2 về cách xác định khía cạnh | CN | Ghi chú | 13.5 |
| 17–19/12 | Phân xử **150 câu pilot thành đáp án**: 100 câu sát hạch (khoảng 17 câu/điểm đến, gồm các ca bất đồng nhiều nhất trong `disagreements.csv`) và 50 câu đào tạo | CN, cả nhóm họp ca khó | `pilot/exports/KEY.json` | 13.3, 13.5 |
| 20/12 | **Sát hạch từng người** so với đáp án: dùng luôn nhãn pilot đã có của 6 người (không gán thêm), `iaa.py pilot/exports/*.json` có thêm KEY.json, đọc các cặp KEY~người. Đạt khi κ target, category, polarity ≥ 0,70 và F1 span ≥ 0,70 | CN | Bảng đạt/chưa đạt | 13.5 |
| 19–22/12 | Hướng dẫn v1.4: quy tắc ranh giới span; DESTINATION ↔ SERVICE; OVERALL ↔ SCENERY ↔ ATTRACTION; OPINION ↔ OTHER; neutral ↔ positive; context_used cho khía cạnh ẩn. Khóa **22/12** | CN, họp cả nhóm | v1.4 có lịch sử phiên bản | 13.2 (giai đoạn 5) |
| 20/12 | Bộ lọc train: đo độ chính xác và độ phủ trên pilot (đáp án và nhãn đa số) | CN (tạm thay MH) | Số liệu cho §3.4 | 2.4.3 |
| 20/12 | Chọn 5 video POOL Phú Quốc (kênh mới, nhiều bình luận, kênh lớn nhất ≤ 20%) | CN | Danh sách | 2.4.5 |
| 22–23/12 | Đưa video lên GOLD; chạy `finalize`, `clean`, `report`, `log`; ghi hash mới. Chia split theo video (phân tầng destination × video_type). Rút test, dev, 2 tập chẩn đoán, 100 câu đo hiệu năng người. Chèn 5% câu có đáp án vào mỗi dự án. Tạo dự án Label Studio | CN | Split và hash ghi trong `meta/qc_log.md` | 13.4, 13.5, 16.2 |
| **24/12** | **Cổng pilot:** nghiệm thu 14.4, kết quả sát hạch, v1.4 đã khóa, test đã rút. NT ghi vào `meta/nghiem_thu.md` | NT | Biên bản | 14.4 |
| 25/12 – 14/01 | Gán kép test 3.000 câu và 2 tập chẩn đoán (thêm khoảng 1.050–1.500 câu). Chỉ người đã đạt sát hạch được gán; người chưa đạt sát hạch lại bằng tập khác. Cặp gán theo miền, phân xử trong 1–2 ngày bằng người thứ ba miền khác. **Khóa test 14/01** | 6 người gán | Test và tập chẩn đoán đã khóa, IAA sau hiệu chỉnh | 13.2, 16.2 |
| 01/01 – 04/02 | Gán train và dev 12.000 câu theo đợt hằng tuần. Họp hiệu chỉnh hằng tuần. Gán từ đầu một mẫu nhỏ train để đo độ lệch do LLM | 6 người gán | Ghi `annotation_seconds`, `label_source`, `selection_strategy` | 13.4, 13.5 |
| Tuần 6 (~22/01) | **Mốc kiểm khía cạnh:** đếm khía cạnh theo điểm đến; điểm đến nào chưa chắc đạt 2.000 thì tăng số câu train theo 2.4.2 | CN | Quyết định ghi vào mục 1 | 2.4.2 |
| Tuần 5–6 | Người đo hiệu năng gán độc lập 600 câu test (trước đó học và sát hạch trên 150 câu đáp án) | HP, người ngoài nhóm | F1 của con người | 14.5 |
| **04/02** | **Khóa GOLD:** `validate_absa.py --stats --check-sampling` hợp lệ 100% | CN | Snapshot cùng hash | 15, 2.4.5 |
| 05 – 25/02 | Benchmark theo 16.8: đủ các nhóm mô hình, LLM ít nhất 1 đóng + 2 mở; **5 seed**; bootstrap 95%; paired bootstrap có hiệu chỉnh Holm; chạy có và không có ngữ cảnh; ma trận 6×6, bỏ một miền, theo phương ngữ, trên tập chẩn đoán; kiểm tra nhiễm dữ liệu theo published_year; lưu dự đoán trên test | MH | Bảng §6 | 16.8; dàn ý §6 |
| Tuần 10–11 | Phân tích khoảng 200 lỗi theo mục 16.7 | MH | §6.8 | 16.7 |
| Song song | Viết bài: §3 (tuần 1–2), §4.1–4.3 và datasheet (tuần 3–5), §4.4–4.7 và §5 (tuần 4–8), §6 (tuần 9–11) | CN | Bản thảo | Dàn ý |
| 04/03 | Bản thảo v1.0 | CN | | |
| 05 – 18/03 | Thầy góp ý; giữ DOI Zenodo ở chế độ hạn chế kèm datasheet | CN | | Dàn ý; 2.6 |
| **25/03** | Nộp LRE (hạn cứng 31/03) | CN | Mã bài nộp | |

## 5. Mục của bài và nguồn số liệu

| Mục | Số liệu | Lấy từ |
|---|---|---|
| §3.3 Làm sạch | Phễu theo lý do loại, QC kèm khoảng tin cậy 95% theo điểm đến, số câu có che thông tin | `meta/cleaning_stats.csv`, `meta/qc_log.md` |
| §3.4 Lấy mẫu, chia tập | Kích thước các tập, quy tắc lọc train và trọng số, 2 tập chẩn đoán, video Phú Quốc đưa lên GOLD | Split và log lọc của MH |
| §4.5 IAA | κ target / category / sentiment; F1 span chính xác và chồng lấn; F1 bộ đầy đủ; **trước** (pilot) và **sau** (test) hiệu chỉnh | `scripts/iaa.py` |
| §4.6 Hiệu năng người | F1 theo từng tác vụ trên 600 câu | `iaa.py`, so với nhãn đã phân xử |
| §4.7 Chi phí | Giây/câu và giây/khía cạnh (trung vị, IQR) | `annotation_seconds` |
| §5 Thống kê | Bảng 2, phân bố nhãn, độ khó, phương ngữ, JS divergence và tỷ lệ từ ngoài từ vựng | `validate_absa.py --stats` |
| §6 Benchmark | Bảng 3–4, ngữ cảnh, LLM, lỗi | Code và artifact của MH |

## 6. Rủi ro chính

| Rủi ro | Dấu hiệu | Xử lý |
|---|---|---|
| Thiếu khía cạnh | Mốc tuần 6 dưới tiến độ | Tăng số câu train của điểm đến đó (2.4.2) |
| Người gán chưa đạt sát hạch | κ hoặc F1 so với đáp án dưới 0,70 | Đào tạo lại, sát hạch bằng tập khác; chưa cho gán test |
| Ranh giới span vẫn lệch | F1 chính xác trên test thấp | Quy tắc v1.4; theo dõi qua 5% câu có đáp án |
| Thiếu câu phương ngữ miền Trung | Dưới 300 trên GOLD | Lấy dư cho train; ghi số thật |
| GPU cho 5 seed mọi thiết lập | Khối lượng tăng khoảng 1,7 lần so với phương án 5/3 | CN xác nhận GPU trước 05/02; ngân sách API LLM không phải ràng buộc |
| Ý kiến pháp chế (P2) về muộn | Chưa có phản hồi trước 25/03 | Vẫn nộp được với bản Zenodo hạn chế; chỉ chờ để công khai |

## 7. Việc đồng bộ tài liệu

- [ ] Bản thảo: §6.1 và phần cài đặt đổi "three seeds" thành **5 seed**; ESM_4; §4 và phụ lục ghi 10%; §3.4 mô tả bộ lọc train, 2 tập chẩn đoán, video Phú Quốc.
- [ ] Hướng dẫn v1.4: bảng mục 2.4.1 ghi gán kép 10%; quy tắc ranh giới span.
- [x] `KE_HOACH_DU_AN.md`, `KE_HOACH_DEN_10-12.md`, README: đã đánh dấu thay bằng file này (16/12). Excel ghi "cũ" trong README.
- [x] Master timeline (`master-plan-vitravel/index.html`) cập nhật theo file này (16/12); bỏ bản sao trong repo này, bảng vai trò chuyển về đây.
- [ ] `meta/nghiem_thu.md`: điền G1–G4 (đang trống).

## 8. Việc cần thầy góp ý (P3)

Thầy là người duyệt cuối trước khi nộp (và là đồng tác giả, LRE yêu cầu mọi tác giả đồng ý bản nộp). Hai lần góp ý:

| Khi | Thầy đọc | Cần thầy quyết hoặc góp ý |
|---|---|---|
| Ngắn, quanh cổng 24/12 | Trang tóm tắt: kết quả pilot, quy tắc lọc train, cách lập đáp án và phân xử không có người riêng, v1.4 | Thiết kế lấy mẫu và phân xử có đủ chặt cho phản biện không. Sửa sau khi đã gán test thì phải gán lại |
| 05 – 18/03/2027 | Bản thảo v1.0 đủ các mục | (1) Đóng góp và định vị so với các bộ ABSA tiếng Việt đã có; (2) phương pháp gán nhãn, IAA, hạn chế (đáp án có phiếu của người được sát hạch, lọc train làm lệch phân bố); (3) thiết kế benchmark và kiểm định thống kê; (4) mục đạo đức, pháp chế, Data availability; (5) chọn tạp chí và cover letter |

Cần xác nhận với thầy: có đọc được đúng 05–18/03 không, và có muốn xem lần ngắn trước 24/12 không.

