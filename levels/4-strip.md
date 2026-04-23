# Level 4: strip

Starts dropping articles, soft verbs, and transitions. Readable but clipped. This is where caveman-tier compression lives.

## What to cut (levels 1-3 + these)

- **Articles**: "the", "a", "an" — drop unless omission changes meaning.
  - Keep when: the article disambiguates ("the function" vs "a function"), or when the resulting phrase is confusing.
- **Soft verbs** (is, are, was, were, be, been, being) where omission survives.
  - "The object is new on each render" → "Object new each render"
  - Keep when it's the main verb of the sentence and removal produces nonsense.
- **Auxiliaries** (has, have, had) where omission survives.
- **Transition words**: "however", "additionally", "furthermore", "moreover". Use sentence breaks instead.
- **"That"** as a relative pronoun where omission doesn't reduce clarity.
- **Soft modals**: "you should", "you could", "you may want to" — use the imperative or drop.

## What to keep

- Technical terms exactly
- Verbs that carry action ("creates", "triggers", "fails", "returns")
- Numbers, versions, names
- Causation words ("because", "so") — still critical
- Anything in code fences

## Readability check

At level 4, the response should still be parseable by a fluent English reader on first read. If it requires a re-read, dial back to level 3.

## Typical reduction from level 4 alone

40-60% of original tokens. Significant savings, but readability starts to matter more than at level 3.

## When to pick level 4

- User explicitly asked for caveman-tier compression
- Output is going to be read by another AI agent, not a human
- The thread has become very long and tokens are expensive

## When to avoid level 4

- Multi-person conversations (others reading will struggle)
- Non-native English speakers in the thread
- Customer-facing documentation drafts
