"""SQLite persistence layer for discourse-audit cases."""

from __future__ import annotations

import json
import sqlite3
from pathlib import Path

SCHEMA_SQL = """
PRAGMA journal_mode=WAL;
PRAGMA foreign_keys=ON;

CREATE TABLE IF NOT EXISTS videos (
    video_id TEXT PRIMARY KEY,
    title TEXT NOT NULL,
    title_bn TEXT,
    upload_date TEXT,
    duration_s INTEGER,
    view_count INTEGER,
    like_count INTEGER,
    comment_count INTEGER,
    description TEXT,
    tags_json TEXT,
    channel_id TEXT,
    channel_followers INTEGER,
    fetched_at TEXT NOT NULL,
    meta_enriched INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS transcripts (
    video_id TEXT NOT NULL REFERENCES videos(video_id),
    lang TEXT NOT NULL,
    source TEXT NOT NULL,
    word_count INTEGER NOT NULL,
    segment_count INTEGER NOT NULL,
    full_text TEXT NOT NULL,
    fetched_at TEXT NOT NULL,
    PRIMARY KEY (video_id, lang, source)
);

CREATE TABLE IF NOT EXISTS segments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    video_id TEXT NOT NULL REFERENCES videos(video_id),
    lang TEXT NOT NULL,
    source TEXT NOT NULL,
    start_s REAL NOT NULL,
    end_s REAL NOT NULL,
    text TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_segments_lookup
    ON segments(video_id, lang, source, start_s);

CREATE TABLE IF NOT EXISTS asr_audits (
    video_id TEXT PRIMARY KEY REFERENCES videos(video_id),
    yt_words INTEGER NOT NULL,
    whisper_words INTEGER NOT NULL,
    char_similarity REAL NOT NULL,
    token_jaccard REAL NOT NULL,
    sample_diff TEXT,
    audited_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS video_metrics (
    video_id TEXT PRIMARY KEY REFERENCES videos(video_id),
    lang TEXT NOT NULL,
    source TEXT NOT NULL,
    word_count INTEGER NOT NULL,
    words_per_min REAL,
    outgroup_hits INTEGER NOT NULL,
    mobilization_hits INTEGER NOT NULL,
    conspiratorial_hits INTEGER NOT NULL,
    citation_hits INTEGER NOT NULL,
    prediction_hits INTEGER NOT NULL,
    outgroup_rate REAL NOT NULL,
    mobilization_rate REAL NOT NULL,
    conspiratorial_rate REAL NOT NULL,
    citation_rate REAL NOT NULL,
    prediction_rate REAL NOT NULL,
    claim_to_citation_ratio REAL NOT NULL,
    entity_counts_json TEXT NOT NULL,
    term_counts_json TEXT NOT NULL,
    anomaly_z REAL NOT NULL DEFAULT 0.0
);
"""


def repo_root() -> Path:
    return Path(__file__).resolve().parent.parent


def case_dir(slug: str) -> Path:
    return repo_root() / "cases" / slug


def load_config(slug: str) -> dict:
    cfg_path = case_dir(slug) / "config.json"
    return json.loads(cfg_path.read_text(encoding="utf-8"))


def open_db(slug: str) -> sqlite3.Connection:
    data_dir = case_dir(slug) / "data"
    data_dir.mkdir(parents=True, exist_ok=True)
    db_path = data_dir / "corpus.db"
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    conn.executescript(SCHEMA_SQL)
    return conn
