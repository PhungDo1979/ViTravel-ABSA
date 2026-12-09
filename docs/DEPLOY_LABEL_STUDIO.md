# Dựng Label Studio cho nhóm (pilot 300)

Đã chạy thử ngày 09/12/2026 với Label Studio 1.23.0: tạo dự án từ `label_config.xml`, import `tasks_pilot.json`, gán thử, export, rồi `absa_labelstudio.py export` và `validate_absa.py` cho kết quả **ĐẠT**.

## 0. Trước khi dựng

- **R8 và P2:** đặt dữ liệu trên VM đám mây (GCP…) là đổi quy tắc R8 ("không đưa lên dịch vụ đám mây khác khi chưa có ý kiến pháp chế"). CN ghi quyết định vào kế hoạch, và trong hồ sơ P2 ghi rõ: bình luận đã che lưu trên VM do nhóm quản lý, vùng [..], chỉ thành viên có tài khoản truy cập.
- **`tasks_pilot.json` không có trên GitHub** (có văn bản bình luận). CN gửi riêng qua Google Drive tài khoản trường. Sau khi nhận, kiểm tra sha256 trùng với `meta/qc_log.md`: `0aeb8fd5…dcc80`.
- **Máy:** Linux, 2 vCPU, 4 GB RAM, có Docker, mở cổng 80 và 443. Trên GCP: `e2-medium`, vùng `asia-southeast1`, tick "Allow HTTP/HTTPS traffic". `e2-micro` (1 GB) không đủ.

## 1. Chạy Label Studio và HTTPS

Không cần mua tên miền: `sslip.io` biến IP thành tên miền, Caddy tự lấy chứng chỉ HTTPS.

```bash
IP=$(curl -s ifconfig.me); HOST=${IP//./-}.sslip.io; echo $HOST
mkdir -p ~/ls-data ~/caddy && chmod 777 ~/ls-data
# Tạo thông tin admin, giữ kín, không commit
printf 'LS_ADMIN_EMAIL=cn@vitravel.local\nLS_ADMIN_PASSWORD=%s\nLS_TOKEN=%s\n' \
  "$(openssl rand -base64 18)" "$(openssl rand -hex 20)" > ~/ls-admin.env && chmod 600 ~/ls-admin.env
set -a; . ~/ls-admin.env; set +a

docker network create ls
docker run -d --name ls --network ls --restart unless-stopped -v ~/ls-data:/label-studio/data \
  -e LABEL_STUDIO_HOST=https://$HOST -e CSRF_TRUSTED_ORIGINS=https://$HOST \
  -e LABEL_STUDIO_USERNAME=$LS_ADMIN_EMAIL -e LABEL_STUDIO_PASSWORD=$LS_ADMIN_PASSWORD \
  -e LABEL_STUDIO_USER_TOKEN=$LS_TOKEN -e LABEL_STUDIO_DISABLE_SIGNUP_WITHOUT_LINK=true \
  heartexlabs/label-studio:1.23.0
docker run -d --name caddy --network ls --restart unless-stopped -p 80:80 -p 443:443 -v ~/caddy:/data \
  caddy:2 caddy reverse-proxy --from $HOST --to ls:8080
```

Mở `https://$HOST`, đăng nhập bằng `LS_ADMIN_EMAIL` và `LS_ADMIN_PASSWORD`.

Bản 1.23 tắt token API kiểu cũ. Bật lại để script dùng được `LS_TOKEN`:

```bash
docker exec -w /label-studio/label_studio ls /label-studio/.venv/bin/python manage.py shell -c "
from jwt_auth.models import JWTSettings
from organizations.models import Organization
for o in Organization.objects.all():
    s, _ = JWTSettings.objects.get_or_create(organization=o); s.legacy_api_tokens_enabled = True; s.save()"
```

## 2. Tạo 6 dự án pilot

Mỗi người gán một dự án riêng, đủ 300 task, để không ai thấy nhãn của người khác (κ đo độc lập). Script bỏ qua dự án đã có, chạy lại không tạo trùng.

```bash
git clone git@github.com:PhungDo1979/ViTravel-ABSA.git && cd ViTravel-ABSA   # chép tasks_pilot.json vào đây
LS_TOKEN=$LS_TOKEN python3 scripts/labelstudio_pilot_projects.py --url https://$HOST --tasks tasks_pilot.json
```

Script in **link mời đăng ký**. Chỉ gửi link này trong nhóm chat: ai có link mới tạo được tài khoản. 6 người gán và 3 người phân xử tự đăng ký bằng email của mình, rồi nhắn "đăng nhập OK" (checklist G4).

## 3. Sao lưu hằng ngày

Nhãn chỉ nằm trong `~/ls-data/label_studio.sqlite3`. Mất VM là mất nhãn, nên phải sao lưu ra ngoài VM.

```bash
mkdir -p ~/backup && crontab -l 2>/dev/null | { cat; echo '0 23 * * * docker exec ls /label-studio/.venv/bin/python -c "import sqlite3; sqlite3.connect(\"/label-studio/data/label_studio.sqlite3\").backup(sqlite3.connect(\"/label-studio/data/export/backup.sqlite3\"))" && cp ~/ls-data/export/backup.sqlite3 ~/backup/ls-$(date +\%F).sqlite3'; } | crontab -
```

Mỗi tuần CN tải bản mới nhất trong `~/backup/` về Drive trường (`gcloud compute scp` hoặc `scp`). Nếu dùng GCP, có thể bật thêm snapshot đĩa theo lịch.

## 4. Export để tính κ

Với mỗi dự án: **Export → JSON**, hoặc `curl -H "Authorization: Token $LS_TOKEN" "https://$HOST/api/projects/<id>/export?exportType=JSON" -o B1.json`. Sau đó:

```bash
python3 scripts/absa_labelstudio.py export --ls-export B1.json --out-dir pilot/B1
python3 scripts/validate_absa.py --labels pilot/B1/absa_labels.jsonl --meta pilot/B1/comments_meta.jsonl --videos meta/videos.jsonl
```

Thư mục `pilot/` chứa văn bản bình luận: không commit.
