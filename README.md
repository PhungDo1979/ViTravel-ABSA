# ABSA du lịch tiếng Việt từ YouTube — pipeline thu thập

**Nguồn chuẩn** (mọi quyết định về phạm vi, nhãn, quy mô, chia tập, phát hành theo các file này):

- `docs/ABSA_Du_Lich_Annotation_Guidelines_version1.3_DoThiMinhPhung.docx` — hướng dẫn gán nhãn v1.3
- `docs/Dan_y_paper1.docx` — dàn ý bài báo dữ liệu
- `docs/[5]_Bai luan NCS_DoThiMinhPhung.pdf` — đề cương

Repo này chỉ hiện thực phần thu thập dữ liệu (guideline Phần II) và giữ các script của guideline.

| Thư mục | Nội dung |
|---|---|
| `configs/` | 6 điểm đến (guideline 2.1), truy vấn theo từ khóa 2.3, quota, retention |
| `src/pipeline/` | Khám phá video, metadata, thu bình luận + reply, refresh/purge |
| `infra/` | PostgreSQL (Docker Compose, chỉ mở localhost) và schema |
| `annotation/` | `absa_labelstudio.py`, `validate_absa.py` của guideline (stdlib, phát hành kèm dữ liệu) |
| `tests/` | Kiểm thử pipeline |

## Chạy

```bash
cp .env.example .env            # điền POSTGRES_PASSWORD, DATABASE_URL, YOUTUBE_API_KEY
set -a; . ./.env; set +a
docker compose -f infra/docker-compose.yml --env-file .env up -d
uv sync
uv run python -m pipeline init-db
uv run python -m pipeline discover --limit 80   # search.list; dừng an toàn ở 80% quota
uv run python -m pipeline fetch-videos          # videos.list + quyết định phạm vi (geo.py)
uv run python -m pipeline collect               # chỉ video in_scope; chạy lại = tiếp từ checkpoint
uv run python -m pipeline refresh               # refresh sau 25 ngày, purge sau 30 ngày
uv run python -m pipeline stats                 # video/kênh/năm/bình luận/reply theo điểm đến, quota hôm nay
uv run python -m pipeline daily                 # refresh -> fetch-videos -> collect -> discover (cho cron)
TEST_DATABASE_URL=postgresql://... uv run pytest   # DB test bị xóa sạch schema public
```

Cron (quota reset 0h giờ Pacific = 15h VN mùa đông / 14h mùa hè):

```cron
30 15 * * * cd /path/to/ABSA_DuLich && set -a && . ./.env && set +a && uv run python -m pipeline daily >> data/daily.log 2>&1
```

## Quy tắc vận hành

- **Quota:** `search.list` có bucket riêng 100 lượt/ngày; các endpoint khác chung 10.000 unit/ngày. Pipeline dừng ở 80% mỗi bucket và ghi mọi request (kể cả lỗi) vào `api_calls`. Kiểm tra quota thực tế trong Cloud Console; nếu project dùng mô hình cũ thì sửa `[quota]` trong `configs/sampling.toml`.
- **Phạm vi video:** mỗi video có đúng một điểm đến chính (guideline 2.2). Khớp nhiều điểm đến → `multi_destination`, không thu cho tới khi người duyệt chọn điểm đến chính.
- **Bình luận:** thu cấp đầu và reply (guideline 2.3), reply có `parent_comment_id`. API chỉ nhúng một phần reply mỗi thread; `stats` báo tỷ lệ đã thu / `commentCount`.
- **Quyền riêng tư:** không thu tên, ảnh, mã kênh của người bình luận (tham số `fields` loại khỏi response). Không tải video/audio.
- **Lưu trữ 30 ngày** (YouTube Developer Policies III.E): refresh theo ID sau 25 ngày; bình luận không còn trả về thì xóa nội dung; quá 30 ngày chưa refresh thì purge. `text_sha256` (băm văn bản NFC) được giữ để đối chiếu khi tải lại (guideline 2.6).

## Chưa làm

Lọc ngôn ngữ/spam/trùng, che thông tin cá nhân, mã nội bộ `V001`/`C000001`/`CH001` và bảng ánh xạ, tách gold/pool, chia 70/10/20, xuất task cho Label Studio.
