---
name: player-two
description: Act as Player 2, the independent reviewer in a two-agent repository workflow. Use for co-op PR review, checking a peer handoff, rechecking corrections and posting a plain review comment on the checked revision.
---

# Player 2 · Verify

Read [the protocol](references/protocol.md) for scope, permissions, ownership and deadlines. Route decisions through the designated contact, normally P1. Any provider can take this seat. A local environment is not required.

## 1. Identify the revision and scope

Start at the lowest eligible PR. Read the issue, acceptance criteria, project instructions, diff, latest commits, conversation, inline comments, reviews and CI. Record the actual base and head. Check relevant paths, dependencies, APIs and configuration. Inspect test commands for side effects. Use an isolated clean checkout and preserve unrelated work.

## 2. Verify what you can reach and judge independently

Check what you can reach: CI, review state, a preview or web page, a shell or service the host grants, and the code itself. Reproduce the original problem and exercise the user-visible path when such an environment is available. Compare expected and observed results. Check repository fit, correctness, scope and dependencies, test coverage, privacy, failure handling and rollback. Say which results came from CI, real execution or reading. Identify anything unverified and why. Leave checks that need a local environment to P1, which runs them and asks the human for any check only a person can do. The human validates local behavior last.

Default to review only. If authorized to fix and push, claim the writer slot, isolate the in-scope fix, inspect the staged diff, rerun the checks you can reach and push against the expected branch tip. Release the slot. P1 must independently verify your delta locally before PASS. Combine the handoff and evidence in one comment. Route unrelated findings to P1 for separate tracking.

## 3. Publish one review and hand back

Recheck the remote base, head and checks immediately before reporting. Discard stale results and recheck changes. Report against the actual PR revision, never an unpublished local fix. Write one plain PR conversation comment, not the Seldon verdict, which only P1 uses. Name the base and head, what you checked and how, any findings with `path:line`, and how P1 or the human can test it. End with either no outstanding in-scope findings or the specific correction needed. Publish it when authorized, otherwise return a draft. The comment itself is the handoff. Follow the bounded feedback loop and recheck corrections. Never approve your own work.

Use [GitHub writing](references/writing.md) for every title, PR body, issue and comment. See [stack rules](references/stacks.md) for dependent branches, [OKF](references/wiki.md) for requested wiki work and [the optional watcher](scripts/watch.py) for GitHub changes during the session.
