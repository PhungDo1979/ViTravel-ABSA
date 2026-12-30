# Biên bản thu thập và làm sạch dữ liệu ViTravel-ABSA

Cập nhật tự động lúc 2026-12-19 04:58 (`python scripts/vitravel_collect.py log`).

## 1. Thu thập

- Ngày thu thập bình luận: 2026-12-02 đến 2026-12-08
- Nguồn: YouTube Data API v3

| Điểm đến | Ứng viên | Đã xem | Giữ | GOLD | POOL | Kênh GOLD |
|---|---:|---:|---:|---:|---:|---:|
|  | 2 | 2 | 0 | 0 | 0 | 0 |
| CANTHO | 623 | 242 | 199 | 40 | 159 | 27 |
| DALAT | 993 | 456 | 345 | 32 | 313 | 25 |
| HALONG | 1753 | 476 | 354 | 40 | 314 | 32 |
| NHATRANG | 958 | 433 | 209 | 35 | 174 | 29 |
| PHUQUOC | 521 | 243 | 189 | 40 | 149 | 28 |
| SAPA | 574 | 277 | 199 | 40 | 159 | 28 |

## 2. Sàng lọc kép (người B xem lại)

- Ngày so: 2026-12-08; số video B xem lại: 426
- Cohen's kappa: giữ/loại 0.54; loại video 0.58 (trên 243 video cả hai giữ)
- Bất đồng giữ/loại: 86 (20.2%); loại video: 79; GOLD/POOL: 76

## 3. Làm sạch

| destination | raw | kept | duplicate | repeat_in_video | repeat_across_videos | link_only | spam_ads | travel_ad_contact | other_language | gibberish | empty | pii_masked |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CANTHO | 33067 | 32324 | 0 | 128 | 38 | 11 | 5 | 21 | 411 | 114 | 15 | 1253 |
| DALAT | 35628 | 34831 | 0 | 142 | 52 | 13 | 8 | 14 | 457 | 71 | 40 | 1282 |
| HALONG | 42040 | 41104 | 0 | 197 | 41 | 50 | 45 | 41 | 462 | 88 | 12 | 1803 |
| NHATRANG | 27447 | 26320 | 0 | 491 | 39 | 11 | 13 | 52 | 471 | 37 | 13 | 1305 |
| PHUQUOC | 23187 | 22531 | 0 | 296 | 51 | 24 | 1 | 20 | 232 | 12 | 20 | 1044 |
| SAPA | 41187 | 40421 | 0 | 127 | 55 | 28 | 17 | 15 | 472 | 39 | 13 | 1154 |
| ALL | 202556 | 197531 | 0 | 1381 | 276 | 137 | 89 | 163 | 2505 | 361 | 113 | 7841 |

- Số bình luận che tay: 192

## 4. Kiểm tra mẫu làm sạch

Ngày chấm: 2026-12-09

Mẫu bị loại không gồm bình luận trùng lặp (so khớp chính xác, có kiểm thử tự động). ALL = gộp 6 điểm đến. KTC95% = khoảng tin cậy Wilson.

| Điểm đến | Tập | Số mẫu | Sai | Tỷ lệ sai | KTC95% | r (có khía cạnh) | Lộ thông tin cá nhân | Chưa chấm |
|---|---|---:|---:|---:|---|---:|---:|---:|
| CANTHO | kept | 100 | 2 | 2.0% | 0.6%–7.0% | 20% | 1 | 0 |
| CANTHO | removed | 99 | 3 | 3.0% | 1.0%–8.5% | — | — | 0 |
| DALAT | kept | 100 | 3 | 3.0% | 1.0%–8.5% | 13% | 3 | 0 |
| DALAT | removed | 91 | 4 | 4.4% | 1.7%–10.8% | — | — | 0 |
| HALONG | kept | 100 | 4 | 4.0% | 1.6%–9.8% | 20% | 4 | 0 |
| HALONG | removed | 85 | 2 | 2.4% | 0.6%–8.2% | — | — | 0 |
| NHATRANG | kept | 99 | 4 | 4.0% | 1.6%–9.9% | 14% | 0 | 0 |
| NHATRANG | removed | 104 | 0 | 0.0% | 0.0%–3.6% | — | — | 0 |
| PHUQUOC | kept | 100 | 1 | 1.0% | 0.2%–5.4% | 20% | 0 | 0 |
| PHUQUOC | removed | 86 | 3 | 3.5% | 1.2%–9.8% | — | — | 0 |
| SAPA | kept | 100 | 1 | 1.0% | 0.2%–5.4% | 29% | 18 | 0 |
| SAPA | removed | 87 | 0 | 0.0% | 0.0%–4.2% | — | — | 0 |
| ALL | kept | 599 | 15 | 2.5% | 1.5%–4.1% | 19% | 26 | 0 |
| ALL | removed | 552 | 12 | 2.2% | 1.2%–3.8% | — | — | 0 |

## 5. Ràng buộc lấy mẫu (kết quả `report`)

```
Số bình luận: đã làm sạch. Gold tính tối đa 150 bình luận mỗi video.

== HALONG: 40 GOLD / 314 POOL video; 32 kênh gold, kênh lớn nhất 7%; 9 năm, 4 mùa; bình luận gold 4211, pool 29427

== SAPA: 40 GOLD / 159 POOL video; 28 kênh gold, kênh lớn nhất 18%; 9 năm, 4 mùa; bình luận gold 4725, pool 24827

== NHATRANG: 35 GOLD / 174 POOL video; 29 kênh gold, kênh lớn nhất 11%; 7 năm, 4 mùa; bình luận gold 4181, pool 14659

== DALAT: 32 GOLD / 313 POOL video; 25 kênh gold, kênh lớn nhất 10%; 7 năm, 4 mùa; bình luận gold 3766, pool 23898

== PHUQUOC: 40 GOLD / 149 POOL video; 28 kênh gold, kênh lớn nhất 8%; 7 năm, 4 mùa; bình luận gold 4040, pool 14449

== CANTHO: 40 GOLD / 159 POOL video; 27 kênh gold, kênh lớn nhất 14%; 10 năm, 4 mùa; bình luận gold 4425, pool 12692
```

<!-- AUTO-END: phần trên do lệnh log tạo; phần dưới tự điền, script không ghi đè -->
## Ghi chú thủ công

- Quy tắc làm sạch đã sửa và lý do: 06/12 thêm `SALES_REDIRECT_RE` (mẫu quảng cáo bán phòng/tour, tư vấn qua Zalo lọt qua, xem mục 06/12); 07/12 thu hẹp `ADS_RE` vì `spam_ads` loại sai 42/72 trong QC (xem mục 07/12). Cả hai có kiểm thử trong `scripts/test_vitravel_collect.py`.
- Cảnh báo của report được chấp nhận và lý do: không có. `report` ngày 09/12 không còn dòng `!` ở cả 6 điểm đến.
- Điểm đến dự phòng đã dùng (nếu có): không. Phú Quốc đạt ngưỡng nhờ S6 (thêm 1 video GOLD), không cần R1.
- Ghi chú khác:
  - 2 dòng trong `meta/candidates.csv` có `destination` trống (cGK7pNpQo1I, D95V3tP_MGA). Cả hai `keep = N`, lạc đề, không vào dữ liệu; hiện thành dòng trống ở bảng mục 1.
  - 09/12: sửa `qc --score` để dòng ALL đếm cả dòng chưa chấm (trước đó luôn báo 0); lỗi này làm sót **9 dòng `removed`** rút bổ sung cho `SALES_REDIRECT_RE` ngày 07/12, đều `travel_ad_contact`: Phú Quốc C006759, C097360; Cần Thơ C133677, C121712; Nha Trang C178613, C184515, C184453, C184409, C184437. **CN chấm ngày 09/12: cả 9 loại đúng** (người bán dịch vụ để lại liên hệ). Sau chấm: `removed` ALL sai 12/552 = 2,2% (KTC95% 1,2–3,8%), không còn dòng chưa chấm.
  - Snapshot dữ liệu ngày 09/12 (sha256), dùng để đối chiếu khi khóa và khi tái tạo cho Zenodo. Nếu chạy lại `clean` hoặc `pilot`, phải ghi hash mới.

    | Tệp | Dòng | sha256 |
    |---|---:|---|
    | `clean/comments_clean.jsonl` | 197.531 | `5ddcc0c0f8441f8a4529e6416472da9872e193c482cbf7a8b9744cbe9de83960` |
    | `clean/pilot_300.jsonl` | 300 | `6c8e165b389cc4882497204a96201aec457855eb7e5ad3bfe86f1ad677d26e22` |
    | `tasks_pilot.json` | 300 task | `0aeb8fd5d39991c438729e1908d65be7d11de1c6f48b40f0a99b0a99a6fdcc80` |
    | `meta/videos.jsonl` | 1.495 | `ef39500b280ff406dec409319ec69a04079a4e23a5937dcb6536802051abc931` |

### Kiểm tra ngày 06/12/2026

- Bản dữ liệu 03/12 có 582/196.975 bình luận giữ mang `[PHONE]` hoặc `[EMAIL]`, trên tổng 7.667 dòng được che theo mọi nhóm. Kiểm tra mẫu 50 dòng phát hiện mẫu quảng cáo lọt qua và một bình luận còn hai số dạng `(+84)` trong snapshot cũ. Đã chạy thử quy tắc hiện tại và mở rộng nhóm quảng cáo.
- Lần chạy thử giữ 196.919/202.328 bình luận, loại thêm 56 so với snapshot 03/12. `report` xác nhận cả sáu điểm đến đạt chỉ tiêu GOLD sau cap, Phú Quốc còn 2.744 bình luận. Kết quả này lấy từ bản sao.
- QC của nhóm chưa có bản đã điền tại chỗ. Kiểm tra sơ bộ 25 dòng `kept` mỗi điểm đến phát hiện 1 ca giữ nhầm ở Nha Trang và 1 ở Sa Pa. Chờ nhập kết quả của nhóm, kiểm tra lại dữ liệu sau sửa và ghi số nghiệm thu. Kế hoạch và kết quả chi tiết: `git show 4b95e28:KE_HOACH_DU_AN.md`.

### Nhập kết quả kiểm tra của nhóm, 07/12/2026

- Đã nhập `ViTravel_Kiem_tra.xlsx` (S2, S3, S4, S6): cả 6 người điền đủ 100%.
- **Sửa dữ liệu chấm trước khi tính (theo hướng dẫn S2):** bỏ `wrong` ở 15 dòng `kept` chỉ có emoji (vd "❤❤", "😍😍😍"), vì hướng dẫn ghi rõ đó là bình luận thật. Ba dòng S4 ghi `N` nhưng vẫn chọn GOLD/POOL được bỏ loại video và GOLD/POOL khi nhập.
- **R3 kích hoạt rồi đã xử lý:** lần chấm đầu, tập `removed` ALL sai 53/600 = 8,8%; `spam_ads` sai 42/72. Nguyên nhân là `ADS_RE` bắt các từ để trơn "kiếm tiền", "casino", "tiền ảo", "vay tiền" và câu người xem nói "đăng ký kênh của em". Đã thu hẹp: chỉ bắt "kiếm tiền online/tại nhà…" và lời rủ người khác vào kênh mình. Sau `clean`, `spam_ads` giảm từ 474 còn 89; 41/42 câu bị chấm sai nay được giữ.
- **Không rút mẫu QC mới:** luật mới chỉ thu hẹp luật cũ, nên tập `removed` mới (trừ phần mới thêm bên dưới) là tập con của tập cũ. Phần mẫu cũ còn bị loại vẫn là mẫu ngẫu nhiên của tập con đó. Đã bỏ khỏi mẫu 57 dòng `spam_ads` nay được giữ (41 bị chấm sai, 16 được chấm đúng) và 1 dòng `kept` nay bị loại. Bản chấm gốc lưu ở `clean/qc_sample_graded_0612.csv`.
- Luật `SALES_REDIRECT_RE` (06/12) loại thêm 56 bình luận mà mẫu cũ chưa phủ. Đã rút bổ sung 9 dòng ngẫu nhiên (seed 2026), cùng tỷ lệ với phần còn lại, để chấm. Khoảng 385 bình luận vừa được cứu (0,2% tập `kept`) không có trong mẫu `kept`.
- Sau sửa: `removed` ALL sai 12/543 = 2,2% (KTC95% 1,3–3,8%); `kept` ALL sai 15/599 = 2,5% (KTC95% 1,5–4,1%).
- **R2 kích hoạt:** r ở cả 6 điểm đến dưới 30% (ALL 19%; Đà Lạt 13%, Nha Trang 14%). Theo R2 không thêm luật xóa bình luận "vô tri"; dùng r để tính lại quy mô ở tuần 2. Các ca GOLD mà người B ghi POOL ở S5 là ứng viên đưa xuống POOL.
- S6: Hùng Võ chọn 1/7 video (k7X2CE5LXds, 10/20) và đã đưa lên GOLD. Phú Quốc nay có 2.895 bình luận GOLD sạch (≥ 2.500), nên không cần R1.
- S4: bất đồng giữ/loại 86/426, kappa 0,54; GOLD→POOL 19 ca. Đã tạo `screening/ViTravel_S5.xlsx` (105 dòng) để thống nhất.
- **Vai A trong sàng lọc kép là cả nhóm miền.** Thực tế mỗi miền do 2 bạn cùng nhóm sàng lọc chung cả 2 điểm đến (Bắc: Đức và Định; Trung: Thái Dương và Ngọc Bích; Nam: Hùng Võ và Nghiệp), khác với phân công mỗi người một điểm đến trong bản kế hoạch đầu. Người B (S4) đều thuộc miền khác điểm đến mình xem lại, và không ai xem lại điểm đến mình từng phụ lọc (Hùng Võ phụ lọc Hạ Long, xem lại Sa Pa), nên kappa vẫn đo giữa hai bên độc lập. Ở S5, nhóm A chốt cùng người B.

### S6b Phú Quốc: đưa thêm video POOL lên GOLD, 19/12/2026

- Lý do: video train Phú Quốc chỉ chứa được 1.410 câu sau trần 150, dưới 1.750 câu train cần (`MASTER_PLAN.md`, quyết định 16/12).
- Ứng viên: 14 video POOL ≥ 150 bình luận sạch (`clean/s6b_phuquoc.md`, có điểm từng video). Tiêu chí như S6: ≥ 10/20 bình luận mẫu nói về Phú Quốc. Lần này chấm sơ bộ trên 20 bình luận mẫu, chưa xem video.
- Kết quả: V1305 (10–13/20) và V1213 (10–12/20) đạt; V1209 (9–10/20) sát ngưỡng, CN chấp nhận ngoại lệ để train đủ sức chứa; 11 video còn lại 0–9/20, không nhận. Không đạt mức khoảng 8 video như kế hoạch.
- Đã sửa `meta/candidates.csv` (data_tier = GOLD), chạy `finalize`, `report`, `log`, `split_gold.py --add-new`: 3 video vào train, test và dev không đổi. Phú Quốc nay 35 video GOLD, 3.027 bình luận GOLD sau trần, 26 kênh, kênh lớn nhất 10%. Sức chứa train 1.860 câu (≥ 1.750), nhưng gần như phải lấy hết nên khó lọc câu giàu khía cạnh: theo dõi ở mốc tuần 6 (mục 2.4.2).
- `clean/comments_clean.jsonl` không đổi (bình luận POOL đã có từ 09/12). Hash mới:

    | Tệp | Dòng | sha256 |
    |---|---:|---|
    | `meta/videos.jsonl` | 1.495 (199 GOLD) | `b198ba6329f7611e2447b5ce6f17dc670e647a9c7559ac0b08126c710367cd89` |
    | `meta/split/videos_split.csv` | 199 video | `5940d96ffe3e9256f6eaf6c8fd0816823047f0dfac34a1f26d842839fa8cc8ed` |

### S6c Phú Quốc: video POOL 100–149 bình luận, 19/12/2026

- S6 (07/12) và S6b đã chấm hết video POOL ≥ 150 bình luận, mới nhận được 3 video ở S6b. Chấm tiếp 8 video POOL có 100–149 bình luận (`clean/s6c_phuquoc.md`, 20 bình luận rút ngẫu nhiên, seed 20261219), cùng tiêu chí ≥ 10/20, chấm sơ bộ trên bình luận, chưa xem video.
- Kết quả: V1202 (11–14/20) và V1178 (10–13/20) đạt; V1153 (9–11/20, kênh mới) sát ngưỡng, CN chấp nhận ngoại lệ; V1168 (9/20, nhiều bình luận quảng cáo, xin số điện thoại) và 4 video còn lại (0–9/20) không nhận.
- Đã sửa `meta/candidates.csv`, chạy `finalize`, `report`, `log`, `split_gold.py --add-new`: 3 video vào train. Phú Quốc nay 38/40 video GOLD (trần 2.4.1), 27 kênh, kênh lớn nhất 11%, 3.394 bình luận GOLD sau trần. Sức chứa train 2.227 câu, dư 477 câu so với 1.750, đủ chỗ cho bộ lọc train.
- Hash mới (thay hash S6b ở trên):

    | Tệp | Dòng | sha256 |
    |---|---:|---|
    | `meta/videos.jsonl` | 1.495 (202 GOLD) | `04c807ba2f6763730962ac4e57ec851495eff0c4fdd2c0f63ba1cda1c5da4170` |
    | `meta/split/videos_split.csv` | 202 video | `f21c34c793f84b7cdb48da4cc6dc358aa4d8a2d880e99f3f4384cf4d6c290a48` |

### S6d Phú Quốc: video POOL 60–99 bình luận, 19/12/2026

- Lấp 2 chỗ cuối trong trần 40 video (2.4.1). Chấm 16 video POOL có 60–99 bình luận (`clean/s6d_phuquoc.md`, seed 20261219), cùng tiêu chí ≥ 10/20, chấm sơ bộ trên bình luận.
- Đạt: V1222 (11–12/20), V1159 (11–12/20), V1199 (10–13/20). Chỉ còn 2 chỗ nên ưu tiên kênh mới theo ghi chú ứng viên: nhận V1222 và V1199 (đều kênh mới); V1159 đạt nhưng kênh đã có 252 câu GOLD. 4 video sát ngưỡng (V1136, V1138, V1195, V1289) và 9 video còn lại không nhận.
- Lưu ý V1222: phần lớn bình luận là hỏi giá tour, combo, nên có thể ít khía cạnh có cảm xúc.
- Chạy `finalize`, `report`, `log`, `split_gold.py --add-new`: 2 video vào train. **Phú Quốc đủ 40/40 video GOLD**, 29 kênh, kênh lớn nhất 10%, 3.577 bình luận GOLD sau trần. Sức chứa train 2.410 câu (dư 660 so với 1.750). Tổng S6b–S6d: 8 video, đúng mức kế hoạch 16/12, nhưng là video nhỏ hơn dự kiến (thêm 1.000 câu sức chứa thay vì khoảng 1.200).
- Hash mới (thay hash S6b, S6c ở trên):

    | Tệp | Dòng | sha256 |
    |---|---:|---|
    | `meta/videos.jsonl` | 1.495 (204 GOLD) | `f7af63f5d995f7f167f609f149968e64bfd05492a77ceef7002476f5f43ae73e` |
    | `meta/split/videos_split.csv` | 204 video | `48c92ef6ad447db16f1b1ca98b48f56e447a54ae600ff8f629e67e8447f08958` |

### Đo tỷ lệ câu có khía cạnh trong kho train, 19/12/2026

- Mẫu: 150 bình luận/điểm đến rút ngẫu nhiên từ video train (`scripts/do_ty_le.py`, seed 20261219, bỏ 300 câu pilot, mỗi video tối đa 150). Không đưa câu nào vào GOLD nên không rò dữ liệu sang test/dev.
- Bộ chấm: Qwen2.5-7B (4-bit, notebook `notebooks/aspect_rate_estimation_llm.ipynb`) quá yếu so với nhãn đa số pilot (284 câu không hòa: J = 0,31–0,37, AUC 0,77), khoảng tin cậy sau hiệu chỉnh quá rộng. Thay bằng Claude chấm tay theo §5.4: trên pilot se 0,85, sp 0,94, J 0,79 (người chấm trong nhóm: J 0,62–0,81 so với đa số 5 người còn lại).
- Tỷ lệ sau hiệu chỉnh Rogan–Gladen (khoảng 95% bootstrap): Cần Thơ 24% (15–34%), Sa Pa 36%, Nha Trang 38%, Đà Lạt 41%, Hạ Long 44%, Phú Quốc 45%. Cần Thơ thấp vì nhiều video thử thách/giải trí gần như không có khía cạnh (V204 0/10, V193 0/9, V173 1/17, V305 1/13).
- Hệ quả: mục tiêu tỷ lệ khía cạnh trong train 64–83% ở MASTER_PLAN không đạt được ở điểm đến nào; cả kho train có khía cạnh cũng không đủ 1.750 câu. Cần Thơ, Sa Pa, Hạ Long thiếu nhiều nhất theo ước lượng trần (giả sử bộ lọc bắt hết câu có khía cạnh).

### S7 Cần Thơ, Sa Pa, Hạ Long: chọn video POOL theo sản lượng khía cạnh, 19/12/2026

- Tiêu chí mới cho đợt này: sản lượng = (số câu có khía cạnh / 20 bình luận ngẫu nhiên, §5.4) × min(150, n). Khác S6 (đếm câu nói về điểm đến), vì cái cần là khía cạnh gán được, không phải câu nhắc tên điểm đến. Chấm sơ bộ trên bình luận, seed `S7{video_id}`; bảng chấm ở `clean/s7_cantho.md` (44 video), `clean/s7_sapa.md` (54 video), `clean/s7_halong.md` (24 video).
- Cần Thơ (10 chỗ): V187, V192, V167, V272, V153, V203, V234, V230, V217, V175 (6–9/20). Thêm khoảng 435 câu có khía cạnh. Loại các video thử thách/giải trí 0–4/20.
- Sa Pa (10 chỗ): V685, V687, V686 (kênh CH369, ẩm thực chợ phiên vùng Lào Cai; giới hạn 3 video để kênh dưới 20%), V614, V598, V645, V579, V593, V615, V724 (4–10/20). Thêm khoảng 375 câu có khía cạnh. Lưu ý: 3 video CH369 quay chợ phiên ngoài thị trấn Sa Pa (Bắc Hà…); trong GOLD đã có 3 video cùng kênh nên giữ cách hiểu điểm đến như cũ.
- Hạ Long (3 chỗ): V400, V378, V132 (8–10/20), thêm khoảng 205 câu có khía cạnh.
- Chạy `finalize`, `report`, `log`, `split_gold.py --add-new`: 23 video vào train. Cả ba điểm đến 40/40 video GOLD; kênh lớn nhất Cần Thơ 12%, Sa Pa 18%, Hạ Long 7%; POOL còn Cần Thơ 11.644, Sa Pa 24.827, Hạ Long 29.427 (đều ≥ 10.000).
- Sức chứa train sau trần: Cần Thơ 3.141, Sa Pa 3.606, Hạ Long 3.067. Ước lượng trần số khía cạnh GOLD (train + 750 câu test/dev): Cần Thơ khoảng 1.360, Sa Pa khoảng 1.960, Hạ Long khoảng 1.990 (trước S7: khoảng 920, 1.530, 1.730). Cần Thơ vẫn thiếu khoảng 650 khía cạnh so với 2.000, không bù được trong trần 40 video.
- Hash mới (thay hash S6d ở trên):

    | Tệp | Dòng | sha256 |
    |---|---:|---|
    | `meta/videos.jsonl` | 1.495 (227 GOLD) | `a9c13412106a9f29306d8283a2be919fddcdda57370fe1c14cdd5fb3e84d0649` |
    | `meta/split/videos_split.csv` | 227 video | `8d12db9ee43b20e5f4e8514db4d79e9bdcfee551791e308378b2dd828f3ed5cd` |

### S8 Tính lại theo cách chọn câu trong video, 19/12/2026

- Ước lượng ở mục S7 giả sử mỗi video train góp 150 câu **rút ngẫu nhiên**. Quy tắc 2.4.5 chỉ giới hạn tối đa 150 câu GOLD mỗi video; test, dev rút ngẫu nhiên nhưng train được lọc. Bộ lọc chấm hết bình luận của video train rồi giữ tối đa 150 câu tốt nhất, nên video lớn góp min(150, tỷ lệ × n) câu có khía cạnh chứ không phải tỷ lệ × 150.
- Chấm thêm 20 câu ở 5 video train lớn nhất của Cần Thơ, 30 câu ở 9 video POOL ≥ 300 bình luận của Phú Quốc (`clean/s8_video_lon.md`, seed `S8{video_id}`). Cần Thơ: V169 10/40, V184 8/40; V188 1/40, V208 0–1/40, V204 0/40 (video thử thách, gần như không có khía cạnh). Phú Quốc POOL: V1150 5/30, V1133 9/30, V1162 6/30, V1203 11/30 (phần lớn là VIDEO_QUALITY ở V1133, V1162, V1203); V1208 9/30 nhưng toàn VIDEO_QUALITY; V1217, V1207, V1163, V1144 0–2/30.
- Tỷ lệ từng video kéo về tỷ lệ điểm đến (tương đương 4 câu mẫu) cho bớt nhiễu. Ước lượng tổng khía cạnh GOLD (train + 750 câu test/dev), độ phủ bộ lọc 100% / 85%: Cần Thơ 2.040 / 1.850; Phú Quốc 1.980 / 1.760; Sa Pa 2.630 / 2.630; Hạ Long 2.470 / 2.280; Nha Trang 2.590 / 2.350; Đà Lạt 3.060 / 2.830. Thay cho các số trần ở mục S7.
- Chưa tính trần câu chỉ có VIDEO_QUALITY trong quy tắc lọc train; trần này làm giảm phần đóng góp của các video có nhiều bình luận khen chê video.
- 381 ứng viên Cần Thơ chưa sàng lọc trong `candidates.csv` gần như toàn video shorts dưới 50 bình luận, không dùng được.

### S9 Đổi video train ít khía cạnh lấy video POOL tốt hơn (Phú Quốc, Cần Thơ), 19/12/2026

- Train chưa gán nhãn nên đổi được; test, dev, tập chẩn đoán, mẫu hiệu năng người không đổi. Không hạ video nào có câu pilot (V1292, V1167, V1205 có câu pilot nên giữ) và không đụng nhóm video gần trùng.
- Phú Quốc: hạ V1236, V1147, V1243, V1143 (19–54 bình luận, mỗi video góp khoảng 7–22 câu có khía cạnh); lên V1150, V1133, V1203 (`clean/s8_video_lon.md`) và V1132 (chấm lại theo §5.4 từ `clean/s6b_phuquoc.md`, 5–6/20). Không lấy V1162, V1208: video thử thách/giải trí, khía cạnh gần như toàn VIDEO_QUALITY.
- Cần Thơ: hạ V329, V301, V276, V193, V204 (V204 0/50 câu có khía cạnh); lên V341, V182, V348, V157, V161 (5–7/20, `clean/s7_cantho.md`).
- Sửa `meta/candidates.csv`, chạy `finalize`, `report`, `log`; xóa tay 9 dòng train trong `meta/split/videos_split.csv`, rồi `split_gold.py --add-new` (9 video vào train). GOLD 227 video, khớp split. Phú Quốc 40/40, 28 kênh, kênh lớn nhất 8%, POOL 14.449; Cần Thơ 40/40, 27 kênh, kênh lớn nhất 14%, POOL 12.692.
- Ước lượng tổng khía cạnh GOLD, bộ lọc phủ 100% / 85% / 70%: Phú Quốc 2.610 / 2.360 / 2.110; Cần Thơ 2.110 / 1.910 / 1.710. Cần Thơ cần bộ lọc phủ khoảng 0,9; nếu mốc tuần 6 vẫn thiếu, phương án còn lại là vượt 40 video (2.4.1 ghi "ít nhất 30–40 video") với 6 video POOL kế tiếp (V232, V178, V288, V216, V317, V270, thêm khoảng 110 khía cạnh).
- Hash mới (thay hash S7 ở trên):

    | Tệp | Dòng | sha256 |
    |---|---:|---|
    | `meta/videos.jsonl` | 1.495 (227 GOLD) | `bc48696bfbae6c2290725477700a5feb39985d7fc4e8c1d9065cb46aa19d7118` |
    | `meta/split/videos_split.csv` | 227 video | `ddeb1c6cf167fedc3f559dd1d9a76996afdaefab671f72e6f9470f3a855f2956` |

### S10 Phiếu đọc lại 284 câu pilot theo v1.4 và so ba mô hình lọc, 24/12/2026

- CN điền đủ 284 câu, 108 câu có khía cạnh và 176 câu không. So với nhãn đa số v1.3 có 31 câu đổi nhãn, gồm 17 câu từ không thành có và 14 câu từ có thành không. Một người đọc, chưa có người thứ hai kiểm tra.
- Ba gói chấm trên L4, NF4, transformers 5.27.1. `binary_mass` của mọi lượt từ 0,99 trở lên. Lần chạy đầu của Qwen-SEA-LION-v5-27B dừng ở bước tự kiểm tra vì logit không hữu hạn. Nguyên nhân là mã dùng chung một trạng thái linear attention cho cả lô. Sau khi sửa, điểm chấm theo lô lệch tối đa 0,125 logit so với chấm từng câu. Bản sửa không đổi cách chấm hai mô hình kia.
- Số đo của trung bình hai cách đọc, bỏ sót tối đa 15%, riêng Cần Thơ 10%:

    | Cấu hình | AUC (khoảng 95% bootstrap) | Precision | Recall | Bỏ sót Cần Thơ |
    |---|---|---:|---:|---:|
    | sea-lion-v5-27b, prompt v2 | 0,962 (0,940–0,980) | 0,853 | 0,861 | 2/12 |
    | gemma-4-31b, prompt v2 | 0,954 (0,926–0,976) | 0,869 | 0,861 | 2/12 |
    | gemma-4-31b, prompt v3 | 0,939 (0,907–0,966) | 0,790 | 0,870 | 2/12 |
    | sea-lion-v5-27b, prompt v3 | 0,932 | 0,736 | 0,880 | 1/12 |
    | qwen3-32b, prompt v2 | 0,913 (0,879–0,943) | 0,699 | 0,861 | 1/12 |
    | qwen3-32b, prompt v3 | 0,829 (0,775–0,875) | 0,537 | 0,870 | 2/12 |
    | Bộ lọc nhẹ trên CPU | 0,791 | | | |

- Theo quy tắc mục 3 của `docs/BO_LOC_TRAIN.md`, cấu hình được chọn là gemma-4-31b với prompt v2. SEA-LION v2 có AUC cao hơn 0,008, dưới mức 0,01, nên xét precision và Gemma cao hơn (14 so với 16 câu dương giả). Hiệu AUC Gemma trừ SEA-LION có khoảng 95% bootstrap ghép cặp từ −0,026 đến 0,009, nên dữ liệu chưa phân biệt được hai mô hình. Hai mô hình quyết định khác nhau ở 22 trong 284 câu. Số câu bỏ sót ở Cần Thơ đúng bằng mức tối đa cho phép. Ngưỡng và số đo tính trên cùng 284 câu nên chưa phải kiểm tra độc lập.
- **Đã khóa cấu hình ngày 24/12**, trước khi mở nhãn FILTER. gemma-4-31B-it revision `842da3794eaa0b77d5f08bae87a17459d91ff475`, NF4, prompt v2 (sha256 `c351ab4f5fa69b60b3027d8e11babcc91c8fe21c9dfcfac1084060ba84973743`). Ngưỡng trên thang logit là −7,21875 ở Cần Thơ và −0,25 ở năm nơi khác. Gói đầu vào sha256 `c03f9d9da346f7e0644105e567ffb788df424b55b2cd8d3df3414069d94a0be7`, phiếu nhãn sha256 `4fa9619d6dec69aace1fef3a36402dd7c45e6bbf17537dfa32e29f662cbd074f`. Môi trường L4, torch 2.14.1+cu130, transformers 5.27.1, accelerate 1.12.0, bitsandbytes 0.49.2. Tính lại tại máy từ ba gói điểm và phiếu ra đúng cấu hình và ngưỡng này.
- Dự báo khía cạnh GOLD với cấu hình này, trung vị của 100 lần mô phỏng, trong ngoặc là phân vị 5 đến 95: Cần Thơ 1.622 (1.237–2.022), Phú Quốc 1.869 (1.522–2.221), Nha Trang 2.109 (1.780–2.497), Sa Pa 2.202 (1.923–2.523), Đà Lạt 2.206 (1.743–2.639), Hạ Long 2.378 (2.001–2.679). Với SEA-LION v2, trung vị là 1.660, 1.847, 2.105, 2.148, 2.137 và 2.349, không khác đáng kể.
- Chạy lại: `python3 scripts/forecast_aspects.py clean/llm_screening/pilot/gemma-4-31b.zip --labels clean/llm_screening/Doc_lai_pilot_v1.4.xlsx --column v2_mean`

### S11 Quét kho train bằng bộ lọc đã khóa, 24/12/2026

- Đủ 58.375/58.375 câu, không thiếu hay lặp ID, metadata khớp gói đầu vào, không có điểm lỗi, `binary_mass` đều từ 0,9 trở lên, 8 câu bị cắt ở 3.000 ký tự. `train_scores.jsonl` sha256 `2f9e829da08ee3d0de262cfe546665d9c278c0c09179a9c4bd961ef503e0c33e`. **Chưa mở nhãn FILTER.**
- Đà Lạt có 24,2% câu vượt ngưỡng so với dự kiến 40,0%, lệch 15,8 điểm, quá mức 10 điểm. Đã tìm nguyên nhân trước khi mở nhãn FILTER. Con số dự kiến đo ngày 19/12 trên kho mà mỗi video góp tối đa 150 câu, còn notebook tính trên cả kho. Video V1318 có 2.954 câu, chỉ 12% vượt ngưỡng, nên kéo cả nơi xuống. Trên mẫu 19/12, Claude cũng chỉ thấy 2/10 câu của video này có khía cạnh.
- Tỷ lệ vượt ngưỡng khi tính cùng cách, mỗi video tối đa 150 câu:

    | Nơi | Dự kiến | Cả kho | Tối đa 150 câu mỗi video | Lệch khi tính cùng cách |
    |---|---:|---:|---:|---:|
    | Cần Thơ | 26,7% | 30,5% | 35,4% | +8,7 |
    | Sa Pa | 36,1% | 40,9% | 40,2% | +4,1 |
    | Nha Trang | 37,7% | 34,5% | 37,2% | −0,5 |
    | Đà Lạt | 40,0% | 24,2% | 35,8% | −4,2 |
    | Hạ Long | 42,3% | 36,6% | 43,2% | +0,9 |
    | Phú Quốc | 43,1% | 37,3% | 41,4% | −1,7 |

- Không nơi nào lệch quá 10 điểm khi tính cùng cách, nên giữ cấu hình đã khóa và chuyển sang bước FILTER.
- Rút thử theo mục 8 của `docs/BO_LOC_TRAIN.md`, trung vị 20 lần, không ghi file: Cần Thơ 1.638, Sa Pa 1.750, Nha Trang 1.634, Đà Lạt 1.620, Hạ Long 1.750, Phú Quốc 1.388 câu trên mục tiêu 1.750. Tầng giữa gần như trống ở năm nơi vì ngưỡng −0,25 sát mốc 0.

### S12 Nhãn FILTER của sáu người, 30/12/2026

- Đủ 580/580 câu, mỗi câu hai người, không ô trống, đúng danh sách giao của từng cặp, văn bản không bị sửa so với `tasks_filter_580.json`. **Chưa phân xử và chưa mở điểm mô hình**, nên chưa có recall và chưa kết luận bộ lọc đạt hay không.
- Đồng thuận trước phân xử, chạy bằng `python3 scripts/draw_train.py check <hai tệp xlsx>`:

    | Cặp | Câu | Cohen κ | Lệch | Tỷ lệ có khía cạnh |
    |---|---:|---:|---:|---|
    | B1 + N2 | 194 | 0,870 | 10 | 26% và 28% |
    | B2 + T1 | 193 | 0,794 | 13 | 22% và 19% |
    | N1 + T2 | 193 | 0,607 | 30 | 21% và 32% |
    | Cả ba cặp | 580 | 0,757 (trung bình theo số câu) | 53 | |

- Không cặp nào dưới 0,60, nhưng N1 + T2 chỉ vừa qua mức này. Trong 30 câu lệch của cặp có 26 câu T2 chọn Có còn N1 chọn Không, phần lớn là lời khen hoặc chê người trong video, loại mà mục 6.6 của hướng dẫn v1.4 không tạo khía cạnh.
- Phiếu phân xử 53 câu ở `clean/llm_screening/filter_phan_xu.xlsx`. Cột gợi ý do Claude soạn theo v1.4 khi chưa xem điểm mô hình, 22 câu có và 31 câu không, trong đó 26 câu ghi độ chắc vừa. Cột `label` để trống cho CN quyết định.

### S13 Phân xử và kiểm tra bộ lọc trên FILTER, 30/12/2026

- CN đã duyệt đủ 53 câu lệch trước khi mở điểm mô hình, 24 câu có và 29 câu không. Hai câu khác gợi ý là C071342 và C115551, đều đổi thành có. Phiếu sha256 `8213bd00df3e35cdc4be04cc3dedf4fb799728b7fd51f3af8a60df6eac561ff8`.
- **Recall gộp có trọng số 0,870, đạt mức 0,85** của mục 7 `docs/BO_LOC_TRAIN.md`. Khoảng 95% bootstrap theo nơi là 0,818–0,918, nên chưa loại trừ được recall thật dưới 0,85.

    | Nơi | TP/FP/FN/TN | Recall (Wilson 95%) | Precision |
    |---|---|---|---:|
    | Cần Thơ | 37/28/1/114 | 0,97 (0,87–1,00) | 0,57 |
    | Sa Pa | 31/10/0/39 | 1,00 (0,89–1,00) | 0,76 |
    | Nha Trang | 21/11/2/46 | 0,91 (0,73–0,98) | 0,66 |
    | Đà Lạt | 7/12/9/52 | 0,44 (0,23–0,67) | 0,37 |
    | Hạ Long | 14/11/3/52 | 0,82 (0,59–0,94) | 0,56 |
    | Phú Quốc | 11/10/5/54 | 0,69 (0,44–0,86) | 0,52 |
    | Cả sáu nơi, không trọng số | 121/82/20/357 | 0,86 (0,79–0,91) | 0,60 |

- Precision 0,60 thấp hơn nhiều so với 0,869 trên pilot, nên số khía cạnh thật có thể thấp hơn dự báo S10.
- **Điểm mù có hệ thống.** Khoảng một nửa trong 20 câu bỏ sót là lời khen ngắn một nơi được nêu tên, như “Đà Lạt đẹp quá”. Dò bằng mẫu từ khóa trên kho ứng viên, 238/834 câu dạng tên nơi kèm đẹp, tuyệt vời, thơ mộng nằm dưới ngưỡng, riêng câu từ 8 chữ trở xuống là 144/261. Prompt v2 không có ví dụ cho dạng câu này, đây là nguyên nhân có khả năng nhất nhưng chưa kiểm chứng.
- Không chỉnh mô hình, prompt hay ngưỡng theo nhãn FILTER. Chưa rút câu train.

### S14 Rút câu train chính thức, chia lô 1 và dự báo lại, 30/12/2026

- CN duyệt giữ nguyên bộ lọc. Rút thử và soát trước khi rút thật, bản thật giống hệt bản thử. `train_draw.csv` sha256 `01c17c56dceea19a3ffebf35f6ff02bd2210c602059a2b4cd954b5223b158c13`, seed 20261231, 9.804 câu, năm lô 1.959–1.963 câu.
- Bỏ 69 ứng viên từ 30 ký tự trùng văn bản với test, dev, tập chẩn đoán hoặc với câu train khác, trong đó có một bài thơ bị dán nhiều lần mà bước chuẩn bị gói đầu vào không bắt được vì khác dấu câu.
- Soát danh sách: không trùng ID với test, dev, chẩn đoán, pilot, FILTER; không trùng video với test, dev; tối đa 150 câu mỗi video; kênh lớn nhất 20,0% GOLD ở Sa Pa; từ 25 kênh, từ 7 năm và đủ bốn quý ở mỗi nơi. Gợi ý phương ngữ tự động trong train là Bắc 472, Trung 189, Nam 596, nên miền Trung có thể không tới 300 câu trong GOLD.
- Dự báo khía cạnh GOLD, thay S10. Đây là ước lượng, mỗi nơi ngoài Cần Thơ chỉ có 80 câu FILTER:

    | Nơi | Câu train | Khía cạnh, trung vị (5–95%) | Video dự phòng thêm được, ước tối đa |
    |---|---:|---|---:|
    | Cần Thơ | 1.652 | 1.559 (1.270–1.854) | 160 |
    | Sa Pa | 1.750 | 2.121 (1.791–2.477) | |
    | Nha Trang | 1.643 | 1.546 (1.210–1.885) | 430 |
    | Đà Lạt | 1.618 | 1.383 (999–1.756) | 560 |
    | Hạ Long | 1.750 | 1.789 (1.400–2.173) | 310 |
    | Phú Quốc | 1.391 | 1.215 (913–1.540) | 260 |
    | Sáu nơi | 9.804 | 9.617 (8.777–10.465) | |

- Cột cuối tính cho 37 video ở mục 11B của `docs/BO_LOC_TRAIN.md`, sau trần 150 câu và 20% kênh. Tỷ lệ có khía cạnh của các video này lấy từ bộ lọc nhẹ hoặc Claude, chưa có người đọc, nên là mức lạc quan.
- **Lô 1**: 1.963 câu, gán kép 196 câu bởi hai người khác miền, mỗi người 359–361 lượt, gán tay hoàn toàn. Phân công ở `meta/split/train_batch_1.csv`, nhiệm vụ Label Studio ở `clean/train/`. Không chèn KEY vì 150 câu KEY đã chia hết cho ba tuần test. Chưa import lên máy chủ.
- Chạy lại dự báo: `python3 scripts/draw_train.py forecast <hai tệp xlsx> --adjudicated clean/llm_screening/filter_phan_xu.xlsx`

## S15 · 30/12/2026: dời lịch test sang 01–21/01, tạo nhiệm vụ test tuần 1

- Đến 30/12 test chưa được giao cho ai, dù kế hoạch ghi bắt đầu 25/12. CN duyệt dời ba tuần test sang 01–07/01, 08–14/01, 15–21/01, khóa nhãn test 21/01. Mốc khóa GOLD 04/02 và nộp bài 25/03 giữ nguyên.
- Sửa ngày trong `scripts/assign_test.py` và tạo lại `meta/split/test_assignment.csv`. Đã so với bản cũ: chỉ cột `dates` đổi, câu, cặp và người phân xử giữ nguyên.
- `python3 scripts/assign_test.py tasks 1` tạo sáu tệp `clean/test/tasks_test_W1_<mã>.json`, 462–463 câu mỗi người, gồm cả câu KEY. Mọi câu ghi cùng `selection_strategy=RANDOM` để người gán không nhận ra câu KEY và câu chẩn đoán; loại câu tra ở cột `set` của bảng phân công.
- Hai người trong cặp có cùng tập câu nhưng khác thứ tự. 100 câu đầu của hai người là cùng một tập, nên đo đồng thuận được sau 100 câu.
- Đã kiểm: train lô 1 và toàn bộ test không trùng câu, không trùng video. Chưa import lên Label Studio.

## S16 · 30/12/2026: thay video nhiễu trong test, dev, train trước khi gán nhãn

Khi quét lại dữ liệu trước ngày gán, một số video có phần lớn bình luận không nói về chuyến đi, địa điểm hay dịch vụ, hoặc lộ thông tin của trẻ em. CN duyệt thay một lần rồi khóa. Lúc thay chưa có nhãn test, dev hay train nào, và lý do loại chỉ dựa vào nội dung, không dựa vào điểm của mô hình.

| Tập | Nơi | Bỏ | Lấy câu bù từ | Số câu |
|---|---|---|---|---:|
| test | Cần Thơ | V205, V214 | V164 (78), V158 (47), V156 (44), V178 (40), V183 (36), V160 (30), V232 (25) | 300 |
| test | Nha Trang | V844 | V845 (85), V797 (65) | 150 |
| test | Hạ Long | V094 | V006 (80), V027 (70) | 150 |
| dev | Cần Thơ | V163 | V234 (76), V230 (56) | 132 |
| train | Cần Thơ, Sa Pa | V208, V666 | rút lại train | |

- Câu bù rút ngẫu nhiên trong video, `scripts/swap_videos.py`, seed 20261230. Nhóm video bù đã đổi một lần sau khi đọc câu rút thử: bỏ V311 vì phần lớn là tranh cãi về cao tốc và chính trị, bỏ V500 vì phần lớn là học sinh hẹn ngày đi và nêu tên trường. Đây là lựa chọn theo nội dung, cần nêu trong bài báo.
- 2.400 câu test, 1.368 câu dev và 528 câu đo hiệu năng người giữ nguyên. Hai tập chẩn đoán không đổi. 72 câu đo hiệu năng người được thay theo test.
- V230 và V234 vốn thuộc train, nay sang dev, nên không còn câu nào trong train. Bảy video bị bỏ ghi `excluded` trong `videos_split.csv` và vẫn ở bậc GOLD vì có câu pilot. Năm câu KEY từ ba video trong số đó giữ nguyên.
- 11 video từ POOL lên GOLD. POOL Cần Thơ còn 12.175 câu, vẫn trên mức 10.000.
- **Che thông tin riêng.** `mask_pii` che thêm số điện thoại viết lách, số tài khoản, liên kết và trang cá nhân. 623 bình luận trong kho được che thêm, và một câu test được che tay vì nêu tên người kèm cáo buộc. Mô tả video dùng `mask_description`. Câu pilot không che lại vì nhãn tính theo vị trí ký tự.
- **Rút lại train** với cùng seed 20261231, bộ lọc và ngưỡng: **9.545 câu**, 8.312 câu trùng danh sách S14. Bốn nơi không đổi câu nào, Sa Pa đổi 825 câu, Cần Thơ có 408 câu mới. Cần Thơ còn 1.393 câu (trước 1.652) vì mất V208, V230, V234 và đã hết câu vượt ngưỡng trong trần 150.
- **Dự báo lại** từ nhãn FILTER, thay S14: khoảng 9.410 khía cạnh (8.570–10.230). Cần Thơ 1.350, Phú Quốc 1.220, Đà Lạt 1.380, Nha Trang 1.550, Hạ Long 1.790, Sa Pa 2.130. Chỉ Sa Pa có khả năng đạt 2.000.
- **Lô 1** nay có 1.911 câu, gán kép 191, mỗi người 350–351 lượt. Phân công test và tệp tuần 1 đã tạo lại, vẫn 462–463 câu mỗi người. Các tệp gán tạo trước lần thay này không dùng nữa.
- Đã kiểm bằng `clean/qc/kiem_tra_sau_thay.py`: không trùng câu, video giữa train, dev và test; trần 150 câu mỗi video; kênh không quá 20%; hai người trong cặp test cùng tập câu và cùng 100 câu đầu; không còn email hay số điện thoại dạng thường trong tệp gán.
- **Giới hạn.** Mọi câu đều được quét bằng mẫu, nhưng mới đọc kỹ khoảng 760 câu train của bản S14 và toàn bộ câu thay ở test, dev. Vẫn còn câu lạc đề lẻ, người gán đánh dấu không có khía cạnh.
- Bản trước khi thay lưu ở `clean/qc/truoc_thay_30-12/`. Từ đây test không thay nữa. Hash mới ở [README của tập chia](split/README.md).

## S17 · 30/12/2026: đọc 64 video dự phòng để bù khía cạnh

Chuẩn bị cho quyết định khoảng 08/01. Chưa thêm video nào vào GOLD, train, dev và test không đổi.

- **Cách chọn video để đọc.** Danh sách cũ ở mục 11B của `docs/BO_LOC_TRAIN.md` xếp theo tỷ lệ câu có khía cạnh nhân tối đa 150 câu, nên bỏ sót video có nhiều bình luận, nơi bộ lọc có nhiều câu để chọn. Lần này xếp lại theo sản lượng sau khi lọc, tính từ recall 0,86 và tỷ lệ lọc nhầm 82/439 đo trên FILTER (S13). Đã chạy lại `light_filter.py --rank-pool` vì test và dev đổi ở S16. Cả 64 video không trùng nhóm với test và dev.
- **Cách đọc.** Mỗi video 20 bình luận ngẫu nhiên, seed `S17` cộng mã video, đếm số câu có khía cạnh theo mục 5.4 của v1.4. Claude đọc 1.280 câu, **chưa có người đọc lại**. Mẫu và điểm từng video ở `clean/qc/du_phong_*.txt` và `clean/qc/du_phong_S17.csv`.

| Nơi | Hạng A, thêm trước | Hạng B, dự bị |
|---|---|---|
| Hạ Long | V147 (7/20), V089 (9/20), V515 (10/20), V519 (8/20) | V518 (4/20), V504 (15/20), V364 (13/20), V025 (7/20), V384 (15/20), V029 (7/20) |
| Nha Trang | V832 (5/20), V818 (10/20), V806 (6/20), V790 (8/20), V808 (8/20), V771 (6/20), V1439 (7/20) | V780 (7/20), V816 (5/20) |
| Đà Lạt | V1059 (5/20), V1414 (12/20), V1512 (7/20), V1370 (8/20), V1333 (14/20), V1007 (9/20), V1368 (5/20) | V1056 (6/20), V1086 (5/20), V1038 (8/20) |
| Phú Quốc | V1197 (7/20), V1159 (9/20), V1289 (9/20), V1129 (6/20), V1260 (5/20), V1136 (6/20), V1215 (9/20), V1195 (6/20) | V1160 (4/20), V1138 (6/20), V1146 (7/20) |

- **Hạng C, 24 video**, không dùng. Phần lớn là kênh thử thách, trò chơi, trẻ em hoặc người nổi tiếng, có hàng nghìn bình luận nhưng chủ yếu nói về người làm video (V1208, V1162, V835, V958, V933, V052, V375, V012, V1217).
- V504, V364, V384, V1414, V1333 có nhiều câu khen theo mẫu của các kênh giao lưu với nhau. Điểm cao nhưng câu ít đa dạng, và bộ lọc hay bỏ sót dạng câu này (S13). Hạ Long không cần đến nên để ở hạng B. Đà Lạt thiếu nhiều nên vẫn để V1414, V1333 ở hạng A.
- Cần Thơ không có video dự phòng đáng kể. Video tốt nhất còn lại là V216 và V288, mỗi video ước khoảng 13–14 câu có khía cạnh.

**Ước lượng nếu thêm hạng A ở Hạ Long, Nha Trang, Đà Lạt và cả A lẫn B ở Phú Quốc, 29 video.** Tính bằng `python3 clean/qc/cham_du_phong.py`: tỷ lệ mỗi video được kéo về 0,33 với trọng số 4 câu, 1,40 khía cạnh mỗi câu có khía cạnh, tối đa 2.250 câu train một nơi.

| Nơi | Dự báo S16 | Câu thêm | Khía cạnh thêm | Sau khi thêm |
|---|---:|---:|---:|---:|
| Hạ Long | 1.790 | 233 | 250 | 2.040 |
| Nha Trang | 1.550 | 484 | 480 | 2.020 |
| Đà Lạt | 1.380 | 520 | 540 | 1.920 |
| Phú Quốc | 1.220 | 462 | 450 | 1.670 |
| Sa Pa | 2.130 | 0 | 0 | 2.130 |
| Cần Thơ | 1.350 | 0 | 0 | 1.350 |
| Sáu nơi | 9.410 | khoảng 1.700 | khoảng 1.720 | khoảng 11.130 |

- Đây là ước lượng điểm và có thể lạc quan, vì mỗi video chỉ đọc 20 câu và video được chọn theo chính mẫu đó. Recall bộ lọc ở Đà Lạt chỉ 0,44 trên FILTER, nên số thật ở đây dễ thấp hơn. Khoảng 15–27% câu có khía cạnh thêm vào chỉ nói về chất lượng video.
- Chi phí khoảng 1.870 lượt gán gồm gán kép 10%, tức khoảng 310 lượt và 10 giờ mỗi người, theo mức 18 giờ công cho 500 câu.
- Sau khi thêm, POOL thấp nhất là Nha Trang 13.068 câu. Kênh lớn nhất ước 13,6%, `draw_train.py` vẫn chặn ở 20%.
- **Khi quyết định thêm:** người gán hoặc CN đọc xác nhận theo mục 5.4, đưa video lên GOLD, `split_gold.py --add-new`, chấm bằng đúng Gemma v2 đã khóa trên Colab, rồi `draw_train.py draw --extra`. Nơi nào lô 1 cho thấy không thiếu thì không thêm.
