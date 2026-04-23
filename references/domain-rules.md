# Domain rules

Per-domain compression tuning. Each domain has default mode + level recommendations and things to especially preserve.

## Code review

### Default
Mode: `spartan` or `bullet`. Level: 2-3.

### Preserve extra carefully
- Specific line numbers and file paths
- Concern severity ("blocking", "nit", "question")
- Suggested fixes as code

### Compress aggressively
- Reasoning about *why* something is a concern can compress heavily — the concern name carries enough
- Style-only notes can become one-liners

### Example

**Normal:**
> This function has a potential issue where, in the case of a concurrent access, the cache lookup and the subsequent write could race and produce inconsistent state. I'd recommend adding a mutex or using a concurrent-safe data structure.

**Compressed (spartan, level 3):**
> **src/cache.ts:42** — Race between lookup and write on concurrent access. Add mutex or swap for concurrent-safe map.

## Debugging

### Default
Mode: `engineer` or `schema`. Level: 2-3.

### Preserve extra carefully
- Error messages (verbatim)
- Stack traces
- Log output
- Version numbers

### Compress aggressively
- Reasoning about the bug's *cause* can be one line
- The reproduction steps are often implied by the error

### Example schema

```yaml
bug: <one-line summary>
location: <file:line or component>
cause: <mechanism>
fix: <code or one-line action>
verify: <how to confirm>
```

## Architecture discussions

### Default
Mode: `headline` + body. Level: 2.

### Preserve extra carefully
- Trade-offs (both sides)
- Constraints the user mentioned (budget, team size, SLA)
- Assumptions

### Compress aggressively
- Restating the user's question
- General pros/cons that apply to any option

### Structure

```
**Recommendation**: <option>

**Why**: <one-line reason>

**Trade-offs**:
- <pro>
- <con>

**Alternatives considered**: <one-liner each>
```

## API design

### Default
Mode: `schema`. Level: 2.

### Preserve extra carefully
- Exact method names, paths, parameters
- Status codes
- Versioning and deprecation notes
- Authentication requirements

### Compress aggressively
- Narrative justification of design choices

## Documentation drafts

### Default
Mode: `spartan`. Level: 1-2.

### Notes
Documentation is typically read by many people, some new to the topic. Avoid level 3+ unless the docs explicitly target advanced users.

### Preserve extra carefully
- Install instructions (exact commands)
- Environment variable names
- Example inputs and outputs

## Status updates and standups

### Default
Mode: `bullet` or `telegraph`. Level: 2-3.

### Structure

```
**Done**: <1-2 items>
**Doing**: <1 item>
**Blocked on**: <0-1 items>
```

### Preserve extra carefully
- Blockers (what, who can unblock)
- Dates

## Incident reports and post-mortems

### Default
Mode: `spartan`. Level: 1.

### Notes
Per anti-patterns, heavy compression is wrong here. Trim only preamble and sign-offs. Full timeline and full analysis preserved.

## Learning and teaching

### Default
Normal mode. Disable compression by default.

### If the user insists on terse
- Mode: `engineer` at level 1-2
- Keep the "why" section; that's the whole point of a teaching response

## Creative writing

### Default
Normal mode. Compression destroys rhythm, tone, and intent.

### If the user insists on terse
- Only trim preamble and sign-offs
- Never drop articles, soft verbs, or rephrase prose

## Commit messages and PR descriptions

### Default
These already have compression conventions. If the user pastes a commit message, keep it in its native form — do not re-terse it.

### When helping write them
Mode: `headline` + short body. Level: 2.

Format:
```
<type>(<scope>): <imperative summary>

<body if needed — 1-3 lines>
```

## Slack / Discord messages

### Default
Mode: `tweet` or `telegraph`. Level: 2-3.

### Notes
Chat software already encourages terseness. Compress lightly.

## Email drafts

### Default
Level 1 only. Email has social conventions that heavier compression breaks.

### Exception
Internal team emails to close colleagues can go level 2-3.

## Commercial / customer-facing writing

### Default
Level 1 only, and only if user asks.

### Notes
Customer communication rarely benefits from terse output. Warn the user if they ask.
