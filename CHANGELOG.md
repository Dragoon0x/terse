# Changelog

All notable changes to terse will be documented here.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [0.1.0] — 2026-04-23

Initial release.

### Added

- `SKILL.md` with YAML frontmatter, pushy description, lean body (< 500 lines)
- 10 compression modes in `modes/`:
  - `spartan` — clean, readable, military-direct
  - `caveman` — tribute to the original, drop articles/pleasantries/soft verbs
  - `telegraph` — short sentences, period-driven rhythm
  - `tweet` — 280-char paragraph budget
  - `headline` — news-wire, noun-first
  - `bullet` — every statement becomes a bullet
  - `schema` — JSON/YAML-shaped responses
  - `zen` — one idea per line, blank lines between
  - `engineer` — answer first, reasoning on request
  - `dense` — max information per token
- 5 aggressiveness levels in `levels/`:
  - `1-trim`, `2-snip`, `3-cut`, `4-strip`, `5-bare`
- Reference documents in `references/`:
  - `preservation-rules.md` — 6-category list of what never gets compressed
  - `compression-patterns.md` — 12 reusable transformations
  - `anti-patterns.md` — hard-stops and soft warnings
  - `domain-rules.md` — per-domain tuning (code review, debugging, architecture, teaching, etc.)
  - `trigger-dictionary.md` — 60+ activation phrases with resolution rules
- Benchmark suite in `benchmarks/`:
  - `corpus.json` — 20 prompts × 11 responses each (baseline + 10 modes)
  - `runner.py` — stdlib-only benchmark runner with preservation checks
  - `results.json` — machine-readable results
  - `report.md` — human-readable report with per-mode and per-category breakdowns
  - `methodology.md` — full measurement methodology with honest limitations
- `scripts/measure.py` — standalone token estimator (with optional `tiktoken` calibration)
- Landing page in `docs/` (GitHub Pages-ready, Inter font, interactive demo)
- Top-level docs: `README.md`, `LICENSE` (MIT), `DISCLAIMER.md`, `CONTRIBUTING.md`

### Benchmark results (corpus v1)

Mean reduction across 20 prompts (10 modes):

- `zen`: 77.5%
- `dense`: 76.4%
- `engineer`: 75.7%
- `caveman`: 75.1%
- `tweet`: 73.3%
- `headline`: 72.9%
- `telegraph`: 71.9%
- `schema`: 68.5%
- `spartan`: 62.0%
- `bullet`: 58.6%
