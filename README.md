# ViTravel-ABSA · Bình luận YouTube du lịch tiếng Việt

**[Mở MASTER_PLAN.md](MASTER_PLAN.md)** để xem việc tiếp theo, người phụ trách, dữ liệu đã khóa, kết quả đã chạy và kế hoạch Paper 1. Đây là file duy nhất cần đọc khi bắt đầu phiên làm việc hoặc giao việc cho AI. Cập nhật tiến độ trực tiếp ở đó.

## Tra cứu khi thao tác

| Việc | Tài liệu và công cụ |
|---|---|
| Thu thập, kiểm tra nguồn | [Hướng dẫn](docs/GUIDE_CRAWLING.md) · [Script thu thập](scripts/vitravel_collect.py) · [Nhật ký QC](meta/qc_log.md) |
| Gán nhãn | [Hướng dẫn gán nhãn](docs/huong_dan_gan_nhan/Huong_dan_gan_nhan_v1.4.md) · [Tài liệu kỹ thuật](docs/huong_dan_gan_nhan/Tai_lieu_ky_thuat_v1.4.md) · [Label Studio](docs/DEPLOY_LABEL_STUDIO.md) · [Chuyển đổi dữ liệu](scripts/absa_labelstudio.py) |
| Đo chất lượng | [IAA và sát hạch](scripts/iaa.py) · [Kiểm tra GOLD](scripts/validate_absa.py) · [Nghiệm thu](meta/nghiem_thu.md) |
| Lọc train | [Mô tả và phương án dự phòng](docs/BO_LOC_TRAIN.md) · [Chuẩn bị dữ liệu](scripts/prepare_llm_screening.py) · [Ngưỡng và dự báo](scripts/forecast_aspects.py) · [Bộ lọc nhẹ CPU](scripts/light_filter.py) · [Notebook lọc trên Colab L4](notebooks/ViTravel_Train_Filter.ipynb) · [Stage 2](notebooks/ViTravel_Stage2_Pilot.ipynb) |

Giữ dữ liệu riêng trên máy dự án. Không đưa `.env`, `raw/`, `private/`, `clean/`, `tasks_*.json` hoặc văn bản bình luận lên GitHub.
