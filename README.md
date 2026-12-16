# ViTravel-ABSA — thu thập dữ liệu bình luận du lịch YouTube

**Nguồn chuẩn:** `docs/ABSA_Du_Lich_Annotation_Guidelines_version1.3_DoThiMinhPhung.docx` (hướng dẫn gán nhãn v1.3). [`docs/Dan_y_paper1.md`](docs/Dan_y_paper1.md) (bản gốc `.docx`)

**Cách chạy:** xem [GUIDE_CRAWLING.md](GUIDE_CRAWLING.md).

| Tệp | Nội dung |
|---|---|
| `scripts/vitravel_collect.py` | Tìm video, chốt video, thu bình luận, làm sạch, kiểm tra mẫu (`qc`), sàng lọc kép (`recheck`), biên bản (`log`), report, rút mẫu pilot (Phần II, III, mục 10.7) |
| `scripts/screening_xlsx.py` | Xuất/nhập file Excel sàng lọc video chia cho 3 nhóm |
| `scripts/validate_absa.py`, `scripts/absa_labelstudio.py` | Script của hướng dẫn gán nhãn (kiểm tra dữ liệu, cầu nối Label Studio) |
| `scripts/labelstudio_pilot_projects.py`, [`docs/DEPLOY_LABEL_STUDIO.md`](docs/DEPLOY_LABEL_STUDIO.md) | Dựng Label Studio cho nhóm, tạo 6 dự án pilot, sao lưu, export |
| `scripts/iaa.py`, `scripts/test_iaa.py` | Độ đồng thuận (mục 14.2): κ theo trường, F1 span/bộ/liên kết, theo điểm đến và theo người, lỗi schema, danh sách ưu tiên phân xử. `python3 scripts/iaa.py pilot/exports/*.json --videos meta/videos.jsonl --exclude C036362 --out pilot/iaa` |
| `scripts/test_vitravel_collect.py` | Kiểm thử offline: `python scripts/test_vitravel_collect.py` |
| `GUIDE_CRAWLING.md` | Hướng dẫn duy nhất cho thu thập, sàng lọc, làm sạch, nghiệm thu |
| [**MASTER_PLAN.md**](MASTER_PLAN.md) | **Kế hoạch duy nhất còn hiệu lực (từ 16/12):** nguồn chuẩn, quyết định đã chốt, quy mô, lịch, nguồn số liệu cho từng mục bài báo |
| [Kế hoạch toàn dự án](KE_HOACH_DU_AN.md) | Cũ (06/12), chỉ để tra cứu |
| [Master timeline](https://github.com/tri21723/master-plan-vitravel) | Repo riêng `master-plan-vitravel`: sơ đồ phụ thuộc, lịch theo tuần, mốc, rủi ro, quyết định. Sửa cùng lúc với `MASTER_PLAN.md` |
| `KE_HOACH_DEN_10-12.md` | Cũ. Master plan giai đoạn chuẩn bị 02–10/12: lịch theo ngày, sản phẩm, rủi ro và phương án xử lý |
| `THONG_KE_CRAWL.md` | Nhật ký các lượt crawl (số liệu theo ngày) |
| `screening/` | File sàng lọc đã điền (tập GOLD/POOL) |
| `docs/` | Hướng dẫn gán nhãn v1.3, dàn ý bài báo, kế hoạch 4 tháng |

Ba script chỉ dùng thư viện chuẩn Python ≥ 3.8 và phải nằm cùng thư mục. Thư mục dữ liệu `raw/`, `private/`, `clean/` không đưa lên GitHub.
