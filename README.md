# ViTravel-ABSA — thu thập dữ liệu bình luận du lịch YouTube

**Nguồn chuẩn:** `docs/ABSA_Du_Lich_Annotation_Guidelines_version1.3_DoThiMinhPhung.docx` (hướng dẫn gán nhãn v1.3), `docs/Dan_y_paper1.docx`, `docs/[5]_Bai luan NCS_DoThiMinhPhung.pdf`.

**Cách chạy:** xem [GUIDE_CRAWLING.md](GUIDE_CRAWLING.md).

| Tệp | Nội dung |
|---|---|
| `vitravel_collect.py` | Tìm video, chốt video, thu bình luận, làm sạch, report, rút mẫu pilot (Phần II, III, mục 10.7) |
| `validate_absa.py`, `absa_labelstudio.py` | Script của hướng dẫn gán nhãn (kiểm tra dữ liệu, cầu nối Label Studio) |
| `test_vitravel_collect.py` | Kiểm thử offline: `python test_vitravel_collect.py` |

Ba script chỉ dùng thư viện chuẩn Python ≥ 3.8 và phải nằm cùng thư mục. Thư mục dữ liệu `raw/`, `private/`, `clean/` không đưa lên GitHub.
