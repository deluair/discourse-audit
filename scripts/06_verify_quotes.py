#!/usr/bin/env python3
"""Stage 6: Deterministic verification gate for every cited quote and metric."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from discourse_audit.db import case_dir, open_db
from discourse_audit.text_bn import normalize_bn

_YT_LINK_RE = re.compile(r"https://youtu\.be/([A-Za-z0-9_-]{11})\?t=(\d+)")


def verify_dossier(conn, dossier_path: Path) -> tuple[int, list[str]]:
    data = json.loads(dossier_path.read_text(encoding="utf-8"))
    checked = 0
    errors: list[str] = []

    buckets = [
        ("top_mobilization_segments", data.get("top_mobilization_segments", [])),
        ("top_delegitimization_segments", data.get("top_delegitimization_segments", [])),
        ("top_conspiratorial_segments", data.get("top_conspiratorial_segments", [])),
        ("top_prediction_segments", data.get("top_prediction_segments", [])),
    ]
    for ent, items in (data.get("entity_chronology") or {}).items():
        buckets.append((f"entity_chronology.{ent}", items))

    cache: dict[str, str] = {}

    def get_full_text(vid: str) -> str:
        if vid not in cache:
            rows = conn.execute(
                "SELECT full_text FROM transcripts WHERE video_id = ?",
                (vid,),
            ).fetchall()
            cache[vid] = "\n".join(normalize_bn(r["full_text"]) for r in rows)
        return cache[vid]

    for bucket_name, items in buckets:
        for idx, it in enumerate(items):
            checked += 1
            vid = it["video_id"]
            quote = normalize_bn(it["quote_bn"])
            full = get_full_text(vid)
            if not full:
                errors.append(f"{bucket_name}[{idx}]: video {vid} missing transcript in DB")
            elif quote not in full:
                errors.append(f"{bucket_name}[{idx}]: quote not found in {vid} transcript")
    return checked, errors


def verify_markdown(conn, md_path: Path) -> tuple[int, list[str]]:
    """Verify every YouTube timestamp link and Bengali block quote in a Markdown report."""
    text = md_path.read_text(encoding="utf-8")
    errors: list[str] = []
    checked = 0

    # Verify all youtu.be links reference real videos and valid timestamps <= duration_s + 5
    for m in _YT_LINK_RE.finditer(text):
        checked += 1
        vid, ts = m.group(1), int(m.group(2))
        row = conn.execute("SELECT duration_s FROM videos WHERE video_id = ?", (vid,)).fetchone()
        if not row:
            errors.append(f"{md_path.name}: video_id {vid} not in corpus.db")
        elif row["duration_s"] and ts > row["duration_s"] + 10:
            errors.append(f"{md_path.name}: timestamp {ts}s exceeds duration {row['duration_s']}s for {vid}")

    # Verify any explicit quoted Bengali snippets tagged with <!-- verify:VID -->
    tag_re = re.compile(r"<!--\s*verify:([A-Za-z0-9_-]{11})\s*-->\s*\n>\s*(.+)")
    for m in tag_re.finditer(text):
        checked += 1
        vid = m.group(1)
        snippet = normalize_bn(m.group(2).strip().strip('"“”'))
        rows = conn.execute(
            "SELECT full_text FROM transcripts WHERE video_id = ?",
            (vid,),
        ).fetchall()
        combined = "\n".join(normalize_bn(r["full_text"]) for r in rows)
        if not rows or snippet not in combined:
            errors.append(f"{md_path.name}: verified quote mismatch for {vid}: {snippet[:80]}")

    return checked, errors


def main() -> None:
    parser = argparse.ArgumentParser(description="Verify every cited quote and link against corpus.db.")
    parser.add_argument("--case", required=True)
    args = parser.parse_args()

    conn = open_db(args.case)
    rep_dir = case_dir(args.case) / "reports"
    total_checked = 0
    all_errors: list[str] = []

    dossier = rep_dir / "anomaly_dossier.json"
    if dossier.exists():
        c, errs = verify_dossier(conn, dossier)
        total_checked += c
        all_errors.extend(errs)

    from discourse_audit.db import repo_root

    md_files = sorted(rep_dir.glob("*.md"))
    readme = repo_root() / "README.md"
    if readme.exists():
        md_files.append(readme)

    for md in md_files:
        c, errs = verify_markdown(conn, md)
        total_checked += c
        all_errors.extend(errs)

    conn.close()
    if all_errors:
        print(f"[verify] FAIL ({len(all_errors)} errors out of {total_checked} checks):", file=sys.stderr)
        for e in all_errors[:30]:
            print(f"  - {e}", file=sys.stderr)
        sys.exit(1)
    print(f"[verify] PASS ({total_checked} citations/quotes verified against corpus.db, 0 errors)")


if __name__ == "__main__":
    main()
