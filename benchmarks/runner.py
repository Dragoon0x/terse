#!/usr/bin/env python3
"""
runner.py — runs TERSE's benchmark over corpus.json.

For every prompt × every mode, computes character, word, and estimated-token
reductions vs. the baseline. Runs a preservation check for code blocks,
file paths, commands, and specific names. Writes results.json and report.md.

Usage:
    python runner.py
"""
from __future__ import annotations
import json
import re
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / "scripts"))
from measure import measure  # noqa: E402


# ---------- preservation checks ----------

CODE_FENCE = re.compile(r"```[^\n]*\n(.*?)```", re.DOTALL)
INLINE_CODE = re.compile(r"`([^`\n]+)`")


def extract_code_blocks(text: str) -> list[str]:
    """Return content of every triple-backtick block."""
    return CODE_FENCE.findall(text)


def extract_inline_code(text: str) -> list[str]:
    """Return every inline-code span."""
    return INLINE_CODE.findall(text)


def preservation_report(baseline: str, compressed: str) -> dict:
    """
    Check whether important elements of the baseline survive in the compressed form.
    Returns counts and a pass/fail flag.
    """
    # Inline code spans from baseline that should appear in compressed
    b_inline = extract_inline_code(baseline)
    preserved_inline = sum(1 for snippet in b_inline if f"`{snippet}`" in compressed)

    # Code-block tokens (at least one meaningful line from each baseline block
    # should appear somewhere in compressed, even if reformatted)
    b_blocks = extract_code_blocks(baseline)
    preserved_blocks = 0
    for block in b_blocks:
        # Use the most substantive line as a proxy
        lines = [ln.strip() for ln in block.splitlines() if ln.strip()]
        if not lines:
            preserved_blocks += 1  # empty block = vacuously preserved
            continue
        # Pick the longest line as the fingerprint
        fingerprint = max(lines, key=len)
        if fingerprint in compressed:
            preserved_blocks += 1

    # Specific identifiers we seeded across the corpus - lightweight check
    identifiers = [
        "useMemo", "useCallback", "useEffect",
        "process.memoryUsage", "clinic.js",
        "loadFromSource",
        "Access-Control-Allow-Origin", "CORSMiddleware",
        "rack-cors", "cors",
        "DynamoDB", "Postgres", "PostgreSQL",
        "lsof", "netstat", "taskkill",
        "git branch -a",
        "G1", "ZGC", "Shenandoah",
        "Clerk", "Auth0", "Supabase Auth", "WorkOS",
    ]
    expected_ids = [i for i in identifiers if i in baseline]
    preserved_ids = sum(1 for i in expected_ids if i in compressed)

    pass_inline = preserved_inline == len(b_inline)
    pass_blocks = preserved_blocks == len(b_blocks)
    pass_ids = preserved_ids == len(expected_ids)

    return {
        "inline_code": {"expected": len(b_inline), "preserved": preserved_inline, "pass": pass_inline},
        "code_blocks": {"expected": len(b_blocks), "preserved": preserved_blocks, "pass": pass_blocks},
        "identifiers": {"expected": len(expected_ids), "preserved": preserved_ids, "pass": pass_ids},
        "overall_pass": pass_inline and pass_blocks and pass_ids,
    }


# ---------- benchmark runner ----------

def run():
    corpus_path = HERE / "corpus.json"
    corpus = json.loads(corpus_path.read_text())

    # Collect per-mode metrics
    per_mode: dict[str, list[dict]] = {}
    per_prompt: list[dict] = []

    for prompt_entry in corpus:
        baseline = prompt_entry["baseline"]
        bm = measure(baseline)
        prompt_summary = {
            "id": prompt_entry["id"],
            "category": prompt_entry["category"],
            "baseline": bm,
            "modes": {},
        }

        for mode_name, compressed in prompt_entry["responses"].items():
            cm = measure(compressed)
            # Reduction ratios
            char_red = 1 - (cm["chars"] / bm["chars"]) if bm["chars"] else 0
            word_red = 1 - (cm["words"] / bm["words"]) if bm["words"] else 0
            tok_red = 1 - (cm["token_estimate"] / bm["token_estimate"]) if bm["token_estimate"] else 0
            mean_red = (char_red + word_red + tok_red) / 3

            preservation = preservation_report(baseline, compressed)

            mode_record = {
                "compressed": cm,
                "char_reduction": round(char_red, 4),
                "word_reduction": round(word_red, 4),
                "token_reduction": round(tok_red, 4),
                "mean_reduction": round(mean_red, 4),
                "preservation": preservation,
            }
            prompt_summary["modes"][mode_name] = mode_record
            per_mode.setdefault(mode_name, []).append({
                "prompt_id": prompt_entry["id"],
                **mode_record,
            })

        per_prompt.append(prompt_summary)

    # Per-mode aggregates
    mode_aggregates = {}
    for mode, rows in per_mode.items():
        char_reds = [r["char_reduction"] for r in rows]
        word_reds = [r["word_reduction"] for r in rows]
        tok_reds = [r["token_reduction"] for r in rows]
        mean_reds = [r["mean_reduction"] for r in rows]
        pass_count = sum(1 for r in rows if r["preservation"]["overall_pass"])

        mode_aggregates[mode] = {
            "n": len(rows),
            "char_reduction_mean": round(statistics.mean(char_reds), 4),
            "char_reduction_stdev": round(statistics.stdev(char_reds), 4) if len(char_reds) > 1 else 0,
            "word_reduction_mean": round(statistics.mean(word_reds), 4),
            "word_reduction_stdev": round(statistics.stdev(word_reds), 4) if len(word_reds) > 1 else 0,
            "token_reduction_mean": round(statistics.mean(tok_reds), 4),
            "token_reduction_stdev": round(statistics.stdev(tok_reds), 4) if len(tok_reds) > 1 else 0,
            "mean_reduction": round(statistics.mean(mean_reds), 4),
            "mean_reduction_min": round(min(mean_reds), 4),
            "mean_reduction_max": round(max(mean_reds), 4),
            "preservation_pass_rate": round(pass_count / len(rows), 4),
        }

    results = {
        "corpus_size": len(corpus),
        "modes": sorted(per_mode.keys()),
        "aggregates": mode_aggregates,
        "per_prompt": per_prompt,
    }

    (HERE / "results.json").write_text(json.dumps(results, indent=2))
    print(f"wrote {HERE / 'results.json'}")

    # Also write a human-readable markdown report
    write_report(results)


def pct(x: float) -> str:
    return f"{x * 100:.1f}%"


def write_report(results: dict):
    lines = []
    lines.append("# TERSE benchmark report")
    lines.append("")
    lines.append(f"Corpus: **{results['corpus_size']} prompts** across 5 categories (code review, debugging, architecture, learning, quick Q&A).")
    lines.append("")
    lines.append(f"Modes measured: **{', '.join(results['modes'])}**")
    lines.append("")
    lines.append("Metrics: character reduction, word reduction, estimated-token reduction (see `methodology.md` for the estimator). Preservation pass rate = fraction of prompts where inline code, code blocks, and seeded identifiers all survived compression.")
    lines.append("")
    lines.append("## Headline results")
    lines.append("")
    lines.append("| Mode | Mean reduction | Min | Max | Preservation pass |")
    lines.append("|---|---|---|---|---|")
    # Sort modes by mean_reduction descending
    sorted_modes = sorted(results["aggregates"].items(), key=lambda kv: -kv[1]["mean_reduction"])
    for mode, agg in sorted_modes:
        lines.append(
            f"| `{mode}` | **{pct(agg['mean_reduction'])}** | "
            f"{pct(agg['mean_reduction_min'])} | {pct(agg['mean_reduction_max'])} | "
            f"{pct(agg['preservation_pass_rate'])} |"
        )
    lines.append("")
    lines.append("## Per-metric breakdown")
    lines.append("")
    lines.append("| Mode | Char reduction | Word reduction | Token reduction |")
    lines.append("|---|---|---|---|")
    for mode, agg in sorted_modes:
        lines.append(
            f"| `{mode}` | {pct(agg['char_reduction_mean'])} ± {pct(agg['char_reduction_stdev'])} | "
            f"{pct(agg['word_reduction_mean'])} ± {pct(agg['word_reduction_stdev'])} | "
            f"{pct(agg['token_reduction_mean'])} ± {pct(agg['token_reduction_stdev'])} |"
        )
    lines.append("")
    lines.append("## Per-category view")
    lines.append("")
    categories = {"code-review", "debugging", "architecture", "learning", "quick-qa"}
    by_cat: dict[str, dict[str, list[float]]] = {c: {} for c in categories}
    for prompt in results["per_prompt"]:
        cat = prompt["category"]
        for mode, rec in prompt["modes"].items():
            by_cat[cat].setdefault(mode, []).append(rec["mean_reduction"])
    for cat in sorted(categories):
        lines.append(f"### {cat}")
        lines.append("")
        lines.append("| Mode | Mean reduction |")
        lines.append("|---|---|")
        mode_means = sorted(
            ((m, statistics.mean(v)) for m, v in by_cat[cat].items()),
            key=lambda kv: -kv[1],
        )
        for mode, m in mode_means:
            lines.append(f"| `{mode}` | {pct(m)} |")
        lines.append("")

    lines.append("## How to reproduce")
    lines.append("")
    lines.append("```bash")
    lines.append("cd benchmarks")
    lines.append("python runner.py")
    lines.append("```")
    lines.append("")
    lines.append("Reads `corpus.json`, writes `results.json`, regenerates this report.")
    lines.append("")
    lines.append("See `methodology.md` for the full measurement methodology, including honest limitations.")

    (HERE / "report.md").write_text("\n".join(lines) + "\n")
    print(f"wrote {HERE / 'report.md'}")


if __name__ == "__main__":
    run()
