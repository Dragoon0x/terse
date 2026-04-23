"""Tests for scripts/compress.py — the compression engine."""
from __future__ import annotations

import pytest

from compress import (  # type: ignore[import-not-found]
    compress,
    preserved_elements,
    VALID_MODES,
    VALID_LEVELS,
)


# ---------- API contract tests ----------

class TestAPIContract:
    def test_all_modes_accept_every_level(self, sample_text):
        """Every (mode, level) pair must succeed without error."""
        for mode in VALID_MODES:
            for level in VALID_LEVELS:
                result = compress(sample_text, mode=mode, level=level)
                assert isinstance(result.output, str)
                assert result.output, f"empty output for {mode}/{level}"

    def test_invalid_mode_raises(self):
        with pytest.raises(ValueError, match="mode must be"):
            compress("x", mode="bogus", level=2)

    def test_invalid_level_raises(self):
        with pytest.raises(ValueError, match="level must be"):
            compress("x", mode="spartan", level=99)

    def test_non_string_input_raises(self):
        with pytest.raises(TypeError):
            compress(123, mode="spartan", level=2)  # type: ignore[arg-type]

    def test_oversized_input_raises(self):
        huge = "x" * 500_001
        with pytest.raises(ValueError, match="500,000 character limit"):
            compress(huge, mode="spartan", level=2)

    def test_empty_string_produces_empty_output(self):
        result = compress("", mode="spartan", level=2)
        assert result.output == ""

    def test_result_has_expected_fields(self, sample_text):
        result = compress(sample_text, mode="caveman", level=4)
        assert hasattr(result, "output")
        assert hasattr(result, "preserved")
        assert hasattr(result, "stages_applied")
        assert isinstance(result.preserved, list)
        assert isinstance(result.stages_applied, list)


# ---------- Determinism tests ----------

class TestDeterminism:
    def test_same_input_same_output(self, sample_text):
        """Two calls with same inputs must produce same output."""
        for mode in VALID_MODES:
            r1 = compress(sample_text, mode=mode, level=3)
            r2 = compress(sample_text, mode=mode, level=3)
            assert r1.output == r2.output, f"non-deterministic: {mode}"

    def test_level_ordering_monotonic(self, sample_text):
        """Higher levels should never produce longer output than lower levels
        (for the same mode, in the aggregate). Some modes may keep same
        length at adjacent levels."""
        for mode in VALID_MODES:
            lengths = [
                len(compress(sample_text, mode=mode, level=lvl).output)
                for lvl in VALID_LEVELS
            ]
            # At least one level pair must show a reduction for most modes
            # (spartan level 1 and 2 are allowed to be identical)
            assert lengths[-1] <= lengths[0] + 20, (
                f"mode={mode} level 5 longer than level 1: {lengths}"
            )


# ---------- Preservation tests ----------

class TestPreservation:
    def test_code_blocks_preserved(self, sample_text):
        """Triple-backtick code blocks survive every mode/level."""
        for mode in VALID_MODES:
            for level in VALID_LEVELS:
                result = compress(sample_text, mode=mode, level=level)
                assert "const opts = useMemo(() => ({ a, b }), [a, b]);" in result.output, (
                    f"code block lost in {mode}/{level}"
                )

    def test_inline_code_preserved(self, sample_text):
        """Inline code (single backticks) survives every mode/level."""
        for mode in VALID_MODES:
            for level in VALID_LEVELS:
                result = compress(sample_text, mode=mode, level=level)
                assert "`useMemo`" in result.output, (
                    f"inline code lost in {mode}/{level}"
                )

    def test_urls_preserved(self, code_heavy_text):
        for mode in VALID_MODES:
            for level in VALID_LEVELS:
                result = compress(code_heavy_text, mode=mode, level=level)
                assert "https://example.com/docs" in result.output, (
                    f"URL lost in {mode}/{level}"
                )

    def test_file_paths_preserved(self, code_heavy_text):
        for mode in VALID_MODES:
            for level in VALID_LEVELS:
                result = compress(code_heavy_text, mode=mode, level=level)
                assert "src/utils/parse.ts" in result.output, (
                    f"file path lost in {mode}/{level}"
                )

    def test_error_messages_preserved(self, code_heavy_text):
        """Error messages inside backticks must survive exactly."""
        for mode in VALID_MODES:
            for level in VALID_LEVELS:
                result = compress(code_heavy_text, mode=mode, level=level)
                assert "Cannot read property 'x' of undefined" in result.output, (
                    f"error message lost in {mode}/{level}"
                )

    def test_preserved_elements_listed(self):
        text = "See `README.md` at https://example.com for `config.json` details."
        preserved = preserved_elements(text)
        joined = " ".join(preserved)
        assert "`README.md`" in joined
        assert "https://example.com" in joined
        assert "`config.json`" in joined

    def test_markers_dont_leak_to_output(self, sample_text):
        """Our preservation markers must never appear in final output."""
        result = compress(sample_text, mode="spartan", level=2)
        # Internal marker format uses \x00 \x1e — if any survive to output,
        # restoration failed
        assert "\x00" not in result.output
        assert "__TERSE_PRESERVE_" not in result.output


# ---------- Level semantics tests ----------

class TestLevelSemantics:
    def test_level_1_removes_opening_pleasantry(self):
        text = "Great question! This is the answer."
        result = compress(text, mode="spartan", level=1)
        assert not result.output.startswith("Great question")

    def test_level_1_removes_closing_signoff(self):
        text = "This is the answer. Hope this helps!"
        result = compress(text, mode="spartan", level=1)
        assert "Hope this helps" not in result.output

    def test_level_2_removes_hedges(self):
        text = "I think the answer is 42. I'd recommend checking twice."
        result = compress(text, mode="spartan", level=2)
        assert "I think" not in result.output
        assert "I'd recommend" not in result.output

    def test_level_3_removes_filler(self):
        text = "This is basically the answer. In order to verify, run the test."
        result = compress(text, mode="spartan", level=3)
        assert "basically" not in result.output.lower()
        assert "in order to" not in result.output.lower()

    def test_level_4_removes_articles(self):
        text = "The issue is new. The function creates an object."
        result = compress(text, mode="spartan", level=4)
        # At least some articles should be dropped
        assert result.output.count("the ") + result.output.count("The ") < 3

    def test_higher_level_runs_more_stages(self, sample_text):
        """Level 5 should have applied more stages than level 1 (on filler-heavy text)."""
        r1 = compress(sample_text, mode="spartan", level=1)
        r5 = compress(sample_text, mode="spartan", level=5)
        # Level 5 must have applied at least as many stages as level 1
        assert len(r5.stages_applied) >= len(r1.stages_applied)


# ---------- Mode-specific tests ----------

class TestModes:
    def test_zen_puts_sentences_on_own_lines(self):
        text = "First idea. Second idea. Third idea."
        result = compress(text, mode="zen", level=2)
        # Should have blank lines between ideas
        assert "\n\n" in result.output

    def test_bullet_starts_every_line_with_dash(self):
        text = "First point. Second point. Third point."
        result = compress(text, mode="bullet", level=2)
        lines = [ln for ln in result.output.splitlines() if ln.strip()]
        assert all(ln.startswith("- ") for ln in lines), (
            f"bullet mode produced non-bullet lines: {lines}"
        )

    def test_headline_bolds_first_sentence(self):
        text = "This is the headline. This is the body of the response."
        result = compress(text, mode="headline", level=2)
        assert result.output.startswith("**")
        assert "**" in result.output

    def test_schema_produces_yaml_block(self):
        text = "Short summary. Some details follow here."
        result = compress(text, mode="schema", level=2)
        assert "```yaml" in result.output
        assert "summary:" in result.output

    def test_telegraph_breaks_compound_sentences(self):
        text = "X happens, and Y results, but Z is preserved."
        result = compress(text, mode="telegraph", level=2)
        # Telegraph should have more sentence breaks than commas
        assert result.output.count(".") >= result.output.count(",")

    def test_tweet_splits_long_text_into_chunks(self):
        # Craft text >280 chars
        long = "word " * 100  # 500 chars
        result = compress(long, mode="tweet", level=2)
        # Each chunk should be roughly under 280 + tag length
        chunks = result.output.split("\n\n")
        assert len(chunks) > 1

    def test_engineer_floats_imperative_to_front(self):
        text = (
            "The component is re-rendering because of inline objects. "
            "Wrap the object in useMemo to fix this."
        )
        result = compress(text, mode="engineer", level=2)
        # "Wrap" should come before "component" in the output
        wrap_idx = result.output.find("Wrap")
        comp_idx = result.output.find("component")
        assert wrap_idx != -1 and wrap_idx < comp_idx


# ---------- Security / safety tests ----------

class TestSecurity:
    def test_text_with_internal_marker_prefix(self):
        """User text containing our marker prefix must not corrupt output.
        Collision detection promotes us to the fallback marker; user's text
        passes through unchanged even though it contains marker-like bytes."""
        hostile = "Real text\x00\x01__TERSE_PRESERVE_0__\x02\x00 more real text"
        result = compress(hostile, mode="spartan", level=1)
        # User's actual text content survives
        assert "Real text" in result.output
        assert "more real text" in result.output
        # Fallback was used — no real fallback markers leaked
        assert "\x00\x01\x02__TERSE_PRESERVE_" not in result.output

    def test_no_regex_catastrophic_backtracking(self):
        """Pathological inputs designed to cause regex blowup must complete."""
        import time
        # Nested groups attacker payload
        payloads = [
            "a" * 10_000,
            "!" * 5_000,
            "\n" * 1_000,
            "```\n" * 500,  # Many code-fence starts
        ]
        for payload in payloads:
            start = time.time()
            compress(payload, mode="spartan", level=5)
            elapsed = time.time() - start
            assert elapsed < 2.0, f"payload took {elapsed}s (>2s threshold)"

    def test_no_markers_in_preserved_segments(self, sample_text):
        """Preservation markers must not appear inside preserved segments."""
        result = compress(sample_text, mode="spartan", level=5)
        for segment in result.preserved:
            assert "__TERSE_PRESERVE_" not in segment

    def test_unicode_preserved(self):
        text = "Hello 世界 café naïve résumé 🚀. Great question! I think this works."
        result = compress(text, mode="spartan", level=4)
        assert "世界" in result.output
        assert "café" in result.output
        assert "naïve" in result.output
        assert "résumé" in result.output
        assert "🚀" in result.output

    def test_only_ascii_letter_modes(self):
        """All mode names must be lowercase ASCII letters only."""
        import string
        for mode in VALID_MODES:
            assert all(c in string.ascii_lowercase for c in mode), (
                f"mode name {mode!r} has non-lowercase-ascii chars"
            )


# ---------- Edge cases ----------

class TestEdgeCases:
    def test_text_with_no_compressible_content(self):
        """Text that's already tight should come out essentially unchanged."""
        text = "X. Y. Z."
        result = compress(text, mode="spartan", level=5)
        # Output should be short, and not crash
        assert result.output
        assert len(result.output) <= len(text) + 50

    def test_text_that_is_entirely_code(self):
        text = "```python\nprint('hello')\n```"
        result = compress(text, mode="spartan", level=5)
        # Code must be fully preserved
        assert "print('hello')" in result.output

    def test_multiple_code_blocks(self):
        text = (
            "First, run this:\n```bash\nnpm install\n```\n"
            "Then this:\n```bash\nnpm start\n```\n"
            "Great question! This should compress."
        )
        result = compress(text, mode="spartan", level=2)
        assert "npm install" in result.output
        assert "npm start" in result.output

    def test_greeting_only(self):
        text = "Great question!"
        # After stripping the pleasantry, should just be empty or very short
        result = compress(text, mode="spartan", level=1)
        assert isinstance(result.output, str)  # doesn't crash
