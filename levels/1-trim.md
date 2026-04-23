# Level 1: trim

The lightest compression. Cut preamble and sign-offs, nothing else. Reads almost identical to a normal Claude response with the ceremony removed.

## What to cut

- Opening pleasantries: "Great question!", "Sure, happy to help!", "I'd be happy to assist."
- Acknowledgments of the prompt: "That's an interesting problem.", "I see what you're trying to do."
- Closing sign-offs: "Let me know if you have more questions!", "Happy coding!", "Hope this helps!"
- Closing summaries that restate what was just said.

## What to keep

- All explanatory prose
- All hedging and nuance
- All structure (headers, bullets, code)
- All transitions ("furthermore", "however", etc.)
- Articles and auxiliary verbs

## Typical reduction from level 1 alone

5-15% of original tokens. Very mild — this is essentially just stripping the social envelope.

## When to pick level 1

- User wants less ceremony but full context (e.g., "just cut the pleasantries, keep the explanation")
- Compression in a teaching or beginner context where you need the detail
- First time applying terse mode in a conversation, as a polite starting point
