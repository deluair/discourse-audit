#!/usr/bin/env python3
"""Stage 5: Extract timestamped rhetorical, predictive, and stance-shift anomaly dossiers."""

from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from discourse_audit.db import case_dir, load_config, open_db
from discourse_audit.text_bn import LexiconMatcher, is_bengali_text


def fmt_ts(sec: float) -> str:
    s = int(sec)
    return f"{s // 60:02d}:{s % 60:02d}"


def yt_link(vid: str, sec: float) -> str:
    return f"https://youtu.be/{vid}?t={int(sec)}"


def main() -> None:
    parser = argparse.ArgumentParser(description="Extract timestamped anomaly evidence dossiers.")
    parser.add_argument("--case", required=True)
    args = parser.parse_args()

    cfg = load_config(args.case)
    conn = open_db(args.case)
    lex = LexiconMatcher(cfg["lexicons"])
    ents = LexiconMatcher(cfg["tracked_entities"])

    # Choose the best Bengali-script transcript track per video (bn-orig > bn > Bengali-in-en)
    rank = {"bn-orig": 3, "bn": 2, "en": 1}
    best_track: dict[str, tuple[str, str]] = {}
    for r in conn.execute("SELECT video_id, lang, source, full_text FROM transcripts"):
        if not is_bengali_text(r["full_text"]):
            continue
        vid = r["video_id"]
        if vid not in best_track or rank.get(r["lang"], 0) > rank.get(best_track[vid][0], 0):
            best_track[vid] = (r["lang"], r["source"])

    rows = [
        r
        for r in conn.execute(
            """
            SELECT s.video_id, s.lang, s.source, s.start_s, s.end_s, s.text,
                   COALESCE(v.title_bn, v.title) AS title, v.upload_date, v.view_count, v.duration_s
            FROM segments s
            JOIN videos v ON v.video_id = s.video_id
            ORDER BY v.upload_date DESC, s.video_id, s.start_s
            """
        ).fetchall()
        if best_track.get(r["video_id"]) == (r["lang"], r["source"])
    ]

    # Load true English segments (non-Bengali text) for paired translation lookup
    en_by_vid: dict[str, list[tuple[float, str]]] = defaultdict(list)
    for r in conn.execute("SELECT video_id, start_s, text FROM segments WHERE lang = 'en' ORDER BY video_id, start_s"):
        if not is_bengali_text(r["text"]):
            en_by_vid[r["video_id"]].append((r["start_s"], r["text"]))

    def nearest_en(vid: str, start_s: float) -> str:
        cands = en_by_vid.get(vid)
        if not cands:
            return ""
        # Collect English segments overlapping [start_s - 4, start_s + 18]
        parts = [txt for t, txt in cands if (start_s - 4.0) <= t <= (start_s + 18.0)]
        return " ".join(parts)[:420]

    # Collect high-signal segments across 4 anomaly axes
    mobilization_spikes: list[dict] = []
    delegitimization_spikes: list[dict] = []
    conspiratorial_insider_claims: list[dict] = []
    prediction_claims: list[dict] = []
    entity_timeline_quotes: dict[str, list[dict]] = defaultdict(list)

    for r in rows:
        txt = r["text"]
        lt, lterms = lex.count(txt)
        et, _ = ents.count(txt)

        base = {
            "video_id": r["video_id"],
            "upload_date": r["upload_date"],
            "title": r["title"],
            "view_count": r["view_count"],
            "start_s": r["start_s"],
            "timestamp": fmt_ts(r["start_s"]),
            "url": yt_link(r["video_id"], r["start_s"]),
            "quote_bn": txt,
            "auto_en": nearest_en(r["video_id"], r["start_s"]),
        }

        if lt["mobilization_urgency"] >= 2 or (lt["mobilization_urgency"] >= 1 and lt["outgroup_delegitimization"] >= 1):
            mobilization_spikes.append({
                **base,
                "score": lt["mobilization_urgency"] * 2 + lt["outgroup_delegitimization"],
                "matched_terms": {k: v for k, v in lterms.items() if v and k in ("mobilization_urgency", "outgroup_delegitimization")},
                "entities": [k for k, v in et.items() if v > 0],
            })

        if lt["outgroup_delegitimization"] >= 2:
            delegitimization_spikes.append({
                **base,
                "score": lt["outgroup_delegitimization"],
                "matched_terms": lterms["outgroup_delegitimization"],
                "entities": [k for k, v in et.items() if v > 0],
            })

        if lt["conspiratorial_insider"] >= 2:
            conspiratorial_insider_claims.append({
                **base,
                "score": lt["conspiratorial_insider"],
                "matched_terms": lterms["conspiratorial_insider"],
                "entities": [k for k, v in et.items() if v > 0],
            })

        if lt["prediction_markers"] >= 2 or (lt["prediction_markers"] >= 1 and (lt["mobilization_urgency"] >= 1 or lt["conspiratorial_insider"] >= 1)):
            prediction_claims.append({
                **base,
                "score": lt["prediction_markers"] * 2 + lt["mobilization_urgency"] + lt["conspiratorial_insider"],
                "matched_terms": lterms["prediction_markers"],
                "entities": [k for k, v in et.items() if v > 0],
            })

        # Track strongly evaluative statements on key political actors over time (for stance-reversal audit)
        for ent_key in ("bnp_tarique", "yunus_interim", "army_security", "jamaat_islamist", "minorities_identity", "india_delhi"):
            if et.get(ent_key, 0) >= 2 and (lt["outgroup_delegitimization"] + lt["conspiratorial_insider"] + lt["mobilization_urgency"] >= 1):
                entity_timeline_quotes[ent_key].append({
                    **base,
                    "entity_hits": et[ent_key],
                    "rhetoric_hits": lt["outgroup_delegitimization"] + lt["conspiratorial_insider"] + lt["mobilization_urgency"],
                    "matched_terms": {k: v for k, v in lterms.items() if v},
                })

    def top_diverse(items: list[dict], max_total: int = 35, max_per_vid: int = 2) -> list[dict]:
        items_sorted = sorted(items, key=lambda x: (x["score"], x["view_count"] or 0), reverse=True)
        out: list[dict] = []
        per_vid: dict[str, int] = defaultdict(int)
        for it in items_sorted:
            if per_vid[it["video_id"]] >= max_per_vid:
                continue
            per_vid[it["video_id"]] += 1
            out.append(it)
            if len(out) >= max_total:
                break
        return out

    # For each tracked entity, take chronological slices (earliest vs mid vs latest) for stance-shift comparison
    entity_chronology: dict[str, list[dict]] = {}
    for ent_key, qlist in entity_timeline_quotes.items():
        qlist_dated = [x for x in qlist if x["upload_date"]]
        qlist_dated.sort(key=lambda x: (x["upload_date"], -x["rhetoric_hits"]))
        # Keep up to 18 temporally spaced high-signal quotes per entity
        if len(qlist_dated) <= 18:
            entity_chronology[ent_key] = qlist_dated
        else:
            step = len(qlist_dated) / 18
            chosen = []
            seen_vids: set[str] = set()
            for i in range(18):
                idx = min(int(i * step), len(qlist_dated) - 1)
                cand = qlist_dated[idx]
                if cand["video_id"] not in seen_vids:
                    seen_vids.add(cand["video_id"])
                    chosen.append(cand)
            entity_chronology[ent_key] = chosen

    dossier = {
        "case": args.case,
        "speaker": cfg["speaker"],
        "counts": {
            "total_bn_segments_scanned": len(rows),
            "mobilization_candidates": len(mobilization_spikes),
            "delegitimization_candidates": len(delegitimization_spikes),
            "conspiratorial_candidates": len(conspiratorial_insider_claims),
            "prediction_candidates": len(prediction_claims),
        },
        "top_mobilization_segments": top_diverse(mobilization_spikes, 35, 2),
        "top_delegitimization_segments": top_diverse(delegitimization_spikes, 35, 2),
        "top_conspiratorial_segments": top_diverse(conspiratorial_insider_claims, 30, 2),
        "top_prediction_segments": top_diverse(prediction_claims, 35, 2),
        "entity_chronology": entity_chronology,
    }

    rep_dir = case_dir(args.case) / "reports"
    rep_dir.mkdir(parents=True, exist_ok=True)
    out_path = rep_dir / "anomaly_dossier.json"
    out_path.write_text(json.dumps(dossier, ensure_ascii=False, indent=2), encoding="utf-8")
    conn.close()
    print(
        f"[anomalies] Scanned {len(rows):,} segments -> mob={len(mobilization_spikes)}, "
        f"delegit={len(delegitimization_spikes)}, consp={len(conspiratorial_insider_claims)}, "
        f"pred={len(prediction_claims)} -> {out_path}"
    )


if __name__ == "__main__":
    main()
