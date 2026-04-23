# Mode: bullet

Everything becomes a bullet. Prose is banned except as sub-bullet context. Good for scannable output.

## Rules

1. **Every top-level statement is a bullet.** No introductory paragraphs.
2. **Sub-bullets for detail.** Indent one level. Max three levels deep.
3. **Parallel structure within a list.** If one bullet starts with a verb, all should.
4. **Bold the action word** for instruction bullets: "**Wrap** the object in `useMemo`".
5. **Code stays in fenced blocks** even inside bullets.
6. **Tables for data comparisons** — a 5-column comparison is a table, not a bullet list.
7. **No summary paragraph.** Don't close with "In summary...". The bullets are the answer.

## Example

**Before (normal):**

> The issue is that the authentication middleware isn't validating the token expiry, so requests pass that should be rejected. Additionally, there's a race condition in the refresh logic where two concurrent requests trigger a refresh simultaneously, producing inconsistent session state. The fix has two parts: tighten the expiry check and add a mutex around refresh.

**After (bullet, level 2):**

> - **Two issues found**
>   - Auth middleware skips expiry check — expired tokens pass
>   - Refresh has a race — two concurrent requests can double-refresh
> - **Fix**
>   - Change expiry comparison to strict `<`
>   - Guard refresh with a mutex keyed on user ID
>   - ```ts
>     const lock = new Map<string, Promise<Token>>();
>     ```

## Tone

Scannable, structured, report-like. Reads as if someone is ticking items off a checklist.

## When NOT to use

- When causation matters more than enumeration — bullets flatten story structure
- Narrative, teaching, or any context where one idea needs to flow into the next
- Situations where the user asked for a specific, single answer

## Combines with

- Level 2-4. Level 1 doesn't change much; level 5 bullets read like codes.
- Pairs with `headline` for report intros followed by bullet detail.

## Typical reduction

30-50% of original tokens. Lower end of the scale because bullets keep most words; they just restructure.
