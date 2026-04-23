# Level 2: snip

Adds hedge and pleasantry removal on top of level 1. Still full sentences, still all articles, just tighter prose.

## What to cut (level 1 + these)

- Non-informative hedges: "I think", "I'd say", "it seems", "probably, but not certainly"
  - Keep hedges that carry real uncertainty. "Probably a race condition — check with `go test -race`" keeps "probably" because it's a genuine claim about confidence.
- Rhetorical softeners: "you might want to", "it could be worth", "you may wish to"
- Redundant intros inside the body: "As mentioned earlier", "Just to reiterate"
- Conversational filler: "basically", "essentially", "just", "really", "actually"
- Padding phrases: "in order to" → "to"; "the reason for this is that" → "because"
- Transition scaffolding: "That said,", "With that being said,", "Having said all that,"

## What to keep

- All real technical content
- Articles (the, a, an) — level 2 keeps grammar intact
- Auxiliary verbs (is, are, has)
- Structural transitions that carry causation ("because", "so", "therefore")
- Genuine uncertainty markers

## Typical reduction from level 2 alone

15-30% of original tokens. This is where compression starts to feel real without losing readability.

## When to pick level 2

- Default when user says "be terse" without more detail and context doesn't demand heavier
- Any situation where a non-native English reader will see the output
- Code review in a team context where the review goes into a PR description
