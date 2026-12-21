# ViTravel-ABSA — bộ dữ liệu ABSA bình luận du lịch YouTube (Paper 1)

## Nguồn chuẩn

| Tài liệu | Quy định |
|---|---|
| [**MASTER_PLAN.md**](MASTER_PLAN.md) | Kế hoạch duy nhất còn hiệu lực: quyết định, quy mô, lịch, vai trò, quy tắc làm việc, nguồn số liệu cho bài báo |
| [Master timeline](https://github.com/tri21723/master-plan-vitravel) | Sơ đồ phụ thuộc, lịch tuần, mốc. Sửa cùng lúc với `MASTER_PLAN.md` |
| [`docs/paper/Dan_y_paper1.md`](docs/paper/Dan_y_paper1.md) | Dàn ý Paper 1 |
| Hướng dẫn gán nhãn v1.3 (`docs/huong_dan_gan_nhan/…version1.3…docx`); v1.4 dự thảo, khóa 22/12 (`docs/huong_dan_gan_nhan/…version1.4…docx` / `.md`) | Quy mô, lấy mẫu, quy trình gán, IAA, benchmark |
| [docs/GUIDE_CRAWLING.md](docs/GUIDE_CRAWLING.md) | Cách thu thập, sàng lọc, làm sạch dữ liệu |

## Sàng lọc LLM trên Colab

[Hướng dẫn](docs/LLM_SCREENING_COLAB.md) · [Notebook](notebooks/ViTravel_LLM_Screening.ipynb) · Đầu vào riêng `clean/llm_screening/vitravel_input.json.gz`. Chạy PILOT trước, sau đó dùng FULL cho train.

## Script (`scripts/`, chỉ dùng thư viện chuẩn Python ≥ 3.8, trừ `build_guideline_v14.py` cần python-docx)

| Script | Việc |
|---|---|
| `vitravel_collect.py` | Tìm, chốt video; thu và làm sạch bình luận; `qc`, `recheck`, `log`, `report`, rút pilot |
| `screening_xlsx.py`, `kiem_tra_xlsx.py` | Xuất/nhập Excel sàng lọc và kiểm tra cho nhóm |
| `validate_absa.py`, `absa_labelstudio.py` | Kiểm tra schema; cầu nối Label Studio (`config` tạo `label_config.xml`, `tasks`, `export`) |
| `labelstudio_pilot_projects.py`, [`docs/DEPLOY_LABEL_STUDIO.md`](docs/DEPLOY_LABEL_STUDIO.md) | Dựng Label Studio, tạo dự án, sao lưu, export |
| `iaa.py` | Độ đồng thuận và sát hạch (κ, F1 span, lỗi schema) → `pilot/iaa/`, `pilot/sat_hach/` |
| `key_draft.py` | Nháp đáp án 150 câu từ nhãn pilot → `pilot/key/` |
| `split_gold.py` | Chia GOLD theo video, rút test/dev/tập chẩn đoán (đã khóa) → `meta/split/` |
| `assign_test.py` | Chia cặp gán test khác miền → `meta/split/test_assignment.csv` |
| `do_ty_le.py` | Rút mẫu đo tỷ lệ câu có khía cạnh trong kho train → `clean/do_ty_le/` |
| `prepare_llm_screening.py`, `build_screening_notebook.py` | Tạo gói train và pilot cục bộ, dựng notebook từ `llm_screening.py` |
| `build_guideline_v14.py` | Dựng hướng dẫn v1.4 `.docx` và `.md` |
| `test_vitravel_collect.py`, `test_iaa.py` | Kiểm thử offline |

## Thư mục

- `meta/`: danh sách video, thống kê, `qc_log.md` (hash snapshot), `nghiem_thu.md`, `split/`.
- `pilot/`: export pilot, IAA, đáp án, sát hạch, `TONG_QUAN_PILOT_300.md`.
- `screening/`: file sàng lọc GOLD/POOL. `notebooks/`: đo tỷ lệ bằng LLM.
- `docs/`: `GUIDE_CRAWLING.md`, `DEPLOY_LABEL_STUDIO.md`, và
  - `huong_dan_gan_nhan/`: hướng dẫn gán nhãn v1.3, v1.4, đề xuất v1.4;
  - `paper/`: dàn ý và bản thảo Paper 1;
  - `bao_cao/`: báo cáo tiến độ, tóm tắt gửi thầy, bảng CN duyệt tuần;
  - `luu_tru/`: tài liệu cũ chỉ để tra cứu (kế hoạch 4 tháng, bản nháp P1–P3 02/12).
- Không đưa lên GitHub: `raw/`, `private/`, `clean/`, `.env`, `tasks_*.json`.

Tài liệu kế hoạch cũ (`KE_HOACH_DU_AN.md`, `KE_HOACH_DEN_10-12.md`, `THONG_KE_CRAWL.md`, `THONG_KE_PILOT.md`) đã xóa 21/12; tra lại bằng `git show 4b95e28:<tên file>`.
