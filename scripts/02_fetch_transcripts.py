#!/usr/bin/env python3
"""Stage 2: Fetch full video metadata + timestamped auto-captions (bn-orig, en)."""

from __future__ import annotations

import argparse
import concurrent.futures
import json
import subprocess
import sys
import tempfile
import time
from datetime import UTC, datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from discourse_audit.db import load_config, open_db
from discourse_audit.subs import parse_json3, parse_vtt
from discourse_audit.text_bn import word_count


def select_video_ids(conn, strategy: str, limit: int, force: bool) -> list[str]:
    """Select video IDs to fetch according to sampling strategy."""
    where_clause = "" if force else """
        WHERE v.video_id NOT IN (
            SELECT DISTINCT video_id FROM transcripts WHERE lang IN ('bn-orig', 'bn')
        )
    """
    if strategy == "recent":
        # Preserve catalog insertion order (rowid 1 = newest on YouTube playlist)
        rows = conn.execute(
            f"SELECT v.video_id FROM videos v {where_clause} ORDER BY v.rowid ASC LIMIT ?",
            (limit,),
        ).fetchall()
        return [r[0] for r in rows]

    if strategy == "top-views":
        rows = conn.execute(
            f"SELECT v.video_id FROM videos v {where_clause} ORDER BY COALESCE(v.view_count, 0) DESC LIMIT ?",
            (limit,),
        ).fetchall()
        return [r[0] for r in rows]

    if strategy == "stratified":
        # Balanced sample: 45% newest, 30% top-viewed across history, 25% evenly spaced across catalog
        all_rows = conn.execute(
            f"SELECT v.rowid, v.video_id, COALESCE(v.view_count, 0) as vc FROM videos v {where_clause} ORDER BY v.rowid ASC"
        ).fetchall()
        if not all_rows:
            return []
        picked: list[str] = []
        seen: set[str] = set()

        def add_id(vid: str) -> None:
            if vid not in seen and len(picked) < limit:
                seen.add(vid)
                picked.append(vid)

        n_recent = max(1, int(limit * 0.45))
        for r in all_rows[:n_recent]:
            add_id(r[1])

        n_top = max(1, int(limit * 0.30))
        for r in sorted(all_rows, key=lambda x: x[2], reverse=True)[: n_top * 2]:
            if len(picked) >= n_recent + n_top:
                break
            add_id(r[1])

        # Evenly spaced across remaining history for temporal stance tracking
        remaining = [r[1] for r in all_rows if r[1] not in seen]
        need = limit - len(picked)
        if need > 0 and remaining:
            step = max(1, len(remaining) / need)
            for i in range(need):
                idx = min(int(i * step), len(remaining) - 1)
                add_id(remaining[idx])
        return picked

    raise ValueError(f"Unknown strategy: {strategy}")


def fetch_metadata_only(vid: str, sleep_s: float) -> dict:
    """Fetch full video JSON metadata without downloading subtitles (immune to sub 429)."""
    if sleep_s > 0:
        time.sleep(sleep_s)
    url = f"https://www.youtube.com/watch?v={vid}"
    cmd = ["yt-dlp", "--dump-single-json", "--skip-download", "--no-warnings", url]
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=45, check=False)
    info = json.loads(proc.stdout) if proc.returncode == 0 and proc.stdout.strip() else {}
    return {"video_id": vid, "ok": bool(info), "info": info, "tracks": [], "stderr": proc.stderr.strip()[:200]}


def fetch_one(vid: str, langs: str, sleep_s: float) -> dict:
    """Download info.json and json3/vtt captions for a single video in an isolated temp dir."""
    if sleep_s > 0:
        time.sleep(sleep_s)
    url = f"https://www.youtube.com/watch?v={vid}"
    with tempfile.TemporaryDirectory(prefix=f"da_{vid}_") as td:
        out_tmpl = str(Path(td) / "%(id)s")
        cmd = [
            "yt-dlp",
            "--skip-download",
            "--write-info-json",
            "--write-auto-sub",
            "--write-sub",
            "--sub-langs",
            langs,
            "--sub-format",
            "json3/vtt",
            "--no-warnings",
            "-o",
            out_tmpl,
            url,
        ]
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=60, check=False)
        info_path = next(Path(td).glob("*.info.json"), None)
        info = json.loads(info_path.read_text(encoding="utf-8")) if info_path else {}

        tracks: list[dict] = []
        for lang_code in [x.strip() for x in langs.split(",") if x.strip()]:
            j3 = next(Path(td).glob(f"*.{lang_code}.json3"), None)
            vtt = next(Path(td).glob(f"*.{lang_code}.vtt"), None)
            segs = []
            src = ""
            if j3:
                segs = parse_json3(j3)
                src = "yt_auto_json3"
            elif vtt:
                segs = parse_vtt(vtt)
                src = "yt_auto_vtt"
            if segs:
                full_text = " ".join(s.text for s in segs)
                tracks.append(
                    {
                        "lang": lang_code,
                        "source": src,
                        "full_text": full_text,
                        "word_count": word_count(full_text),
                        "segments": [(s.start_s, s.end_s, s.text) for s in segs],
                    }
                )
        return {
            "video_id": vid,
            "ok": bool(info or tracks),
            "info": info,
            "tracks": tracks,
            "stderr": proc.stderr.strip()[:300] if proc.returncode != 0 else "",
        }


def save_result(conn, res: dict) -> None:
    vid = res["video_id"]
    now = datetime.now(UTC).isoformat()
    info = res.get("info") or {}
    with conn:
        if info:
            conn.execute(
                """
                UPDATE videos SET
                    title_bn = COALESCE(?, title_bn),
                    upload_date = COALESCE(?, upload_date),
                    duration_s = COALESCE(?, duration_s),
                    view_count = COALESCE(?, view_count),
                    like_count = COALESCE(?, like_count),
                    comment_count = COALESCE(?, comment_count),
                    description = COALESCE(?, description),
                    tags_json = COALESCE(?, tags_json),
                    channel_followers = COALESCE(?, channel_followers),
                    fetched_at = ?,
                    meta_enriched = 1
                WHERE video_id = ?
                """,
                (
                    info.get("title"),
                    info.get("upload_date"),
                    info.get("duration"),
                    info.get("view_count"),
                    info.get("like_count"),
                    info.get("comment_count"),
                    info.get("description"),
                    json.dumps(info.get("tags") or [], ensure_ascii=False),
                    info.get("channel_follower_count"),
                    now,
                    vid,
                ),
            )
        for tr in res.get("tracks") or []:
            lang = tr["lang"]
            src = tr["source"]
            conn.execute(
                """
                INSERT INTO transcripts (
                    video_id, lang, source, word_count, segment_count, full_text, fetched_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(video_id, lang, source) DO UPDATE SET
                    word_count = excluded.word_count,
                    segment_count = excluded.segment_count,
                    full_text = excluded.full_text,
                    fetched_at = excluded.fetched_at
                """,
                (vid, lang, src, tr["word_count"], len(tr["segments"]), tr["full_text"], now),
            )
            conn.execute(
                "DELETE FROM segments WHERE video_id = ? AND lang = ? AND source = ?",
                (vid, lang, src),
            )
            conn.executemany(
                "INSERT INTO segments (video_id, lang, source, start_s, end_s, text) VALUES (?, ?, ?, ?, ?, ?)",
                [(vid, lang, src, s0, s1, txt) for s0, s1, txt in tr["segments"]],
            )


def main() -> None:
    parser = argparse.ArgumentParser(description="Fetch timestamped YouTube captions and metadata.")
    parser.add_argument("--case", required=True)
    parser.add_argument("--strategy", choices=["recent", "top-views", "stratified"], default="stratified")
    parser.add_argument("--limit", type=int, default=120)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--langs", default="bn-orig,en", help="Comma-separated subtitle languages")
    parser.add_argument("--sleep", type=float, default=0.3, help="Per-worker jitter sleep seconds")
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--enrich-missing", action="store_true", help="Backfill metadata for videos with meta_enriched=0 and existing transcripts")
    parser.add_argument("--ids", nargs="*", help="Explicit video IDs to fetch")
    args = parser.parse_args()

    _ = load_config(args.case)
    conn = open_db(args.case)
    if args.enrich_missing:
        vids = [
            r[0]
            for r in conn.execute(
                "SELECT DISTINCT v.video_id FROM videos v JOIN transcripts t ON t.video_id = v.video_id WHERE v.meta_enriched = 0"
            ).fetchall()
        ]
        print(f"[transcripts] Enriching metadata for {len(vids)} videos (workers={args.workers})", flush=True)
        t0 = time.time()
        ok = 0
        with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as ex:
            futs = {ex.submit(fetch_metadata_only, vid, args.sleep): vid for vid in vids}
            for i, fut in enumerate(concurrent.futures.as_completed(futs), 1):
                res = fut.result()
                if res["ok"]:
                    save_result(conn, res)
                    ok += 1
                if i % 15 == 0 or i == len(vids):
                    print(f"[enrich] {i}/{len(vids)} | ok={ok} | {time.time() - t0:.1f}s", flush=True)
        conn.close()
        return

    vids = args.ids if args.ids else select_video_ids(conn, args.strategy, args.limit, args.force)
    print(f"[transcripts] Selected {len(vids)} videos (strategy={args.strategy}, workers={args.workers})", flush=True)
    if not vids:
        conn.close()
        return

    t0 = time.time()
    ok_tracks = 0
    no_tracks = 0
    errors = 0

    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as ex:
        futs = {ex.submit(fetch_one, vid, args.langs, args.sleep): vid for vid in vids}
        for i, fut in enumerate(concurrent.futures.as_completed(futs), 1):
            vid = futs[fut]
            try:
                res = fut.result()
                save_result(conn, res)
                if res["tracks"]:
                    ok_tracks += 1
                else:
                    no_tracks += 1
                if i % 10 == 0 or i == len(vids):
                    elapsed = time.time() - t0
                    print(
                        f"[transcripts] {i}/{len(vids)} | ok={ok_tracks} no_sub={no_tracks} err={errors} | {elapsed:.1f}s",
                        flush=True,
                    )
            except (subprocess.SubprocessError, OSError, json.JSONDecodeError, ValueError) as e:
                errors += 1
                print(f"[transcripts] ERROR {vid}: {e}", file=sys.stderr, flush=True)

    conn.close()
    print(f"[transcripts] Done in {time.time() - t0:.1f}s | ok={ok_tracks} no_sub={no_tracks} err={errors}")


if __name__ == "__main__":
    main()
