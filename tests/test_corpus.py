"""Corpus validation — schema compliance, uniqueness, coverage."""
from __future__ import annotations

import json
import re
from pathlib import Path

import pytest


VALID_MODES = [
    "spartan", "caveman", "telegraph", "tweet", "headline",
    "bullet", "schema", "zen", "engineer", "dense",
]


@pytest.fixture
def corpus(corpus_path: Path) -> list[dict]:
    return json.loads(corpus_path.read_text())


class TestCorpusStructure:
    def test_corpus_exists(self, corpus_path: Path):
        assert corpus_path.is_file()

    def test_corpus_is_list(self, corpus: list):
        assert isinstance(corpus, list)
        assert len(corpus) > 0

    def test_each_entry_has_required_fields(self, corpus: list[dict]):
        required = {"id", "category", "prompt", "baseline", "responses"}
        for entry in corpus:
            missing = required - set(entry.keys())
            assert not missing, f"{entry.get('id')} missing: {missing}"

    def test_ids_are_unique(self, corpus: list[dict]):
        ids = [e["id"] for e in corpus]
        duplicates = [i for i in ids if ids.count(i) > 1]
        assert not duplicates, f"duplicate ids: {set(duplicates)}"

    def test_id_format(self, corpus: list[dict]):
        for entry in corpus:
            assert re.match(r"^[a-z]{2}-[0-9]{2}$", entry["id"]), (
                f"invalid id format: {entry['id']}"
            )

    def test_categories_valid(self, corpus: list[dict]):
        valid = {
            "code-review", "debugging", "architecture", "learning", "quick-qa",
            "systems-design", "api-design",
        }
        for entry in corpus:
            assert entry["category"] in valid, (
                f"{entry['id']} has invalid category: {entry['category']}"
            )


class TestCorpusCoverage:
    def test_every_entry_covers_all_modes(self, corpus: list[dict]):
        for entry in corpus:
            missing = set(VALID_MODES) - set(entry["responses"].keys())
            assert not missing, f"{entry['id']} missing modes: {missing}"

    def test_no_unexpected_modes(self, corpus: list[dict]):
        for entry in corpus:
            extra = set(entry["responses"].keys()) - set(VALID_MODES)
            assert not extra, f"{entry['id']} has unexpected modes: {extra}"

    def test_baseline_longer_than_compressed(self, corpus: list[dict]):
        """Every compressed response should be shorter than the baseline
        (character-wise)."""
        for entry in corpus:
            baseline_len = len(entry["baseline"])
            for mode, resp in entry["responses"].items():
                assert len(resp) < baseline_len, (
                    f"{entry['id']}/{mode}: compressed ({len(resp)}) "
                    f">= baseline ({baseline_len})"
                )

    def test_baseline_minimum_length(self, corpus: list[dict]):
        """Baselines should have enough text to be representative."""
        for entry in corpus:
            assert len(entry["baseline"]) >= 50, (
                f"{entry['id']} baseline too short: {len(entry['baseline'])} chars"
            )


class TestCorpusContent:
    def test_no_empty_responses(self, corpus: list[dict]):
        for entry in corpus:
            for mode, resp in entry["responses"].items():
                assert resp.strip(), f"{entry['id']}/{mode}: empty response"

    def test_caveman_shorter_than_baseline(self, corpus: list[dict]):
        """Caveman should be notably shorter than baseline."""
        for entry in corpus:
            cv = len(entry["responses"]["caveman"])
            bl = len(entry["baseline"])
            reduction = 1 - cv / bl
            assert reduction > 0.3, (
                f"{entry['id']}: caveman only reduces by {reduction:.1%}"
            )

    def test_categories_represented(self, corpus: list[dict]):
        """Corpus should cover the core categories."""
        categories = {e["category"] for e in corpus}
        core = {"code-review", "debugging", "architecture", "learning", "quick-qa"}
        missing = core - categories
        assert not missing, f"core categories missing: {missing}"
