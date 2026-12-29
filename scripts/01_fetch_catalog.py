#!/usr/bin/env python3
"""Stage 1: Fetch full YouTube channel video catalog into SQLite + JSONL."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from datetime import UTC, datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from discourse_audit.db import case_dir, load_config, open_db


def main() -> None:
    parser = argparse.ArgumentParser(description="Fetch YouTube channel catalog metadata.")
    parser.add_argument("--case", required=True, help="Case slug under cases/")
    parser.add_argument("--limit", type=int, default=0, help="Optional max videos (0 = all)")
    args = parser.parse_args()

    cfg = load_config(args.case)
    cdir = case_dir(args.case)
    data_dir = cdir / "data"
    data_dir.mkdir(parents=True, exist_ok=True)
    raw_jsonl = data_dir / "catalog_raw.jsonl"

    cmd = [
        "yt-dlp",
        "--flat-playlist",
        "--dump-json",
        cfg["channel_url"],
    ]
    if args.limit > 0:
        cmd.extend(["--playlist-end", str(args.limit)])

    print(f"[catalog] Running: {' '.join(cmd)}", flush=True)
    proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if proc.returncode != 0 and not proc.stdout.strip():
        print(proc.stderr, file=sys.stderr)
        sys.exit(proc.returncode)

    lines = [ln for ln in proc.stdout.splitlines() if ln.strip()]
    raw_jsonl.write_text("\n".join(lines) + "\n", encoding="utf-8")

    now = datetime.now(UTC).isoformat()
    conn = open_db(args.case)
    inserted = 0
    total_views = 0
    durations: list[int] = []

    with conn:
        for ln in lines:
            row = json.loads(ln)
            vid = row.get("id")
            if not vid:
                continue
            title = row.get("title") or ""
            dur = row.get("duration")
            views = row.get("view_count")
            if isinstance(views, (int, float)):
                total_views += int(views)
            if isinstance(dur, (int, float)):
                durations.append(int(dur))

            conn.execute(
                """
                INSERT INTO videos (
                    video_id, title, duration_s, view_count, channel_id, fetched_at
                ) VALUES (?, ?, ?, ?, ?, ?)
                ON CONFLICT(video_id) DO UPDATE SET
                    title = COALESCE(NULLIF(excluded.title, ''), videos.title),
                    duration_s = COALESCE(excluded.duration_s, videos.duration_s),
                    view_count = COALESCE(excluded.view_count, videos.view_count),
                    fetched_at = excluded.fetched_at
                """,
                (vid, title, int(dur) if dur else None, int(views) if views else None, cfg["channel_id"], now),
            )
            inserted += 1

    conn.close()
    med_dur = sorted(durations)[len(durations) // 2] if durations else 0
    short_cnt = sum(1 for d in durations if d <= 300)
    print(
        f"[catalog] Stored {inserted} videos | Total views: {total_views:,} | "
        f"Median duration: {med_dur}s | Short (<=5m): {short_cnt}"
    )


if __name__ == "__main__":
    main()
