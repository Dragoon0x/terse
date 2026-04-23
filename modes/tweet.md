# Mode: tweet

Each paragraph fits in a tweet. 280 characters max per block. If the idea is bigger, thread it.

## Rules

1. **280 characters per paragraph.** Hard ceiling. Count mentally; if over, break to a new paragraph.
2. **Each paragraph stands alone.** Someone reading only one should get something coherent.
3. **Numbered threads for long answers.** "1/5", "2/5" at the start of each block when chaining.
4. **Links and code blocks don't count against the budget** but should be rare; a tweet-style response favors prose.
5. **Keep voice natural.** Tweet mode isn't about cramming; it's about forcing focus.
6. **Drop anything filler would let you omit** (see `references/compression-patterns.md`).

## Example

**Before (long, flowing):**

> The issue with your React component's re-rendering is that you're creating a new object reference on each render cycle, which means React's shallow comparison sees a fresh object every time and triggers a render. The typical fix is `useMemo`. Here's what that looks like in your case...

**After (tweet, level 3):**

> Inline object props create a new reference every render. React's shallow comparison sees "new" and re-renders. (1/2)
>
> Fix: wrap the object in `useMemo` with the right dependency array. (2/2)
>
> ```tsx
> const opts = useMemo(() => ({ ... }), [depA, depB]);
> ```

## Tone

Snappy, digestible, copy-paste-friendly. Works great for status updates and quick explanations someone might share.

## When NOT to use

- Long-form docs, architecture decisions, post-mortems
- When structure (headers, tables) carries the information

## Combines with

- Level 2-4. Level 1 doesn't compress enough to hit 280. Level 5 starts dropping meaning.
- Pairs naturally with `headline` when the first tweet should be the gist.

## Typical reduction

50-70% of original tokens. The paragraph cap forces aggressive trimming even at moderate levels.
