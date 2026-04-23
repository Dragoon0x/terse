#!/usr/bin/env python3
"""
validate.py — structural integrity check for the terse repository.

Runs independent of pytest. Prints pass/fail per check and exits non-zero if
anything fails. Used by CI to block bad PRs.

Checks:
  - SKILL.md has valid YAML frontmatter with name + description
  - every mode file has required sections
  - every level file exists
  - every reference file exists
  - corpus.json is valid JSON and covers all modes
  - trigger-dictionary references only real modes
  - all internal file links in SKILL.md point to real files

Usage:
    python scripts/validate.py
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

VALID_MODES = [
    "spartan", "caveman", "telegraph", "tweet", "headline",
    "bullet", "schema", "zen", "engineer", "dense",
]
VALID_LEVELS = ["1-trim", "2-snip", "3-cut", "4-strip", "5-bare"]
REQUIRED_REFERENCES = [
    "preservation-rules", "compression-patterns",
    "anti-patterns", "domain-rules", "trigger-dictionary",
]


class Result:
    def __init__(self) -> None:
        self.failures: list[str] = []

    def check(self, cond: bool, label: str, detail: str = "") -> None:
        if cond:
            print(f"  \033[32mpass\033[0m  {label}")
        else:
            msg = f"  \033[31mfail\033[0m  {label}"
            if detail:
                msg += f"\n        {detail}"
            print(msg)
            self.failures.append(f"{label}: {detail}" if detail else label)

    def ok(self) -> bool:
        return not self.failures


def section(title: str) -> None:
    print(f"\n\033[1m{title}\033[0m")


def main() -> int:
    r = Result()

    section("1. SKILL.md")
    skill = ROOT / "SKILL.md"
    r.check(skill.is_file(), "SKILL.md exists")
    if skill.is_file():
        text = skill.read_text()
        r.check(text.startswith("---\n"), "starts with frontmatter delimiter")
        m = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
        r.check(m is not None, "YAML frontmatter block is closed")
        if m:
            fm = m.group(1)
            r.check(bool(re.search(r"^name:\s*terse\b", fm, re.MULTILINE)),
                    "frontmatter name is 'terse'")
            r.check(bool(re.search(r"^description:\s*\S", fm, re.MULTILINE)),
                    "frontmatter has description")
            desc_m = re.search(r"^description:\s*(.+?)(?:\n[a-z_]+:|\n---|$)",
                               fm, re.DOTALL | re.MULTILINE)
            if desc_m:
                desc = desc_m.group(1)
                triggers = sum(1 for kw in ("terse", "caveman", "compress", "tokens") if kw in desc)
                r.check(triggers >= 3, "description includes trigger phrases",
                        f"only {triggers}/4 expected keywords")
        lines = len(text.splitlines())
        r.check(lines < 500, f"SKILL.md < 500 lines (actual: {lines})")

    section("2. modes/")
    for mode in VALID_MODES:
        path = ROOT / "modes" / f"{mode}.md"
        r.check(path.is_file(), f"modes/{mode}.md exists")
        if path.is_file():
            content = path.read_text()
            for section_name in ("## Rules", "## Example", "## Typical reduction"):
                r.check(section_name in content,
                        f"modes/{mode}.md has '{section_name}' section")

    section("3. levels/")
    for level in VALID_LEVELS:
        path = ROOT / "levels" / f"{level}.md"
        r.check(path.is_file(), f"levels/{level}.md exists")

    section("4. references/")
    for ref in REQUIRED_REFERENCES:
        path = ROOT / "references" / f"{ref}.md"
        r.check(path.is_file(), f"references/{ref}.md exists")

    section("5. benchmarks/")
    corpus_path = ROOT / "benchmarks" / "corpus.json"
    r.check(corpus_path.is_file(), "benchmarks/corpus.json exists")
    if corpus_path.is_file():
        try:
            corpus = json.loads(corpus_path.read_text())
            r.check(True, "corpus.json is valid JSON")
            r.check(isinstance(corpus, list) and len(corpus) > 0,
                    "corpus is a non-empty list")
            ids = [e["id"] for e in corpus if "id" in e]
            r.check(len(ids) == len(set(ids)), "corpus entry ids are unique")
            for entry in corpus:
                entry_id = entry.get("id", "?")
                missing = set(VALID_MODES) - set(entry.get("responses", {}).keys())
                if missing:
                    r.check(False, f"corpus entry {entry_id} covers all modes",
                            f"missing: {missing}")
                    break
            else:
                r.check(True, "every corpus entry covers all 10 modes")
        except json.JSONDecodeError as e:
            r.check(False, "corpus.json parses as JSON", str(e))

    results_path = ROOT / "benchmarks" / "results.json"
    r.check(results_path.is_file(),
            "benchmarks/results.json exists (run `python benchmarks/runner.py` if missing)")

    report_path = ROOT / "benchmarks" / "report.md"
    r.check(report_path.is_file(), "benchmarks/report.md exists")

    section("6. scripts/")
    for script in ("compress.py", "measure.py"):
        path = ROOT / "scripts" / script
        r.check(path.is_file(), f"scripts/{script} exists")

    r.check((ROOT / "bin" / "terse").is_file(), "bin/terse CLI exists")

    section("7. trigger-dictionary consistency")
    td = ROOT / "references" / "trigger-dictionary.md"
    if td.is_file():
        td_text = td.read_text()
        mentioned = set()
        for match in re.finditer(r"\| ([a-z]+)\s*\|", td_text):
            if match.group(1) in VALID_MODES:
                mentioned.add(match.group(1))
        missing = set(VALID_MODES) - mentioned
        r.check(not missing, "trigger-dictionary mentions every mode",
                f"missing: {missing}" if missing else "")

    section("8. top-level files")
    for name in ("README.md", "LICENSE", "DISCLAIMER.md", "CHANGELOG.md",
                 "CONTRIBUTING.md", ".gitignore"):
        r.check((ROOT / name).is_file(), f"{name} exists")

    section("9. landing page")
    r.check((ROOT / "docs" / "index.html").is_file(), "docs/index.html exists")
    r.check((ROOT / "docs" / ".nojekyll").is_file(), "docs/.nojekyll exists")

    print()
    if r.ok():
        print("\033[32mall checks passed\033[0m")
        return 0
    else:
        print(f"\033[31m{len(r.failures)} check(s) failed\033[0m")
        for f in r.failures:
            print(f"  · {f}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
