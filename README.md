# Discourse Audit

Empirical, reproducible pipeline for auditing public political video discourse: metadata cadence, timestamped transcript ingestion, rhetorical/mobilization mechanics, temporal stance contradictions, and primary-source claim verification.

> **Status:** Private local research repository. No public publication or redistribution without explicit verification and cooling-off review.

## Analytical Scope

This repository treats political commentary as an empirical media/communication phenomenon—measuring *how* mass-reach online commentators build narratives, frame group identities, issue predictions or factual claims, and shift positions over time.

Every finding in generated reports must satisfy four rules:
1. **Primary provenance:** Exact YouTube video ID, upload date, timestamp (`t=<seconds>`), and verbatim original-language quote alongside an English translation.
2. **Deterministic verification:** `scripts/06_verify_quotes.py` verifies that every cited quote, video ID, date, and metric matches the local SQLite corpus (`corpus.db`).
3. **Neutral descriptive framing:** Use established media-studies and international human-rights analytical taxonomies (UN Rabat Plan of Action six-part context test; Susan Benesch's Dangerous Speech framework; standard stance-consistency & claim-verification rubrics). Avoid psychiatric labels, personal invective, or unverified legal conclusions.
4. **Zero-cost local execution:** All ingestion and analysis run locally (`yt-dlp` captions, optional `ms5` local Whisper Bengali GPU ASR, Python/SQLite).

## Layout

- `discourse_audit/`: Core Python package (Bengali text normalization, YouTube VTT/JSON3 parsing, SQLite schema, analytical lexicons & statistical anomaly detectors).
- `scripts/01_fetch_catalog.py`: Fetches channel catalog metadata into `cases/<slug>/data/corpus.db`.
- `scripts/02_fetch_transcripts.py`: Downloads and parses timestamped `bn-orig` / `en` captions with rate-limiting and resume support.
- `scripts/03_asr_verify_ms5.py`: Optional local Bengali GPU ASR verification via `ms5` (`whisper-cli` + BengaliAI q8) for caption quality checks or captionless uploads.
- `scripts/04_analyze_corpus.py`: Computes quantitative discourse, engagement, cadence, framing-density, and structural anomaly metrics.
- `scripts/05_extract_anomalies.py`: Extracts candidate temporal contradictions, failed/unfalsifiable predictions, identity-mobilization spikes, and rhetorical templates with timestamped evidence.
- `scripts/06_verify_quotes.py`: Verifies all citations, timestamps, and quantitative tables in reports against `corpus.db`.
- `cases/<slug>/`: Speaker-specific configuration, local SQLite corpus, and verified reports.

## Quickstart

```bash
uv sync
uv run python scripts/01_fetch_catalog.py --case pinaki-bhattacharya
uv run python scripts/02_fetch_transcripts.py --case pinaki-bhattacharya --limit 100
uv run python scripts/04_analyze_corpus.py --case pinaki-bhattacharya
uv run python scripts/05_extract_anomalies.py --case pinaki-bhattacharya
uv run python scripts/06_verify_quotes.py --case pinaki-bhattacharya
```
