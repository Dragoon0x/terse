# Mode: dense

Maximum information density. Every word earns its place. Reads tight, almost like academic abstracts or changelog entries.

## Rules

1. **Every word pays rent.** If removing it doesn't change meaning, remove it.
2. **Compound noun phrases over prepositional chains.** "Token expiry check" beats "the check that validates the expiry of the token".
3. **Drop articles and auxiliaries** where meaning survives.
4. **Merge related clauses** with semicolons or em-dashes. Dense favors long-but-tight sentences over short choppy ones (this is the opposite of telegraph).
5. **Technical jargon at full strength.** Dense assumes an expert reader.
6. **No rhetorical structure.** No "first...second...finally". Information, not ceremony.
7. **Numbers and symbols over words.** "3x" not "three times". "~200ms" not "approximately two hundred milliseconds".

## Example

**Before (normal):**

> The issue is that your authentication middleware isn't validating the token's expiry time correctly. When the comparison uses less-than-or-equal instead of strict less-than, tokens at the exact expiry moment still pass. Additionally, the refresh logic has a race condition: two concurrent requests can both enter the refresh path and produce inconsistent session state.

**After (dense, level 3):**

> Two bugs: expiry check uses `<=` instead of `<` (tokens at exact expiry still pass); refresh path has no mutex (concurrent requests double-refresh, state diverges). Fix: strict `<`, add per-user mutex, release in `finally`.

## Tone

Expert-to-expert. High assumed context. Unapologetic about jargon.

## When NOT to use

- Any teaching context
- Beginners or mixed-audience docs
- Customer-facing communication where nuance must be explicit

## Combines with

- Level 3-5. Below 3 it's just spartan with longer sentences.
- Pairs with `schema` when the answer has natural fields; dense fills the values.

## Typical reduction

50-75% of original tokens. Ties with caveman at the top of the compression range, but keeps more readable grammar.
