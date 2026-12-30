# Chia tập GOLD và mẫu rút

seed `20261339`; script `scripts/split_gold.py`. Không rút lại sau khi khóa.

## Video theo tập

| Điểm đến | train | dev | test | Câu có trong video test | Câu trong video dev |
|---|---:|---:|---:|---:|---:|
| CANTHO | 18 | 5 | 7 | 4951 | 757 |
| DALAT | 23 | 3 | 6 | 1319 | 408 |
| HALONG | 26 | 4 | 7 | 1360 | 338 |
| NHATRANG | 26 | 3 | 6 | 1377 | 2029 |
| PHUQUOC | 18 | 6 | 8 | 1846 | 350 |
| SAPA | 21 | 3 | 6 | 2088 | 376 |

## Số câu đã rút

| Điểm đến | test | dev | chẩn đoán ngữ cảnh | hiệu năng người |
|---|---:|---:|---:|---:|
| CANTHO | 500 | 250 | 150 | 100 |
| DALAT | 500 | 250 | 131 | 100 |
| HALONG | 500 | 250 | 103 | 100 |
| NHATRANG | 500 | 250 | 150 | 100 |
| PHUQUOC | 500 | 250 | 150 | 100 |
| SAPA | 500 | 250 | 150 | 100 |

Tập chẩn đoán phương ngữ (gợi ý tự động từ từ điển 10.11, người gán xác nhận): NORTH 36 ⚠ dưới 150, ghi số thật (2.4.5), CENTRAL 38 ⚠ dưới 150, ghi số thật (2.4.5), SOUTH 45 ⚠ dưới 150, ghi số thật (2.4.5)

Test theo video_type: ACCOMMODATION_REVIEW 306, CULTURE 35, DESTINATION_REVIEW 378, FOOD_REVIEW 178, TRAVEL_GUIDE 1109, VLOG 994

Chưa đạt: không

## Hash

| Tệp | sha256 |
|---|---|
| `meta/videos.jsonl` | `ef39500b280ff406dec409319ec69a04079a4e23a5937dcb6536802051abc931` |
| `clean/comments_clean.jsonl` | `5ddcc0c0f8441f8a4529e6416472da9872e193c482cbf7a8b9744cbe9de83960` |
| `clean/pilot_300.jsonl` | `6c8e165b389cc4882497204a96201aec457855eb7e5ad3bfe86f1ad677d26e22` |
| `meta/split/videos_split.csv` | `5879e864ab162faa0815e821cb3068f3b36bce3de41b8bb98d3038fd03b6a06d` |
| `meta/split/dev.csv` | `0b38f4c131fef44b772db1c93a3bed03e9f3953208704637396011fab5ec6d0e` |
| `meta/split/diag_context.csv` | `7765e7d733d8faef1164c14b10c23dc98e917f6fa140973839e96f2e82a2ed1c` |
| `meta/split/diag_dialect.csv` | `06fca7e1139540c0bfab6047b1c6e767a09cba69fc5f7eadf0ac2e73e5df26d4` |
| `meta/split/human_perf.csv` | `cca9433afcac45cb3ec8359d78b4863443f1a531b809316f0b76f78e38d1cd09` |
| `meta/split/test.csv` | `6ad183cb34a1453066b408c9d33b07eb53f776d2af2c94b3330b4c495401facc` |

## Bổ sung 19/12/2026: video Phú Quốc mới vào train

`split_gold.py --add-new` thêm 8 video vào train: V1209, V1213, V1305 (S6b), V1153, V1178, V1202 (S6c), V1199, V1222 (S6d), xem `meta/qc_log.md`. Test, dev, các tập chẩn đoán và mẫu hiệu năng người không đổi. Hash mới: `meta/videos.jsonl` `f7af63f5d995f7f167f609f149968e64bfd05492a77ceef7002476f5f43ae73e`, `meta/split/videos_split.csv` `48c92ef6ad447db16f1b1ca98b48f56e447a54ae600ff8f629e67e8447f08958`. Phú Quốc 40/40 video GOLD; sức chứa train 2.410 câu sau trần 150.

## Bổ sung 19/12/2026 (S7): video Cần Thơ, Sa Pa, Hạ Long mới vào train

`split_gold.py --add-new` thêm 23 video vào train. Cần Thơ: V153, V167, V175, V187, V192, V203, V217, V230, V234, V272. Sa Pa: V579, V593, V598, V614, V615, V645, V685, V686, V687, V724. Hạ Long: V132, V378, V400. Video được chọn theo sản lượng khía cạnh, xem `meta/qc_log.md` (S7). Test, dev, các tập chẩn đoán và mẫu hiệu năng người không đổi. Hash mới: `meta/videos.jsonl` `a9c13412106a9f29306d8283a2be919fddcdda57370fe1c14cdd5fb3e84d0649`, `meta/split/videos_split.csv` `8d12db9ee43b20e5f4e8514db4d79e9bdcfee551791e308378b2dd828f3ed5cd`. Cả ba điểm đến 40/40 video GOLD; sức chứa train sau trần 150: Cần Thơ 3.141, Sa Pa 3.606, Hạ Long 3.067.

## Sửa 19/12/2026 (S9): đổi 9 video train

Xóa tay 9 dòng train (Phú Quốc V1236, V1147, V1243, V1143; Cần Thơ V329, V301, V276, V193, V204; các video này về POOL), rồi `split_gold.py --add-new` thêm 9 video vào train: V1132, V1133, V1150, V1203, V157, V161, V182, V341, V348. Lý do và số đo ở `meta/qc_log.md` (S9). Test, dev, các tập chẩn đoán và mẫu hiệu năng người không đổi. Hash mới: `meta/videos.jsonl` `bc48696bfbae6c2290725477700a5feb39985d7fc4e8c1d9065cb46aa19d7118`, `meta/split/videos_split.csv` `ddeb1c6cf167fedc3f559dd1d9a76996afdaefab671f72e6f9470f3a855f2956`. Sức chứa train sau trần 150: Phú Quốc 2.887, Cần Thơ 3.191.

## Sửa 30/12/2026 (S16): thay video nhiễu trước khi gán nhãn

`scripts/swap_videos.py`, seed 20261230. Test bỏ V205, V214, V844, V094; dev bỏ V163; train bỏ V208, V666. Lý do, video bù và số câu ở `meta/qc_log.md` (S16). Số câu mỗi nơi trong test, dev và mẫu hiệu năng người không đổi, các bảng ở đầu tệp về video và `video_type` là của lần chia đầu. Test theo video_type nay là ACCOMMODATION_REVIEW 156, CULTURE 35, DESTINATION_REVIEW 499, FOOD_REVIEW 178, TRAVEL_GUIDE 1259, VLOG 873. Hash mới:

| Tệp | sha256 |
|---|---|
| `meta/videos.jsonl` | `d2405c5605b0f9f55db0b53d48241d1fc7eaa092b1211ae9e0e78a93e4aaca9c` |
| `clean/comments_clean.jsonl` | `225018f441a2df59e34ab2e5909b8e451d8936262c6f3b590db282016cbc2196` |
| `meta/split/videos_split.csv` | `336fbb698bfec4df624c1ca0b1943b7e68ff59cf0176ed26a90e8c5986b8de8a` |
| `meta/split/test.csv` | `e4cee655605ed8e31c6726e0e50879d78b4775198579730777366c76ec31c02e` |
| `meta/split/dev.csv` | `937b2686c1d4ca8ce646152844daa88ab264e32a1dc649f17abecf68fc3a6f40` |
| `meta/split/human_perf.csv` | `09536249f9be6a8e0883033bbbd710ca7280120c81933992bd04ca9b058b66c0` |
| `meta/split/test_assignment.csv` | `8bacdedde79d668df5734735c5059c33b1b6a789c5c707ea7c48a65a55678b98` |
| `meta/split/train_batch_1.csv` | `69be05f5ead3d4f30123cbbbf2d55e37a4e14e97ddae14777cf0479e901f420f` |
| `clean/llm_screening/train_draw.csv` | `5f36f977ec73ab175beef3dae59f784baaebbceb169eb31691682f5dd5da1eb8` |
