"""Tests for benchmarks/runner.py — benchmark harness."""
from __future__ import annotations

import json
from pathlib import Path

import pytest


class TestRunnerOutputs:
    def test_results_json_exists(self, results_path: Path):
        assert results_path.is_file(), "results.json missing — run benchmarks/runner.py"

    def test_results_json_valid(self, results_path: Path):
        data = json.loads(results_path.read_text())
        assert "corpus_size" in data
        assert "modes" in data
        assert "aggregates" in data
        assert "per_prompt" in data

    def test_all_modes_in_aggregates(self, results_path: Path):
        data = json.loads(results_path.read_text())
        expected = {
            "spartan", "caveman", "telegraph", "tweet", "headline",
            "bullet", "schema", "zen", "engineer", "dense",
        }
        assert set(data["aggregates"].keys()) == expected

    def test_aggregates_have_expected_fields(self, results_path: Path):
        data = json.loads(results_path.read_text())
        for mode, agg in data["aggregates"].items():
            required = {
                "n",
                "char_reduction_mean", "char_reduction_stdev",
                "word_reduction_mean", "word_reduction_stdev",
                "token_reduction_mean", "token_reduction_stdev",
                "mean_reduction", "mean_reduction_min", "mean_reduction_max",
                "preservation_pass_rate",
            }
            assert required.issubset(agg.keys()), f"{mode} missing fields"

    def test_reduction_values_in_valid_range(self, results_path: Path):
        """All reduction ratios should be between 0 and 1."""
        data = json.loads(results_path.read_text())
        for mode, agg in data["aggregates"].items():
            assert 0 <= agg["mean_reduction"] <= 1, (
                f"{mode} mean_reduction={agg['mean_reduction']} out of range"
            )
            assert 0 <= agg["preservation_pass_rate"] <= 1

    def test_all_modes_compress_positively(self, results_path: Path):
        """Every mode should achieve >0% reduction on average."""
        data = json.loads(results_path.read_text())
        for mode, agg in data["aggregates"].items():
            assert agg["mean_reduction"] > 0, (
                f"{mode} failed to compress (mean_reduction={agg['mean_reduction']})"
            )


class TestPreservationReport:
    def test_report_has_expected_structure(self, results_path: Path):
        data = json.loads(results_path.read_text())
        for prompt in data["per_prompt"]:
            for mode, rec in prompt["modes"].items():
                pres = rec["preservation"]
                assert "inline_code" in pres
                assert "code_blocks" in pres
                assert "identifiers" in pres
                assert "overall_pass" in pres
                for cat in ("inline_code", "code_blocks", "identifiers"):
                    assert "expected" in pres[cat]
                    assert "preserved" in pres[cat]
                    assert "pass" in pres[cat]


class TestReportMarkdown:
    def test_report_md_exists(self, repo_root: Path):
        path = repo_root / "benchmarks" / "report.md"
        assert path.is_file()

    def test_report_mentions_every_mode(self, repo_root: Path):
        text = (repo_root / "benchmarks" / "report.md").read_text()
        for mode in ["spartan", "caveman", "telegraph", "tweet", "headline",
                     "bullet", "schema", "zen", "engineer", "dense"]:
            assert mode in text, f"mode {mode} missing from report.md"

    def test_report_has_category_sections(self, repo_root: Path):
        text = (repo_root / "benchmarks" / "report.md").read_text()
        for cat in ["code-review", "debugging", "architecture", "learning", "quick-qa"]:
            assert cat in text, f"category {cat} missing from report.md"
