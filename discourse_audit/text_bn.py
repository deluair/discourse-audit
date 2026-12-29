"""Bengali-safe Unicode normalization, tokenization, and lexicon matching.

Handles Bengali nukta composition exclusions (য়, ড়, ঢ়) which Unicode NFC
decomposes into base + nukta, preventing false mismatches across transcripts
and dictionaries.
"""

from __future__ import annotations

import re
import unicodedata
from collections import Counter

# Canonical precomposed nukta replacements (post-NFC)
_NUKTA_RECOMPOSE = str.maketrans({})
_NUKTA_PAIRS = (
    ("\u09af\u09bc", "\u09df"),  # য + ় -> য়
    ("\u09a1\u09bc", "\u09dc"),  # ড + ় -> ড়
    ("\u09a2\u09bc", "\u09dd"),  # ঢ + ় -> ঢ়
)

# Token pattern: Bengali block (letters, vowel signs, virama, nukta) or ASCII words
_TOKEN_RE = re.compile(r"[\u0980-\u09FF]+(?:[-'][\u0980-\u09FF]+)*|[A-Za-z0-9]+(?:[-'][A-Za-z0-9]+)*")
_WS_RE = re.compile(r"\s+")


def normalize_bn(text: str) -> str:
    """Normalize Bengali & Latin text consistently for matching.

    Preserves Bengali nukta characters in precomposed form (য়/ড়/ঢ়),
    removes zero-width joiners/non-joiners used inconsistently in ASR,
    lowercases ASCII, and collapses whitespace.
    """
    if not text:
        return ""
    s = unicodedata.normalize("NFC", text)
    s = s.replace("\u200c", "").replace("\u200d", "").replace("\ufeff", "")
    for decomp, comp in _NUKTA_PAIRS:
        s = s.replace(decomp, comp)
    s = s.lower()
    return _WS_RE.sub(" ", s).strip()


def tokenize(text: str) -> list[str]:
    """Extract normalized Bengali and Latin word tokens."""
    return _TOKEN_RE.findall(normalize_bn(text))


def word_count(text: str) -> int:
    return len(tokenize(text))


def is_bengali_text(text: str, min_ratio: float = 0.25) -> bool:
    """Detect whether a transcript is predominantly Bengali script regardless of YouTube lang tag."""
    if not text:
        return False
    bn_chars = sum(1 for ch in text if "\u0980" <= ch <= "\u09ff")
    alpha_chars = sum(1 for ch in text if ch.isalpha())
    return alpha_chars > 0 and (bn_chars / alpha_chars) >= min_ratio


def _compile_term_pattern(term: str) -> re.Pattern[str]:
    """Compile a boundary-aware regex for a Bengali or Latin term.

    For single-word Bengali terms >= 3 chars, allows standard Bengali case/plural
    inflectional suffixes (e.g., -কে, -এর, -রা, -দের, -তে, -টা, -টি, -গুলো, -র)
    while requiring a strict left word boundary so short roots never match
    mid-word. Multi-word phrases match on token boundaries.
    """
    norm = normalize_bn(term)
    escaped = re.escape(norm)
    is_latin = all(ord(c) < 128 for c in norm)
    if is_latin:
        return re.compile(rf"(?<![a-z0-9]){escaped}(?![a-z0-9])")
    # Bengali boundary: not preceded by a Bengali letter/mark
    left = r"(?<![\u0980-\u09FF])"
    if " " in norm or len(norm) <= 2:
        right = r"(?![\u0980-\u09FF])"
    else:
        # Allow common Bengali nominal suffixes (up to 4 chars) without matching unrelated compounds
        right = r"(?:(?:ের|এর|কে|রা|দের|তে|টা|টি|গুলো|গুলি|র|ও|ই|য়|য়ে|তেও|কেও|সহ|বাদ|বাদী|দেরকে))?(?![\u0980-\u09FF])"
    return re.compile(f"{left}{escaped}{right}")


class LexiconMatcher:
    """Compiled multi-category lexicon matcher for Bengali + English discourse."""

    def __init__(self, categories: dict[str, list[str]]) -> None:
        self.compiled: dict[str, list[tuple[str, re.Pattern[str]]]] = {}
        for cat, terms in categories.items():
            seen: set[str] = set()
            items: list[tuple[str, re.Pattern[str]]] = []
            for t in terms:
                nt = normalize_bn(t)
                if not nt or nt in seen:
                    continue
                seen.add(nt)
                items.append((nt, _compile_term_pattern(nt)))
            self.compiled[cat] = items

    def count(self, text: str) -> tuple[dict[str, int], dict[str, dict[str, int]]]:
        """Return (category_totals, category -> term -> count)."""
        norm = normalize_bn(text)
        totals: dict[str, int] = {}
        by_term: dict[str, dict[str, int]] = {}
        for cat, patterns in self.compiled.items():
            c: Counter[str] = Counter()
            for term, pat in patterns:
                hits = len(pat.findall(norm))
                if hits:
                    c[term] = hits
            totals[cat] = sum(c.values())
            by_term[cat] = dict(c.most_common())
        return totals, by_term
