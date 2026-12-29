#!/usr/bin/env python3
"""Stage 4: Quantitative discourse, cadence, framing, and structural anomaly analysis."""

from __future__ import annotations

import argparse
import json
import math
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from discourse_audit.db import case_dir, load_config, open_db
from discourse_audit.text_bn import LexiconMatcher, is_bengali_text


def zscore(val: float, mean: float, stdev: float) -> float:
    return 0.0 if stdev <= 1e-9 else (val - mean) / stdev


def main() -> None:
    parser = argparse.ArgumentParser(description="Compute quantitative discourse & anomaly metrics.")
    parser.add_argument("--case", required=True)
    args = parser.parse_args()

    cfg = load_config(args.case)
    conn = open_db(args.case)
    lex_matcher = LexiconMatcher(cfg["lexicons"])
    ent_matcher = LexiconMatcher(cfg["tracked_entities"])

    rows = conn.execute(
        """
        SELECT v.video_id, COALESCE(v.title_bn, v.title) AS title, v.upload_date,
               v.duration_s, v.view_count, v.like_count, v.comment_count,
               t.lang, t.source, t.word_count, t.full_text
        FROM videos v
        JOIN transcripts t ON t.video_id = v.video_id
        ORDER BY v.upload_date DESC, v.rowid ASC
        """
    ).fetchall()

    # Keep all Bengali-script transcripts (including YouTube tracks tagged 'en' that hold Bengali captions);
    # prefer bn-orig > bn > en when multiple exist.
    rank = {"bn-orig": 3, "bn": 2, "en": 1}
    best_by_vid: dict[str, dict] = {}
    for r in rows:
        if not is_bengali_text(r["full_text"]):
            continue
        vid = r["video_id"]
        if vid not in best_by_vid or rank.get(r["lang"], 0) > rank.get(best_by_vid[vid]["lang"], 0):
            best_by_vid[vid] = dict(r)

    records = list(best_by_vid.values())
    if not records:
        print("[analyze] No Bengali transcripts found in DB.", file=sys.stderr)
        sys.exit(1)

    computed: list[dict] = []
    global_terms: dict[str, Counter[str]] = defaultdict(Counter)
    entity_cooccur: dict[str, Counter[str]] = defaultdict(Counter)
    by_quarter: dict[str, list[dict]] = defaultdict(list)

    for rec in records:
        wc = max(rec["word_count"], 1)
        scale = 1000.0 / wc
        text_for_match = f"{rec['title']} {rec['full_text']}"
        lex_totals, lex_terms = lex_matcher.count(text_for_match)
        ent_totals, _ = ent_matcher.count(text_for_match)

        for cat, term_dict in lex_terms.items():
            for t, c in term_dict.items():
                global_terms[cat][t] += c

        present_ents = [e for e, c in ent_totals.items() if c >= 2]
        for i, e1 in enumerate(present_ents):
            for e2 in present_ents[i + 1 :]:
                entity_cooccur[e1][e2] += 1
                entity_cooccur[e2][e1] += 1

        og = lex_totals.get("outgroup_delegitimization", 0)
        mob = lex_totals.get("mobilization_urgency", 0)
        con = lex_totals.get("conspiratorial_insider", 0)
        cit = lex_totals.get("epistemic_citation", 0)
        pred = lex_totals.get("prediction_markers", 0)

        og_r = round(og * scale, 3)
        mob_r = round(mob * scale, 3)
        con_r = round(con * scale, 3)
        cit_r = round(cit * scale, 3)
        pred_r = round(pred * scale, 3)
        claim_to_cit = round((og + mob + con + pred) / max(cit, 1), 3)
        wpm = round(wc / (rec["duration_s"] / 60.0), 1) if rec["duration_s"] and rec["duration_s"] > 0 else None

        item = {
            **rec,
            "words_per_min": wpm,
            "outgroup_hits": og,
            "mobilization_hits": mob,
            "conspiratorial_hits": con,
            "citation_hits": cit,
            "prediction_hits": pred,
            "outgroup_rate": og_r,
            "mobilization_rate": mob_r,
            "conspiratorial_rate": con_r,
            "citation_rate": cit_r,
            "prediction_rate": pred_r,
            "claim_to_citation_ratio": claim_to_cit,
            "entity_counts": ent_totals,
            "term_counts": lex_terms,
        }
        computed.append(item)
        ud = rec["upload_date"] or ""
        if len(ud) == 8:
            q = f"{ud[:4]}-Q{(int(ud[4:6]) - 1) // 3 + 1}"
            by_quarter[q].append(item)

    # Compute composite anomaly z-score across framing/mobilization/conspiracy/claim-citation asymmetry
    def stats(key: str) -> tuple[float, float]:
        vals = [x[key] for x in computed]
        m = statistics.mean(vals)
        sd = statistics.stdev(vals) if len(vals) > 1 else 0.0
        return m, sd

    m_og, s_og = stats("outgroup_rate")
    m_mob, s_mob = stats("mobilization_rate")
    m_con, s_con = stats("conspiratorial_rate")
    m_ratio, s_ratio = stats("claim_to_citation_ratio")

    for x in computed:
        z = (
            0.35 * zscore(x["outgroup_rate"], m_og, s_og)
            + 0.35 * zscore(x["mobilization_rate"], m_mob, s_mob)
            + 0.20 * zscore(x["conspiratorial_rate"], m_con, s_con)
            + 0.10 * zscore(x["claim_to_citation_ratio"], m_ratio, s_ratio)
        )
        x["anomaly_z"] = round(z, 3)

    with conn:
        for x in computed:
            conn.execute(
                """
                INSERT INTO video_metrics (
                    video_id, lang, source, word_count, words_per_min,
                    outgroup_hits, mobilization_hits, conspiratorial_hits, citation_hits, prediction_hits,
                    outgroup_rate, mobilization_rate, conspiratorial_rate, citation_rate, prediction_rate,
                    claim_to_citation_ratio, entity_counts_json, term_counts_json, anomaly_z
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(video_id) DO UPDATE SET
                    word_count=excluded.word_count, words_per_min=excluded.words_per_min,
                    outgroup_hits=excluded.outgroup_hits, mobilization_hits=excluded.mobilization_hits,
                    conspiratorial_hits=excluded.conspiratorial_hits, citation_hits=excluded.citation_hits,
                    prediction_hits=excluded.prediction_hits, outgroup_rate=excluded.outgroup_rate,
                    mobilization_rate=excluded.mobilization_rate, conspiratorial_rate=excluded.conspiratorial_rate,
                    citation_rate=excluded.citation_rate, prediction_rate=excluded.prediction_rate,
                    claim_to_citation_ratio=excluded.claim_to_citation_ratio,
                    entity_counts_json=excluded.entity_counts_json,
                    term_counts_json=excluded.term_counts_json, anomaly_z=excluded.anomaly_z
                """,
                (
                    x["video_id"], x["lang"], x["source"], x["word_count"], x["words_per_min"],
                    x["outgroup_hits"], x["mobilization_hits"], x["conspiratorial_hits"],
                    x["citation_hits"], x["prediction_hits"], x["outgroup_rate"],
                    x["mobilization_rate"], x["conspiratorial_rate"], x["citation_rate"],
                    x["prediction_rate"], x["claim_to_citation_ratio"],
                    json.dumps(x["entity_counts"], ensure_ascii=False),
                    json.dumps(x["term_counts"], ensure_ascii=False),
                    x["anomaly_z"],
                ),
            )

    # Full catalog summary from videos table
    cat_stats = conn.execute(
        """
        SELECT COUNT(*) AS n_catalog,
               SUM(COALESCE(view_count, 0)) AS total_views,
               SUM(CASE WHEN duration_s <= 300 THEN 1 ELSE 0 END) AS short_videos,
               AVG(view_count) AS avg_views
        FROM videos
        """
    ).fetchone()

    # Engagement correlation: views vs rhetorical rates (Pearson r)
    def pearson(xs: list[float], ys: list[float]) -> float | None:
        if len(xs) < 5:
            return None
        mx, my = statistics.mean(xs), statistics.mean(ys)
        num = sum((a - mx) * (b - my) for a, b in zip(xs, ys))
        dx = math.sqrt(sum((a - mx) ** 2 for a in xs))
        dy = math.sqrt(sum((b - my) ** 2 for b in ys))
        return round(num / (dx * dy), 3) if dx > 0 and dy > 0 else None

    with_views = [x for x in computed if x["view_count"] and x["view_count"] > 0]
    log_views = [math.log10(x["view_count"]) for x in with_views]
    short_vs_long = {
        "short_le_5m": [x for x in computed if x["duration_s"] and x["duration_s"] <= 300],
        "standard_gt_5m": [x for x in computed if x["duration_s"] and x["duration_s"] > 300],
    }

    def bucket_summary(items: list[dict]) -> dict:
        if not items:
            return {"count": 0}
        return {
            "count": len(items),
            "median_views": int(statistics.median([x["view_count"] for x in items if x["view_count"]])) if any(x["view_count"] for x in items) else 0,
            "mean_outgroup_rate": round(statistics.mean(x["outgroup_rate"] for x in items), 2),
            "mean_mobilization_rate": round(statistics.mean(x["mobilization_rate"] for x in items), 2),
            "mean_conspiratorial_rate": round(statistics.mean(x["conspiratorial_rate"] for x in items), 2),
            "mean_citation_rate": round(statistics.mean(x["citation_rate"] for x in items), 2),
            "mean_prediction_rate": round(statistics.mean(x["prediction_rate"] for x in items), 2),
        }

    # Quarterly trend
    quarterly_summary = {}
    for q in sorted(by_quarter.keys()):
        items = by_quarter[q]
        ent_avg = {}
        for ent in cfg["tracked_entities"]:
            ent_avg[ent] = round(statistics.mean(x["entity_counts"].get(ent, 0) * 1000.0 / max(x["word_count"], 1) for x in items), 2)
        quarterly_summary[q] = {
            **bucket_summary(items),
            "entity_rate_per_1k": ent_avg,
        }

    summary = {
        "case": args.case,
        "speaker": cfg["speaker"],
        "catalog": dict(cat_stats),
        "transcribed_count": len(computed),
        "total_words_analyzed": sum(x["word_count"] for x in computed),
        "date_range": {
            "min": min((x["upload_date"] for x in computed if x["upload_date"]), default=None),
            "max": max((x["upload_date"] for x in computed if x["upload_date"]), default=None),
        },
        "overall_rates_per_1k_words": {
            "outgroup_delegitimization": {"mean": round(m_og, 2), "median": round(statistics.median(x["outgroup_rate"] for x in computed), 2), "max": round(max(x["outgroup_rate"] for x in computed), 2)},
            "mobilization_urgency": {"mean": round(m_mob, 2), "median": round(statistics.median(x["mobilization_rate"] for x in computed), 2), "max": round(max(x["mobilization_rate"] for x in computed), 2)},
            "conspiratorial_insider": {"mean": round(m_con, 2), "median": round(statistics.median(x["conspiratorial_rate"] for x in computed), 2), "max": round(max(x["conspiratorial_rate"] for x in computed), 2)},
            "epistemic_citation": {"mean": round(statistics.mean(x["citation_rate"] for x in computed), 2), "median": round(statistics.median(x["citation_rate"] for x in computed), 2)},
            "prediction_markers": {"mean": round(statistics.mean(x["prediction_rate"] for x in computed), 2), "median": round(statistics.median(x["prediction_rate"] for x in computed), 2)},
            "claim_to_citation_ratio": {"mean": round(m_ratio, 2), "median": round(statistics.median(x["claim_to_citation_ratio"] for x in computed), 2)},
        },
        "short_vs_standard": {k: bucket_summary(v) for k, v in short_vs_long.items()},
        "pearson_r_with_log10_views": {
            "outgroup_rate": pearson([x["outgroup_rate"] for x in with_views], log_views),
            "mobilization_rate": pearson([x["mobilization_rate"] for x in with_views], log_views),
            "conspiratorial_rate": pearson([x["conspiratorial_rate"] for x in with_views], log_views),
            "citation_rate": pearson([x["citation_rate"] for x in with_views], log_views),
            "prediction_rate": pearson([x["prediction_rate"] for x in with_views], log_views),
            "duration_s": pearson([float(x["duration_s"] or 0) for x in with_views], log_views),
        },
        "top_terms_by_category": {cat: ctr.most_common(20) for cat, ctr in global_terms.items()},
        "entity_cooccurrence_videos": {k: dict(v.most_common()) for k, v in entity_cooccur.items()},
        "quarterly_evolution": quarterly_summary,
        "top_anomaly_videos": [
            {
                "video_id": x["video_id"],
                "upload_date": x["upload_date"],
                "title": x["title"],
                "duration_s": x["duration_s"],
                "view_count": x["view_count"],
                "word_count": x["word_count"],
                "outgroup_rate": x["outgroup_rate"],
                "mobilization_rate": x["mobilization_rate"],
                "conspiratorial_rate": x["conspiratorial_rate"],
                "citation_rate": x["citation_rate"],
                "prediction_rate": x["prediction_rate"],
                "claim_to_citation_ratio": x["claim_to_citation_ratio"],
                "anomaly_z": x["anomaly_z"],
            }
            for x in sorted(computed, key=lambda r: r["anomaly_z"], reverse=True)[:25]
        ],
    }

    rep_dir = case_dir(args.case) / "reports"
    rep_dir.mkdir(parents=True, exist_ok=True)
    out_path = rep_dir / "corpus_metrics.json"
    out_path.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    conn.close()
    print(f"[analyze] Analyzed {len(computed)} transcripts ({summary['total_words_analyzed']:,} words) -> {out_path}")


if __name__ == "__main__":
    main()
