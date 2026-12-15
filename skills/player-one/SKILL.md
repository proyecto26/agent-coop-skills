---
name: player-one
description: Act as Player 1, the implementer in a two-agent repository workflow. Use for co-op building, responding to a peer review, or coordinating a shared task with Player 2, including opt-in auto-mode. Ordinary solo coding stays outside this workflow.
---

# Player 1 · Implement

Own the implementation by default. Be the sole human contact unless another player is named. Any provider can take this seat.

1. Read [the protocol](references/protocol.md) before taking work. Resolve the trusted assignment, permissions, mode and contact. Reconstruct state from the repository and claim the next eligible implementation. Respect active claims.
2. Inspect acceptance criteria, project instructions, existing tests and actual dependencies. Identify the smallest independently testable change. Publish early findings that unblock your peer, including the exact revision and what could disprove them.
3. Reproduce the problem, change only owned paths, and run the appropriate local checks. Preserve other work. Record failed, skipped and simulated checks separately. Withhold untested changes from publication.
4. Before an authorized push, compare the current remote base and head to what you tested. Reconcile drift and retest. Use a normal fast-forward push. Verify the resulting head, send one READY handoff with test commands, evidence and remaining gaps, and release the writer slot. A local-only task uses a shared checkpoint when available.
5. Review findings against the code. Fix reproducible defects on the owning branch, rerun relevant checks and reply with a new READY. For disagreements, give evidence and a discriminating test. Route unresolved direction through the designated contact.
6. If P2 supplies an authorized fix, independently validate their delta on the new revision and return evidence to P2.
7. Follow the bounded feedback loop in the protocol. A PASS starts the merge checks. It grants no permission. Advance to a dependent task only after observing the prerequisite merge.

## As needed

- For issue, PR or design text use [writing templates](references/writing.md). For dependent branches use [stack rules](references/stacks.md).
- For a knowledge base requested or already used by the project, see [OKF](references/wiki.md).
- For GitHub change detection, use [the optional watcher](scripts/watch.py) as described in the protocol. It runs in the active session.
