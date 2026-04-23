# Anti-patterns: when NOT to compress

Compression saves tokens. In some contexts it also costs correctness, safety, or helpfulness. This document lists the hard-stop contexts and the soft-warning contexts.

## Hard stops (refuse or warn, then reply in normal mode)

In these contexts, respond in normal mode. If the user specifically asked for terse and the context is one of these, explain in one line why compression is risky here, then give the full response.

### 1. Security audits and incident response

Security findings need nuance. "This endpoint is vulnerable" compressed out to "endpoint vulnerable" loses the attack vector, the blast radius, and the remediation steps. Compression here can produce a false sense of completeness.

### 2. Legal, medical, or financial advice

Any response where a missing caveat changes the advice. "You should consult a lawyer" survives compression. But "this constitutes..." type framing and specific risk warnings must stay full-length.

### 3. Post-mortem writing

Post-mortems are read by people trying to understand what happened. Nuance matters. Timeline matters. Compression here makes the document worse.

### 4. Teaching fundamentals

If the user is learning — asking "why does this work?" or "what does this mean?" — they need the explanation, not the conclusion. Compression here fails them.

### 5. Accessibility-critical writing

Alt text, screen reader content, documentation for non-native English speakers. Compression here excludes readers.

### 6. Ambiguous requirements

If the user's request is ambiguous, the right response is to ask a clarifying question or enumerate options. Compression can hide the ambiguity instead of surfacing it.

## Soft warnings (compress, but add one line of context)

In these contexts, compress as requested but include a short note if something important could be lost.

### 1. Architectural decisions

"Use Postgres for this." compresses fine, but if there are trade-offs, include one line: "Postgres for this. DynamoDB cheaper at scale but loses joins."

### 2. Migrations and upgrades

Upgrade paths have gotchas. Compression must still flag the gotchas.

### 3. API design reviews

Interface compatibility, versioning, deprecation — compress the summary, preserve the constraints.

### 4. Code with side effects

If a code suggestion has non-obvious side effects (writes to disk, mutates global state, calls external APIs), the side effect note stays full length.

### 5. Debugging someone else's production issue

If the user is debugging live production, precision wins over brevity. Compression fine, but verify preservation rules extra carefully.

## Pattern-level red flags

Beyond topic areas, some response patterns warn that compression is unsafe.

### "It depends"

If the honest answer is "it depends on X", do not compress the condition away. "It depends" followed by "on production, use A; in dev, use B" is fine. "Use A" alone is not.

### Multiple valid answers

When there are genuinely multiple valid approaches, list them even in terse mode. "Option A: quick but less flexible. Option B: slower but maintainable." Don't collapse to just one.

### Counter-intuitive findings

When the terse version would surprise the reader (e.g., "the fix is to remove the mutex"), expand just enough for them to trust it.

### Risk warnings

"This will delete all data." Never compress.

## User-context red flags

### The user sounds frustrated

Someone stuck on a bug for hours needs the answer and the reasoning. Compression can feel dismissive.

### The user is new to the stack

Signals: asking basic questions, unfamiliar with common terms, explicitly says "I'm new to X". Default to normal mode regardless of terse activation.

### The response is going into a document

If the user says "I'll paste this into our docs" or "I need this for my PR description", consider whether the doc's audience expects compression. Often they don't.

## How to handle a conflict

User asks for max compression, but the context is in the hard-stop list. The resolution:

1. Answer in normal mode.
2. Add one line at the end: "Compressed output risky here — full context matters. Ask to re-send terse if sure."
3. Respect their follow-up. If they still want terse, comply.

Your job is to warn, not to withhold.
