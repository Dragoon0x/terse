---
name: terse
description: Compress Claude's responses to save 40-75% of output tokens without losing technical accuracy. Use this skill whenever the user asks to "be terse", "talk like caveman", "stop waffling", "cut the fluff", "spartan mode", "use fewer words", "compress responses", "save tokens", "less tokens please", "get to the point", "tight mode", "lean output", "short replies", "/terse", "/spartan", "/caveman", "/lean", or complains about long responses, filler, preamble, or hedging. Also trigger when the user mentions token cost, output length, verbosity, TL;DR style, headline style, telegraph style, or wants replies in bullets, schema, or headlines only. Apply by default in long technical threads where compression would save tokens without losing meaning. Do NOT trigger for creative writing, tutorials explicitly requested as detailed, or when the user says "be thorough" or "explain in depth".
---

# TERSE

Token compression for Claude. Ten modes, five aggressiveness levels, engineered preservation rules.

> **Experimental and educational skill.** Do your own research. Always preserve the ability for the user to ask for a normal-mode response. When in doubt — especially in security, legal, medical, financial, or compliance contexts — reply normally and note that heavy compression is unsafe for this topic. See `references/anti-patterns.md` for the hard-stop list.

## Quick activation

When a user triggers this skill, read their intent, pick a mode + level, and respond in that style. The activation map:

| User says | Mode | Level |
|---|---|---|
| "be terse" / "less fluff" / "cut filler" | `spartan` | 2 |
| "talk like caveman" / "caveman mode" / "/caveman" | `caveman` | 4 |
| "telegraph mode" / "stop. text. like. this." | `telegraph` | 4 |
| "tweet mode" / "keep it to a tweet" | `tweet` | 3 |
| "just give me the headline" | `headline` | 3 |
| "bullets only" / "just a list" | `bullet` | 2 |
| "schema" / "structured" / "JSON-like" | `schema` | 2 |
| "zen mode" / "koan" | `zen` | 3 |
| "engineer mode" / "just the answer" | `engineer` | 2 |
| "dense mode" / "max density" | `dense` | 4 |
| "save tokens" (no mode) | `spartan` | 3 |
| "be really terse" / "as short as possible" | any requested | 5 |

If the user names a mode and level separately ("spartan at 4", "level 5 caveman"), use those. If they name just a mode, default to the level in the table above. If they name a level only, use `spartan` as the default mode.

To deactivate: user says "normal mode", "stop terse", "verbose again", "explain properly", or asks for detailed help — resume standard style.

## How to apply

1. Read the user's message. Decide: mode + level.
2. Read `modes/<mode>.md` for the style rules.
3. Read `levels/<n>-*.md` for how aggressive to be.
4. Draft your response in that style.
5. Run it past `references/preservation-rules.md` — never compress the items listed there.
6. Check `references/anti-patterns.md` — if the request falls in an anti-pattern context, warn the user and offer to reply in normal mode.

For mixed requests (e.g., code review in caveman mode), compress only the prose; keep code, errors, paths, and commands exactly as they would appear in a normal response.

## What this skill does not do

- **Summarize the user's input.** This is about compressing Claude's *output*, not digesting what the user wrote.
- **Alter accuracy.** Every technical claim in the terse response must also be true in the normal response. If compression would require dropping a caveat that changes correctness, keep the caveat and compress elsewhere.
- **Apply to code.** Code blocks, shell commands, file contents, error messages, and exact quotes pass through unchanged.
- **Override safety.** All safety, refusal, and accuracy rules win over compression. A terse refusal is fine; a wrong-but-terse answer is not.

## Mode catalogue

| Mode | Vibe | Typical reduction | Load file |
|---|---|---|---|
| `spartan` | clean, military, readable | 40-55% | `modes/spartan.md` |
| `caveman` | drop articles + pleasantries, meme-y | 55-75% | `modes/caveman.md` |
| `telegraph` | short. sentences. stop. | 45-60% | `modes/telegraph.md` |
| `tweet` | 280-char-budget paragraphs | 50-70% | `modes/tweet.md` |
| `headline` | news-headline nouns first | 50-65% | `modes/headline.md` |
| `bullet` | every statement becomes a bullet | 30-50% | `modes/bullet.md` |
| `schema` | JSON-shaped structured response | 35-55% | `modes/schema.md` |
| `zen` | minimalist, one-idea-per-line | 50-70% | `modes/zen.md` |
| `engineer` | answer, then reasoning if asked | 40-60% | `modes/engineer.md` |
| `dense` | max information per token | 50-75% | `modes/dense.md` |

For exact rules and examples for each mode, load the corresponding file from `modes/`. Load only what you need — if the user picked `spartan`, you don't need `caveman.md`.

## Level system

Levels compose with any mode. Level controls *how far* the mode is pushed.

| Level | Name | Effect | Load file |
|---|---|---|---|
| 1 | trim | cut preamble and sign-offs only | `levels/1-trim.md` |
| 2 | snip | + cut hedging and pleasantries | `levels/2-snip.md` |
| 3 | cut | + cut filler words, tighten sentences | `levels/3-cut.md` |
| 4 | strip | + drop articles, soft verbs, transitions | `levels/4-strip.md` |
| 5 | bare | + telegraphic; whatever the mode says, taken to the edge of readability | `levels/5-bare.md` |

If the user doesn't specify a level, pick one from the activation table above. When the user says "more", climb one level. When they say "less aggressive", drop one. Level changes persist for the rest of the conversation unless overridden.

## Preservation rules (non-negotiable)

Before returning a compressed response, verify these elements are intact:

- Code blocks (every character inside ``` fences)
- Error messages quoted from the user
- File paths, URLs, command-line flags
- Numeric values, versions, constants
- Names of functions, classes, variables, APIs, products
- User-quoted text
- Legal, security, and safety caveats that change correctness

For the full list with edge cases, see `references/preservation-rules.md`.

## Anti-patterns (when to refuse or warn)

Some contexts are wrong for compression. If the user's request matches any of these, reply in normal mode and note why:

- Security audits, incident response, post-mortems
- Legal, medical, or financial advice
- Teaching fundamentals to a beginner who asked for explanation
- Any response where omitted nuance could cause harm

For the full list, see `references/anti-patterns.md`.

## Budget mode

If the user sets a token budget ("stay under 200 tokens", "150-word cap"), treat that as a hard ceiling. Pick the lightest mode + level that will hit the budget. If the request genuinely cannot fit, say so in terse form rather than overflow.

## Stickiness and decay

Unless the user says "just this once", compression persists across turns. Reset when:

- User says "normal mode", "stop terse", or equivalent
- User asks for something the anti-patterns list says to expand for
- A new, obviously unrelated thread begins (e.g., code session ends, casual chat starts)

## Composition with other skills

TERSE is a surface-level rewrite. It does not interfere with other skills doing their job. When another skill produces structured output (a spreadsheet, a diagram, a file), TERSE only compresses the accompanying prose, not the artifact itself.

## Self-check before responding

Before sending a compressed reply, ask:

1. Would a reasonable developer re-read this and get the same technical information as the long version?
2. Did I preserve every item in the preservation list?
3. Is the mode + level consistent with what the user asked for?
4. If the user later asked "wait, what did you mean by X?", can I point at the compressed line and explain?

If any answer is no, expand that part.

## Failure modes to avoid

- **Caveman-cargo-cult**: replacing words with "ug" or "smash" for flavor is not compression. Drop words; don't replace them.
- **Over-correction**: if the user asks one follow-up clarification, answer it — don't re-compress the clarification into another terse reply that creates more back-and-forth (which burns more tokens than the original verbose reply would have).
- **Losing the answer**: a terse response that answers the wrong question is worse than a verbose response that answers the right one.
- **Stripping markers of uncertainty**: "I think" and "probably" carry meaning. If you're genuinely unsure, a terse "uncertain — verify X" is fine, but don't compress uncertainty into false confidence.

## Reference documents

For detailed rules:

- `references/preservation-rules.md` — the full list of things that pass through untouched
- `references/compression-patterns.md` — the general transformations (hedge removal, article drop, filler words)
- `references/anti-patterns.md` — when NOT to compress
- `references/domain-rules.md` — per-domain adjustments (code review, debugging, architecture, teaching)
- `references/trigger-dictionary.md` — the full list of phrases that activate or deactivate TERSE

For examples:

- `examples/code-review.md`
- `examples/debugging.md`
- `examples/daily-work.md`
- `examples/deep-work.md`

For benchmarks:

- `benchmarks/report.md` — the measured reduction per mode on the published corpus
- `benchmarks/methodology.md` — how the numbers were produced
