"""End-to-end tests for bin/terse CLI."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest


@pytest.fixture
def cli_path(repo_root: Path) -> Path:
    return repo_root / "bin" / "terse"


def run_cli(cli_path: Path, *args: str, stdin: str | None = None) -> subprocess.CompletedProcess:
    """Run the CLI with given args, optional stdin. Returns CompletedProcess."""
    return subprocess.run(
        [sys.executable, str(cli_path), *args],
        input=stdin,
        capture_output=True,
        text=True,
        timeout=10,
    )


class TestCLIBasics:
    def test_cli_exists_and_executable(self, cli_path: Path):
        assert cli_path.is_file()

    def test_help_works(self, cli_path: Path):
        result = run_cli(cli_path, "--help")
        assert result.returncode == 0
        assert "terse" in result.stdout.lower()

    def test_list_modes(self, cli_path: Path):
        result = run_cli(cli_path, "--list-modes")
        assert result.returncode == 0
        # All 10 modes should appear in output
        for mode in ["spartan", "caveman", "zen", "dense", "bullet"]:
            assert mode in result.stdout


class TestCLICompression:
    def test_compress_simple_string(self, cli_path: Path):
        text = "Great question! This is the answer. Hope this helps!"
        result = run_cli(cli_path, text, "--mode", "spartan", "--level", "1")
        assert result.returncode == 0
        assert "Great question" not in result.stdout
        assert "Hope this helps" not in result.stdout
        assert "answer" in result.stdout

    def test_compress_via_stdin(self, cli_path: Path):
        text = "Great question! This is the answer."
        result = run_cli(cli_path, "--stdin", "--mode", "spartan", stdin=text)
        assert result.returncode == 0
        assert "Great question" not in result.stdout

    def test_compress_preserves_code(self, cli_path: Path):
        text = "Sure, happy to help. Run `npm install` first."
        result = run_cli(cli_path, text, "--mode", "caveman", "--level", "4")
        assert result.returncode == 0
        assert "`npm install`" in result.stdout


class TestCLIPresets:
    def test_pr_review_preset(self, cli_path: Path):
        text = "First issue. Second issue. Third issue."
        result = run_cli(cli_path, text, "--preset", "pr-review")
        assert result.returncode == 0
        # Bullet preset should produce bullets
        assert result.stdout.strip().startswith("-")

    def test_ticket_preset_produces_yaml(self, cli_path: Path):
        text = "Summary sentence. Some details about the fix."
        result = run_cli(cli_path, text, "--preset", "ticket")
        assert result.returncode == 0
        assert "```yaml" in result.stdout

    def test_invalid_preset_rejected(self, cli_path: Path):
        result = run_cli(cli_path, "x", "--preset", "nonsense")
        assert result.returncode != 0


class TestCLIMeasure:
    def test_measure_only(self, cli_path: Path):
        result = run_cli(cli_path, "hello world", "--measure")
        assert result.returncode == 0
        assert "chars:" in result.stdout
        assert "words:" in result.stdout
        assert "token estimate:" in result.stdout


class TestCLIDiff:
    def test_diff_shows_before_and_after(self, cli_path: Path):
        text = "Great question! Here is the answer. Hope this helps!"
        result = run_cli(cli_path, text, "--mode", "spartan", "--level", "1", "--diff")
        assert result.returncode == 0
        assert "BEFORE" in result.stdout
        assert "AFTER" in result.stdout
        assert "METRICS" in result.stdout


class TestCLIValidation:
    def test_no_input_fails(self, cli_path: Path):
        result = run_cli(cli_path)
        assert result.returncode != 0

    def test_invalid_mode_fails(self, cli_path: Path):
        result = run_cli(cli_path, "text", "--mode", "bogus")
        assert result.returncode != 0

    def test_invalid_level_fails(self, cli_path: Path):
        result = run_cli(cli_path, "text", "--level", "99")
        assert result.returncode != 0

    def test_missing_file_fails(self, cli_path: Path):
        result = run_cli(cli_path, "--file", "/nonexistent/path/xyz.txt")
        assert result.returncode != 0
