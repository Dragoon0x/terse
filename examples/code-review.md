# example: using terse for code review

context: you paste a React component and ask Claude to review it. here's what the same review looks like without terse, and across a few modes.

## the prompt

> review this component for issues.
>
> ```tsx
> function UserProfile({ userId, onEdit }) {
>   const [user, setUser] = useState(null);
>   useEffect(() => {
>     fetch(`/api/users/${userId}`)
>       .then(r => r.json())
>       .then(setUser);
>   }, []);
>
>   return <div>{user && <Card user={user} options={{ edit: onEdit }} />}</div>;
> }
> ```

## normal Claude (≈ 140 words)

> Great question! Looking at your `UserProfile` component, I see a few issues worth addressing. First, the `useEffect` has an empty dependency array but references `userId`, which means if the `userId` prop changes, the component won't refetch. You should include `userId` in the dependency array. Second, the `fetch` has no error handling — if the request fails, `setUser` never gets called and the component will sit in a loading state forever. Third, you're creating a new options object on every render (`{ edit: onEdit }`), which means `Card` will re-render every time `UserProfile` renders, even if nothing meaningful changed. Consider wrapping it in `useMemo`. Happy to sketch out the fixes if you'd like!

## terse · spartan · level 2 (≈ 80 words)

> Three issues:
>
> 1. `useEffect` has empty deps but references `userId`. Component won't refetch on `userId` change. Add `userId` to deps.
> 2. No error handling on `fetch`. Failed request leaves component in loading state forever.
> 3. Inline `{ edit: onEdit }` object creates a new reference each render. `Card` re-renders unnecessarily. Wrap in `useMemo`.

## terse · bullet · level 2 (≈ 60 words)

> - **Missing dependency**
>   - `useEffect` references `userId` but deps are empty
>   - Fix: add `userId` to the dependency array
> - **No error handling**
>   - Failed `fetch` leaves component stuck in loading state
>   - Fix: add `.catch()` and handle the error
> - **Unnecessary re-renders**
>   - `{ edit: onEdit }` is a new object every render
>   - Fix: wrap in `useMemo`

## terse · schema · level 2 (≈ 55 words)

```yaml
issues:
  - loc: useEffect deps
    bug: empty array but references userId
    fix: add userId to deps
  - loc: fetch
    bug: no error handling
    fix: add .catch; show error state
  - loc: options object
    bug: new reference per render; Card re-renders
    fix: wrap in useMemo
```

## terse · caveman · level 4 (≈ 35 words)

> Three bugs:
>
> 1. `useEffect` deps empty, references `userId`. Won't refetch. Add `userId`.
> 2. `fetch` no error handling. Failed fetch = stuck loading.
> 3. Inline `{ edit: onEdit }` new ref per render. `Card` re-renders. `useMemo`.

## which mode for code review?

- **`spartan` or `bullet`** is the safest default. readable by anyone on your team, compresses the review without dropping any concern.
- **`schema`** is great when the review is going into a ticket or PR template.
- **`caveman` or `dense`** only if the review is just for you — compression is aggressive enough that a teammate unfamiliar with the codebase might miss nuance.

see `references/domain-rules.md` for the full domain-specific guidance.
