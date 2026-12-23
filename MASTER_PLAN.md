# MASTER PLAN ViTravel-ABSA · Paper 1 · cập nhật 21/12/2026

Mục tiêu 1: bộ dữ liệu GOLD, benchmark và Paper 1 nộp *Language Resources and Evaluation* ngày **25/03/2027**, hạn cứng **31/03/2027**. Đây là kế hoạch duy nhất còn hiệu lực. Mọi việc phải khớp với hai nguồn quy định ở mục 0. Gặp chỗ lệch thì ghi vào mục 7, không tự đặt quy trình mới.

Master timeline (sơ đồ phụ thuộc, lịch tuần, mốc): repo [`master-plan-vitravel`](https://github.com/tri21723/master-plan-vitravel), chỉ giữ một bản ở đó. Trang giải thích (mô phỏng số khía cạnh): https://claude.ai/artifact/MEsbKi16phSmGhECrdrgxE

## 0. Nguồn chuẩn

| Thứ tự | Nguồn | Quy định điều gì |
|---|---|---|
| 1 | [Dàn ý Paper 1](docs/paper/Dan_y_paper1.md) | Nội dung bài, bảng, chỉ số, nơi đăng |
| 2 | Hướng dẫn gán nhãn **v1.4** (chốt nội dung 22/12, khóa 24/12): `docs/huong_dan_gan_nhan/ABSA_Du_Lich_Annotation_Guidelines_version1.4_DoThiMinhPhung.docx` và bản `.md` cùng tên, dựng bằng `scripts/build_guideline_v14.py`. v1.3 (`docs/huong_dan_gan_nhan/ABSA_Du_Lich_Annotation_Guidelines_version1.3_DoThiMinhPhung.docx`) chỉ áp dụng cho pilot và sát hạch đợt đầu; số mục ghi "v1.3" trong tài liệu này vẫn đúng ở v1.4 | Quy mô, lấy mẫu, quy trình gán, IAA, benchmark, phát hành. Dàn ý dẫn về các mục này |
| 3 | Bản thảo `docs/paper/Paper1_draft_v0.1_LRE.docx` | Câu chữ của bài; sửa theo 1 và 2 |

Số liệu: chỉ dùng snapshot khóa **09/12** (`meta/qc_log.md` có hash, `meta/cleaning_stats.csv`) và kết quả chạy script (`pilot/iaa/`, `validate_absa.py --stats`).

Kế hoạch cũ đã xóa khỏi repo 21/12 (`KE_HOACH_DU_AN.md`, `KE_HOACH_DEN_10-12.md`, `THONG_KE_CRAWL.md`, `THONG_KE_PILOT.md`); cần tra thì `git show 4b95e28:<tên file>`. Còn để tra cứu, không cập nhật: `docs/luu_tru/Kế hoạch 4 tháng.xlsx`, `docs/luu_tru/ban_nhap_02-12.md` (bản nháp P1–P3). Khi sửa file này thì sửa luôn master timeline cho khớp.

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

Quyền với dữ liệu: API key, `raw/`, `private/` chỉ CN giữ. Người gán chỉ làm việc trên Label Studio. Liên lạc và báo cáo hằng ngày theo mục Quy tắc làm việc ngay dưới.

### Quy tắc làm việc

- **Báo cáo hằng ngày** trước 21:00 trên kênh chung: `[mã] ngày` rồi 4 dòng *Xong* (kèm số đếm, ví dụ 40/75), *Đang làm*, *Vướng* (ghi "không" nếu không có), *Ngày mai*.
- **Nghiệm thu:** người làm không tự nghiệm thu (việc của người gán do CN kiểm; việc của CN, MH do NT kiểm). "Đạt" phải có bằng chứng: output lệnh, commit, tệp, ảnh chụp hoặc email. Không qua cổng trước thì không làm việc của cổng sau, trừ khi NT ghi ngoại lệ. Không đạt thì ghi ngay việc làm lại, người làm, hạn mới. Kết quả ghi vào `meta/nghiem_thu.md`.
- **Repo:** trên GitHub chỉ có code, tài liệu, `meta/`, `screening/`; không bao giờ có `.env`, `raw/`, `private/`, `clean/`, `tasks_*.json` (đã có trong `.gitignore`). Chỉ CN chạy `vitravel_collect.py` và sửa `meta/`, `screening/`, file `.xlsx` (máy khác chạy sẽ ra bộ mã V/C khác; git không gộp được Excel). MH viết code benchmark trong thư mục hoặc nhánh riêng, mở pull request cho CN duyệt. Trước khi push, CN chạy `git status` và kiểm không có `raw/`, `private/`, `clean/`, `.env`.

## 1. Quyết định đã chốt

| Ngày | Quyết định | Căn cứ |
|---|---|---|
| 09/12 | LLM gán trước chỉ cho một phần train, người sửa toàn bộ (`LLM_CORRECTED`); dev và test gán tay từ đầu (`HUMAN`) | v1.3 mục 2.4.4, 13.4 |
| 09/12 | Gán kép 10% train/dev cho mỗi điểm đến | v1.3 mục 13.2 (10–15%) |
| 16/12 | Quy mô cố định **1.750 / 250 / 500** mỗi điểm đến (10.500 / 1.500 / 3.000) | v1.3 mục 2.4.1, 16.2; dàn ý §3.4 |
| 16/12 | Train "lọc bớt bình luận ít thông tin", ghi `selection_strategy`. Nếu đến mốc tuần 6 điểm đến nào chưa chắc đạt 2.000 khía cạnh thì áp mục 2.4.2: **tăng số câu train của điểm đến đó** | v1.3 mục 2.4.1–2.4.3; bản thảo §3.4 |
| 16/12 | VIDEO_QUALITY được tính vào mốc ≥ 2.000 khía cạnh; §5 báo thêm số khía cạnh không tính VIDEO_QUALITY | Taxonomy v1.3 (18 mã) |
| 16/12 | **5 seed cho mọi mô hình tinh chỉnh, mọi thiết lập** (thay quyết định 5/3 ngày 09/12) | Dàn ý §6.3; v1.3 mục 16.8 |
| 16/12 | Phú Quốc đưa **khoảng 8 video** POOL lên GOLD (tổng 40, trần của 2.4.1), người duyệt chấm ≥ 10/20 như S6; video mới vào train vì test đã rút. Không cào mới. Thay mức 5 video: các video train hiện có nhỏ, 5 video ước tính chỉ được ~1.900 khía cạnh | v1.3 mục 2.4.1, 2.4.2, 2.4.5 |
| 16/12 | Phát hành: trước khi nộp, tạo bản Zenodo hạn chế truy cập, giữ DOI, kèm datasheet; phản biện truy cập qua link riêng. Công khai khi bài được nhận và đã có ý kiến pháp chế (P2) | Dàn ý "Lộ trình"; v1.3 mục 2.6 |
| 16/12 | Sát hạch 13.5: F1 span ≥ 0,70 tính theo **khớp chồng lấn**; bài báo báo cáo cả khớp chính xác và chồng lấn | v1.3 mục 13.5, 14.2 |
| 16/12 | Gán kép test: **cặp khác miền, xoay vòng 3 tuần** (9 cặp khác nhau); người thứ ba phân xử thuộc miền không có trong cặp; mỗi lô chèn 5% câu KEY, không ai gặp lại câu cũ. Lịch: `meta/split/test_assignment.csv` | v1.3 mục 13.2, 13.5 |
| 16/12 | Bộ lọc train dùng LLM: **chưa chốt**, nghiêng về mô hình mở cỡ nhỏ chạy trên Colab. Cần chốt và đo trên pilot trước khi bắt đầu gán train (01/01) | v1.3 mục 2.4.1 |
| 21/12 | Góp ý 19/12 (lọc bằng từ khóa, rút train 70% HIGH / 30% LOW): **lọc từ khóa chỉ làm mốc so sánh trong §3.4, không thay bộ lọc LLM** (số đo ở mục 2). Train đã lọc ghi `selection_strategy` = `STRATIFIED` (danh mục v1.3 không có `MODEL_RANKED`); v1.4 ghi rõ `STRATIFIED` gồm cả chọn theo điểm bộ lọc. Không dùng lệnh `split`/`prescreen`/`sample` của script 19/12: split đã khóa bằng `split_gold.py` (seed 20261339) | v1.3 mục 2.4.1, 13.4 |
| 22/12 | **Chốt v1.4 làm chuẩn duy nhất** cho test, dev, train; khóa 24/12 (thay 22/12), trước khi gán test. Duyệt C1–C4 theo cách gán ghi trong dự thảo. Đổi tên mã `SERVICE` → `SERVICE_QUALITY`; nhóm `DESTINATION` → `NATURE_ENVIRONMENT`, `SERVICE` → `SERVICE_QUALITY`, `VIDEO` → `VIDEO_QUALITY`; target giữ nguyên. Nhãn pilot không gán lại, script tự đổi mã khi đọc. `VIDEO_OPINION` được kèm khía cạnh du lịch neutral. Sổ tay là bản rút gọn, khác nhau thì theo bản đầy đủ | v1.4 mục 5.5.1, 5.7, 9.1, 15.3, 15.5 |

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
- ~~Tỷ lệ câu train có khía cạnh cần đạt: Đà Lạt 64%, Phú Quốc 66%, Nha Trang 72%, Sa Pa 75%, Cần Thơ 81%, Hạ Long 83%.~~ Bỏ 19/12: đo trên kho train (150 câu/điểm đến) thì tỷ lệ tự nhiên chỉ 24–45%, và tổng số câu có khía cạnh trong kho train của mọi điểm đến đều dưới 1.750. Mục tiêu mới: bộ lọc lấy được càng nhiều câu có khía cạnh trong kho càng tốt (độ phủ cao), phần còn lại của 1.750 câu lấy câu không có khía cạnh. Số đo ở `meta/qc_log.md` (Đo tỷ lệ, 19/12).
- Vì số câu có khía cạnh trong kho train luôn dưới 1.750, phần câu không có khía cạnh trong train tự nhiên chiếm hơn 30%: mô hình vẫn học được cách nhận ra câu không có khía cạnh, không cần đặt riêng tỷ lệ 70/30.
- Mốc từ khóa (21/12, 284 câu pilot có nhãn đa số, tỷ lệ tự nhiên 37%): chấm 0–3 điểm (≥ 5 từ, có từ khía cạnh, có từ đánh giá). Ngưỡng ≥ 2: độ chính xác 63%, độ phủ **78%**, J 0,51. Claude trên cùng tập: 90%, **85%**, J **0,79**. Không dùng từ khóa làm bộ lọc vì độ phủ dưới 0,85, nhóm LOW còn khoảng 15% câu có khía cạnh mà quy tắc 70/30 sẽ bỏ mất phần lớn, và danh sách từ làm lệch về khía cạnh nói thẳng (bỏ sót câu ngầm ý, tiếng lóng, không dấu). Pilot nhỏ nên khoảng tin cậy còn rộng; nếu prompt Claude từng chỉnh trên pilot thì J 0,79 có thể hơi lạc quan, kiểm lại trên các câu test đầu tiên đã gán kép.

## 3. Hiện trạng ngày 19/12

- Dữ liệu khóa 09/12: **202.556** câu thô, **197.531** câu sạch; **196** video GOLD (kho 67.553 câu, còn 20.986 sau trần 150/video) và 1.299 video POOL. QC sai 2,2% ở phần bị loại, 2,5% ở phần được giữ.
- Pilot 300 câu: đủ 1.794 lượt gán (không tính câu ví dụ C036362).
  - Số đo lại 18/12 trên export đã sửa lỗi (16/12 trong ngoặc):
  - r = 39% (40%), m = 1,34 (1,34). Ước tính số khía cạnh ở mục 2 không đổi.
  - κ target / category / sentiment = 0,772 / 0,778 / **0,842** (0,771 / 0,768 / 0,771): sentiment đạt mục tiêu 0,80; target và category trên mức tối thiểu 0,60, chưa tới 0,80 (mục 14.4).
  - F1 span khía cạnh 0,471 (chính xác) và 0,627 (chồng lấn) (0,465 / 0,623): lệch chủ yếu ở ranh giới span.
  - Lỗi schema: **0 ERROR** (19/12), từ 168 ngày 16/12, 10 sáng 18/12, 1 tối 18/12. Danh sách: `pilot/iaa/sua_loi.md`.
- Hướng dẫn v1.4: đã chốt nội dung 22/12 (`docs/huong_dan_gan_nhan/ABSA_Du_Lich_Annotation_Guidelines_version1.4_DoThiMinhPhung.docx` và `.md`), C1–C4 đã duyệt, đã đổi tên mã trùng với target. Khóa 24/12. `label_config.xml`, `validate_absa.py`, `iaa.py` và sổ tay đã theo v1.4; còn phải dán `label_config.xml` mới vào dự án Label Studio.
- Đáp án `pilot/exports/KEY.json` (20/12): 150 câu, 0 ERROR. CN sửa 61/150 câu so với gợi ý lượt trung tâm (21/39 câu tranh chấp, 40/111 câu còn lại); ghi số này vào §4 cạnh hạn chế "người được sát hạch cũng góp phiếu".
- Sát hạch 13.5 (20/12, 100 câu, ngưỡng chồng lấn): **5/6 đạt** (B1, B2, N1, N2, T2). **T1 chưa đạt**: κ category 0,605, κ polarity 0,722, F1 span chồng lấn 0,662. Bảng: `pilot/sat_hach/report.md`.
- Chưa có: sát hạch lại T1, bộ lọc train, code benchmark (P5).

## 4. Lịch

### Việc 17–24/12 (cập nhật 18/12)

Đã làm xong 16/12, không cần người:
- [x] Chia split và rút test 3.000, dev 1.500, chẩn đoán ngữ cảnh 834, chẩn đoán phương ngữ 119, mẫu hiệu năng người 600: `meta/split/` (seed 20261339, có hash). Video Phú Quốc mới đưa lên sẽ vào train bằng `split_gold.py --add-new`, không rút lại.
- [x] Bản nháp đáp án 150 câu: `pilot/key/key_plan.csv` (100 sát hạch, 50 đào tạo; 41 câu cần CN quyết), `tasks_key_review.json` để import vào Label Studio kèm gợi ý.
- [x] 19/12: làm mới gợi ý đáp án theo export 0 ERROR (`key_draft.py --keep`, giữ nguyên 150 câu): còn **39** câu cần CN quyết (Cần Thơ 11, Nha Trang 9, Đà Lạt 6, Sa Pa 6, Hạ Long 5, Phú Quốc 2).
- [x] `iaa.py --only` và bảng sát hạch 13.5 (tự hiện khi có `KEY.json`).
- [x] Danh sách lỗi từng người: `pilot/iaa/sua_loi.md`.
- [x] Ứng viên Phú Quốc cho người duyệt: `clean/s6b_phuquoc.md` (14 video, 20 bình luận mẫu mỗi video; tệp có văn bản nên không lên git).
- [x] Đề xuất v1.4: `docs/huong_dan_gan_nhan/v1.4_de_xuat.md`. Tóm tắt gửi thầy: `docs/bao_cao/tom_tat_gui_thay.md`. Biên bản: `meta/nghiem_thu.md` đã điền bằng chứng và thêm bảng cổng pilot.
- [x] Bản thảo: "three seeds" → "five seeds".
- [x] 18/12: dự thảo hướng dẫn v1.4 (`scripts/build_guideline_v14.py` dựng `.docx` và `.md`), 4 điểm chờ C1–C4.
- [x] 18/12: thu export đã sửa lỗi, chạy lại `iaa.py`: 168 → 10 ERROR; cập nhật `pilot/iaa/` và `sua_loi.md`.
- [x] 18/12 tối: B2, T1, T2 sửa lần hai, chạy lại `iaa.py`: 10 → 1 ERROR (T1, T2 hết lỗi); κ không đổi đáng kể.
- [x] 19/12: sửa câu cuối B2 C008620 trong `pilot/exports/B2.json` (thêm OPINION và relation, mục 11.3), chạy lại `iaa.py`: **0 ERROR**. B2 cần sửa y như vậy trên Label Studio.
- [x] 19/12: S6b Phú Quốc. Chấm 14 ứng viên trên 20 bình luận mẫu: V1305, V1213 đạt; V1209 9–10/20, CN nhận làm ngoại lệ; 11 video còn lại không đạt. Đã sửa `meta/candidates.csv`, chạy `finalize`, `report`, `log`, `split_gold.py --add-new`: 3 video vào train. Phú Quốc 35 video GOLD, kênh lớn nhất 10%, sức chứa train 1.860 câu (≥ 1.750). Hash mới trong `meta/qc_log.md`.
- [x] 19/12: S6c Phú Quốc. Chấm 8 video POOL 100–149 bình luận: V1202, V1178 đạt; V1153 9–11/20, CN nhận làm ngoại lệ. 3 video vào train. Phú Quốc **38/40 video GOLD**, kênh lớn nhất 11%, sức chứa train **2.227 câu** (dư 477 so với 1.750). Hash mới trong `meta/qc_log.md`.
- [x] 19/12: đo tỷ lệ câu có khía cạnh trong kho train (Claude chấm 900 câu, đã kiểm trên pilot: J 0,79; Qwen2.5-7B chỉ J 0,31–0,37, không dùng được). Sau hiệu chỉnh: Cần Thơ 24%, Sa Pa 36%, Nha Trang 38%, Đà Lạt 41%, Hạ Long 44%, Phú Quốc 45%.
- [x] 19/12: S7. Chọn video POOL theo sản lượng khía cạnh (câu có khía cạnh/20 × min(150, n)): Cần Thơ +10, Sa Pa +10, Hạ Long +3, cả ba 40/40 video GOLD. Ước lượng ban đầu (giả sử rút ngẫu nhiên 150 câu/video) đã thay bằng S8.
- [x] 19/12: S8. Tính lại khi bộ lọc chọn câu trong video (2.4.5 chỉ giới hạn 150 câu/video, không bắt rút ngẫu nhiên ở train). Tổng khía cạnh GOLD ước lượng, bộ lọc phủ 100% / 85%: Cần Thơ 2.040 / 1.850, Phú Quốc 1.980 / 1.760, bốn điểm đến còn lại ≥ 2.280. Chi tiết trong `meta/qc_log.md`.
- [x] 19/12: S9. Đổi 9 video train ít khía cạnh lấy video POOL tốt hơn: Phú Quốc 4 (lên V1150, V1133, V1203, V1132), Cần Thơ 5 (lên V341, V182, V348, V157, V161). Tổng khía cạnh GOLD ước lượng, bộ lọc phủ 100% / 85%: Phú Quốc 2.610 / 2.360, Cần Thơ 2.110 / 1.910. Hash mới trong `meta/qc_log.md`.
- [x] 20/12: CN duyệt xong đáp án 150 câu trên Label Studio (3 lượt export, sửa hết lỗi schema), lưu `pilot/exports/KEY.json`. Chạy sát hạch → `pilot/sat_hach/`: 5/6 đạt, T1 chưa đạt. Lưu ý: chạy lại nghiệm thu pilot (`pilot/iaa`) thì không đưa KEY.json vào danh sách tệp.
- [x] 21/12: xem góp ý 19/12 (`updated_2112/`: readMe, hướng dẫn thu thập mục 7, script có `split`/`prescreen`/`sample`). Đã có sẵn trong kế hoạch, trừ 3 ý đã thêm: định nghĩa `STRATIFIED` trong v1.4, báo cáo tỷ lệ tự nhiên và sau lọc ở §3.4, mốc từ khóa cho việc 7. Đã xóa `updated_2112/` và `docs/ViTravel_thu_thap_du_lieu_0512.zip` (cùng dòng script cũ; `channel-scan`, `autoscreen` giống hệt nhau, lấy lại bằng `git show 2fd14e5:docs/ViTravel_thu_thap_du_lieu_0512.zip`).
- [x] 19/12: S6d Phú Quốc. Chấm 16 video POOL 60–99 bình luận, 3 video đạt; 2 chỗ cuối ưu tiên kênh mới: nhận V1222, V1199 (V1159 đạt nhưng kênh đã có 252 câu). **Phú Quốc đủ 40/40 video GOLD**, 29 kênh, kênh lớn nhất 10%, sức chứa train **2.410 câu**. Hash mới trong `meta/qc_log.md`.

Còn lại, cần người:

| # | Việc | Ai | Hạn | Phụ thuộc |
|---|---|---|---|---|
| 1 | ~~Sửa lỗi schema~~ Xong 19/12: 168 → 10 → 1 → 0 ERROR. Còn: B2 sửa C008620 trên Label Studio cho khớp export (xem `pilot/iaa/sua_loi.md`) | B2 | 19/12, trước họp | — |
| 2 | Gặp T1 (29% câu có khía cạnh) và B2 (58%) | CN | 17/12 | — |
| 3 | ~~Duyệt đáp án 150 câu, export `pilot/exports/KEY.json`~~ Xong 20/12: 0 ERROR, CN sửa 61/150 câu so với gợi ý | CN | 18/12 | — |
| 4 | ~~Duyệt video Phú Quốc~~ Xong 19/12: nhận 8 video (S6b: V1305, V1213, V1209; S6c: V1202, V1178, V1153; S6d: V1222, V1199), Phú Quốc 40/40. V1209, V1153 không còn là ngoại lệ: theo sản lượng khía cạnh (cách chọn S7) cả hai vẫn hơn các video thay thế; dự phòng nếu cần đổi: V1159, V1165, V1291, V1254, V1279 | CN | 19/12 | — |
| 5 | ~~Chốt v1.4, duyệt C1–C4~~ Xong 22/12 (`docs/huong_dan_gan_nhan/ABSA_Du_Lich_Annotation_Guidelines_version1.4_DoThiMinhPhung.docx`). Còn: gửi file và sổ tay cho 6 người gán | CN | 23/12 | — |
| 6 | ~~Sát hạch~~ Xong 20/12 (`pilot/sat_hach/report.md`): 5/6 đạt. **T1 chưa đạt** (κ category 0,605, polarity 0,722, F1 chồng lấn 0,662): chưa được gán test. Cần chốt cách sát hạch lại: cả 150 câu đáp án T1 đã gán ở pilot, nên phải có tập mới (đề xuất: ôn lỗi category trên 50 câu đào tạo, rồi gán 30–50 câu mới có đáp án của CN). Nếu T1 chưa đạt trước 25/12 thì chia lại cặp trong `meta/split/test_assignment.csv` | CN, T1 | 24/12 | 1, 3, 5 |
| 7 | Bộ lọc train bằng LLM: chốt mô hình, đo trên pilot, hạn trước 01/01. Bộ lọc chấm hết bình luận của video train (khoảng 58.000 câu) rồi chọn tối đa 150 câu/video; cần độ phủ ≥ 0,85, Cần Thơ khoảng 0,9. Qwen2.5-7B zero-shot không đủ (J 0,31–0,37); cần mô hình mạnh hơn. Mục tiêu là độ phủ cao (bắt hết câu có khía cạnh), không còn mức 64–83%. Ghi kết quả đối chiếu trên pilot (kèm mốc từ khóa J 0,51) vào `meta/qc_log.md` | CN | trước 01/01 | chọn mô hình |
| 8 | Gửi `docs/bao_cao/tom_tat_gui_thay.md` cho thầy | CN | 20/12 | 5 |
| 9 | Khóa v1.4; tạo dự án Label Studio cho test bằng `label_config.xml` mới, theo `meta/split/test_assignment.csv` (đã chia cặp và chèn 5% câu KEY) | CN | 24/12 | 5 |
| 10 | Có tên người đo hiệu năng (ngoài nhóm) và NT | CN | 22/12 | — |
| 11 | Cổng pilot, NT điền `meta/nghiem_thu.md` | NT | 24/12 | 6, 9, 10 |

**Phú Quốc cần khoảng 8 video, không phải 5.** Video train hiện có của Phú Quốc nhỏ: 1.431 câu, sức chứa 1.410 câu sau trần 150. Như vậy train gần như phải lấy hết, không lọc được. Ước tính với 5 video: khoảng 1.450 khía cạnh train + 311 test + 156 dev ≈ 1.900, thiếu mức 2.000. Với 8 video (tổng 40, đúng trần 30–40 của 2.4.1) thì đạt nếu tỷ lệ duyệt cho phép. Nếu không đủ video đạt 10/20, áp dụng 2.4.2 ở tuần 6.

**Cập nhật 19/12:** đã nhận đủ 8 video qua ba đợt chấm (S6b: 3/14 video ≥ 150 bình luận; S6c: 3/8 video 100–149; S6d: 2 trong 3 video đạt ở nhóm 60–99, ưu tiên kênh mới), tính cả 2 ngoại lệ sát ngưỡng V1209, V1153. Phú Quốc 40/40 video GOLD (trần 2.4.1), 29 kênh, sức chứa train 2.410 câu, dư 660 so với 1.750. Vì phần lớn là video nhỏ nên chỉ thêm 1.000 câu sức chứa thay vì khoảng 1.200; vẫn kiểm kỹ ở mốc tuần 6. Không thêm được video nữa (đã chạm trần 40); nếu thiếu thì tăng câu train trong phần dư 660 câu (2.4.2), vẫn thiếu thì ghi số thật.

### Lịch tổng

| Hạn | Việc | Người | Đầu ra | Căn cứ |
|---|---|---|---|---|
| 17–19/12 | Sửa lỗi trong `pilot/iaa/issues.csv` trên Label Studio, export lại, chạy lại `iaa.py` cho tới khi hết ERROR (xong 19/12: 0 ERROR) | 6 người gán | `pilot/exports/` mới | 14.4 |
| 17/12 | Gặp riêng T1 và B2 về cách xác định khía cạnh | CN | Ghi chú | 13.5 |
| 17–19/12 | Phân xử **150 câu pilot thành đáp án**: 100 câu sát hạch (khoảng 17 câu/điểm đến, gồm các ca bất đồng nhiều nhất trong `disagreements.csv`) và 50 câu đào tạo | CN, cả nhóm họp ca khó | `pilot/exports/KEY.json` | 13.3, 13.5 |
| 20/12 | **Sát hạch từng người** so với đáp án: dùng luôn nhãn pilot đã có của 6 người (không gán thêm), `iaa.py pilot/exports/*.json` có thêm KEY.json, đọc các cặp KEY~người. Đạt khi κ target, category, polarity ≥ 0,70 và F1 span ≥ 0,70 | CN | Bảng đạt/chưa đạt | 13.5 |
| 19–24/12 | Hướng dẫn v1.4: quy tắc ranh giới span; DESTINATION ↔ SERVICE; OVERALL ↔ SCENERY ↔ ATTRACTION; OPINION ↔ OTHER; neutral ↔ positive; context_used cho khía cạnh ẩn. Chốt nội dung 22/12, khóa **24/12** | CN, họp cả nhóm | v1.4 có lịch sử phiên bản | 13.2 (giai đoạn 5) |
| 20/12 | Bộ lọc train: đo độ chính xác và độ phủ trên pilot (đáp án và nhãn đa số) | CN (tạm thay MH) | Số liệu cho §3.4 | 2.4.3 |
| ~~20/12~~ | ~~Chọn 5 video POOL Phú Quốc~~ Xong 19/12, thay bằng S6b–S6d: nhận 8 video, 40/40, 29 kênh, kênh lớn nhất 10% | CN | Danh sách | 2.4.5 |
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
| §3.4 Lấy mẫu, chia tập | Kích thước các tập, quy tắc lọc train và trọng số, 2 tập chẩn đoán, video Phú Quốc đưa lên GOLD; tỷ lệ câu có khía cạnh **tự nhiên** (từ test) và **sau lọc** (từ train), nêu tỷ lệ tự nhiên thấp như một phát hiện; bộ lọc LLM so với mốc từ khóa | Split và log lọc của MH |
| §4.5 IAA | κ target / category / sentiment; F1 span chính xác và chồng lấn; F1 bộ đầy đủ; **trước** (pilot) và **sau** (test) hiệu chỉnh | `scripts/iaa.py` |
| §4.6 Hiệu năng người | F1 theo từng tác vụ trên 600 câu | `iaa.py`, so với nhãn đã phân xử |
| §4.7 Chi phí | Giây/câu và giây/khía cạnh (trung vị, IQR) | `annotation_seconds` |
| §5 Thống kê | Bảng 2, phân bố nhãn, độ khó, phương ngữ, JS divergence và tỷ lệ từ ngoài từ vựng | `validate_absa.py --stats` |
| §6 Benchmark | Bảng 3–4, ngữ cảnh, LLM, lỗi | Code và artifact của MH |

## 6. Rủi ro chính

| Rủi ro | Dấu hiệu | Xử lý |
|---|---|---|
| Thiếu khía cạnh | Ước lượng sau S9 (bộ lọc phủ 85%): Cần Thơ 1.910, các điểm đến khác ≥ 2.280 | Bộ lọc chọn câu trong video, Cần Thơ cần độ phủ khoảng 0,9 (việc 7). Mốc tuần 6 vẫn thiếu: thêm 6 video POOL Cần Thơ kế tiếp, vượt 40 video (2.4.1 ghi "ít nhất 30–40"; thêm khoảng 110 khía cạnh); cuối cùng mới ghi số thật |
| Người gán chưa đạt sát hạch | κ hoặc F1 so với đáp án dưới 0,70 | Đào tạo lại, sát hạch bằng tập khác; chưa cho gán test |
| Ranh giới span vẫn lệch | F1 chính xác trên test thấp | Quy tắc v1.4; theo dõi qua 5% câu có đáp án |
| Thiếu câu phương ngữ miền Trung | Dưới 300 trên GOLD | Lấy dư cho train; ghi số thật |
| GPU cho 5 seed mọi thiết lập | Khối lượng tăng khoảng 1,7 lần so với phương án 5/3 | CN xác nhận GPU trước 05/02; ngân sách API LLM không phải ràng buộc |
| Ý kiến pháp chế (P2) về muộn | Chưa có phản hồi trước 25/03 | Vẫn nộp được với bản Zenodo hạn chế; chỉ chờ để công khai |

## 7. Việc đồng bộ tài liệu

- [ ] Bản thảo: ~~"three seeds" → 5 seed~~ (đã sửa 16/12); ESM_4; §4 và phụ lục ghi 10%; §3.4 mô tả bộ lọc train, 2 tập chẩn đoán, video Phú Quốc.
- [x] Hướng dẫn v1.4, phần `selection_strategy`: `STRATIFIED` gồm cả chọn theo điểm bộ lọc (LLM hoặc từ khóa) (quyết định 21/12; đã ghi 22/12).
- [x] Hướng dẫn v1.4: bảng mục 2.4.1 ghi gán kép 10%; quy tắc ranh giới span (chốt 22/12).
- [x] `KE_HOACH_DU_AN.md`, `KE_HOACH_DEN_10-12.md`, README: đã đánh dấu thay bằng file này (16/12). Excel ghi "cũ" trong README.
- [x] Master timeline (`master-plan-vitravel/index.html`) cập nhật theo file này (18/12); bỏ bản sao trong repo này, bảng vai trò chuyển về đây.
- [ ] `meta/nghiem_thu.md`: điền G1–G4 (đang trống).

## 8. Việc cần thầy góp ý (P3)

Thầy là người duyệt cuối trước khi nộp (và là đồng tác giả, LRE yêu cầu mọi tác giả đồng ý bản nộp). Hai lần góp ý:

| Khi | Thầy đọc | Cần thầy quyết hoặc góp ý |
|---|---|---|
| Ngắn, quanh cổng 24/12 | Trang tóm tắt: kết quả pilot, quy tắc lọc train, cách lập đáp án và phân xử không có người riêng, v1.4 | Thiết kế lấy mẫu và phân xử có đủ chặt cho phản biện không. Sửa sau khi đã gán test thì phải gán lại |
| 05 – 18/03/2027 | Bản thảo v1.0 đủ các mục | (1) Đóng góp và định vị so với các bộ ABSA tiếng Việt đã có; (2) phương pháp gán nhãn, IAA, hạn chế (đáp án có phiếu của người được sát hạch, lọc train làm lệch phân bố); (3) thiết kế benchmark và kiểm định thống kê; (4) mục đạo đức, pháp chế, Data availability; (5) chọn tạp chí và cover letter |

Cần xác nhận với thầy: có đọc được đúng 05–18/03 không, và có muốn xem lần ngắn trước 24/12 không.

