#!/usr/bin/env python3
"""
compress.py — deterministic, rule-based text compression engine for TERSE.

Implements every mode and every level as executable rules. Pure stdlib, no
dependencies, no network. This is the reference implementation of the rules
that `SKILL.md` describes.

Design invariants (tested in tests/test_compress.py):
  1. Preservation is absolute. Code fences, inline code, URLs, and file paths
     are extracted, replaced with placeholders, compressed, then restored.
  2. Every function is pure and deterministic given the same input.
  3. Level controls which pattern stages run. Higher level = more stages.
  4. Modes are composed from a shared pattern library; differences are
     mode-specific post-processing.

Public API:
    compress(text: str, mode: str, level: int) -> CompressionResult

Where `CompressionResult` has `.output`, `.preserved` (list of preserved
segments), and `.stages_applied` (which transformation stages ran).

Security:
    - No eval/exec on input text.
    - Regex patterns are hardcoded constants; user text is only treated as
      data. No regex-from-user-input.
    - Placeholder tokens use a long unguessable marker to prevent collision
      with user text. If collision occurs, we escalate markers until clean.
    - Bounded operations: no unbounded loops over input text.
"""
from __future__ import annotations

import re
import secrets
from dataclasses import dataclass, field
from typing import Callable


VALID_MODES = (
    "spartan", "caveman", "telegraph", "tweet", "headline",
    "bullet", "schema", "zen", "engineer", "dense",
)

VALID_LEVELS = (1, 2, 3, 4, 5)


# ---------- Preservation ----------

# Deterministic marker: constant prefix/suffix with index in between. The
# prefix and suffix use non-whitespace, non-line-break control characters
# (NUL + SOH / STX + NUL) that are vanishingly rare in natural text. We
# deliberately avoid \x1c-\x1f because Python's str.splitlines() treats
# them as line separators, which would split markers during whitespace
# normalization.
_MARKER_PREFIX = "\x00\x01__TERSE_PRESERVE_"
_MARKER_SUFFIX = "__\x02\x00"
_MARKER_PREFIX_FALLBACK = "\x00\x01\x02__TERSE_PRESERVE_"
_MARKER_SUFFIX_FALLBACK = "__\x01\x02\x00"


@dataclass
class CompressionResult:
    output: str
    preserved: list[str] = field(default_factory=list)
    stages_applied: list[str] = field(default_factory=list)


def _make_marker(index: int, prefix: str, suffix: str) -> str:
    return f"{prefix}{index}{suffix}"


def _choose_markers(text: str) -> tuple[str, str]:
    """Pick markers that don't collide with any substring of text."""
    if _MARKER_PREFIX not in text and _MARKER_SUFFIX not in text:
        return _MARKER_PREFIX, _MARKER_SUFFIX
    if _MARKER_PREFIX_FALLBACK not in text and _MARKER_SUFFIX_FALLBACK not in text:
        return _MARKER_PREFIX_FALLBACK, _MARKER_SUFFIX_FALLBACK
    # Extremely unlikely — fall back to secrets-based token. Compression will
    # still work, just non-deterministic on this single adversarial input.
    token = secrets.token_hex(8)
    return f"\x00\x1e__TERSE_{token}_", f"_{token}__\x1e\x00"


def _extract_preserved(text: str) -> tuple[str, list[str], str, str]:
    """
    Replace preserved segments (code blocks, inline code, URLs, file paths)
    with deterministic placeholder markers. Returns (text_with_markers,
    segments_list, prefix, suffix).
    """
    prefix, suffix = _choose_markers(text)
    preserved: list[str] = []
    out = text

    def _repl(m: re.Match) -> str:
        preserved.append(m.group(0))
        return _make_marker(len(preserved) - 1, prefix, suffix)

    # 1. Triple-backtick code fences (greedy across newlines)
    out = re.sub(r"```[^\n]*\n.*?```", _repl, out, flags=re.DOTALL)

    # 2. Inline code (single backticks, no newlines)
    out = re.sub(r"`[^`\n]+`", _repl, out)

    # 3. URLs (http/https)
    out = re.sub(r"https?://[^\s)>\]]+", _repl, out)

    # 4. Absolute unix paths and windows paths
    out = re.sub(r"(?<![A-Za-z0-9_])(/[A-Za-z0-9_./\-]+\.[A-Za-z0-9]+)", _repl, out)
    out = re.sub(r"(?<![A-Za-z0-9_])([A-Z]:\\[A-Za-z0-9_.\\\-]+)", _repl, out)

    return out, preserved, prefix, suffix


def _restore_preserved(text: str, preserved: list[str], prefix: str, suffix: str) -> str:
    """Restore preserved segments back into the text."""
    for i, segment in enumerate(preserved):
        marker = _make_marker(i, prefix, suffix)
        text = text.replace(marker, segment)
    return text


# ---------- Pattern stages ----------

# Stage 1: strip social envelope (opening pleasantries and closing sign-offs)
_OPENING_PLEASANTRIES = [
    r"^\s*Great question[!.]?\s*",
    r"^\s*Sure[,!.]\s*(happy to help[!.]?)?\s*",
    r"^\s*Sure thing[!.]\s*",
    r"^\s*Happy to help[!.]?\s*",
    r"^\s*I'?d be happy to (help|take a look|assist)[.!]?\s*",
    r"^\s*I'?d be glad to[^.]+[.!]\s*",
    r"^\s*That'?s (a |an )?(great|interesting|good) (question|problem)[!.]?\s*",
    r"^\s*Thanks for (sharing|asking)[^.]*[.!]\s*",
    r"^\s*Ah[,!]?\s*",
    r"^\s*Honestly[,!]?\s*",
    r"^\s*Let me (explain|take a look|help|sketch)[^.]*[.!]\s*",
]

_CLOSING_SIGNOFFS = [
    r"\s*Hope (this|that) helps[!.]?\s*$",
    r"\s*Let me know if you have (more|any) questions[!.]?\s*$",
    r"\s*Happy (coding|debugging|hacking)[!.]?\s*$",
    r"\s*Feel free to (ask|reach out)[^.]*[.!]\s*$",
    r"\s*Happy to (dig|sketch|walk|narrow)[^.]*[.!]\s*$",
    r"\s*I can (point to|sketch out|dig into|walk through)[^.]*if[^.]*[.!]\s*$",
    r"\s*Let me know .*if [^.]*[.!]\s*$",
]

# Stage 2: hedge and pleasantry removal inside body
_HEDGES = [
    (r"\bI think\b[,]?\s*", ""),
    (r"\bI believe\b[,]?\s*", ""),
    (r"\bI'?d say\b[,]?\s*", ""),
    (r"\bit seems (like|that)\b[,]?\s*", ""),
    (r"\bit appears (that|to be)\b[,]?\s*", ""),
    (r"\byou might want to\b\s*", ""),
    (r"\byou could consider\b\s*", ""),
    (r"\byou may wish to\b\s*", ""),
    (r"\bI'?d recommend\b\s*", ""),
    (r"\bI would recommend\b\s*", ""),
    (r"\bI'?d suggest\b\s*", ""),
    (r"\bmy recommendation is (that|to)\b\s*", ""),
]

_META_COMMENTARY = [
    (r"\bas (mentioned|discussed) (earlier|above|previously)\b[,]?\s*", ""),
    (r"\bjust to (summarize|reiterate|note)\b[,]?\s*", ""),
    (r"\bit'?s worth (noting|mentioning) that\b[,]?\s*", ""),
    (r"\bwhat this means is\b[,]?\s*", ""),
    (r"\bin other words\b[,]?\s*", ""),
    (r"\bto put it another way\b[,]?\s*", ""),
]

# Stage 3: filler word removal and phrase tightening
_FILLER = [
    (r"\bbasically\b[,]?\s*", ""),
    (r"\bessentially\b[,]?\s*", ""),
    (r"\bactually\b[,]?\s*", ""),
    (r"\bliterally\b[,]?\s*", ""),
    (r"(?<=\w)\s+just\s+(?=\w)", " "),  # "you just need" -> "you need"
    (r"\breally\s+(\w+ly)\b", r"\1"),  # "really quickly" -> "quickly"
    (r"\bin order to\b", "to"),
    (r"\bthe reason (for this |why this happens )?is (that|because)\b", "because"),
    (r"\bdue to the fact that\b", "because"),
    (r"\bat this (point|moment) in time\b", "now"),
    (r"\bhaving said (all )?that\b[,]?\s*", ""),
    (r"\bthat (being|having been) said\b[,]?\s*", ""),
    (r"\bwith that (being |having been )?said\b[,]?\s*", ""),
]

# Stage 4: article and soft-verb removal
_ARTICLES = [
    # Drop "the" before common technical nouns where safe
    (r"\bthe (issue|problem|bug|cause|fix|reason|result|point|idea)\b", r"\1"),
    (r"\bthe (function|component|middleware|handler|service|system)\b", r"\1"),
    (r"\ba (new|bad|good|common) ", r"\1 "),
    (r"\ban? (object|array|string|number|error|exception|issue)\b", r"\1"),
]

_SOFT_VERBS = [
    (r"\bis (being |currently )?(caused|triggered|produced|created|generated|thrown) by\b", "from"),
    (r"\bis (most |very |quite )?likely\b", ""),
    (r"\bis (usually|typically|often|generally)\b", ""),
    (r"\b(that )?has been\b", ""),
]

# Stage 5: bare-level aggressive symbol replacement
_SYMBOLS = [
    (r"\b(which|that) (results in|causes|leads to|produces|triggers)\b", " ->"),
    (r"\b(approximately|around|roughly) (\d)", r"~\2"),
    (r"\b(greater|more) than (\d)", r">\2"),
    (r"\b(less|fewer) than (\d)", r"<\2"),
]


def _apply_patterns(text: str, patterns: list, tag: str) -> tuple[str, bool]:
    """Apply a list of (regex, replacement) patterns. Returns (text, any_changed)."""
    changed = False
    for pattern, repl in patterns:
        new_text, n = re.subn(pattern, repl, text, flags=re.IGNORECASE | re.MULTILINE)
        if n > 0:
            changed = True
        text = new_text
    return text, changed


def _strip_envelope(text: str) -> tuple[str, bool]:
    """Strip opening pleasantries and closing sign-offs."""
    changed = False
    for pattern in _OPENING_PLEASANTRIES:
        new_text, n = re.subn(pattern, "", text, count=1, flags=re.IGNORECASE)
        if n > 0:
            changed = True
            text = new_text
    for pattern in _CLOSING_SIGNOFFS:
        new_text, n = re.subn(pattern, "", text, count=1, flags=re.IGNORECASE)
        if n > 0:
            changed = True
            text = new_text
    return text, changed


def _normalize_whitespace(text: str) -> str:
    """Collapse repeated spaces, normalize trailing/leading whitespace per line."""
    # Trim trailing whitespace per line
    text = "\n".join(line.rstrip() for line in text.splitlines())
    # Collapse runs of spaces (not newlines)
    text = re.sub(r"[ \t]{2,}", " ", text)
    # Collapse more than 2 consecutive newlines
    text = re.sub(r"\n{3,}", "\n\n", text)
    # Strip leading/trailing blank lines
    return text.strip()


# ---------- Mode-specific transformations ----------

def _mode_caveman(text: str) -> str:
    """Extra caveman-style substitutions beyond the standard stages."""
    # "X is caused by Y" -> "X = Y"
    text = re.sub(r"\b(\w+(?:\s+\w+){0,3}) is caused by ", r"\1 <- ", text, flags=re.IGNORECASE)
    # Drop "you" in instructions: "you need to X" -> "X"
    text = re.sub(r"^\s*you need to\s+", "", text, flags=re.MULTILINE | re.IGNORECASE)
    text = re.sub(r"^\s*you should\s+", "", text, flags=re.MULTILINE | re.IGNORECASE)
    text = re.sub(r"^\s*you can\s+", "", text, flags=re.MULTILINE | re.IGNORECASE)
    return text


def _mode_telegraph(text: str) -> str:
    """Break compound sentences into short ones."""
    # Replace ", and " / ", but " / "; " with sentence breaks
    text = re.sub(r",\s+and\s+", ". ", text)
    text = re.sub(r",\s+but\s+", ". ", text)
    text = re.sub(r";\s+", ". ", text)
    # Drop explicit transitions
    text = re.sub(r"\b(however|moreover|furthermore|additionally|meanwhile)\b[,]?\s*", "",
                  text, flags=re.IGNORECASE)
    return text


def _mode_zen(text: str) -> str:
    """Put each sentence on its own line with blank lines between."""
    # Split on sentence-ending punctuation followed by whitespace
    sentences = re.split(r"(?<=[.!?])\s+", text)
    sentences = [s.strip() for s in sentences if s.strip()]
    return "\n\n".join(sentences)


def _mode_bullet(text: str) -> str:
    """Turn sentences into bullet points."""
    sentences = re.split(r"(?<=[.!?])\s+", text)
    sentences = [s.strip().rstrip(".") for s in sentences if s.strip()]
    return "\n".join(f"- {s}" for s in sentences)


def _mode_headline(text: str) -> str:
    """Take the first sentence and bold it as the headline."""
    sentences = re.split(r"(?<=[.!?])\s+", text, maxsplit=1)
    if not sentences:
        return text
    headline = sentences[0].rstrip(".").strip()
    rest = sentences[1] if len(sentences) > 1 else ""
    if rest:
        return f"**{headline}.**\n\n{rest}"
    return f"**{headline}.**"


def _mode_engineer(text: str) -> str:
    """Lead with the answer — find the imperative sentence and float it to front."""
    sentences = [s for s in re.split(r"(?<=[.!?])\s+", text) if s.strip()]
    if not sentences:
        return text

    # Find the sentence that looks most like an imperative / answer
    # (starts with a verb, or contains "use/wrap/add/fix/change")
    imperative_markers = re.compile(
        r"^\s*(use|wrap|add|fix|change|set|run|call|drop|remove|import|install|"
        r"configure|enable|disable|check|try|make|ensure)\b",
        re.IGNORECASE,
    )
    for i, s in enumerate(sentences):
        if imperative_markers.match(s.strip()):
            if i == 0:
                return text
            # Float this sentence to the front
            reordered = [sentences[i]] + sentences[:i] + sentences[i + 1 :]
            return " ".join(reordered)
    return text


def _mode_tweet(text: str) -> str:
    """Break text into 280-char paragraphs."""
    words = text.split()
    paragraphs: list[str] = []
    current = ""
    for word in words:
        if len(current) + len(word) + 1 > 280:
            paragraphs.append(current.strip())
            current = word
        else:
            current = f"{current} {word}" if current else word
    if current:
        paragraphs.append(current.strip())
    if len(paragraphs) > 1:
        total = len(paragraphs)
        return "\n\n".join(f"{p} ({i+1}/{total})" for i, p in enumerate(paragraphs))
    return paragraphs[0] if paragraphs else text


def _mode_dense(text: str) -> str:
    """Merge short sentences with semicolons where natural."""
    # Collapse "X. Y." -> "X; Y." for short pairs (both under ~12 words)
    sentences = re.split(r"(?<=[.!?])\s+", text)
    out: list[str] = []
    i = 0
    while i < len(sentences):
        s = sentences[i].strip()
        if not s:
            i += 1
            continue
        # If current sentence is short and next is short and they're related
        if (i + 1 < len(sentences) and
                len(s.split()) <= 12 and
                len(sentences[i + 1].split()) <= 12 and
                s.endswith(".") and
                not s.endswith(":")):
            next_s = sentences[i + 1].strip()
            merged = s.rstrip(".") + "; " + next_s[0].lower() + next_s[1:]
            out.append(merged)
            i += 2
        else:
            out.append(s)
            i += 1
    return " ".join(out)


def _yaml_escape(s: str) -> str:
    """Minimal YAML-safe string: escape only what must be escaped, preserving
    the marker characters. Simple quoted scalar with internal quotes escaped."""
    # Strip leading/trailing whitespace, then escape single quotes by doubling them
    s = s.strip().replace("'", "''")
    return f"'{s}'"


def _mode_schema(text: str) -> str:
    """Wrap the output in a simple YAML-shaped summary block."""
    # Naive but deterministic: put the first sentence as "summary" and rest as "detail"
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", text) if s.strip()]
    if not sentences:
        return text
    summary = sentences[0].rstrip(".")
    detail = " ".join(sentences[1:]).strip()
    lines = ["```yaml", f"summary: {summary}"]
    if detail:
        lines.append(f"detail: {_yaml_escape(detail)}")
    lines.append("```")
    return "\n".join(lines)


_MODE_POST: dict[str, Callable[[str], str]] = {
    "caveman": _mode_caveman,
    "telegraph": _mode_telegraph,
    "zen": _mode_zen,
    "bullet": _mode_bullet,
    "headline": _mode_headline,
    "engineer": _mode_engineer,
    "tweet": _mode_tweet,
    "dense": _mode_dense,
    "schema": _mode_schema,
    "spartan": lambda t: t,  # no extra post-processing
}


# ---------- Public API ----------

def compress(text: str, mode: str = "spartan", level: int = 2) -> CompressionResult:
    """
    Compress `text` using the given `mode` and `level`.

    Raises ValueError for invalid mode or level.
    Never modifies preserved content (code, URLs, file paths, inline code).
    """
    if not isinstance(text, str):
        raise TypeError(f"text must be str, got {type(text).__name__}")
    if mode not in VALID_MODES:
        raise ValueError(f"mode must be one of {VALID_MODES}, got {mode!r}")
    if level not in VALID_LEVELS:
        raise ValueError(f"level must be one of {VALID_LEVELS}, got {level!r}")

    # Bound input size to prevent DoS on pathological inputs
    if len(text) > 500_000:
        raise ValueError("text exceeds 500,000 character limit")

    stages: list[str] = []

    # Extract preserved segments before any compression
    working, preserved, prefix, suffix = _extract_preserved(text)

    # Level 1+: strip envelope
    if level >= 1:
        new_working, changed = _strip_envelope(working)
        working = new_working
        if changed:
            stages.append("strip_envelope")

    # Level 2+: hedges and meta-commentary
    if level >= 2:
        new_working, c1 = _apply_patterns(working, _HEDGES, "hedges")
        new_working, c2 = _apply_patterns(new_working, _META_COMMENTARY, "meta")
        working = new_working
        if c1:
            stages.append("hedges")
        if c2:
            stages.append("meta_commentary")

    # Level 3+: filler removal
    if level >= 3:
        new_working, changed = _apply_patterns(working, _FILLER, "filler")
        working = new_working
        if changed:
            stages.append("filler")

    # Level 4+: articles and soft verbs
    if level >= 4:
        new_working, c1 = _apply_patterns(working, _ARTICLES, "articles")
        new_working, c2 = _apply_patterns(new_working, _SOFT_VERBS, "soft_verbs")
        working = new_working
        if c1:
            stages.append("articles")
        if c2:
            stages.append("soft_verbs")

    # Level 5: symbol substitutions
    if level >= 5:
        new_working, changed = _apply_patterns(working, _SYMBOLS, "symbols")
        working = new_working
        if changed:
            stages.append("symbols")

    # Apply mode-specific post-processing
    post_fn = _MODE_POST[mode]
    working = post_fn(working)
    stages.append(f"mode:{mode}")

    # Normalize whitespace
    working = _normalize_whitespace(working)

    # Restore preserved segments
    output = _restore_preserved(working, preserved, prefix, suffix)

    return CompressionResult(
        output=output,
        preserved=preserved,
        stages_applied=stages,
    )


def preserved_elements(text: str) -> list[str]:
    """Return all elements that compress() would preserve from the given text."""
    _, preserved, _, _ = _extract_preserved(text)
    return preserved
