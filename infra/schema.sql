-- P1 schema: discovery, video metadata, comments (top-level + embedded replies), quota log.
-- Idempotent: safe to re-run with `python -m pipeline init-db`.

CREATE TABLE IF NOT EXISTS api_calls (
  id         bigserial PRIMARY KEY,
  called_at  timestamptz NOT NULL DEFAULT now(),
  quota_day  date NOT NULL,          -- Pacific Time date (quota reset)
  bucket     text NOT NULL,          -- 'default' | 'search'
  endpoint   text NOT NULL,
  units      int  NOT NULL,
  status     int  NOT NULL           -- HTTP status; 0 = network error
);
CREATE INDEX IF NOT EXISTS api_calls_day ON api_calls (quota_day, bucket);

-- One search stratum: destination x video group x query x time window x order.
CREATE TABLE IF NOT EXISTS search_tasks (
  id             bigserial PRIMARY KEY,
  destination_id text NOT NULL,
  video_group    text NOT NULL,
  query          text NOT NULL,
  window_start   date NOT NULL,
  window_end     date NOT NULL,
  search_order   text NOT NULL,
  config_sha     text NOT NULL,
  status         text NOT NULL DEFAULT 'pending',   -- pending | done | failed
  page_token     text,
  pages          int  NOT NULL DEFAULT 0,
  error          text,
  searched_at    timestamptz,
  UNIQUE (destination_id, query, window_start, window_end, search_order)
);

-- Every hit is kept (frame provenance), even if the video is later rejected.
CREATE TABLE IF NOT EXISTS search_results (
  task_id     bigint NOT NULL REFERENCES search_tasks,
  page        int    NOT NULL,
  rank        int    NOT NULL,
  video_id    text   NOT NULL,
  searched_at timestamptz NOT NULL DEFAULT now(),
  PRIMARY KEY (task_id, page, rank)
);

CREATE TABLE IF NOT EXISTS videos (
  video_id               text PRIMARY KEY,
  -- metadata (videos.list); NULLed on purge
  channel_id             text,
  title                  text,
  description            text,
  tags                   text[],
  category_id            text,
  default_language       text,
  default_audio_language text,
  duration               text,           -- ISO 8601; lets you separate Shorts later
  published_at           timestamptz,
  comment_count          bigint,         -- statistics.commentCount (incl. replies) for completeness ratio
  metadata_status        text NOT NULL DEFAULT 'pending',  -- pending | ok | unavailable | purged
  fetched_at             timestamptz,
  refreshed_at           timestamptz,
  -- scope decision (automatic first pass; reviewer may override)
  matched_destinations   text[],
  matched_regions        text[],
  scope_decision         text,           -- in_scope | multi_destination | uncertain (only in_scope is collected)
  scope_reason           text,
  scope_rule_version     text,
  scope_reviewed_by      text,           -- NULL = automatic
  -- comment collection checkpoint (one job per video)
  collect_status         text NOT NULL DEFAULT 'pending',
    -- pending | running | completed | retry_wait | comments_disabled | unavailable | failed
  page_token             text,
  pages                  int  NOT NULL DEFAULT 0,
  attempts               int  NOT NULL DEFAULT 0,
  stop_reason            text,           -- end_of_pages | page_cap | <API reason>
  collect_started_at     timestamptz,
  collect_finished_at    timestamptz,
  lease_owner            text,
  lease_until            timestamptz,
  next_run_at            timestamptz
);

-- No commenter identity of any kind (name, avatar, channel id, or hash of it): not even requested from the API.
CREATE TABLE IF NOT EXISTS comments (
  comment_id        text PRIMARY KEY,    -- YouTube comment id, never the thread id
  video_id          text NOT NULL REFERENCES videos,
  parent_comment_id text,                -- NULL = top-level; replies are labelled independently (guideline 2.3)
  text              text,                -- textDisplay with textFormat=plainText; NULL after purge
  text_sha256       text,                -- sha256 of NFC text (guideline 2.6)
  like_count        int,
  total_reply_count int,                -- top-level only
  published_at      timestamptz,
  updated_at        timestamptz,
  collected_at      timestamptz NOT NULL,
  refreshed_at      timestamptz NOT NULL,
  status            text NOT NULL DEFAULT 'available'   -- available | unavailable | purged
);
ALTER TABLE comments ADD COLUMN IF NOT EXISTS parent_comment_id text;  -- DBs created before replies
CREATE INDEX IF NOT EXISTS comments_video ON comments (video_id);
CREATE INDEX IF NOT EXISTS comments_refresh ON comments (refreshed_at) WHERE status = 'available';
