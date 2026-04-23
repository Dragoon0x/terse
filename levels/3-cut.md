# Level 3: cut

Tightens sentence structure. Active voice, verb-first imperatives, shorter clauses.

## What to cut (levels 1-2 + these)

- Passive voice → active voice. "The token is validated by the middleware" → "The middleware validates the token."
- Long prepositional chains. "The check that is responsible for validating the expiry of the token" → "The token expiry check."
- Compound sentences with redundant clauses. "The issue, which is caused by the object reference changing, results in re-renders" → "The changing object reference causes re-renders."
- Nominalizations. "Do an investigation of" → "investigate". "Provide a recommendation" → "recommend".
- Weak verbs. "It's important to note that" → cut entirely. "You can see that" → cut entirely.
- Throat-clearing within paragraphs: "What this means is..."

## What to keep

- Articles, in most cases
- Complete grammar
- All causal connectors ("because", "so")

## Sentence-length target

Median 10-15 words per sentence. Some may be shorter, but avoid 25+ word sentences unless the content genuinely needs it.

## Typical reduction from level 3 alone

25-40% of original tokens. Level 3 is where responses start to feel noticeably compressed to the reader.

## When to pick level 3

- Default when user says "keep it tight" or "trim the fat"
- Long technical threads where token cost is starting to matter
- Bug reports, PR descriptions, status updates
