# Skills List — inventory and original-source credits

This collection curates editable upstream copies and publishes category-prefixed skill packages. Original authors retain credit. [sources.json](sources.json) is the single record of selection, authorship, licenses, reviewed revisions, supporting status, and companion skills. `scripts/build-skills.py` validates those records and generates every table on this page; edit the records, not the tables. Selection and generation do not install skills into an agent.

## Original sources

<!-- inventory:sources -->

| Source | Original author | License and copyright | Reviewed upstream revision |
| --- | --- | --- | --- |
| [dipeshwalia/skills-list](https://github.com/dipeshwalia/skills-list) | Dipesh Walia | [MIT — 2026 Dipesh Walia](skills/workflow-ask-neon/LICENSE) | Local original |
| [mattpocock/skills](https://github.com/mattpocock/skills) | Matt Pocock | [MIT — 2026 Matt Pocock](upstreams/mattpocock/LICENSE) | [`255351f0a1d3a3a1b6fcf87200c1110f5e8c5777`](https://github.com/mattpocock/skills/commit/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777) |
| [pstack in cursor/plugins](https://github.com/cursor/plugins/tree/4d5593ed7f5d978ab643800443aad3d8c131d289/pstack) | Lauren Tan | [MIT — 2026 Lauren Tan](upstreams/cursor-plugins/pstack/LICENSE) | [`4d5593ed7f5d978ab643800443aad3d8c131d289`](https://github.com/cursor/plugins/commit/4d5593ed7f5d978ab643800443aad3d8c131d289) |
| [ayghri/i-have-adhd](https://github.com/ayghri/i-have-adhd) | Ayoub Ghriss | [MIT — 2026 Ayoub Ghriss](upstreams/i-have-adhd/LICENSE) | [`bc3cc3caab7f4c296ac1fc8ad6b36797bee03825`](https://github.com/ayghri/i-have-adhd/commit/bc3cc3caab7f4c296ac1fc8ad6b36797bee03825) |
| [kucherenko/jscpd](https://github.com/kucherenko/jscpd) | Andrey Kucherenko | [MIT — 2013-2024 Andrey Kucherenko](upstreams/jscpd/LICENSE) | [`45390947bd3c77ed2c0a9a5863852197505a6821`](https://github.com/kucherenko/jscpd/commit/45390947bd3c77ed2c0a9a5863852197505a6821) |
| [AminBlg/SimpleEnglish](https://github.com/AminBlg/SimpleEnglish) | AminBlg | [MIT — 2026 AminBlg](upstreams/simple-english/LICENSE) | [`300432a9e4c473229a7049ab61b8ca2522d9214c`](https://github.com/AminBlg/SimpleEnglish/commit/300432a9e4c473229a7049ab61b8ca2522d9214c) |
| [shadcn/improve](https://github.com/shadcn/improve) | shadcn | [MIT — 2026 shadcn](upstreams/improve/LICENSE.md) | [`cac56e1ebd3c279aa9153616cfeac7b174ab90f9`](https://github.com/shadcn/improve/commit/cac56e1ebd3c279aa9153616cfeac7b174ab90f9) |
| [t3dotgg/tstack](https://github.com/t3dotgg/tstack) | Theo Browne | [MIT — 2026 Theo Browne](upstreams/tstack/LICENSE) | [`11e37a74d0a6868c121cd0910ab2b3bd9873b92a`](https://github.com/t3dotgg/tstack/commit/11e37a74d0a6868c121cd0910ab2b3bd9873b92a) |
| [statelyai/skills](https://github.com/statelyai/skills) | Stately Software, Inc. | [MIT — 2026 Stately Software, Inc.](upstreams/stately/LICENSE) | [`b49ab4603bfe7b3ed5f050e8fb01ac95bdbeef45`](https://github.com/statelyai/skills/commit/b49ab4603bfe7b3ed5f050e8fb01ac95bdbeef45) |

<!-- /inventory:sources -->

The source repositories remain Git subtrees so upstream updates can merge with local customizations. The pstack license applies to pstack; other plugins in the Cursor repository retain their own authorship and notices.

## Requested skills

<!-- inventory:requested -->

| Category | Invocation / original skill | Purpose | Original author and source | Package |
| --- | --- | --- | --- | --- |
| Workflow | `/workflow-build-loe` / `build-loe` | Build, revise, and review engineering effort estimates, staffing capacity, uncertainty, and dependencies. | [Dipesh Walia · original](https://github.com/dipeshwalia/skills-list/tree/HEAD/skills/workflow-build-loe) | [SKILL.md](skills/workflow-build-loe/SKILL.md) |
| Workflow | `/workflow-diagrams` / `diagrams` | Create and maintain Excalidraw+ diagrams through the CLI, with Stately for executable statecharts. | [Dipesh Walia · original](https://github.com/dipeshwalia/skills-list/tree/HEAD/skills/workflow-diagrams) | [SKILL.md](skills/workflow-diagrams/SKILL.md) |
| Workflow | `/workflow-ask-neon` / `ask-neon` | Ask Gemini Neon with xhigh reasoning through Antigravity CLI. | [Dipesh Walia · original](https://github.com/dipeshwalia/skills-list/tree/HEAD/skills/workflow-ask-neon) | [SKILL.md](skills/workflow-ask-neon/SKILL.md) |
| Workflow | `/workflow-grill-with-docs` / `grill-with-docs` | Interview a design while building its domain documentation. | [Matt Pocock · original](https://github.com/mattpocock/skills/tree/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/grill-with-docs) | [SKILL.md](skills/workflow-grill-with-docs/SKILL.md) |
| Workflow | `/workflow-wayfinder` / `wayfinder` | Plan a large effort through linked decision tickets. | [Matt Pocock · original](https://github.com/mattpocock/skills/tree/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/wayfinder) | [SKILL.md](skills/workflow-wayfinder/SKILL.md) |
| Workflow | `/workflow-to-tickets` / `to-tickets` | Break a plan into implementation tickets and dependencies. | [Matt Pocock · original](https://github.com/mattpocock/skills/tree/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/to-tickets) | [SKILL.md](skills/workflow-to-tickets/SKILL.md) |
| Workflow | `/workflow-implement-spec` / `implement-spec` | Coordinate implementation of a specification and its tickets. | [Matt Pocock · original](https://github.com/mattpocock/skills/tree/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/implement-spec) | [SKILL.md](skills/workflow-implement-spec/SKILL.md) |
| Workflow | `/workflow-grill-me` / `grill-me` | Sharpen a plan or design through questions. | [Matt Pocock · original](https://github.com/mattpocock/skills/tree/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/productivity/grill-me) | [SKILL.md](skills/workflow-grill-me/SKILL.md) |
| Workflow | `/workflow-grilling` / `grilling` | Work through decisions with focused questions. | [Matt Pocock · original](https://github.com/mattpocock/skills/tree/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/productivity/grilling) | [SKILL.md](skills/workflow-grilling/SKILL.md) |
| Workflow | `/workflow-handoff` / `handoff` | Prepare context for another agent or session. | [Matt Pocock · original](https://github.com/mattpocock/skills/tree/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/productivity/handoff) | [SKILL.md](skills/workflow-handoff/SKILL.md) |
| Workflow | `/workflow-to-questionnaire` / `to-questionnaire` | Turn open questions into an answerable questionnaire. | [Matt Pocock · original](https://github.com/mattpocock/skills/tree/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/productivity/to-questionnaire) | [SKILL.md](skills/workflow-to-questionnaire/SKILL.md) |
| Workflow | `/workflow-writing-for-agents` / `writing-for-agents` | Write instructions and context for agent readers. | [Matt Pocock · original](https://github.com/mattpocock/skills/tree/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/productivity/writing-for-agents) | [SKILL.md](skills/workflow-writing-for-agents/SKILL.md) |
| Workflow | `/workflow-teach` / `teach` | Build a learning plan and track understanding. | [Matt Pocock · original](https://github.com/mattpocock/skills/tree/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/productivity/teach) | [SKILL.md](skills/workflow-teach/SKILL.md) |
| Workflow | `/workflow-code-review` / `code-review` | Review an implementation for correctness and design. | [Matt Pocock · original](https://github.com/mattpocock/skills/tree/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/code-review) | [SKILL.md](skills/workflow-code-review/SKILL.md) |
| Workflow | `/workflow-codebase-design` / `codebase-design` | Design interfaces, boundaries, and test seams. | [Matt Pocock · original](https://github.com/mattpocock/skills/tree/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/codebase-design) | [SKILL.md](skills/workflow-codebase-design/SKILL.md) |
| Workflow | `/workflow-research` / `research` | Investigate an unfamiliar topic or technical question. | [Matt Pocock · original](https://github.com/mattpocock/skills/tree/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/research) | [SKILL.md](skills/workflow-research/SKILL.md) |
| Workflow | `/workflow-tdd` / `tdd` | Develop through tests and incremental implementation. | [Matt Pocock · original](https://github.com/mattpocock/skills/tree/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/tdd) | [SKILL.md](skills/workflow-tdd/SKILL.md) |
| Workflow | `/workflow-how` / `how` | Explain architecture, runtime flow, and ownership boundaries. | [Lauren Tan · original](https://github.com/cursor/plugins/tree/4d5593ed7f5d978ab643800443aad3d8c131d289/pstack/skills/how) | [SKILL.md](skills/workflow-how/SKILL.md) |
| Workflow | `/workflow-statechart` / `statechart` | Check TLA+ state models or Lean 4 proofs and produce Mermaid diagrams. | [Lauren Tan · original](https://github.com/cursor/plugins/tree/4d5593ed7f5d978ab643800443aad3d8c131d289/pstack/skills/statechart) | [SKILL.md](skills/workflow-statechart/SKILL.md) |
| Writing | `/writing-technical-writing` / `technical-writing` | Write and review structured technical documentation. | [Lauren Tan · original](https://github.com/cursor/plugins/tree/4d5593ed7f5d978ab643800443aad3d8c131d289/pstack/skills/technical-writing) | [SKILL.md](skills/writing-technical-writing/SKILL.md) |
| Writing | `/writing-unslop` / `unslop` | Remove filler and common AI writing patterns. | [Lauren Tan · original](https://github.com/cursor/plugins/tree/4d5593ed7f5d978ab643800443aad3d8c131d289/pstack/skills/unslop) | [SKILL.md](skills/writing-unslop/SKILL.md) |
| Writing | `/writing-i-have-adhd` / `i-have-adhd` | Make answers direct, scannable, and easier to follow. | [Ayoub Ghriss · original](https://github.com/ayghri/i-have-adhd/tree/bc3cc3caab7f4c296ac1fc8ad6b36797bee03825/skills/i-have-adhd) | [SKILL.md](skills/writing-i-have-adhd/SKILL.md) |
| Workflow | `/workflow-dry-refactoring` / `dry-refactoring` | Refactor confirmed duplication detected by jscpd. | [Andrey Kucherenko · original](https://github.com/kucherenko/jscpd/tree/45390947bd3c77ed2c0a9a5863852197505a6821/skills/dry-refactoring) | [SKILL.md](skills/workflow-dry-refactoring/SKILL.md) |
| Writing | `/writing-simple-english` / `simple-english` | Write clear instructions using simplified technical English. | [AminBlg · original](https://github.com/AminBlg/SimpleEnglish/tree/300432a9e4c473229a7049ab61b8ca2522d9214c/skills/simple-english) | [SKILL.md](skills/writing-simple-english/SKILL.md) |
| Workflow | `/workflow-improve` / `improve` | Audit a codebase and prepare plans for another agent to execute. | [shadcn · original](https://github.com/shadcn/improve/tree/cac56e1ebd3c279aa9153616cfeac7b174ab90f9/skills/improve) | [SKILL.md](skills/workflow-improve/SKILL.md) |
| T3 | `/t3-full-send` / `full-send` | Complete a change through verification, review, and a merged pull request. | [Theo Browne · original](https://github.com/t3dotgg/tstack/tree/11e37a74d0a6868c121cd0910ab2b3bd9873b92a/skills/full-send) | [SKILL.md](skills/t3-full-send/SKILL.md) |
| T3 | `/t3-full-stop` / `full-stop` | Prepare a verified, reviewed pull request for the user to merge. | [Theo Browne · original](https://github.com/t3dotgg/tstack/tree/11e37a74d0a6868c121cd0910ab2b3bd9873b92a/skills/full-stop) | [SKILL.md](skills/t3-full-stop/SKILL.md) |
| T3 | `/t3-council` / `council` | Gather and reconcile reviews from three model providers. | [Theo Browne · original](https://github.com/t3dotgg/tstack/tree/11e37a74d0a6868c121cd0910ab2b3bd9873b92a/skills/council) | [SKILL.md](skills/t3-council/SKILL.md) |
| T3 | `/t3-sol-loop` / `sol-loop` | Review changes with GPT Sol through bounded feedback rounds. | [Theo Browne · original](https://github.com/t3dotgg/tstack/tree/11e37a74d0a6868c121cd0910ab2b3bd9873b92a/skills/sol-loop) | [SKILL.md](skills/t3-sol-loop/SKILL.md) |
| T3 | `/t3-file-pr` / `file-pr` | File a concise pull request that explains the problem and solution. | [Theo Browne · original](https://github.com/t3dotgg/tstack/tree/11e37a74d0a6868c121cd0910ab2b3bd9873b92a/skills/file-pr) | [SKILL.md](skills/t3-file-pr/SKILL.md) |
| T3 | `/t3-takeover` / `takeover` | Finish existing work while preserving its contributors’ credit. | [Theo Browne · original](https://github.com/t3dotgg/tstack/tree/11e37a74d0a6868c121cd0910ab2b3bd9873b92a/skills/takeover) | [SKILL.md](skills/t3-takeover/SKILL.md) |
| T3 | `/t3-babysit-pr` / `babysit-pr` | Monitor pull request checks and reviews and address verified findings. | [Theo Browne · original](https://github.com/t3dotgg/tstack/tree/11e37a74d0a6868c121cd0910ab2b3bd9873b92a/skills/babysit-pr) | [SKILL.md](skills/t3-babysit-pr/SKILL.md) |
| T3 | `/t3-modernize` / `modernize` | Rebase an older pull request and reassess whether its change still belongs. | [Theo Browne · original](https://github.com/t3dotgg/tstack/tree/11e37a74d0a6868c121cd0910ab2b3bd9873b92a/skills/modernize) | [SKILL.md](skills/t3-modernize/SKILL.md) |
| T3 | `/t3-leaving-pr-comments` / `leaving-pr-comments` | Write concise GitHub comments with explicit agent attribution. | [Theo Browne · original](https://github.com/t3dotgg/tstack/tree/11e37a74d0a6868c121cd0910ab2b3bd9873b92a/skills/leaving-pr-comments) | [SKILL.md](skills/t3-leaving-pr-comments/SKILL.md) |
| Workflow | `/workflow-stately` / `stately` | Find implicit state machines, check flows, and review changes for state bugs. | [Stately Software, Inc. · original](https://github.com/statelyai/skills/tree/b49ab4603bfe7b3ed5f050e8fb01ac95bdbeef45/skills/stately) | [SKILL.md](skills/workflow-stately/SKILL.md) |
| Workflow | `/workflow-xstate-v5` / `xstate-v5` | Design, implement, review, and migrate XState v5 machines and actors. | [Stately Software, Inc. · original](https://github.com/statelyai/skills/tree/b49ab4603bfe7b3ed5f050e8fb01ac95bdbeef45/skills/xstate-v5) | [SKILL.md](skills/workflow-xstate-v5/SKILL.md) |
| Workflow | `/workflow-xstate-v6` / `xstate-v6` | Write, review, test, and migrate XState v6 machines using the installed package's docs. | [Stately Software, Inc. · original](https://github.com/statelyai/skills/tree/b49ab4603bfe7b3ed5f050e8fb01ac95bdbeef45/skills/xstate-v6) | [SKILL.md](skills/workflow-xstate-v6/SKILL.md) |
| Workflow | `/workflow-state-management` / `state-management` | Model and refactor application state, derived values, events, and ownership. | [Stately Software, Inc. · original](https://github.com/statelyai/skills/tree/b49ab4603bfe7b3ed5f050e8fb01ac95bdbeef45/skills/state-management) | [SKILL.md](skills/workflow-state-management/SKILL.md) |
| Writing | `/writing-readme` / `readme` | Keep README sections aligned with code through symbolic HTML comments. | [Stately Software, Inc. · original](https://github.com/statelyai/skills/tree/b49ab4603bfe7b3ed5f050e8fb01ac95bdbeef45/skills/readme) | [SKILL.md](skills/writing-readme/SKILL.md) |

<!-- /inventory:requested -->

## Supporting dependencies

These complete the selected workflows. They are included separately from the user-requested skills, and each one must be required or recommended by another selected skill.

<!-- inventory:supporting -->

| Category | Invocation / original skill | Purpose | Original author and source | Package |
| --- | --- | --- | --- | --- |
| Workflow | `/workflow-domain-modeling` / `domain-modeling` | Support the design interviews in grill-with-docs and wayfinder. | [Matt Pocock · original](https://github.com/mattpocock/skills/tree/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/domain-modeling) | [SKILL.md](skills/workflow-domain-modeling/SKILL.md) |
| Workflow | `/workflow-to-spec` / `to-spec` | Write specifications consumed by implementation and ticket workflows. | [Matt Pocock · original](https://github.com/mattpocock/skills/tree/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/to-spec) | [SKILL.md](skills/workflow-to-spec/SKILL.md) |
| Workflow | `/workflow-prototype` / `prototype` | Resolve uncertain design questions with a prototype. | [Matt Pocock · original](https://github.com/mattpocock/skills/tree/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/prototype) | [SKILL.md](skills/workflow-prototype/SKILL.md) |
| Workflow | `/workflow-setup-matt-pocock-skills` / `setup-matt-pocock-skills` | Configure a project’s tracker and documentation conventions. | [Matt Pocock · original](https://github.com/mattpocock/skills/tree/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/setup-matt-pocock-skills) | [SKILL.md](skills/workflow-setup-matt-pocock-skills/SKILL.md) |
| Workflow | `/workflow-jscpd` / `jscpd` | Detect duplication before dry-refactoring. | [Andrey Kucherenko · original](https://github.com/kucherenko/jscpd/tree/45390947bd3c77ed2c0a9a5863852197505a6821/skills/jscpd) | [SKILL.md](skills/workflow-jscpd/SKILL.md) |

<!-- /inventory:supporting -->

## Companion skills

The builder rejects a selection that leaves out a required companion. Recommendations are optional and may name skills this collection does not include.

<!-- inventory:companions -->

| Skill | Requires (enforced) | Recommends (optional) |
| --- | --- | --- |
| `diagrams` | `stately` | — |
| `grill-with-docs` | `grilling`, `domain-modeling` | — |
| `wayfinder` | `grilling`, `domain-modeling`, `research`, `prototype`, `setup-matt-pocock-skills` | — |
| `to-tickets` | `setup-matt-pocock-skills` | — |
| `implement-spec` | `tdd`, `code-review`, `setup-matt-pocock-skills` | `to-spec`, `to-tickets` |
| `grill-me` | `grilling` | — |
| `code-review` | `setup-matt-pocock-skills` | — |
| `tdd` | `codebase-design` | — |
| `to-spec` | `setup-matt-pocock-skills` | — |
| `how` | — | `why` (not selected) |
| `technical-writing` | `unslop` | — |
| `dry-refactoring` | `jscpd` | — |
| `jscpd` | — | `compare-codebases` (not selected), `code-migration` (not selected) |
| `full-send` | `sol-loop`, `file-pr`, `babysit-pr` | — |
| `full-stop` | `full-send` | — |
| `file-pr` | `leaving-pr-comments` | `babysit-pr` |
| `takeover` | `modernize`, `file-pr`, `babysit-pr`, `leaving-pr-comments` | — |
| `babysit-pr` | `leaving-pr-comments` | — |
| `modernize` | `leaving-pr-comments` | — |
| `stately` | — | `xstate-v5`, `create-formal-verification-skill` (not selected), `maintain-formal-verification-skill` (not selected) |
| `xstate-v6` | `xstate-v5`, `stately` | — |
| `state-management` | `xstate-v5` | — |

<!-- /inventory:companions -->

## Local changes and runtime requirements

- Generated packages prefix the skill name with its category, rewrite explicit invocations (including quoted names in Skill tool instructions) and selected sibling links, and add a `COLLECTION.md` alias guide. Canonical upstream directories retain their original names. Credits and licenses travel with both copies.
- The canonical pstack `how` copy uses host-supported delegation and model settings, with direct exploration when delegation is unavailable. Its [provenance](upstreams/cursor-plugins/pstack/skills/how/UPSTREAM.md) records that change.
- The canonical `jscpd` copy links its optional comparison workflows to the reviewed upstream revision. Those optional skills are not selected; [its provenance](upstreams/jscpd/skills/jscpd/UPSTREAM.md) records the link change.
- Original invocation settings remain intact except in `unslop`. The pstack `how`, `statechart`, and `technical-writing` skills retain `disable-model-invocation: true`; `i-have-adhd` also retains its explicit-only agent metadata. Hosts that honor those fields require explicit invocation.
- The canonical `unslop` copy drops `disable-model-invocation: true` so the agent can load it when `technical-writing` asks for it; its [provenance](upstreams/cursor-plugins/pstack/skills/unslop/UPSTREAM.md) records that change. Generated sibling links in `dry-refactoring` resolve to `workflow-jscpd`.
- `statechart` includes its scripts and references. Its package leaves out the upstream `scripts/test` fixtures, which only its developers use. Running it needs a supported JavaScript or TypeScript runtime. TLA+ checks use TLC with Java; Lean proof charts use Lean 4.34.1. Toolchain setup uses `mise` when needed, and image rendering uses Pele.
- `dry-refactoring` and `jscpd` use the jscpd CLI when invoked. `improve` can audit without subagents, but its optional `execute` mode requires isolated-worktree delegation and host-compatible model settings.
- This inventory does not install runtime dependencies or activate upstream plugin hooks. `simple-english` includes its four reference files, not the copyrighted official STE dictionary.
- The `t3-` namespace contains all nine tstack skills by Theo Browne. Its GitHub workflows need an authenticated `gh` CLI; `babysit-pr` includes the original executable `scripts/pr-wait`, which uses Python 3 and POSIX file locking. `council` needs models from three providers, and `sol-loop` needs a host that can delegate to GPT Sol. T3 Code integrations are used when available, with the upstream's documented alternatives elsewhere.
- The five selected Stately skills use the Workflow category, except `readme`, which uses Writing. The `stately` package retains its checker, references, and Lauren Tan's bundled engine license and notices; engine tests, its development TypeScript configuration, and the `xstate-v5` and `state-management` evaluation fixtures stay in the canonical upstream only. Checking requires a supported Node, Bun, or Deno runtime and downloads checksum-verified dependencies into the Stately cache when first needed: XState for native checks, Java/TLC for TLA+, and Pele for chart rendering. On macOS and Linux, an installed `everystate` can run TLA+ checks in place of TLC; Lean exports require a separate Lean installation to evaluate. Saving and opening hosted models requires a separately connected Stately MCP server and sign-in. The `xstate-v6` skill reads documentation from the project's installed XState package. Unselected skills, including `model-based-testing` and the Stately Agent skills, and plugin configuration remain in the subtree.

## Keep attribution with each copy

Every selected canonical skill and generated package includes `UPSTREAM.md` and `LICENSE.upstream`. These record the original author, source path, reviewed revision, applicable license, and local changes. Keep both files with copied or shared skills, along with all other upstream notices and inline acknowledgements. The builder checks that each `LICENSE.upstream` matches its project's license file byte for byte.

Updates follow one sequence: merge upstreams, review the changes and provenance, then build. A merge publishes nothing. The builder refuses to publish until a project's `reviewed` revision in sources.json matches the revision merged into its subtree, and until each selected skill's `UPSTREAM.md` names that revision.
