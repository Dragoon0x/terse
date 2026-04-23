# NOTICE

> **Educational and experimental project. Do your own research (DYOR).** See `DISCLAIMER.md` for full terms of use, warranty disclaimer, and liability limitation.

This is an open-source project released under the MIT license. This NOTICE file records trademark acknowledgments and third-party attributions. See `LICENSE` for the full license text and `DISCLAIMER.md` for the full terms of use.

## Trademarks

All product names, logos, and brand names are the property of their respective owners. Use in this repository is for identification and interoperability purposes only and does not imply endorsement or affiliation.

- **Claude** and **Claude Code** are trademarks of Anthropic, PBC. This project is an independent, community-built Claude Code skill. It is not endorsed, sponsored, or officially connected to Anthropic.
- **GitHub** is a trademark of GitHub, Inc., a subsidiary of Microsoft Corporation.
- **Node.js** is a trademark of the OpenJS Foundation.
- **Python** is a trademark of the Python Software Foundation.
- **npm** is a trademark of npm, Inc.
- **OpenAI** is a trademark of OpenAI, Inc. Mentioned only in the context of the `tiktoken` library documentation.
- Product names mentioned in the benchmark corpus (PostgreSQL, DynamoDB, Redis, Auth0, Clerk, Supabase, WorkOS, Firebase, etc.) are trademarks of their respective owners. They appear in the corpus only as realistic content for compression examples; no endorsement is implied.

If you are a trademark owner and believe a reference in this repository should be adjusted, please open an issue with the `trademark` label.

## Third-party references

### Inspired by

- [`JuliusBrussee/caveman`](https://github.com/JuliusBrussee/caveman) — the original caveman Claude Code skill. terse is a tribute-and-extend project inspired by that work. no code from caveman is copied; the contribution is credited in `README.md` and `CHANGELOG.md`.

### Standards referenced

- **Claude Code Skills specification** — the `SKILL.md` format follows the public specification published by Anthropic at https://docs.claude.com/en/docs/claude-code/skills and the open Agent Skills reference at https://github.com/anthropics/skills.
- **MIT License** (Open Source Initiative) — the terms applied to this repository. Full text in `LICENSE`.

### Web typography (landing page)

The `docs/index.html` landing page loads the Inter font family from `rsms.me/inter/` via `<link rel="stylesheet">`. Inter is a free, open-source font by Rasmus Andersson, distributed under the SIL Open Font License v1.1. No Inter files are redistributed in this repository; the landing page loads them as a CDN dependency at runtime. Users who prefer to self-host Inter can replace the `<link>` tag with a local reference.

## No runtime dependencies

The Python engine (`scripts/compress.py`), CLI (`bin/terse`), benchmark runner (`benchmarks/runner.py`), and validator (`scripts/validate.py`) are **pure Python standard library**. No third-party runtime dependencies are imported or required.

`pytest` is used for tests only and is not required to run the CLI or the skill.

`tiktoken` is mentioned as an optional tool for exact token-count calibration (`scripts/measure.py --tiktoken`). It is not imported unless the user explicitly passes that flag.

## Corpus attribution

All 20 prompts and 220 response strings in `benchmarks/corpus.json` are original content written by the author for benchmark purposes. They are not copied from any proprietary source. Technical topics covered (React, PostgreSQL, Docker, git, etc.) are public knowledge; any example code is idiomatic and not taken from a specific codebase.

## Changes from upstream

- **`caveman` mode in `modes/caveman.md`** is an independent, from-scratch specification of caveman-style compression. It does not reuse text from the original caveman skill. The conceptual debt is credited in `README.md` under "Credits".

## Contact

For trademark concerns, licensing questions, or attribution corrections, please open an issue on the repository.
