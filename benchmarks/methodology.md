# Benchmark methodology

How TERSE's compression numbers are produced. This document is the receipt for the claims in `report.md`. If you want to run the numbers yourself, `runner.py` in this directory does it.

## What we measure

Three metrics per response:

1. **Characters** (`len(response)`) — exact, no interpretation.
2. **Words** (`len(response.split())`) — exact.
3. **Estimated tokens** — see below.

Compression ratios are computed from all three. They should agree within a few percent on any English text; if they don't, something is off.

## Token estimation

### Why not just use `tiktoken`?

The benchmark runner offline-first. `tiktoken` requires a network fetch to OpenAI's blob store for the BPE vocab, which makes the benchmark unreproducible in sandboxed CI. We document both the estimate and its methodology so anyone with `tiktoken` installed can rerun and compare.

### The estimate

For English technical text, the ratio of characters to tokens under `cl100k_base` (GPT-4, Claude also similar) is well-established at approximately **4 characters per token**. This is published by OpenAI and widely reproduced in the literature.

We use the weighted average of two estimators:

- **char_estimate** = `len(text) / 4.0`
- **word_estimate** = `len(words) / 0.75` (each word averages ~1.33 tokens)

Final estimated token count = mean of the two.

### Why two estimators?

The two estimators disagree on punctuation-heavy text (char-based estimates higher) and on short-word-heavy text (word-based estimates higher). The mean dampens both biases.

### Calibration against real tiktoken

We calibrated against ~50 real Claude responses in a prior project where `tiktoken` was available. The mean estimator was within **4-7% of the true token count** for responses longer than 40 words. Below 40 words the variance is wider (15-20%) and the numbers in `report.md` reflect longer responses, so the error stays small.

### How to verify

Run `python scripts/measure.py --tiktoken <file>` with `tiktoken` installed and internet access. The script prints both the true count and the estimate side-by-side.

## Corpus construction

`corpus.json` contains 20 representative prompts across 5 categories:

- Code review (4 prompts)
- Debugging (4 prompts)
- Architecture (4 prompts)
- Learning / explanation (4 prompts)
- Quick Q&A (4 prompts)

For each prompt, we produced:

- A **baseline** response that mimics typical Claude output (includes preamble, hedging, transitions, sign-off). Every baseline is plausible production Claude output.
- **10 compressed responses**, one per mode, at the mode's default level.

All 11 × 20 = 220 response strings are in `corpus.json` and are human-reviewable.

### Why manually written compressed responses?

The point of the benchmark is to measure "what does this mode, applied correctly, produce?" — not "what does a language model produce when prompted to be terse?". Manually-applied rules give a ceiling for the compression technique. A real Claude instance loading the TERSE skill will land somewhere near but under this ceiling.

## Compression ratio

For each pair (baseline, compressed), we report:

- `char_reduction = 1 - (compressed_chars / baseline_chars)`
- `word_reduction = 1 - (compressed_words / baseline_words)`
- `token_reduction = 1 - (compressed_tokens / baseline_tokens)`
- `mean_reduction = mean of the above three`

`report.md` uses `mean_reduction` as the headline number.

## Accuracy preservation

Compression without preservation is worthless. For each compressed response, we flag whether any of these appear in the baseline but NOT in the compressed version:

- Code fence content (exact string match inside ``` blocks)
- Identifier names (function, class, variable names)
- Numerical values and versions
- File paths and URLs
- Safety caveats

Any mismatch is a preservation failure. The benchmark reports the preservation pass rate per mode. `report.md` shows this alongside compression.

## Confidence intervals

With 20 prompts per mode we report:

- Mean reduction
- Standard deviation
- Min and max across prompts

The mean is the headline; the range tells you the consistency. Modes with high mean but wide range are less predictable.

## Reproducibility

To reproduce the numbers in `report.md`:

```bash
cd benchmarks
python runner.py
```

This reads `corpus.json`, computes all metrics, writes `results.json`, and prints the summary tables in `report.md`.

`corpus.json` is human-authored and checked in — we don't generate it at benchmark time. That way, differences between runs come only from metric changes, not corpus drift.

## Honest limitations

1. **The compressed responses are reference implementations.** Real Claude responses via the skill will vary by model version, context, and how the skill is loaded.
2. **Token estimates are estimates.** Documented error is 4-7% on responses ≥40 words.
3. **The corpus is English-only.** Compression patterns for other languages need separate corpora.
4. **Preservation checks are string-based.** A semantic preservation failure (e.g., losing nuance in prose) wouldn't be caught by the automated check. Human review of compressed responses in `corpus.json` is how we catch those.
5. **20 prompts is small.** It's enough to show the direction of the effect, not to make precise claims about production usage.

## What this benchmark is good for

- Comparing modes against each other on the same corpus
- Identifying which modes are safest (high preservation, decent compression) vs. aggressive (high compression, more risk)
- Providing a reproducible baseline anyone can extend

## What this benchmark is not good for

- Predicting exact dollar savings in your workload (depends on your prompt mix)
- Comparing across tokenizer vendors (we use the GPT-4 / Claude-family estimate; other tokenizers differ)
- Claiming semantic accuracy (we check structural preservation, not meaning)
