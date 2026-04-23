"""Tests for scripts/measure.py — token estimator."""
from __future__ import annotations

import pytest

from measure import measure  # type: ignore[import-not-found]


class TestMeasureAPI:
    def test_returns_expected_keys(self):
        m = measure("hello world")
        assert set(m.keys()) == {
            "chars", "words", "token_estimate",
            "char_estimate", "word_estimate",
        }

    def test_empty_string(self):
        m = measure("")
        assert m["chars"] == 0
        assert m["words"] == 0
        assert m["token_estimate"] == 0

    def test_single_word(self):
        m = measure("hello")
        assert m["chars"] == 5
        assert m["words"] == 1
        assert m["token_estimate"] > 0

    def test_chars_are_exact(self):
        assert measure("hello world")["chars"] == 11
        assert measure("")["chars"] == 0
        assert measure("a" * 100)["chars"] == 100

    def test_words_are_exact(self):
        assert measure("one two three")["words"] == 3
        assert measure("   one   ")["words"] == 1  # split() normalizes
        assert measure("")["words"] == 0


class TestEstimatorBehavior:
    def test_estimator_increases_monotonically(self):
        """Longer text should produce higher token estimates."""
        short = measure("hi")
        medium = measure("hello world this is a sentence")
        long = measure("hello world " * 20)
        assert short["token_estimate"] < medium["token_estimate"] < long["token_estimate"]

    def test_chars_per_token_ratio_reasonable(self):
        """On English text, we expect ~4 chars per estimated token."""
        sentence = "This is a reasonable length English sentence for testing the estimator."
        m = measure(sentence)
        ratio = m["chars"] / m["token_estimate"]
        # Should be in the 3.5-5.0 range for normal English
        assert 3.0 < ratio < 5.5, f"chars/token ratio {ratio} outside expected range"

    def test_whitespace_only(self):
        m = measure("    \n\n   \t")
        assert m["words"] == 0


class TestMeasureDeterminism:
    def test_same_input_same_output(self):
        text = "The same sentence produces the same metrics every time."
        m1 = measure(text)
        m2 = measure(text)
        assert m1 == m2
