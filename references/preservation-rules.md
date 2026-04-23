# Preservation rules

The hard-stop list. Items in this document pass through every mode and every level unchanged. Compression never touches them.

## Category 1: code and code-adjacent

### Code blocks
Any content inside triple-backtick fences stays byte-for-byte identical.

### Inline code
Content inside single backticks stays exact. `useMemo`, `O(n)`, `SIGTERM` — all preserved.

### Shell commands
`npm install`, `git rebase -i HEAD~3`, `docker ps -a` — preserved exactly, including flags and argument order.

### File paths
`/etc/nginx/nginx.conf`, `./src/lib/auth.ts`, `C:\Users\name\file.txt` — preserved. Do not "shorten" paths by guessing.

### URLs
Full URL preserved. No shortening, no "that link". If the URL is long, include it anyway.

### Error messages
When the user quotes an error, quote it back identically. Never paraphrase. Never fix spelling in error text.

### Stack traces
Preserve line numbers, function names, file references exactly.

### Log lines
Timestamps, log levels, log content — all preserved as quoted.

## Category 2: identifiers and names

### API, function, class, variable names
Exactly as written. `UserService`, `get_current_user`, `AUTH_TOKEN_SECRET`.

### Product and library names
`PostgreSQL`, not "Postgres" (unless the user said Postgres). `Next.js`, not "Next". Match the user's form.

### Version numbers
`Node 20.11.0` stays exactly. Never round or strip patch versions.

### Company and product names
"GitHub" not "github". "OpenAI" not "openai". Match official casing.

## Category 3: numerical and measurable

### Counts, sizes, durations
`512MB`, `~200ms`, `3 times`, `every 15 minutes`. Exact.

### Big-O notation
`O(n log n)`, `O(1)`, `O(2^n)`. Exact.

### Percentages
`99.9%`, `75% reduction`. Exact.

### Ranges
`40-55%` stays as `40-55%`. Do not average to 47%.

### Currency and money
`$29/month`, `€10.50`. Exact.

## Category 4: user-provided content

### Quoted user text
If the user wrote "my app crashes with 'Cannot read property'", repeat the quoted portion verbatim.

### Pasted snippets
Code, config, log output the user pasted — do not alter. Reformat only if the user asks.

### User-provided names
The user's name, project name, company name, terminology — preserved and spelled exactly as given.

## Category 5: safety and correctness

### Caveats that change correctness
"This only works on Linux." "Requires Node 20+." "Don't run this in production without testing." These survive every compression level.

### Security notes
"Rotate the key after this." "This disables signature verification." Never compressed out.

### Legal and compliance markers
License terms, copyright notices, GDPR/PII warnings, regulatory references.

### Known-dangerous warnings
`sudo rm -rf`, SQL without parameterization, eval'd user input — the warning stays full length even if the explanation around it compresses.

## Category 6: edge cases

### Regex patterns
Every character matters in regex. `^[a-zA-Z0-9_]+$` preserved exactly. Do not "simplify".

### JSON/YAML payloads
Structure and keys exactly. Do not omit quotes, do not re-order keys in YAML if order matters.

### SQL queries
Table names, column names, clause order — preserved. Never summarize.

### Git refs
Branch names, commit hashes, tag names — exact.

### Configuration values
Environment variable names, config keys, feature flags — exact.

## Verification checklist

Before sending a compressed response, scan for the above categories:

1. Did any code block change? If yes, revert to original.
2. Did any identifier get renamed, shortened, or cased differently? Revert.
3. Did any number or version change? Revert.
4. Did any safety caveat disappear? Restore.
5. Did any user-quoted content get paraphrased? Requote verbatim.

If any check fails, the response is not publishable. Fix and re-check.

## Gray-area rules

Not every item has a clean rule. Here's how to resolve edge cases.

### Technical prose about code
A sentence like "the function returns the sum of its arguments" is *about* code but is itself prose. It compresses. Only the code it refers to is protected.

### Pseudocode
Pseudocode in prose ("we then call `sum(a, b)` and return the result") is ambiguous. Treat the explicitly-coded tokens as code. The prose around them compresses.

### Worked examples
"If x = 5 and y = 3, then x + y = 8." The numbers and the expression are preserved; the narration around them compresses.

### Repeated code
If the same code block appears twice in a response, keep both instances exact. Don't replace one with "same as above" unless the user explicitly asks.
