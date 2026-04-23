#!/usr/bin/env python3
"""
measure.py — character, word, and token-estimate measurement for TERSE.

Pure stdlib. Works offline. Token estimate uses the documented 4-chars-per-token
heuristic for English text under BPE tokenizers (cl100k_base and similar),
averaged with a words-to-tokens estimator.

Usage:
    python measure.py <file>
    python measure.py --string "some text to measure"
    python measure.py --tiktoken <file>   # also prints true tiktoken count if installed

The --tiktoken path requires `tiktoken` with network access to download the
BPE vocab on first run. Without it, the script falls back to estimates only.
"""
from __future__ import annotations
import argparse
import sys
from pathlib import Path


def measure(text: str) -> dict:
    """
    Return the four metrics for a string:
        chars, words, token_estimate (mean of char- and word-based), and
        the two underlying estimates for transparency.
    """
    chars = len(text)
    words = len(text.split())
    # 4 chars per token is OpenAI's published heuristic for English
    char_est = chars / 4.0
    # ~0.75 words per token for English (i.e., 1 word ≈ 1.33 tokens)
    word_est = words / 0.75 if words else 0.0
    mean_est = (char_est + word_est) / 2.0 if words else char_est
    return {
        "chars": chars,
        "words": words,
        "token_estimate": round(mean_est, 2),
        "char_estimate": round(char_est, 2),
        "word_estimate": round(word_est, 2),
    }


def measure_with_tiktoken(text: str) -> int | None:
    """Real tiktoken count, or None if unavailable."""
    try:
        import tiktoken
        enc = tiktoken.get_encoding("cl100k_base")
        return len(enc.encode(text))
    except Exception:
        return None


def main():
    p = argparse.ArgumentParser()
    p.add_argument("target", nargs="?", help="File path, or omit with --string")
    p.add_argument("--string", help="Measure a string directly instead of a file")
    p.add_argument("--tiktoken", action="store_true", help="Also print true tiktoken count if available")
    args = p.parse_args()

    if args.string:
        text = args.string
        label = "<string>"
    elif args.target:
        text = Path(args.target).read_text()
        label = args.target
    else:
        text = sys.stdin.read()
        label = "<stdin>"

    m = measure(text)
    print(f"target: {label}")
    print(f"  chars:            {m['chars']}")
    print(f"  words:            {m['words']}")
    print(f"  char-estimate:    {m['char_estimate']} tokens (chars / 4)")
    print(f"  word-estimate:    {m['word_estimate']} tokens (words / 0.75)")
    print(f"  mean estimate:    {m['token_estimate']} tokens")

    if args.tiktoken:
        true_count = measure_with_tiktoken(text)
        if true_count is not None:
            err = abs(true_count - m["token_estimate"]) / true_count * 100
            print(f"  tiktoken (true):  {true_count} tokens")
            print(f"  estimate error:   {err:.1f}%")
        else:
            print("  tiktoken: not available (needs install + network on first run)")


if __name__ == "__main__":
    main()
