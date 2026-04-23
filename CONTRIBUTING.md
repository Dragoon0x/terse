# Contributing to terse

PRs welcome. here's how to contribute effectively.

## four kinds of contributions

### 1. new modes

add a file in `modes/` following the existing template. each mode file has:

- `# Mode: <name>` header
- `## Rules` — numbered list of what the mode does
- `## What stays normal` — preservation reminders specific to the mode
- `## Example` — before/after pair
- `## Tone` — one paragraph on voice
- `## When NOT to use`
- `## Combines with` — levels and other modes
- `## Typical reduction` — a range, ideally measured

after adding the mode file:

1. add a row to the mode catalogue in `SKILL.md`
2. add trigger phrases to `references/trigger-dictionary.md`
3. add compressed versions to each prompt in `benchmarks/corpus.json`
4. re-run `python benchmarks/runner.py` to update `results.json` and `report.md`
5. update the mode table in `README.md`

### 2. corpus expansion

more prompts = better numbers.

keep `corpus.json` human-reviewable. each entry needs:

```json
{
  "id": "cat-NN",
  "category": "code-review | debugging | architecture | learning | quick-qa",
  "prompt": "…",
  "baseline": "…",
  "responses": {
    "spartan": "…",
    "caveman": "…",
    // ... all 10 modes
  }
}
```

categories can be added. if adding a new category, update the runner's `categories` set and update `methodology.md` to reflect the corpus composition.

### 3. true tiktoken calibration

if you run the benchmark with `tiktoken` installed and network access:

```bash
pip install tiktoken
python scripts/measure.py --tiktoken benchmarks/corpus.json
```

PR a calibration note with:

- per-mode true-vs-estimated token counts
- error percentage
- conditions (text length, etc.)

this strengthens the methodology doc.

### 4. preservation rules

found an edge case where compression dropped something important? two steps:

1. add the rule to `references/preservation-rules.md`
2. add an automated check to `benchmarks/runner.py`'s `preservation_report()` function
3. add a regression prompt to `corpus.json` where the old behavior would have failed

## guidelines

- **keep SKILL.md lean.** under 500 lines total. detail goes in `modes/`, `levels/`, and `references/`.
- **pushy description in SKILL.md.** skills undertrigger by default; the description must aggressively list phrases that should invoke the skill.
- **honest numbers.** if compression is lower than claimed, update the claim. if preservation is worse, update the preservation column.
- **lowercase, casual voice in public-facing copy** (README, docs, tweet-style annotations). rules and references can be more formal.
- **no em-dashes in public copy.** use periods or commas.
- **MIT-compatible contributions only.**

## style

- markdown for everything except `corpus.json` (which is JSON) and `runner.py` / `measure.py` (which are python)
- python is stdlib-only in the benchmark suite; no runtime dependencies
- the landing page is one html file with inline CSS; avoid build steps

## testing a change before PR

1. re-run `python benchmarks/runner.py` and make sure it still produces `results.json`
2. diff `report.md` before and after your change; expected regressions should be called out in the PR description
3. read your new text out loud — if it sounds like marketing, rewrite

## questions

open an issue. for fast iteration, start with a sketch and ask for feedback before writing the full PR.
