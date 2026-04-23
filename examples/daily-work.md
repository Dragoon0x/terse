# example: terse for daily work

standups, status updates, slack replies, ticket comments. these are terse's natural habitat — the audience is colleagues who have context, the goal is signal not exposition, and the volume is high.

## scenario 1: weekly status update

### prompt
> write my weekly status update. I finished the auth migration, I'm working on the rate limiter rewrite, and I'm blocked waiting for infra to provision the new redis cluster.

### terse · bullet · level 2

> **Done**
> - Auth migration — shipped to production, no regressions after 72h
>
> **In progress**
> - Rate limiter rewrite — ~60% done, ETA end of week
>
> **Blocked**
> - Redis cluster provisioning (waiting on infra) — gating the rate limiter rollout

### terse · headline · level 2

> **Auth migration shipped. Rate limiter rewrite in progress. Blocked on redis cluster.**
>
> - Auth: live for 72h, no regressions
> - Rate limiter: ~60% complete, end-of-week ETA
> - Redis: waiting on infra; gates rate limiter rollout

## scenario 2: slack reply to a question

### prompt
> someone in #eng asked "hey, is the flakiness on the CI workflow a known issue?" — draft a quick reply

### terse · engineer · level 2

> Yes. Known flake in the integration test suite — intermittent timeout on the postgres fixture startup. Tracking in issue #1423.
>
> Retry usually passes. Fix is in review.

### terse · telegraph · level 3

> Known issue. Flake in integration tests. Postgres fixture startup timeout. Tracked in #1423. Retry usually passes. Fix in review.

## scenario 3: ticket comment

### prompt
> comment on this ticket explaining why we're closing it as won't-fix: the feature request doesn't align with the product direction and the team has higher-priority work

### terse · spartan · level 2

> Closing as won't-fix. The request doesn't fit the current product direction, and the team's next quarter is committed to other priorities. If the use case becomes more central over the next planning cycle, please reopen and we'll reassess.
>
> Thanks for filing — happy to discuss further in DM if useful.

note: terse doesn't strip politeness from customer-facing or cross-team writing. social tone is part of the signal here; it's not filler.

## scenario 4: PR description

### prompt
> I just added caching to the user lookup endpoint using redis with a 5-minute TTL. the cache is invalidated on user updates via a pubsub. draft the PR description.

### terse · schema · level 2

```yaml
summary: add redis-backed cache to user lookup endpoint
changes:
  - cache GET /users/:id with 5-minute TTL
  - invalidate on user update via redis pubsub
  - add cache-hit metric to observability
why: p99 latency on /users/:id is dominated by DB lookup
risk: stale reads during pubsub lag (bounded by ttl)
testing:
  - unit tests for cache hit/miss paths
  - integration test for pubsub invalidation
  - load test showed p99 drop from 120ms to 18ms
```

## which modes for daily work?

- **`bullet`** for standups. standard structure, scannable.
- **`headline`** for status updates. one-line summary plus detail.
- **`engineer`** for quick slack replies. direct, no ceremony.
- **`schema`** for PR descriptions and tickets — they often have implicit fields anyway.
- **`spartan` · level 1–2** for customer-facing or cross-team comments — preserves politeness while cutting filler.
