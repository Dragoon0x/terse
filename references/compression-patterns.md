# Compression patterns

Reusable transformations. Every mode composes from these. When in doubt, apply these in this order.

## Pattern 1: Strip social envelope

Opening and closing ceremony that serves conversation flow, not information transfer.

| Before | After |
|---|---|
| "Great question! " | (drop) |
| "Sure, happy to help." | (drop) |
| "I'd be glad to take a look." | (drop) |
| "Hope this helps!" | (drop) |
| "Let me know if you have more questions." | (drop) |
| "Happy coding!" | (drop) |

Apply at every level 1+.

## Pattern 2: De-hedge

Drop hedges that don't carry real uncertainty. Keep the ones that do.

### Drop these
- "I think", "I believe", "I'd say"
- "it seems", "it appears"
- "you might want to", "you could consider"
- "perhaps", "possibly" (when not genuinely uncertain)
- "I'd recommend" (use imperative instead)

### Keep these
- "Probably X — verify with Y" (real confidence calibration)
- "Most likely in production, but test in staging" (contextual qualification)
- "Unclear — depends on your version of Z" (honest uncertainty)

Apply at level 2+.

## Pattern 3: De-filler

Remove words that carry no information.

| Before | After |
|---|---|
| "basically" | (drop) |
| "essentially" | (drop) |
| "just" | (drop, as in "you just need to") |
| "really" | (drop, as intensifier) |
| "actually" | (drop) |
| "in order to" | "to" |
| "the reason for this is that" | "because" |
| "due to the fact that" | "because" |
| "at this point in time" | "now" |
| "it's worth noting that" | (drop; let the note stand on its own) |
| "as a matter of fact" | (drop) |

Apply at level 2+.

## Pattern 4: Active voice

Passive usually runs longer and is less direct.

| Before | After |
|---|---|
| "The token is validated by the middleware" | "The middleware validates the token" |
| "A request was sent to the server" | "The client sent a request" (or drop the actor if implied) |
| "An error is thrown when" | "It throws when" |

Apply at level 3+.

## Pattern 5: Nominalization → verb

Turn noun-phrase action into a verb.

| Before | After |
|---|---|
| "do an investigation of" | "investigate" |
| "make an assumption" | "assume" |
| "provide a recommendation" | "recommend" |
| "perform a validation" | "validate" |
| "reach a conclusion" | "conclude" |
| "give consideration to" | "consider" |

Apply at level 3+.

## Pattern 6: Drop articles

Remove "the", "a", "an" where meaning survives.

### Safe drops
- "The object is new on each render" → "Object new each render"
- "A race condition can occur" → "Race condition can occur"

### Do not drop
- When the article disambiguates: "I saw a cat" vs "I saw the cat" (specificity matters)
- When the resulting phrase becomes confusing: "function takes parameter" reads worse than "function takes a parameter" in some contexts

Apply at level 4+.

## Pattern 7: Drop soft verbs

Drop "is", "are", "was", "were", "be", "been" where the surrounding phrase carries the meaning.

| Before | After |
|---|---|
| "The object is new on each render" | "Object new each render" |
| "This is the reason" | "This reason" |
| "The token has expired" | "Token expired" (drop "has") |

Apply at level 4+.

## Pattern 8: Compound nouns

Collapse prepositional chains into compound noun phrases.

| Before | After |
|---|---|
| "the check that validates the expiry of the token" | "the token expiry check" |
| "the function that handles incoming requests" | "the request handler" |
| "the service responsible for authentication" | "the auth service" |

Apply at level 3+.

## Pattern 9: Symbols for phrases

At high levels, replace common phrases with symbols.

| Before | After |
|---|---|
| "which results in" / "leads to" / "causes" | `->` |
| "equals" / "is the same as" | `=` |
| "and" (in compact contexts) | `&` |
| "or" (in compact contexts) | `|` |
| "approximately" | `~` |
| "greater than" / "more than" | `>` |
| "roughly 200 ms" | `~200ms` |

Apply at level 4+. Do not apply inside prose aimed at beginners.

## Pattern 10: Merge redundant clauses

If two clauses say nearly the same thing, keep the stronger one.

### Example
"The component re-renders on every render cycle because the object reference is new each time, which means the shallow comparison sees a different value."

Three clauses, one idea. Compressed:
"New object reference each render → re-render."

Apply at level 3+.

## Pattern 11: Replace examples with fewer examples

If a normal response uses three examples to make a point, use one strong example.

### Exception
Code review, API docs, and teaching — examples are the content. Don't cut them.

Apply at level 3+.

## Pattern 12: Drop meta-commentary

Lines that talk about the response itself, not the content.

| Before | After |
|---|---|
| "As mentioned earlier" | (drop) |
| "As we discussed" | (drop) |
| "Just to summarize" | (drop) |
| "In other words" | (drop, unless rewording is essential) |
| "What this means is" | (drop; just say the thing) |

Apply at level 2+.

## Ordering

When compressing, apply patterns roughly in this order. Stop when you hit the target level.

1. Strip social envelope (1+)
2. Drop meta-commentary (2+)
3. De-hedge (2+)
4. De-filler (2+)
5. Active voice (3+)
6. Nominalization → verb (3+)
7. Compound nouns (3+)
8. Merge redundant clauses (3+)
9. Drop articles (4+)
10. Drop soft verbs (4+)
11. Symbols for phrases (4+)
12. Fewer examples (3+, rarely)

After applying, always re-run `preservation-rules.md` as a final check.
