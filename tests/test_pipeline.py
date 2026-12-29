"""Unit tests for Bengali normalization, subtitle parsing, and lexicon matching."""

from __future__ import annotations

import json
from pathlib import Path

from discourse_audit.subs import parse_json3, parse_vtt
from discourse_audit.text_bn import LexiconMatcher, normalize_bn, word_count


def test_nukta_normalization_consistency() -> None:
    # Precomposed য় (\u09df) vs decomposed য+় (\u09af\u09bc)
    pre = "রাস্তায় ফয়সালা হবে"
    decomp = "রাস্তা\u09af\u09bc ফ\u09af\u09bcসালা হবে"
    assert normalize_bn(pre) == normalize_bn(decomp)


def test_lexicon_boundary_prevents_substring_false_positives() -> None:
    matcher = LexiconMatcher({"ent": ["র-এর", "দিল্লি"], "mob": ["রাস্তায়", "ফয়সালা"]})
    # Should NOT match random words containing র, SHOULD match inflected দিল্লির and decomposed রাস্তায়
    totals, terms = matcher.count("সরকারের বিরুদ্ধে দিল্লির চক্রান্ত রাস্তায\u09bc ফয়সালা হবে")
    assert totals["ent"] == 1
    assert terms["ent"]["দিল্লি"] == 1
    assert totals["mob"] == 2


def test_parse_json3_and_vtt(tmp_path: Path) -> None:
    j3 = tmp_path / "sample.json3"
    j3.write_text(
        json.dumps(
            {
                "events": [
                    {"tStartMs": 1000, "dDurationMs": 2000, "segs": [{"utf8": "আজই "}, {"utf8": "ফয়সালা"}]},
                    {"tStartMs": 3500, "dDurationMs": 2000, "segs": [{"utf8": "হবে"}]},
                ]
            }
        ),
        encoding="utf-8",
    )
    segs = parse_json3(j3)
    assert len(segs) == 1
    assert segs[0].start_s == 1.0
    assert word_count(segs[0].text) == 3

    vtt = tmp_path / "sample.vtt"
    vtt.write_text(
        "WEBVTT\n\n00:00:01.000 --> 00:00:03.000\nHello world\n\n00:00:03.000 --> 00:00:05.000\nHello world again\n",
        encoding="utf-8",
    )
    vsegs = parse_vtt(vtt)
    assert vsegs[0].text == "Hello world again"
