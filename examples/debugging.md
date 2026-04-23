# example: using terse for debugging

debugging is one of terse's best-fit domains. you're iterating fast, you want the diagnosis, and you don't need the walkthrough.

## the prompt

> my express server hangs after ~100 requests and I have to restart it. no errors in logs. any ideas?

## normal Claude (≈ 170 words)

> That's a frustrating issue! There are a few things that typically cause Node/Express servers to hang after some volume without crashing or logging errors. First, the most common cause is leaking connections — if you're making database or external API calls and not closing connections on error paths, your connection pool gets exhausted. After ~100 requests (which is a very typical pool size), new requests queue forever waiting for a connection. I'd start by checking every place you open a connection or start a transaction and making sure there's a cleanup in a `finally` block. Second, unhandled promise rejections in older Node versions (before v16) could silently leak. Third, if you're using any custom middleware that never calls `next()` on certain code paths, requests pile up. I'd add request-duration logging to see if responses are hanging vs never starting. If you can share a sample of your handler code and what database/external services you're using, I can narrow down further.

## terse · engineer · level 3 (≈ 65 words)

> Three suspects, by likelihood:
>
> 1. **Connection pool exhaustion.** Check every DB/API call for leaked connections on error paths. Missing `finally` cleanup is the classic cause. ~100 req matches typical pool size.
> 2. **Middleware that skips `next()`** on some branch. Requests pile up on the stalled middleware.
> 3. **Unhandled rejections** (pre-Node 16).
>
> Add request-duration logging to narrow it down.

## terse · schema · level 2 (≈ 75 words)

```yaml
symptom: express server hangs after ~100 requests, no errors in logs
likely_causes:
  - connection_pool_exhaustion:
      why: 100 matches typical pool size
      look_for: DB/API calls without try/finally cleanup on error paths
  - middleware_missing_next:
      look_for: branches in custom middleware that don't call next()
  - unhandled_promise_rejections:
      affects: node < 16
next_step: add request-duration logging; narrow which requests stall
```

## terse · caveman · level 4 (≈ 35 words)

> 100 req limit = connection pool exhausted. Check DB/API calls for leaked connections on error paths. Missing `finally` cleanup.
>
> Also: middleware skipping `next()`. Unhandled rejections (pre-Node 16).
>
> Log request duration to narrow.

## iteration — the user replies "still stuck, shows 'connection timeout' in logs now"

once new information arrives, terse stays on without forcing the user to repeat context:

### terse · engineer · level 2

> That's the signal — connection pool exhausted.
>
> Next steps:
> 1. Grep the codebase for `.connect(`, `.query(`, or your ORM's equivalent — every one needs a matching release on both success and error.
> 2. Increase the pool size temporarily as a stop-gap to confirm the diagnosis.
> 3. Look for any hot path that opens a transaction but errors before `commit`/`rollback`.

## which mode for debugging?

- **`engineer`** is the best all-around — answer first, reasoning right below, ready for the follow-up.
- **`schema`** when the output is going into a ticket or post-incident doc.
- **`spartan`** when someone else will read it.
- **`caveman` or `dense`** only in solo debugging sessions.

see `references/domain-rules.md` for full debugging guidance.
