"""python -m pipeline <command>. Env: DATABASE_URL, YOUTUBE_API_KEY."""
import argparse
import hashlib
import os
import sys
import tomllib
from pathlib import Path

import psycopg

from . import jobs
from .yt import Api, QuotaExhausted

ROOT = Path(__file__).resolve().parents[2]


def _load(path):
    raw = Path(path).read_bytes()
    cfg = tomllib.loads(raw.decode())
    cfg["_sha"] = hashlib.sha256(raw).hexdigest()[:12]
    return cfg


def _load_env(path):
    if path.is_file():
        for line in path.read_text(encoding="utf-8").splitlines():
            name, separator, value = line.partition("=")
            if separator and name.strip() in {"DATABASE_URL", "YOUTUBE_API_KEY"}:
                value = value.strip()
                if len(value) >= 2 and value[0] == value[-1] and value[0] in ("'", '"'):
                    value = value[1:-1]
                os.environ.setdefault(name.strip(), value)


def main():
    p = argparse.ArgumentParser(prog="pipeline")
    p.add_argument("--config", default=ROOT / "configs/sampling.toml")
    p.add_argument("--destinations", default=ROOT / "configs/destinations.toml")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("init-db")
    sub.add_parser("discover").add_argument("--limit", type=int, help="max search.list calls this run")
    sub.add_parser("fetch-videos")
    sub.add_parser("collect").add_argument("--max-videos", type=int)
    sub.add_parser("refresh", help="refresh due comments/videos, then purge expired content")
    sub.add_parser("stats")
    sub.add_parser("daily", help="one cron entry: refresh -> fetch-videos -> collect -> discover")
    a = p.parse_args()
    _load_env(ROOT / ".env")

    conn = psycopg.connect(os.environ["DATABASE_URL"], autocommit=True)
    if a.cmd == "init-db":
        conn.execute((ROOT / "infra/schema.sql").read_text())
        return
    if a.cmd == "stats":
        return jobs.stats(conn)

    cfg = _load(a.config)
    dests = _load(a.destinations)["destination"]
    api = Api(psycopg.connect(os.environ["DATABASE_URL"], autocommit=True), cfg["quota"])
    if a.cmd == "daily":
        # Compliance first: refresh/purge get the shared 10k pool before any backfill.
        # discover runs last but on its own search bucket, so it is never starved.
        steps = [lambda: jobs.refresh(conn, api, cfg), lambda: jobs.fetch_videos(conn, api, cfg, dests),
                 lambda: jobs.collect(conn, api, cfg), lambda: jobs.discover(conn, api, cfg, dests)]
        for step in steps:
            try:
                step()
            except QuotaExhausted as e:
                print(f"quota_paused: {e}", file=sys.stderr)
        return
    try:
        if a.cmd == "discover":
            jobs.discover(conn, api, cfg, dests, a.limit)
        elif a.cmd == "fetch-videos":
            jobs.fetch_videos(conn, api, cfg, dests)
        elif a.cmd == "collect":
            jobs.collect(conn, api, cfg, a.max_videos)
        elif a.cmd == "refresh":
            jobs.refresh(conn, api, cfg)
    except QuotaExhausted as e:
        print(f"quota_paused: {e}. Checkpoint saved; rerun after the Pacific-time reset.", file=sys.stderr)


if __name__ == "__main__":
    main()
