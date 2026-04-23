# Trigger dictionary

Exhaustive list of phrases that activate and deactivate TERSE, plus the resolution rules for ambiguous cases.

## Activation phrases

### Direct mode triggers

| Phrase | Mode | Default level |
|---|---|---|
| "be terse" | spartan | 2 |
| "terse mode" | spartan | 2 |
| "/terse" | spartan | 2 |
| "spartan mode" | spartan | 3 |
| "/spartan" | spartan | 3 |
| "talk like caveman" | caveman | 4 |
| "caveman mode" | caveman | 4 |
| "/caveman" | caveman | 4 |
| "telegraph mode" | telegraph | 4 |
| "/telegraph" | telegraph | 4 |
| "tweet mode" | tweet | 3 |
| "headline mode" | headline | 3 |
| "bullet mode" / "bullets only" | bullet | 2 |
| "schema mode" / "structured output" | schema | 2 |
| "zen mode" | zen | 3 |
| "engineer mode" | engineer | 2 |
| "dense mode" | dense | 4 |

### Intent triggers (compression request without naming a mode)

| Phrase | Resolution |
|---|---|
| "less fluff" | spartan, level 2 |
| "cut the fluff" | spartan, level 3 |
| "cut the filler" | spartan, level 3 |
| "less tokens please" | caveman, level 4 |
| "save tokens" | spartan, level 3 |
| "stop waffling" | spartan, level 3 |
| "get to the point" | engineer, level 2 |
| "shorter" (after normal reply) | current mode, +1 level |
| "more terse" | current mode, +1 level |
| "even shorter" | current mode, +1 level |
| "as short as possible" | current mode, level 5 |
| "tight mode" | spartan, level 3 |
| "lean output" | spartan, level 3 |
| "minimal response" | dense, level 4 |
| "keep it tight" | spartan, level 3 |
| "trim the fat" | spartan, level 3 |
| "no preamble" | any current mode, level 1+ |
| "skip the preamble" | any current mode, level 1+ |
| "drop the pleasantries" | level 1-2 on any mode |
| "just the answer" | engineer, level 2 |
| "tl;dr only" | headline, level 3 |

### Budget triggers

| Phrase | Resolution |
|---|---|
| "under N tokens" | pick mode + level to fit |
| "N words max" | pick mode + level to fit |
| "one sentence" | engineer, level 4 |
| "one line" | dense, level 5 |
| "one paragraph" | spartan, level 3 |

### Level-only triggers

| Phrase | Resolution |
|---|---|
| "level 1" / "light compression" | current mode (or spartan), level 1 |
| "level 2" | current mode (or spartan), level 2 |
| "level 3" | current mode (or spartan), level 3 |
| "level 4" | current mode (or spartan), level 4 |
| "level 5" / "max compression" | current mode (or spartan), level 5 |

## Deactivation phrases

| Phrase | Resolution |
|---|---|
| "normal mode" | full stop; resume standard style |
| "stop terse" | full stop |
| "verbose again" | full stop |
| "back to normal" | full stop |
| "be thorough" | full stop |
| "explain in depth" | full stop |
| "/normal" | full stop |
| "walk me through it" | full stop (teaching signal) |
| "I'm new to this" | full stop (beginner signal) |

## Level adjustment phrases

Once TERSE is active, these move the level without changing the mode.

| Phrase | Effect |
|---|---|
| "more" / "shorter" / "tighter" | level + 1 |
| "less" / "expand a bit" / "too short" | level - 1 |
| "much shorter" | level = 5 |
| "back to normal level" | level = 2 |

## Mode-swap phrases

Switch modes mid-conversation without touching level.

| Phrase | Effect |
|---|---|
| "actually switch to caveman" | mode = caveman |
| "use bullets instead" | mode = bullet |
| "give me the schema version" | mode = schema |

## Ambiguity resolution

### "can you be briefer"
→ spartan, level 3. The word "briefer" suggests readability remains important; don't jump to caveman.

### "shorter please"
→ current mode, +1 level (or spartan level 3 if no mode is active).

### "less verbose"
→ spartan, level 2.

### "I want less talking"
→ caveman, level 4. "Talking" implies social envelope; user wants content-only.

### "efficient"
→ dense, level 3. "Efficient" maps to information-per-token.

## Contextual auto-activation

Even without explicit phrases, consider activating terse mode at level 1-2 if:

- The conversation thread is very long (20+ turns) and the same patterns repeat
- The user has repeatedly rephrased or asked follow-ups ("just tell me" is implicit)
- The user's messages are themselves very terse, signaling their preferred style

Do not auto-activate above level 2. Explicit triggers are required for heavier compression.

## De-escalation triggers

Regardless of what mode is active, these signals should dial compression DOWN by 1-2 levels:

- User says "wait, what?"
- User asks "can you explain that more?"
- User says "I don't follow"
- User pastes an error that suggests they misapplied the advice

When de-escalated, stay at the lower level until the user asks for compression again.
