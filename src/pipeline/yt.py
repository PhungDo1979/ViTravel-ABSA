"""YouTube Data API v3 client: quota budget, retry with jitter, request log. Stdlib only."""
import json
import os
import random
import time
from datetime import datetime
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import urlopen
from zoneinfo import ZoneInfo

BASE = "https://www.googleapis.com/youtube/v3/"
RETRY_REASONS = {"rateLimitExceeded", "userRateLimitExceeded", "backendError"}
QUOTA_REASONS = {"quotaExceeded", "dailyLimitExceeded"}


class QuotaExhausted(Exception):
    pass


class ApiError(Exception):
    def __init__(self, status, reason):
        super().__init__(f"HTTP {status} {reason}")
        self.status, self.reason = status, reason


def quota_day():
    return datetime.now(ZoneInfo("America/Los_Angeles")).date()


class Api:
    """`log_conn` must be autocommit so request counts survive a rolled-back data transaction."""

    def __init__(self, log_conn, quota):
        self.conn, self.q = log_conn, quota
        self.key = os.environ["YOUTUBE_API_KEY"]

    def _bucket(self, endpoint):
        if endpoint == "search":
            return self.q["search_bucket"], self.q["search_units"]
        return "default", 1

    def _check(self, bucket, units):
        used = self.conn.execute(
            "SELECT coalesce(sum(units), 0) FROM api_calls WHERE quota_day = %s AND bucket = %s",
            (quota_day(), bucket)).fetchone()[0]
        limit = self.q[f"{bucket}_units_per_day"] * self.q["limit_fraction"]
        if used + units > limit:
            raise QuotaExhausted(f"bucket {bucket}: {used}/{limit:.0f} units used today (PT)")

    def _log(self, bucket, endpoint, units, status):
        self.conn.execute(
            "INSERT INTO api_calls (quota_day, bucket, endpoint, units, status) VALUES (%s, %s, %s, %s, %s)",
            (quota_day(), bucket, endpoint, units, status))

    def call(self, endpoint, **params):
        bucket, units = self._bucket(endpoint)
        url = BASE + endpoint + "?" + urlencode({**params, "key": self.key})  # never log/print url
        status, reason = 0, "network"
        for attempt in range(5):
            self._check(bucket, units)
            status, reason, wait = 0, "network", None
            try:
                with urlopen(url, timeout=30) as r:
                    self._log(bucket, endpoint, units, r.status)
                    return json.load(r)
            except HTTPError as e:
                status, wait = e.code, e.headers.get("Retry-After")
                try:
                    reason = json.load(e)["error"]["errors"][0]["reason"]
                except Exception:
                    reason = ""
            except (URLError, TimeoutError, ConnectionError):
                pass
            self._log(bucket, endpoint, units, status)  # failed requests still cost quota
            if reason in QUOTA_REASONS:
                raise QuotaExhausted(reason)
            if not (status == 0 or status == 429 or status >= 500 or reason in RETRY_REASONS):
                raise ApiError(status, reason)
            time.sleep(float(wait) if wait and wait.isdigit() else min(60, 2 ** attempt) + random.random())
        raise ApiError(status, reason or "retries_exhausted")
