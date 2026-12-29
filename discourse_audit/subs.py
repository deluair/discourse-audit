"""YouTube subtitle parsers (json3 preferred, VTT fallback)."""

from __future__ import annotations

import html
import json
import re
from dataclasses import dataclass
from pathlib import Path


@dataclass
class Segment:
    start_s: float
    end_s: float
    text: str


_TAG_RE = re.compile(r"<[^>]+>")
_WS_RE = re.compile(r"\s+")
_TS_RE = re.compile(
    r"(?:(\d{2}):)?(\d{2}):(\d{2})\.(\d{3})\s+-->\s+(?:(\d{2}):)?(\d{2}):(\d{2})\.(\d{3})"
)


def _clean_text(s: str) -> str:
    s = html.unescape(s)
    s = _TAG_RE.sub("", s)
    return _WS_RE.sub(" ", s).strip()


def parse_json3(path: Path) -> list[Segment]:
    """Parse YouTube json3 timedtext file into clean, non-duplicated segments."""
    raw = json.loads(path.read_text(encoding="utf-8"))
    segments: list[Segment] = []
    for ev in raw.get("events", []):
        segs = ev.get("segs")
        if not segs:
            continue
        text = "".join(s.get("utf8", "") for s in segs)
        text = _clean_text(text)
        if not text:
            continue
        start_ms = ev.get("tStartMs", 0)
        dur_ms = ev.get("dDurationMs", 0)
        start_s = round(start_ms / 1000.0, 2)
        end_s = round((start_ms + dur_ms) / 1000.0, 2)
        # Merge or skip exact consecutive duplicates
        if segments and segments[-1].text == text and abs(segments[-1].start_s - start_s) < 1.5:
            continue
        segments.append(Segment(start_s=start_s, end_s=max(end_s, start_s), text=text))
    return _coalesce_segments(segments)


def _to_sec(h: str | None, m: str, s: str, ms: str) -> float:
    return (int(h or 0) * 3600) + int(m) * 60 + int(s) + int(ms) / 1000.0


def parse_vtt(path: Path) -> list[Segment]:
    """Parse WebVTT with rolling-caption overlap deduplication."""
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    raw_segs: list[Segment] = []
    i = 0
    while i < len(lines):
        m = _TS_RE.search(lines[i])
        if not m:
            i += 1
            continue
        start_s = round(_to_sec(m.group(1), m.group(2), m.group(3), m.group(4)), 2)
        end_s = round(_to_sec(m.group(5), m.group(6), m.group(7), m.group(8)), 2)
        i += 1
        buf: list[str] = []
        while i < len(lines) and lines[i].strip():
            buf.append(lines[i].strip())
            i += 1
        cleaned = _clean_text(" ".join(buf))
        if cleaned:
            raw_segs.append(Segment(start_s=start_s, end_s=end_s, text=cleaned))

    # Deduplicate rolling two-line VTT captions
    deduped: list[Segment] = []
    prev_text = ""
    for seg in raw_segs:
        txt = seg.text
        if txt == prev_text:
            continue
        if prev_text and txt.startswith(prev_text):
            delta = txt[len(prev_text) :].strip()
            prev_text = txt
            if delta:
                deduped.append(Segment(seg.start_s, seg.end_s, delta))
            continue
        prev_text = txt
        deduped.append(seg)
    return _coalesce_segments(deduped)


def _coalesce_segments(segments: list[Segment], max_chunk_s: float = 18.0, max_chars: int = 360) -> list[Segment]:
    """Group micro-caption fragments into readable timestamped utterance windows."""
    if not segments:
        return []
    out: list[Segment] = []
    cur_start = segments[0].start_s
    cur_end = segments[0].end_s
    cur_parts = [segments[0].text]
    cur_len = len(segments[0].text)

    for seg in segments[1:]:
        if (seg.start_s - cur_start) >= max_chunk_s or (cur_len + 1 + len(seg.text)) > max_chars:
            out.append(Segment(cur_start, max(cur_end, cur_start), " ".join(cur_parts)))
            cur_start = seg.start_s
            cur_end = seg.end_s
            cur_parts = [seg.text]
            cur_len = len(seg.text)
        else:
            cur_parts.append(seg.text)
            cur_end = max(cur_end, seg.end_s)
            cur_len += 1 + len(seg.text)

    if cur_parts:
        out.append(Segment(cur_start, max(cur_end, cur_start), " ".join(cur_parts)))
    return out
