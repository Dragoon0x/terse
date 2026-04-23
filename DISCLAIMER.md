# DISCLAIMER

> **read this before using terse.** the entire project is released for **educational and experimental purposes only**. **do your own research (DYOR)**. no warranty. no liability. no professional advice.

---

## 1. Nature of the project

terse is an **experimental, educational, open-source project**. it is provided to the public so that developers can:

- study how token-compression rules might be structured
- learn about Claude Code skills authoring
- run benchmarks and reproduce published measurements
- read, modify, fork, and extend the code freely under MIT license

**terse is not a commercial product.** it has not been audited, certified, or validated for any professional, commercial, production, regulated, or mission-critical use. there is no support contract, no SLA, no uptime guarantee, no paid tier, and no warranty of any kind.

## 2. No warranty, no fitness for any purpose

the software, the skill, the benchmarks, the landing page, and every file in this repository are provided **"AS IS"**, without warranty of any kind, express or implied, including but not limited to the warranties of merchantability, fitness for a particular purpose, non-infringement, accuracy, completeness, security, or uninterrupted operation. see `LICENSE` for the full MIT warranty disclaimer.

by using terse you acknowledge that:

- outputs may contain errors, omissions, or unexpected behavior
- benchmark numbers are estimates based on documented heuristics and are not precise promises
- the Claude Code skill changes how Claude *phrases* responses; it does not change what Claude knows or decides to say
- the deterministic Python engine is a *conservative* reference implementation, not a full reproduction of what Claude will produce with the skill loaded

## 3. Do your own research (DYOR)

do not use terse in any context where an unreviewed AI output could cause harm. always:

- **verify** compressed responses against the original long-form response before acting on them
- **review** the `references/anti-patterns.md` document for contexts where terse should not be used
- **test** in a sandbox before applying to real workflows
- **retain** a non-compressed baseline for anything consequential

this applies especially in domains where missing nuance changes correctness: **security, legal, medical, financial, compliance, regulatory, safety-critical, and life-critical contexts**. terse is not designed for, tested against, or suitable for any of these domains. use it there and you are on your own.

## 4. Not professional advice

nothing produced by terse — including compressed responses, benchmark reports, documentation, the landing page, the CLI, the skill itself, and any example output — constitutes professional advice of any kind. this includes but is not limited to:

- legal advice
- medical advice
- financial or investment advice
- tax advice
- engineering advice for safety-critical or regulated systems
- compliance guidance (SOC 2, HIPAA, GDPR, PCI-DSS, or any other framework)

if you need advice in any of these areas, consult a licensed professional in your jurisdiction.

## 5. AI-generated content

responses that Claude produces with the terse skill loaded are **AI-generated content**. ai-generated content can be inaccurate, incomplete, biased, outdated, or confidently wrong regardless of compression level. always verify factual claims, code, configuration, and recommendations through authoritative sources before acting on them.

terse does not:

- fact-check Claude's output
- verify code correctness
- validate configuration or syntax
- guarantee that compressed output preserves the full meaning of the original

## 6. No affiliation with Anthropic

terse is an **independent, unofficial, community-built** project. it is not endorsed by, affiliated with, sponsored by, or officially connected to Anthropic, Claude, OpenAI, GitHub, or any other organization whose products or services are mentioned in the repository.

- "Claude" and "Claude Code" are products of Anthropic, PBC.
- references in this repository are nominative only, used to describe what the skill is compatible with.
- no trademark claim is made.

if you are Anthropic and you'd like specific language adjusted, open an issue and the author will make the change.

## 7. Liability

to the maximum extent permitted by applicable law, in no event shall the author (Dragoon0x), contributors, or copyright holders be liable for any direct, indirect, incidental, special, exemplary, consequential, punitive, or any other damages (including but not limited to loss of data, loss of revenue, loss of use, business interruption, or reputational harm) arising out of or in connection with:

- use of the software
- inability to use the software
- reliance on any output or measurement produced by the software
- any third-party content, service, or product referenced in the software or its documentation

this applies whether the liability claim is made under contract, tort (including negligence), strict liability, or any other legal theory, and whether or not the author was advised of the possibility of such damages.

## 8. Your responsibility as a user

by installing, running, modifying, distributing, or otherwise using terse you accept that:

- **you** are solely responsible for how you use terse and its output
- **you** must evaluate whether terse is suitable for your context
- **you** must comply with applicable laws, regulations, and third-party terms of service (including Anthropic's usage policies for Claude)
- **you** assume all risk associated with using experimental software

if these terms are unacceptable to you, do not use terse.

## 9. Contribution safety

if you open a pull request, issue, or discussion on this repository, please:

- **do not include real secrets.** api keys, passwords, tokens, credentials of any kind should be placeholders.
- **do not include PII.** personally identifiable information of yourself or third parties.
- **do not include proprietary code or data** from your employer unless you have explicit authorization.
- **scrub logs and outputs** before pasting them in issues. error messages can contain sensitive data.

by submitting a contribution you certify that you have the right to submit it under the MIT license and that it does not violate any third-party agreement you are bound by.

## 10. Jurisdiction and interpretation

this disclaimer is written to be read and relied upon alongside the MIT `LICENSE` file. where this disclaimer and the LICENSE are both applicable, both apply. where they conflict (they shouldn't), the LICENSE's warranty disclaimer and liability limitation take precedence because that is the legally controlling text.

this is an open-source project released to the public for educational purposes. there is no implied service agreement between the author and any user.

## 11. Changes to this disclaimer

the author may update this disclaimer at any time. check the latest version in the repository. continued use of terse constitutes acceptance of the current version.

---

**tl;dr** — terse is an educational, experimental tool. no warranty. do your own research. don't use it for anything regulated, safety-critical, or where you can't verify the output yourself. not affiliated with Anthropic. if you don't accept these terms, don't use it.
