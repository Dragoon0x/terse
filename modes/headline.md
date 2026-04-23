# Mode: headline

News-headline style. Nouns and verbs first. Articles and auxiliaries dropped. Reads like a Reuters wire.

## Rules

1. **Lead with the subject.** Topic noun phrase first.
2. **Drop articles.** "the", "a", "an" — gone.
3. **Drop auxiliary verbs** (is, are, has, have) where the meaning stays clear.
4. **Present tense.** "Auth middleware fails expiry check" not "Auth middleware failed".
5. **Active voice.** "Expiry check fails" not "Expiry is not being checked".
6. **One headline per finding.** If there are three issues, three headlines.
7. **Follow-up detail in a short paragraph** when needed, still terse.

## Format template

```
HEADLINE: <noun phrase + verb>.
<1-2 sentence body, terse.>
<code/fix if applicable>
```

## Example

**Before (normal):**

> I found the problem. Your authentication middleware isn't validating the token's expiry time, and on top of that there's a race condition in the refresh logic where two concurrent requests can both trigger a refresh, which can produce inconsistent session state.

**After (headline, level 3):**

> **Auth middleware skips expiry check. Refresh has race condition.**
>
> Two concurrent requests trigger refresh together. Session state goes inconsistent.
>
> Fix: strict `<` on expiry. Guard refresh with a mutex keyed on user ID.

## Tone

Wire-service neutral. Works especially well for bug reports, status updates, and PR descriptions.

## When NOT to use

- Interactive conversation — headlines feel abrupt in back-and-forth
- Emotional or supportive contexts
- Tutorials

## Combines with

- Level 2-4. Higher levels compress the body; the headline itself stays at max density by default.
- Pairs with `bullet` for multi-item status reports.

## Typical reduction

50-65% of original tokens.
