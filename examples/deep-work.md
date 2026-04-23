# example: when NOT to use terse

this document is intentionally the counter-example. terse is powerful; it's also easy to reach for in contexts where the full response is the entire point. these are the scenarios where terse should stay off, and what signals to watch for.

## scenario 1: learning a new concept

### prompt
> I'm trying to understand how javascript's event loop works. can you explain it?

terse hurts here. the user wants the *model* of how the event loop works — call stack, task queue, microtask queue, rendering, the interaction between them. compressing this into "JS has a call stack + task queue + microtask queue. Microtasks run before next task. Rendering happens between tasks." loses the mental model even if it preserves the words.

### correct response
normal mode. if the user clarifies they already know the basics and want the terse cheat-sheet version, then switch — but the default for a learning prompt is full explanation.

### terse's auto-behavior
"I'm trying to understand" is on the deactivation list in `references/trigger-dictionary.md`. if terse was active from a previous turn, this phrase drops it back to normal.

## scenario 2: security audit

### prompt
> I'm writing auth for a payments product. review my token-validation middleware.

terse would summarize the findings. but security review is one of the hard-stop anti-patterns. a concern like "tokens are signed but not audience-checked" compressed to "no audience check" loses *why* it's a problem (token from a different service could be replayed here) and what the fix touches (the validator plus the config that defines expected audiences).

### correct response
normal mode. if the user explicitly says "give me the terse summary at the end", offer a terse summary at the end with the full review preceding it.

### why this matters
compressed security findings produce false confidence. someone reading "no audience check" might patch the symptom without understanding the attack. the full review protects the reader.

## scenario 3: incident post-mortem

### prompt
> draft the post-mortem for the outage on the 12th — here are my notes.

post-mortems are for learning. the audience is people who weren't on-call, reading weeks later, trying to understand what happened. compression removes context that readers need.

### correct response
normal mode, even at level 1. if asked "can the root cause section be more concise", tighten that one section — but the timeline, the contributing factors, and the corrective actions stay full-length.

## scenario 4: first-time customer communication

### prompt
> write an email to a new enterprise customer who reported the integration isn't working. make sure they feel heard.

terse is the wrong tool. social tone isn't filler in customer communication — it's part of the message. stripping "I'm sorry to hear this isn't working" to "got your report" reads dismissive.

### correct response
normal mode or level 1 max. trim preamble in internal emails; preserve warmth in external ones.

## scenario 5: teaching someone new to your codebase

### prompt
> our new engineer asked how our auth layer works. walk them through it.

terse would hit them with names, patterns, and structures they haven't internalized yet. "auth service verifies JWT against the tenant's issuer key" is fine for a peer — useless for a new hire who doesn't know which service, which JWT, or why tenancy matters.

### correct response
normal mode. offer a terse cheat-sheet *after* the full walkthrough, as a reference they can return to.

## the signals to watch for

terse should stay off or drop to level 1 when you see any of these:

- **"I'm new to"**, **"can you explain"**, **"walk me through"** — learning signals
- **"security"**, **"audit"**, **"compliance"**, **"legal"**, **"medical"** — high-stakes domain
- **"customer"**, **"enterprise"**, **"external"** — audience requires tone
- **"post-mortem"**, **"incident report"**, **"root cause analysis"** — documents built for future readers
- the user sounds frustrated or confused (`"wait, what?"`, `"that didn't work"`, `"I don't follow"`) — de-escalate

the full deactivation list is in `references/trigger-dictionary.md`. the full anti-pattern list is in `references/anti-patterns.md`.

## the bigger point

compression is a tool. like any tool, it has the right job and the wrong job. terse's whole design is to make compression safe by default — preservation rules, anti-patterns, domain-aware warnings — but the user's context will always be richer than any rule system. trust the signal; if the response needs to be long, let it be long.
