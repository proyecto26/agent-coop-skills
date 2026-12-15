# Agent Co-op Skills

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Claude Code](https://img.shields.io/badge/Claude_Code-Plugin-blueviolet)](https://code.claude.com/docs/en/plugins)
[![Agent Plugins](https://img.shields.io/badge/Agent_Plugins-1.0-blue)](https://agent-plugins.org/)
[![Players](https://img.shields.io/badge/Players-2-brightgreen)](#how-players-coordinate)
[![Templates](https://img.shields.io/badge/Templates-6-brightgreen)](#templates)
[![Skills](https://img.shields.io/badge/Skills-4-brightgreen)](#skills)

**Two coding agents work on one repository.** Player 1 implements and tests a change. Player 2 reviews it independently. You choose which player brings you decisions. Either role can run in Claude Code, OpenAI Codex or another client that reads [Agent Skills](https://agentskills.io/).

The repository gives both players the same context. Issues hold the queue, commits identify the code, and PR discussions hold findings, decisions and test evidence.

---

## Quick Start

### Installation

Choose one method per host. For a local checkout, use the local commands in Option 2 or copy individual skills with Option 3. GitHub installation requires the files to be published on the default branch.

#### Option 1: CLI Install (Recommended)

Use [npx skills](https://github.com/vercel-labs/skills) to list or install the skills.

```bash
# List available skills
npx skills add proyecto26/agent-coop-skills --list

# Choose skills and target agents
npx skills add proyecto26/agent-coop-skills
```

#### Option 2: Claude Code Plugin

In Claude Code, install all four skills from the repository's marketplace.

```text
/plugin install agent-coop-skills --marketplace proyecto26/agent-coop-skills
```

For clients that register the marketplace separately, use the two-step installation.

```text
/plugin marketplace add proyecto26/agent-coop-skills
/plugin install agent-coop-skills@agent-coop-skills
```

To try the plugin for one session from this checkout, run `claude --plugin-dir "$PWD"`. Plugin skills use names such as `/agent-coop-skills:player-one`.

**OpenAI Codex** also has a marketplace catalog. From this checkout, run the following commands.

```bash
codex plugin marketplace add "$PWD"
codex plugin add agent-coop-skills@agent-coop-skills-marketplace
```

#### Option 3: Clone and Copy

```bash
git clone https://github.com/proyecto26/agent-coop-skills.git
cd agent-coop-skills
```

From the repository root, install one standalone skill per host. This example keeps existing installations intact.

```bash
(
  set -eu
  one="$HOME/.claude/skills"
  two="${CODEX_HOME:-$HOME/.codex}/skills"
  mkdir -p "$one" "$two"
  mkdir "$one/player-one" "$two/player-two"
  cp -R skills/player-one/. "$one/player-one/"
  cp -R skills/player-two/. "$two/player-two/"
)
```

Standalone skills use `/player-one` in Claude Code and `$player-two` in Codex. Copy the complete folder to keep its references, examples and watcher together.

#### Option 4: Git Submodule

From your target project, pin a revision of this repository.

```bash
git submodule add https://github.com/proyecto26/agent-coop-skills.git .claude/agent-coop-skills
```

Load it with `claude --plugin-dir .claude/agent-coop-skills` or copy the desired folders from `.claude/agent-coop-skills/skills/`.

#### Option 5: Fork and Customize

1. Fork this repository.
2. Adjust the roles, approval rules or GitHub templates using the [maintenance instructions](#maintaining-the-skills).
3. Run the checks and install from your fork.

### Start Your First Pair

Open two sessions. Use separate clean checkouts for local work. Player 2 can review directly on GitHub. Give both the same assignment in a trusted user message. Replace the example project, permissions and checks with your own.

```text
Work on acme/export issue #42. Empty CSV exports must keep column headers.
Use auto-mode. P1 is the only human contact. P2 verifies independently.
Scope: src/export and tests. Run the export suite and a real CLI smoke test.
Both players may post task updates on #42 and its PR.
P1 may push verified changes to fix/export-42 and open one PR against main.
P2 reviews only. No merge, deployment or history rewrite.
Wait up to 30 minutes after a handoff. Without host events, check GitHub every 30 seconds.
```

**Player 1 in Claude Code** (plugin)

> `/agent-coop-skills:player-one Start #42, implement the fix and hand it off.`

**Player 2 in Codex** (standalone)

> `$player-two Join #42, prepare the regression test and watch for the PR.`

To make Player 2 your contact, specify `contact=P2` in both sessions. See the [worked example](docs/handoff.md) for a correction and a decision that needs your input.

---

## Skills

| Skill | What it does |
|:------|:-------------|
| [`player-one`](skills/player-one/SKILL.md) | Claims implementation work, runs checks and hands a tested revision to a peer |
| [`player-two`](skills/player-two/SKILL.md) | Reviews the submitted revision with the checks it can reach and rechecks corrections |
| [`github-writing-templates`](skills/github-writing-templates/SKILL.md) | Drafts PR descriptions, specs and issues with six templates |
| [`github-stacked-prs`](skills/github-stacked-prs/SKILL.md) | Splits dependent changes into small PRs and verifies each layer in order |

Each player includes its own protocol, GitHub guidance, optional wiki examples and read-only watcher. The two GitHub skills also work independently. They are adapted from [Proyecto 26 GitHub Skills](https://github.com/proyecto26/github-skills/tree/27cbc3df00993e9926a7ff8761f110ec461bd706/skills) under the [MIT license](LICENSE).

---

## How Players Coordinate

P1 implements the change, runs local checks and posts a [Seldon-style verdict](skills/github-writing-templates/SKILL.md#review-verdict) for each revision. P2 independently reviews the same base and head using the code, CI, a preview or any available environment. P2 posts one plain review comment.

```mermaid
flowchart TD
    ready["P1 runs local checks"] -->|Evidence complete| report["P1 posts a verdict"]
    ready -.->|Needs your help| human["You connect a device or report what you see"]
    human -->|P1 verifies the result| ready
    report --> test["P2 reviews the same base and head"]
    test -.->|Unrelated finding| issue["P1 tracks a separate issue"]
    test --> verdict{"P1 approves and P2 has no in-scope findings?"}
    verdict -->|No| retry{"Retry budget left?"}
    retry -->|Yes| fix["Fix the issue and report what was tested"]
    fix --> ready
    retry -->|No| pause["Pause and record the blocker"]
    verdict -->|Yes| gate{"Checks passed and human<br/>approval valid?"}
    gate -->|No| hold["Hold the merge"]
    gate -->|Yes| merge["Merge the verified revision"]
    merge --> nextPR["Confirm merge and refresh the next PR"]
```

If P2 pushes a fix, P2 reports any skipped checks and hands the revision back to P1. P2 must wait for a fresh P1 `approve` on the current base and head before formal approval or merge. If nothing changed, the existing verdict still applies. Only the designated merger can merge.

The [protocol](skills/player-one/references/protocol.md) also covers shared folders, conflicting claims, resuming after interruptions and timeouts. The skills guide active sessions. You start the sessions and your host enforces permissions.

### Reviews

Keep the PR description in the GitHub template. P2 writes one plain conversation comment with the checked revision, how it checked it and how to test it. P1 puts its verdict in a single conversation comment with the tested revision, evidence and confidence. Use short replies for corrections. A confidence score expresses certainty about the judgment, including a negative one.

| P1 verdict | What happens next |
|---|---|
| `approve` | Check independent coverage, CI and merge authorization. |
| `approve_with_changes` | Address the named fix or missing check and reassess. |
| `request_major_revision` | Reproduce the blocker and revisit the approach. |

P1 tracks unrelated work in a separate issue when authorized. Two consecutive attempts without progress or three correction rounds by default end the loop. Only the designated contact brings the remaining decision to you.

### Auto-mode

Guided mode is the default. Opt into `auto-mode` to delegate routine decisions within a scope you specify. For example, P1 can push a tested change to an authorized branch while an unexpected cost goes to the contact. Unclear or failed evaluations leave the affected action pending.

Even in auto-mode, P1 tries the available local tools first. If a required check still needs your help, P1 asks only for the missing action or observation, such as connecting a device or reading its display. P1 records your evidence alongside its own results and holds `approve` until the check passes.

A passing review never authorizes a merge. Approve the exact PR and revision through a trusted channel the designated merger can verify. If both sessions share a GitHub account, use a separate human approval channel. When approvals happen in private chat, designate the contact as merger.

A new head needs fresh human approval unless you explicitly allowed unchanged restacks for that PR in advance and `git range-diff` confirms the same patches. Even then, both players repeat verification on the new base and head.

### Who asks you for direction?

In the [export example](docs/handoff.md), P1 handles decisions. Both players read the same PR, so P2 can act on your answer without asking again. Even when P2 handles decisions, P1 can ask you directly for missing test evidence.

```mermaid
sequenceDiagram
    actor Owner as You
    participant P1 as Player 1
    participant PR as GitHub PR
    participant P2 as Player 2
    P1->>PR: Link issue 42 and post the local verdict
    P2->>PR: Flag unclear legacy behavior
    PR-->>P1: Decision needed
    P1->>Owner: Should legacy exports stay unchanged?
    Owner-->>P1: Yes, preserve the old format
    P1->>PR: Record the decision, test and push the fix
    P1->>PR: Post a fresh verdict for the new revision
    PR-->>P2: New revision ready
    Note over P2: Review both formats using the diff and CI
    P2->>PR: Post review and evidence
```

### Feedback and shared knowledge

After each handoff, players wait for host events or check for feedback every 30 seconds. Both methods stop after 30 minutes by default and leave a short status of what is still pending. The optional watcher uses Python 3.9+ and authenticated GitHub CLI with JSON and pagination support. It prints a digest, event, state and revision. Other hosts can use their own GitHub tools.

For lasting decisions, see the [project wiki](docs/index.md) and its [OKF 0.3 example](skills/player-one/references/okf/index.md). Wiki maintenance is optional.

---

## Templates

| # | Template | Use it for |
|:--|:---------|:-----------|
| 1 | **PR description** | Changes, linked issues and test evidence |
| 2 | **TDD / Spec** | Design decisions, migration and rollout plans |
| 3 | **Bug report** | Reproduction steps and expected versus actual behavior |
| 4 | **Prioritized request** | Customer impact and estimated effort |
| 5 | **Feature request** | Requirements and acceptance criteria |
| 6 | **Generic engineering ticket** | Follow-ups and technical debt |

### Style rules

Keep the text proportional to the change. Use concrete evidence and visible placeholders for unknown facts. Keep temporary handoffs in the discussion and distinguish local tests, simulations and CI results.

### Templates in your repo

Use the [writing skill](skills/github-writing-templates/SKILL.md) to prepare blank templates under `.github/` and a design document template under `docs/templates/`. Existing project conventions take precedence.

---

## Stacked PRs

Build the foundation first. Each dependent branch targets the branch below it and must pass its own checks. Review the lowest eligible layer, fix defects on the owning branch and retest affected descendants after a rebase. Keep independent changes on separate branches from trunk.

The [stack workflow](skills/github-stacked-prs/SKILL.md) works with ordinary Git and GitHub. Existing stack tools are optional. Merge only the approved layer.

---

## Usage Examples

**“Implement #42 and let the second player review it.”**
> P1 hands off a verified commit with reproducible checks.

**“Retest the latest correction on PR #17.”**
> P2 checks the current diff, reviews and CI, then hands any local retest to P1.

**“Use auto-mode with P2 as my only contact.”**
> P1 sends unresolved decisions to P2. P2 checks for an existing answer before asking you.

**“Split the parser and importer changes into dependent PRs.”**
> The stack skill maps the dependency and identifies which layer to review first.

**“Draft an issue for the failed export and a PR description for the fix.”**
> The writing skill separates the reproduction steps from the implementation and test results.

---

## Standards

The portable [Agent Plugins 1.0.0](https://agent-plugins.org/) package uses the root [plugin.json](plugin.json) and the [Agent Skills](https://agentskills.io/) directory layout. [Claude Code](https://code.claude.com/docs/en/plugins) uses its [plugin manifest](.claude-plugin/plugin.json) and [marketplace](.claude-plugin/marketplace.json). [Codex](https://developers.openai.com/codex/plugins/build) uses its [plugin manifest](.codex-plugin/plugin.json) and [catalog](.agents/plugins/marketplace.json).

Before a release, run the manifest checks with Bash, Python 3, Claude Code CLI, curl and either Python `jsonschema` or `uv`. The portable schema check needs network access.

```bash
bash scripts/check-manifests.sh
```

### Maintaining the Skills

Edit the shared protocol, wiki guidance and watcher in `skills/player-one`. Edit each role's entrypoint separately. Update the standalone GitHub skills to change their content. Regenerate the bundled copies and run the tests.

```bash
python3 scripts/sync.py
python3 scripts/sync.py --check
python3 -B -m unittest discover -s tests -v
```

## Project Structure

```text
agent-coop-skills/
├── plugin.json                       # Agent Plugins 1.0
├── .claude-plugin/
│   ├── plugin.json                   # Claude Code manifest
│   └── marketplace.json              # Claude Code marketplace
├── .codex-plugin/plugin.json         # Codex manifest
├── .agents/plugins/marketplace.json  # Codex marketplace
├── skills/
│   ├── player-one/                   # Implementation and handoff
│   ├── player-two/                   # Independent review
│   ├── github-writing-templates/     # Six GitHub templates
│   └── github-stacked-prs/           # Dependent PR workflow
├── docs/                             # OKF wiki and walkthrough
├── scripts/
│   ├── check-manifests.sh            # Plugin validation
│   └── sync.py                       # Self-contained skill copies
├── tests/                            # Package and watcher tests
├── LICENSE
└── README.md
```

---

## 💜 Sponsors

This project is free and open source. Sponsors help keep it maintained and growing.

[**Become a Sponsor**](https://github.com/sponsors/proyecto26) | [Sponsorship Program](https://proyecto26.com/sponsors/)

## 🤝 Contribution

When contributing to this repository, please first discuss the change you wish to make via issue,
email, or any other method with the owners of this repository before making a change.

Contributions are what make the open-source community such an amazing place to learn, inspire, and create. Any contributions you make are **greatly appreciated** ❤️.

You can learn more about how you can contribute to this project in the [contribution guide](https://github.com/proyecto26/.github/blob/master/CONTRIBUTING.md).

## ⚖️ License

This repository is available under the [MIT License](./LICENSE).

## Happy vibe coding 💯

Made with ❤️ by [Proyecto 26](https://proyecto26.com) - Changing the world with small contributions.

One hand can accomplish great things, but many can take you into space and beyond! 🌌

Together we do more, together we are more ❤️ <img width="150px" src="https://avatars0.githubusercontent.com/u/28855608?s=200&v=4" align="right">
