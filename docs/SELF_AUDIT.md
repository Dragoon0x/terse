# Self-audit

An honest list of what terse does well, what it doesn't, and what's explicitly out of scope. Updated when things change.

## What terse does well

### As a Claude Code skill

- **Correct format.** `SKILL.md` with YAML frontmatter, directory-based skill with referenced files under `modes/`, `levels/`, `references/`. Matches the current spec.
- **Pushy description.** The description field is written to resist undertriggering, listing concrete phrases.
- **Lean body.** `SKILL.md` is ~160 lines, well under the 500-line recommendation. Detail lives in loaded-on-demand files.
- **Ten modes.** Each with distinct stylistic characteristics. Not variants of each other.
- **Five levels.** Each adds specific, named transformation stages. Composable with any mode.
- **Engineered preservation.** Code, inline code, URLs, file paths, error messages, identifiers — all pass through unchanged across every mode and every level.
- **Anti-pattern hard stops.** Security, legal, medical, teaching contexts are explicitly called out as situations to refuse or warn before compressing.

### As a benchmark

- **Reproducible.** One command: `python benchmarks/runner.py`. Pure stdlib. Takes under a second.
- **Measured, not asserted.** 20 prompts × 10 modes × 3 metrics (chars, words, tokens) = 600 data points.
- **Honest methodology.** `methodology.md` documents the token-estimation heuristic, its calibration error, and the corpus limitations.
- **Preservation is checked.** Not just character counts — the benchmark runs structural preservation checks per (prompt, mode) pair and reports pass rate.
- **Checked-in corpus.** `corpus.json` is human-readable and reviewable. 20 prompts × 11 responses = 220 strings.

### As a tool

- **Working standalone CLI.** `bin/terse` compresses text without Claude. Accepts `--file`, `--stdin`, or inline text. `--diff` shows before/after with metrics.
- **8 named presets.** `pr-review`, `standup`, `ticket`, `debug-blast`, `slack`, `tldr`, `max-save`, `caveman` — each maps to a tuned (mode, level) combination.
- **Live browser demo.** `docs/index.html` runs a JS port of the Python engine. Zero install.
- **No runtime dependencies.** Pure stdlib Python. Fast to audit, fast to install, no supply chain.

### As a codebase

- **101 pytest tests passing.** Coverage includes API contract, determinism, preservation (every mode × every level), level semantics, mode-specific behavior, security (ReDoS, unicode, oversized input, marker collision), and edge cases.
- **Structural validator.** `scripts/validate.py` checks YAML frontmatter, mode file structure, reference file existence, trigger-dictionary consistency, corpus schema, and more. Runs in CI.
- **CI on three axes.** Test, validate, benchmark — each as a separate GitHub Actions job. All pass before merge.
- **Issue and PR templates.** Bug report, new-mode proposal, feature request, PR template. Lowers contribution friction.
- **Security policy.** `SECURITY.md` enumerates engineered protections (input size cap, ReDoS resistance, marker-collision fallback) and reporting procedure.

## What terse doesn't do yet

### Corpus

- **Only 20 prompts.** Enough to show direction; not enough for confident precision claims. A corpus of 100+ would strengthen the benchmark numbers considerably.
- **Only 5 categories.** Code review, debugging, architecture, learning, quick Q&A. Missing: systems design, API design, DevOps, ML/AI-specific, product/design.
- **English only.** Compression rules are tuned for English syntax. Spanish, French, German, Japanese would need their own corpora and rule adaptations.
- **No human review of semantic preservation.** The benchmark checks structural preservation (identifiers, code, numbers). It doesn't verify the *meaning* of compressed responses. Human review of `corpus.json` is the current mitigation.

### Engine

- **Conservative by design.** The Python engine only cuts what it can verify is filler. It doesn't make judgment calls. On short inputs without much filler, it achieves modest compression (10-20%) even at level 5. Claude-with-skill hits 50-75% because Claude can compress semantically. This is a feature, but users should know which ceiling they're looking at.
- **Mode-specific post-processing could be smarter.** Some modes (e.g., `engineer` mode's "imperative float") use simple heuristics. A longer, messier input might not find an imperative sentence to float.
- **Calibration against real `tiktoken` counts not yet committed.** The token-count heuristic has documented ~5% error on inputs >40 words, but the benchmark doesn't ship a one-time calibration run against real tiktoken counts. Left as a contribution opportunity.

### Integration

- **No MCP server wrapper yet.** A future version could expose terse as an MCP tool, callable by any MCP-compatible agent (not just Claude Code).
- **No VS Code / editor integration.** Some users might want a "compress this selection" editor action.
- **No web extension.** Users reading long AI responses on various UIs could benefit from a "compress this" browser extension, but that's a different project.

### Documentation

- **No video or screencast.** A 60-second screencast of the CLI and the live demo would land stronger than any docs.
- **No i18n docs.** The README is English. Audiences in other languages currently have to translate themselves.

## What's explicitly out of scope

Not future work — decisions made deliberately.

- **Semantic preservation guarantees.** terse can't promise the compressed version means exactly what the original did. It preserves structural elements; semantic preservation is human-review territory.
- **Safety / content filtering.** terse rewrites prose style. It does not affect what Claude decides to say. The `anti-patterns.md` list is a style guide, not a safety rail.
- **Compliance certifications.** MIT license, experimental tool. No SOC 2, HIPAA, or other formal claims.
- **Cross-vendor tokenizer equivalence.** We use the GPT-4 / Claude-family ~4-chars-per-token heuristic. Anthropic's exact tokenizer differs slightly; other vendors differ more. The numbers in `report.md` are directionally correct, not precise across all tokenizers.
- **Zero-cost compression.** No compression is free. Even level 1 removes pleasantries that some readers expect. Users must opt in via trigger phrases; we don't compress silently.

## Honest self-comparison to the original

terse exists because caveman had a good idea executed minimally. We owe caveman a clear comparison:

| | caveman | terse |
|---|---|---|
| Core idea | drop filler, save tokens | same |
| Format | single `.skill` file | directory + `SKILL.md` per current spec |
| Modes | 1 | 10 |
| Levels | 1 (implicit) | 5 |
| Preservation rules | informal (described in prose) | 6-category engineered list, tested |
| Anti-pattern guidance | none | 4 hard-stop domains, 4 soft-warning domains |
| Benchmarks | "75%" claim, no data | 20 prompts × 10 modes, measured |
| CLI | none | working, stdlib-only |
| Tests | none visible | 101 pytest tests, CI |
| Landing page | GitHub README | dedicated page with live in-browser demo |
| Repo size | ~1.3KB | ~60 files across 9 directories |

The comparison isn't meant to dunk on caveman. Caveman was a proof-of-concept; terse is what happens when you take that POC seriously and engineer it into a system.

## When to use terse vs. when not to

### Use terse when
- You're iterating fast with Claude and the same verbose structure repeats (preambles, sign-offs, hedging)
- You're reading Claude output for a task where the answer matters more than the ceremony
- You're generating a lot of Claude output that goes into tickets, PR descriptions, status updates
- Cost per token matters to you at scale

### Don't use terse when
- You're learning something new — detail is the point
- You're drafting anything that reaches external customers
- The task is in a hard-stop anti-pattern domain (security, legal, medical, incident reports)
- Someone else will read the output and isn't expecting terse style

## Metrics terse is accountable to

Not all of these are currently measured in CI. Some are on the contribution roadmap.

- **Test coverage**: currently 101 tests; goal is comprehensive coverage of every mode × level × preservation category.
- **Mean compression per mode**: tracked in `benchmarks/report.md`; recomputed on every PR that touches engine or corpus.
- **Preservation pass rate per mode**: tracked in `benchmarks/report.md`; a regression below 25% on any mode should block a PR unless explicitly explained.
- **Validate pass**: `scripts/validate.py` runs in CI and must pass.
- **Benchmark reproducibility**: `benchmark.yml` fails if committed `results.json` or `report.md` differ from a fresh run.

When we add new things, we add the accountability at the same time.
