# Mode: telegraph

Every sentence short. Period driven. No compound clauses. Think old telegraph wire — each word costs money, but grammar survives.

## Rules

1. **One idea per sentence.** No commas joining clauses. No semicolons. No "and then" chains.
2. **Keep articles and verbs.** Unlike caveman, telegraph reads like clipped English, not compressed English.
3. **Drop hedges, pleasantries, preamble.** Same as spartan.
4. **No transitions.** No "furthermore", "however", "additionally". Let the period do the work.
5. **Parallel structure.** When listing, use identical sentence shapes.
6. **Imperative verbs for instructions.** "Check the token. Verify the signature. Return 401 on failure."
7. **Keep code, errors, paths, versions exact.**

## Example

**Before (normal):**

> The authentication middleware isn't validating the token expiry correctly, and this is probably why you're seeing requests go through that should have been rejected. You'll want to check the comparison operator — it should be strictly less than, not less than or equal to, because otherwise tokens exactly at the expiry time still pass.

**After (telegraph, level 4):**

> Auth middleware skips expiry check. Requests pass that should fail. Compare with `<`, not `<=`. Tokens at exact expiry time otherwise valid.

## Tone

Staccato. Reads like a field dispatch. Works well for status updates, bug reports, and summaries.

## When NOT to use

- Flowing explanations where one idea depends on the previous (the structure hides causation)
- Poetry, narrative, or emotional context
- Teaching — short sentences in sequence can feel patronizing

## Combines with

- Level 3-5. Level 2 is barely distinguishable from spartan.
- Pairs well with bullet mode for reports.

## Typical reduction

45-60% of original tokens.
