# Biên bản nghiệm thu giai đoạn chuẩn bị (02–10/12/2026)

Cách nghiệm thu xem `MASTER_PLAN.md`, mục Quy tắc làm việc (bản đầy đủ của giai đoạn chuẩn bị: `git show 4b95e28:KE_HOACH_DEN_10-12.md`, mục 8). NT ghi kết quả, không sửa dữ liệu. Mỗi dòng "Không đạt" phải có việc làm lại, người làm và hạn mới.

## Cổng nghiệm thu

| Cổng | Ngày kiểm | Bằng chứng (commit, tệp, link tin nhắn) | Kết quả | Việc làm lại, người làm, hạn | NT |
|---|---|---|---|---|---|
| G1: video đã chốt, GOLD đã thu | | commit `e89498a`, `1422988`; `meta/videos.jsonl` (196 GOLD / 1.299 POOL); `meta/qc_log.md` mục 1, 5 (S6: Phú Quốc +1 video) | | | |
| G2: phần việc của nhóm | | `meta/qc_score.json`, `meta/recheck_score.json`; `meta/qc_log.md` ghi chú 07–09/12 (S2–S6 đủ 100%); bảng kiểm mẫu bên dưới (còn trống) | | | |
| G3: khóa dữ liệu | | commit `1422988` "freeze data 09/12"; hash `clean/comments_clean.jsonl` = `5ddcc0c0…3960` (`meta/qc_log.md`, `meta/split/README.md`); `meta/cleaning_stats.csv` | | | |
| G4: bàn giao | | commit `66ff6a9` (6 dự án pilot); 1.800/1.800 lượt gán nộp đủ (`pilot/TONG_QUAN_PILOT_300.md`). P2, P3, P5, P6 chưa có bằng chứng: ghi Không đạt kèm hạn mới theo `MASTER_PLAN.md` | | | |

## Cổng pilot (24/12/2026)

Theo `MASTER_PLAN.md` mục 4. Chạy lại `iaa.py` sau khi nhóm sửa lỗi; sát hạch chạy với `pilot/exports/KEY.json` và `--only pilot/key/sat_hach_ids.txt`.

| Tiêu chí | Ngưỡng | Bằng chứng | Kết quả | Việc làm lại, người làm, hạn | NT |
|---|---|---|---|---|---|
| Nghiệm thu gán thử (14.4): κ target, category, sentiment | ≥ 0,60; mục tiêu 0,80 | `pilot/iaa/report.md` (18/12: 0,772 / 0,778 / 0,842; 16/12: 0,771 / 0,768 / 0,771) | | | |
| Lỗi schema pilot | 0 ERROR | `pilot/iaa/issues.csv` sau khi sửa (19/12: 0 ERROR; tối 18/12: 1; sáng 18/12: 10; 16/12: 168) | Đạt (19/12) | B2 sửa C008620 trên Label Studio cho khớp `B2.json`, 19/12 | |
| Đáp án 150 câu đã duyệt | 150/150, câu tranh chấp đã quyết | `pilot/exports/KEY.json`, `pilot/key/key_plan.csv` | | | |
| Sát hạch từng người (13.5) | κ target, category, polarity và F1 span ≥ 0,70 so với đáp án | `pilot/sat_hach/report.md` mục Sát hạch | | | |
| Hướng dẫn v1.4 | đã khóa, có lịch sử phiên bản | `docs/huong_dan_gan_nhan/ABSA_Du_Lich_Annotation_Guidelines_version1.4_DoThiMinhPhung.docx` (chốt nội dung 22/12, lịch sử phiên bản ở mục 15.5) | | Khóa 24/12 | |
| Tập test, dev, chẩn đoán | đã rút, có hash, không trùng video | `meta/split/README.md` (commit `d4632c4`) | | | |
| Người đo hiệu năng, NT | có tên, không thuộc 6 người gán | `MASTER_PLAN.md` mục Vai trò | | | |

## Kiểm tra mẫu từng người (G2, CN kiểm)

Cột QC, PII, recheck ghi số dòng lệch trên 10. Kết quả: 0–2 lệch là Đạt; 3–4 là Đạt có điều kiện; từ 5 là Không đạt.

| Người | QC | PII | recheck | Kết quả | Ghi chú |
|---|---|---|---|---|---|
| B1 | | | | | |
| B2 | | | | | |
| T1 | | | | | |
| T2 | | | | | |
| N1 | | | | | |
| N2 | | | | | |

## Ngoại lệ được chấp nhận

| Hạng mục | Mức đạt thực tế | Lý do chấp nhận | Người duyệt |
|---|---|---|---|
