"""Structural validation tests for SKILL.md and supporting files."""
from __future__ import annotations

import re
from pathlib import Path

import pytest


VALID_MODES = [
    "spartan", "caveman", "telegraph", "tweet", "headline",
    "bullet", "schema", "zen", "engineer", "dense",
]
VALID_LEVELS = ["1-trim", "2-snip", "3-cut", "4-strip", "5-bare"]
REQUIRED_REFERENCES = [
    "preservation-rules", "compression-patterns",
    "anti-patterns", "domain-rules", "trigger-dictionary",
]


class TestSkillMdStructure:
    def test_skill_md_exists(self, skill_path: Path):
        assert skill_path.is_file()

    def test_has_yaml_frontmatter(self, skill_path: Path):
        text = skill_path.read_text()
        assert text.startswith("---\n"), "SKILL.md must start with YAML frontmatter"
        assert "\n---\n" in text, "YAML frontmatter must be closed with ---"

    def test_frontmatter_has_name_and_description(self, skill_path: Path):
        text = skill_path.read_text()
        m = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
        assert m
        frontmatter = m.group(1)
        assert re.search(r"^name:\s*\w", frontmatter, re.MULTILINE)
        assert re.search(r"^description:\s*\S", frontmatter, re.MULTILINE)

    def test_name_matches_repo(self, skill_path: Path):
        text = skill_path.read_text()
        m = re.search(r"^name:\s*(\S+)", text, re.MULTILINE)
        assert m and m.group(1) == "terse"

    def test_description_has_trigger_phrases(self, skill_path: Path):
        """Description must include trigger phrases per skill-authoring best practices."""
        text = skill_path.read_text()
        m = re.search(r"^description:\s*(.+?)(?:\n[a-z_]+:|\n---)",
                      text, re.DOTALL | re.MULTILINE)
        assert m, "description field not found"
        desc = m.group(1)
        # Must contain some triggers
        triggers = ["terse", "caveman", "compress", "tokens"]
        found = sum(1 for t in triggers if t in desc.lower())
        assert found >= 3, f"description only has {found}/4 expected triggers"

    def test_body_under_500_lines(self, skill_path: Path):
        """Per Claude Code guidance, SKILL.md should stay lean."""
        lines = skill_path.read_text().splitlines()
        assert len(lines) < 500, f"SKILL.md is {len(lines)} lines (target <500)"

    def test_references_all_modes(self, skill_path: Path):
        text = skill_path.read_text()
        for mode in VALID_MODES:
            assert f"`{mode}`" in text or f"modes/{mode}" in text, (
                f"SKILL.md does not reference mode {mode}"
            )


class TestModeFiles:
    def test_every_mode_file_exists(self, modes_dir: Path):
        for mode in VALID_MODES:
            path = modes_dir / f"{mode}.md"
            assert path.is_file(), f"missing mode file: {path}"

    def test_no_unexpected_mode_files(self, modes_dir: Path):
        files = {p.stem for p in modes_dir.glob("*.md")}
        assert files == set(VALID_MODES), (
            f"unexpected files: {files - set(VALID_MODES)}, "
            f"missing: {set(VALID_MODES) - files}"
        )

    def test_every_mode_has_required_sections(self, modes_dir: Path):
        required = ["## Rules", "## Example", "## Typical reduction"]
        for mode in VALID_MODES:
            text = (modes_dir / f"{mode}.md").read_text()
            for section in required:
                assert section in text, f"{mode}.md missing section: {section}"

    def test_every_mode_starts_with_title(self, modes_dir: Path):
        for mode in VALID_MODES:
            text = (modes_dir / f"{mode}.md").read_text()
            first_heading = next(
                (ln for ln in text.splitlines() if ln.startswith("# ")),
                None,
            )
            assert first_heading
            assert mode in first_heading.lower(), (
                f"{mode}.md title does not match mode name: {first_heading}"
            )


class TestLevelFiles:
    def test_every_level_file_exists(self, levels_dir: Path):
        for level in VALID_LEVELS:
            path = levels_dir / f"{level}.md"
            assert path.is_file(), f"missing level file: {path}"

    def test_every_level_describes_effect(self, levels_dir: Path):
        for level in VALID_LEVELS:
            text = (levels_dir / f"{level}.md").read_text()
            assert "## What to" in text or "## Typical reduction" in text, (
                f"{level}.md missing expected sections"
            )


class TestReferenceFiles:
    def test_every_reference_exists(self, refs_dir: Path):
        for ref in REQUIRED_REFERENCES:
            path = refs_dir / f"{ref}.md"
            assert path.is_file(), f"missing reference: {path}"

    def test_preservation_rules_covers_all_categories(self, refs_dir: Path):
        text = (refs_dir / "preservation-rules.md").read_text()
        # Must cover at minimum these categories
        required = ["code", "identif", "URL", "error", "numer"]
        for keyword in required:
            assert keyword.lower() in text.lower(), (
                f"preservation-rules.md missing coverage of {keyword}"
            )


class TestTriggerDictionaryConsistency:
    def test_trigger_dictionary_references_only_valid_modes(self, refs_dir: Path):
        text = (refs_dir / "trigger-dictionary.md").read_text()
        # Extract mode references from table cells (| mode | ...)
        # Look for "mode" column entries
        mentioned_modes = set()
        for match in re.finditer(r"\| ([a-z]+)\s*\|", text):
            candidate = match.group(1).strip()
            if candidate in VALID_MODES:
                mentioned_modes.add(candidate)
        # Every valid mode should be mentioned at least once
        missing = set(VALID_MODES) - mentioned_modes
        assert not missing, f"trigger-dictionary.md doesn't mention: {missing}"
