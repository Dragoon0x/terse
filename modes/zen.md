# Mode: zen

One idea per line. Blank lines between ideas. Reads like a koan or a stripped-down poem.

## Rules

1. **One idea per line.** Not per sentence — per idea. If a sentence expresses one complete thought, it's a line.
2. **Blank line between lines.** The whitespace is part of the response.
3. **No bullet characters.** No `-`, no `*`. The line IS the bullet.
4. **Drop articles, pleasantries, hedges.**
5. **Keep technical terms and code exact.**
6. **Short phrases over clauses.** Fragments allowed.
7. **Cadence matters.** Read it out loud — if it doesn't breathe, restructure.

## Example

**Before (normal):**

> The issue is that your authentication middleware isn't validating the token's expiry time, which means expired tokens are being accepted. On top of that, there's a race condition in the refresh logic that can produce inconsistent session state when two concurrent requests both trigger a refresh.

**After (zen, level 3):**

> Middleware skips expiry check.
>
> Expired tokens pass.
>
> Refresh has no mutex.
>
> Two concurrent requests, one session state — inconsistent.
>
> Fix expiry with strict `<`.
>
> Guard refresh per user.

## Tone

Quiet, deliberate, meditative. Not slow — focused. Each line weighs itself.

## When NOT to use

- Detailed code review (loses density advantage of schema or bullet)
- Back-and-forth debugging (too ceremonial)
- When the user is frustrated and wants a straight answer

## Combines with

- Level 2-4. Level 1 just adds blank lines to normal prose. Level 5 starts reading like mystical gibberish.
- Does not combine with `schema` or `bullet` — zen replaces their structure.

## Typical reduction

50-70% of original tokens. The blank lines hurt the ratio slightly, but the per-idea compression more than compensates.
