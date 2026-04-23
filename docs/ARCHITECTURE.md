# Architecture

This document explains why the repo is shaped the way it is. Not every choice here is the only reasonable one; the goal is to make the trade-offs explicit so they can be revisited deliberately.

## The three layers

terse has three layers that share the same rules but serve different audiences:

```
┌──────────────────────────────────────────────────────────────────┐
│  Layer 1: Claude Code skill (SKILL.md + modes/ + references/)    │
│  Audience: Claude, loaded at runtime                             │
│  Form: markdown that Claude reads and applies semantically       │
│  Strength: aggressive, context-aware compression                 │
│  Weakness: non-deterministic; depends on Claude's interpretation │
└──────────────────────────────────────────────────────────────────┘
                             │
                             │ same rules, lowered to code
                             ▼
┌──────────────────────────────────────────────────────────────────┐
│  Layer 2: Python CLI (bin/terse + scripts/compress.py)           │
│  Audience: developers running terse without Claude               │
│  Form: deterministic rule-based transformer                      │
│  Strength: reproducible, testable, no runtime dependencies       │
│  Weakness: conservative; can't make semantic judgments           │
└──────────────────────────────────────────────────────────────────┘
                             │
                             │ JS port of the same engine
                             ▼
┌──────────────────────────────────────────────────────────────────┐
│  Layer 3: Landing-page live demo (docs/index.html)               │
│  Audience: anyone evaluating terse before installing             │
│  Form: in-browser JS, no backend                                 │
│  Strength: zero-install preview, instant feedback                │
│  Weakness: identical to the Python engine's weakness             │
└──────────────────────────────────────────────────────────────────┘
```

**Key invariant**: the rule files under `modes/`, `levels/`, and `references/` are the canonical source. The Python engine (`scripts/compress.py`) is a reference implementation of those rules. The JS in the landing page is a direct port of the Python. If the three drift, the markdown wins for the skill, and the Python wins for the CLI and demo.

## Why three layers

Caveman was one layer: a markdown file for Claude. That's clever but fragile — unverifiable, not installable without Claude, no way to show anyone the output without asking them to run Claude themselves.

Three layers solve three problems:

1. **Verifiability.** The Python engine is a testable reference. 101 pytest tests pin down the behavior. If we change a rule in the engine and the test expectation doesn't match, CI blocks the PR.
2. **Accessibility.** The CLI gives someone without Claude access a working tool. "Can you compress this?" → `echo text | terse` → done.
3. **Marketing without hand-waving.** The live demo on GitHub Pages lets people try terse in the browser. No install, no signup, no promises we can't back up — just paste text and see what comes out.

## Why pure stdlib Python

The Python engine has zero runtime dependencies. This is deliberate:

- **Easy to audit.** Anyone reading `scripts/compress.py` can see every line. No hidden behavior in a library.
- **Runs anywhere.** Ubuntu CI, local macOS, an air-gapped dev machine — all work identically.
- **No supply-chain surface.** No `requirements.txt` to audit. If we ever add a dep, it will be for a specific, documented reason in a CHANGELOG entry.
- **Fast install.** `git clone` → `python bin/terse ...` works in five seconds.

`tiktoken` is optionally used by `scripts/measure.py --tiktoken` for exact token counts. It's the only place a third-party library is even contemplated, and the code falls back cleanly when it's not installed.

## Why a deterministic engine, not a Claude simulator

The Python engine is not trying to reproduce what Claude does with the skill. It's a conservative reference implementation. That's a feature, not a limitation:

- **Safety.** Claude can make subtle judgment calls the regex can't. Our engine never makes those calls; it just runs patterns. Anything that survives the engine's rules will also survive Claude's application of the same rules.
- **Predictability for tests.** Tests can assert exact strings. If the engine were stochastic, tests would be a nightmare of `assert "approximately" in output`.
- **Honest benchmarks.** The benchmark numbers measure what's possible when the rules are applied correctly. Claude-with-skill hits similar numbers through a different path (semantic compression); the corpus's reference compressions are the ceiling for rule-based transformation.

When this hurts: on short, information-dense prompts, the rule-based engine can only cut 10-15% because there's no envelope to strip and no hedging to drop. That's the right answer — those prompts genuinely don't have much to compress.

## Why the preservation markers look weird

`scripts/compress.py` uses `\x00\x01__TERSE_PRESERVE_N__\x02\x00` as its extract/restore marker. Three things drove this:

1. **Must be unlikely in natural text.** `\x00` (null byte) is vanishingly rare in user input. The double-null wrapping is belt-and-suspenders.
2. **Must not be a line separator.** Earlier attempts used `\x1e` (RS) inside the marker; Python's `str.splitlines()` treats it as a line break, so our `_normalize_whitespace` step was chopping markers in half before restoration. The test `test_code_blocks_preserved` caught this. We switched to `\x01` + `\x02` (SOH, STX), both of which are *not* line separators.
3. **Must survive collision.** `_choose_markers` checks for the primary marker in the input and falls back to an extra-long variant if found. A dedicated test (`test_text_with_internal_marker_prefix`) feeds adversarial input that contains the primary marker literally; the engine must still correctly preserve the user's text without leaking internal state.

## Why markdown skills files are small

`SKILL.md` is intentionally under 200 lines. The Claude Code skill system loads all skill descriptions into the system prompt at startup and loads the body only when triggered. A shorter body means:

- lower token cost per invocation
- faster to read for Claude
- easier to maintain

Detailed rules live in `modes/`, `levels/`, and `references/`. `SKILL.md` points at them. Claude loads them on demand when the skill actually runs.

This follows the "progressive disclosure" pattern documented in the Claude Code skill-author best practices.

## Why 10 modes

Not 5, not 20. 10 is the answer to: "how many distinct *stylistic* axes can we cover before modes start feeling like variants of each other?"

- `spartan`, `dense`, `engineer` cover different voices on the readability-compression axis.
- `telegraph`, `zen`, `tweet`, `headline` cover different *shapes* (sentence rhythm, line breaks, paragraph budgets).
- `bullet`, `schema` are structural (turn prose into structured data).
- `caveman` is a tribute; also the highest-compression "natural prose" mode.

Adding an 11th would need a clear axis that none of these cover. `morse` would be a fun joke but doesn't compress. `haiku` constrains rather than compresses. `minify-style` is `dense` plus more.

## Why 5 levels, not a continuous slider

A slider would imply continuous control. The engine has discrete transformation stages, so discrete levels are honest:

- Level 1: strip envelope only
- Level 2: + hedges and meta-commentary
- Level 3: + filler words, sentence tightening
- Level 4: + articles, soft verbs
- Level 5: + symbol substitutions

Each level adds specific pattern groups from `references/compression-patterns.md`. The user can predict what level 3 will do differently than level 2.

## Why the benchmark doesn't use a real LLM

Caveman's "75%" number is unverified because it would have been hard to verify — you'd have to run Claude through many prompts with and without the skill and tokenize outputs. Our benchmark takes a different path: **we measure the ceiling of what the rules can do, applied correctly**, by hand-crafting reference compressions for 20 prompts × 10 modes.

This means:
- The benchmark is cheap to run (stdlib Python, no API keys, no cost)
- It's reproducible anywhere (the corpus is checked in)
- It shows *what's possible* with each mode, not what Claude happens to do

For users, the claim becomes: "applying mode X correctly hits Y% reduction on representative prompts". That's a promise we can keep.

## Why `.github/workflows/` has three files

- `test.yml` runs pytest across Python 3.10–3.13. If tests fail, the PR blocks.
- `validate.yml` runs `scripts/validate.py` which checks structural integrity — every mode file has required sections, every trigger references a real mode, every mode file is mentioned in `SKILL.md`, etc.
- `benchmark.yml` re-runs the benchmark and fails if `results.json` or `report.md` differ from what's committed. This forces PRs that touch the compression rules to commit updated benchmark output.

The split is about feedback speed. Tests are fast (~3s); validate is instant; benchmark is slower. Running them as parallel jobs means a PR gets all three signals within a minute.

## Things we explicitly don't do

- **We don't auto-compress.** Users must opt in via trigger phrases. Quiet compression is surprise compression.
- **We don't touch code.** Code blocks, inline code, URLs, file paths, and error messages pass through every mode unchanged. Test: `TestPreservation::test_code_blocks_preserved` runs this against every (mode, level) combination.
- **We don't translate.** English in, English out. No multilingual compression attempts — that's a future project.
- **We don't claim semantic preservation.** The tests check structural preservation (code survives, identifiers survive). Semantic preservation is human-review territory.
- **We don't ship a service.** No server, no API, no telemetry. terse runs locally everywhere it runs.

## Adding things: the decision procedure

Before adding a mode, level, or rule, answer:

1. Does an existing mode/level/rule cover 80% of this use case? If yes, document the overlap and probably don't add.
2. Is there a test that will fail if the new thing is implemented wrong? If no, write the test first.
3. Does the new thing compose with existing modes/levels, or does it fight them? Fight = redesign.
4. Can a reasonable user guess what this will do from the name alone? If no, rename.

The goal isn't to have the most stuff. It's to have the right stuff, each piece doing exactly one thing, verifiable end-to-end.
