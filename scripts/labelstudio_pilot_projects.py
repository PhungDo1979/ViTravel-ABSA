#!/usr/bin/env python3
"""Tạo 6 dự án pilot (mỗi người gán một dự án, đủ 300 task) trên Label Studio.

Mỗi người một dự án riêng để không ai thấy nhãn của người khác khi gán pilot (κ đo độc lập).
Dự án đã có cùng tên thì bỏ qua, nên chạy lại không tạo trùng.

    LS_TOKEN=<token admin> python3 scripts/labelstudio_pilot_projects.py --url https://<host> --tasks tasks_pilot.json
    LS_TOKEN=<token admin> python3 scripts/labelstudio_pilot_projects.py --url https://<host> --title "Train lô 1" \\
        --tasks "clean/train/tasks_train_L1_{code}.json"        # {code} là B1..N2, mỗi người một tệp

Chỉ dùng thư viện chuẩn. Xem docs/DEPLOY_LABEL_STUDIO.md.
"""
import argparse
import hashlib
import json
import os
import sys
import urllib.request

PEOPLE = [("B1", "Đức"), ("B2", "Định"), ("T1", "Thái Dương"), ("T2", "Ngọc Bích"), ("N1", "Hùng Võ"), ("N2", "Nghiệp")]
NOTE = "Chỉ người có tên trên tiêu đề mở dự án này. Không mở dự án của người khác cho đến khi CN công bố kết quả κ."


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", default="http://localhost:8080")
    ap.add_argument("--tasks", default="tasks_pilot.json")
    ap.add_argument("--title", default="Pilot 300")
    ap.add_argument("--config", default="label_config.xml")
    args = ap.parse_args()
    token = os.environ.get("LS_TOKEN") or sys.exit("Đặt biến môi trường LS_TOKEN (token của tài khoản admin).")
    head = {"Authorization": f"Token {token}", "Content-Type": "application/json"}

    def api(method, path, body=None):
        req = urllib.request.Request(args.url.rstrip("/") + path, method=method, headers=head,
                                     data=None if body is None else json.dumps(body).encode())
        with urllib.request.urlopen(req) as f:
            raw = f.read()
            return json.loads(raw) if raw else None

    files = {}
    for code, _ in PEOPLE:
        path = args.tasks.replace("{code}", code)
        raw = open(path, "rb").read()
        files[code] = json.loads(raw)
        print(f"{path}: sha256 {hashlib.sha256(raw).hexdigest()} (đối chiếu với meta/qc_log.md)")
    cfg = open(args.config, encoding="utf-8").read()
    have = {p["title"] for p in api("GET", "/api/projects?page_size=1000")["results"]}
    for code, name in PEOPLE:
        title, tasks = f"{args.title} – {code} {name}", files[code]
        if title in have:
            print(f"  đã có: {title}")
            continue
        p = api("POST", "/api/projects", {"title": title, "label_config": cfg, "description": NOTE,
                                          "maximum_annotations": 1, "show_skip_button": False,
                                          "show_collab_predictions": False})
        api("POST", f"/api/projects/{p['id']}/import", tasks)
        n = api("GET", f"/api/projects/{p['id']}")["task_number"]
        if n != len(tasks):
            sys.exit(f"  ! {title}: chỉ có {n}/{len(tasks)} task, kiểm tra lại rồi xóa dự án này trước khi chạy lại")
        print(f"  tạo: {title} ({n} task)")
    print("Link mời đăng ký (chỉ gửi trong nhóm):", args.url.rstrip("/") + api("GET", "/api/invite")["invite_url"])


if __name__ == "__main__":
    main()
