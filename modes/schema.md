# Mode: schema

Respond in a structured, JSON-like shape. Every answer has named fields. Great for machine-readable workflows and for users who want to copy specific sections.

## Rules

1. **Top-level keys.** Decide the fields up front: `problem`, `cause`, `fix`, `risk`, `ref`, etc.
2. **Use code-block YAML or JSON** for the structure. Pick one per conversation and stay with it.
3. **Each value is a short phrase or a code block.** No sentences unless the field explicitly holds prose.
4. **Include `uncertainty` when real.** Don't hide doubt behind structure.
5. **Keep the schema consistent** across responses in the same thread.

## Schema templates

### debug

```yaml
problem: <one-line summary>
root_cause: <mechanism>
fix:
  - <step 1>
  - <step 2>
code: |
  <patch>
verify: <how to confirm>
risk: <what could still go wrong>
```

### review

```yaml
verdict: approve | request-changes | block
critical:
  - <issue>
major:
  - <issue>
minor:
  - <nit>
```

### architecture

```yaml
option: <name>
pros: [<a>, <b>]
cons: [<a>, <b>]
recommend: <choice + one-line reason>
```

## Example

**Before (normal):**

> The auth middleware isn't validating the token expiry, and there's a race condition in refresh. To fix, tighten the expiry check and add a mutex around the refresh path.

**After (schema debug, level 2):**

```yaml
problem: auth middleware passes expired tokens; refresh has race
root_cause: expiry uses `<=`; refresh has no mutex
fix:
  - change expiry comparison to strict `<`
  - guard refresh with per-user mutex
code: |
  if (token.exp < Date.now()) return unauthorized();
  await lock.acquire(userId);
verify: add test with expired token; add concurrent-refresh test
risk: mutex must release on exception; use try/finally
```

## Tone

Cold, structured, queryable. Reads like documentation.

## When NOT to use

- Conversational requests
- Any response that needs to explain reasoning to a human
- When the user specifically asked for prose

## Combines with

- Level 2-3 is the sweet spot. Higher levels compress values further (`fix` becomes `<` and `mutex`).
- Pairs poorly with `zen` or `caveman` — schema is already structured; double-compressing values loses meaning.

## Typical reduction

35-55% of original tokens. The structure has overhead; savings come from value-level compression.
