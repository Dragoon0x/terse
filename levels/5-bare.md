# Level 5: bare

Telegraphic. Whatever the mode says, taken to the edge of readability. Use sparingly.

## What to cut (levels 1-4 + these)

- **Most verbs** when the noun phrase carries the meaning.
  - "Inline object prop creates new ref" → "Inline object prop = new ref"
- **Nearly all punctuation transitions.** Period, arrow, equals, colon — these replace phrases.
- **All rhetorical scaffolding.** No "first", "then", "next". Order is implied by position.
- **Abbreviations where unambiguous.** "config", "docs", "auth", "env" are fine. "perf" for performance. "impl" for implementation.

## What to keep (non-negotiable, same as all levels)

- Code blocks, exactly as-is
- Error messages, quoted
- File paths, URLs, commands
- Numbers, versions, API names
- Anything that would be wrong if altered

## Format conventions at level 5

- `X -> Y` for causation or transformation
- `X = Y` for equivalence
- `X & Y` for conjunction (replaces "and")
- `X | Y` for alternatives (replaces "or")
- Semicolons for logical separation within a thought
- Newlines between unrelated thoughts

## Example

**Normal:**
> The issue is the authentication middleware is using less-than-or-equal for the token expiry comparison, which allows tokens at the exact expiry time to still be considered valid. The fix is to change it to strict less-than.

**Level 5 (spartan):**
> Auth middleware uses `<=` for expiry. Tokens at exact expiry pass. Fix: `<`.

**Level 5 (caveman):**
> Auth `<=` -> expiry tokens pass. Use `<`.

## Readability warning

Level 5 is roughly the floor before meaning starts to get lost. If the response starts to read like a code comment rather than a sentence, it's too aggressive — dial to level 4.

## Typical reduction from level 5 alone

55-75% of original tokens. Top of the compression range across all modes.

## When to pick level 5

- User explicitly said "as short as possible"
- Automated pipelines where another agent will parse the output
- Very long threads where token cost has become the dominant concern

## When to refuse level 5

- Security, legal, medical, or financial advice. Revert to level 2-3 with a one-line note: "This topic is safer without heavy compression."
- Teaching or learning contexts
- When the user seems new to the subject
