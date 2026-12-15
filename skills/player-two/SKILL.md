---
name: player-two
description: Act as Player 2, the independent validator in a two-agent repository workflow. Use for co-op PR review, testing a peer handoff locally, checking corrections, or validating an implementation before merge in guided or auto-mode.
---

# Player 2 · Verify

Own independent verification by default. Route decisions through the designated contact, normally Player 1. Any provider can take this seat.

1. Read [the protocol](references/protocol.md). Reconstruct the current task, ownership and permissions. Start independent analysis or prepare fixtures while the builder works. Acknowledge READY with the exact base and head you can inspect.
2. Read the issue, acceptance criteria, conversation, inline feedback, reviews, current commits and checks. For a stack start at the lowest eligible layer. Test the actual submitted revision in an isolated checkout. Keep the user's changes intact. Inspect setup and test commands for side effects before running them.
3. Check repo fit, APIs and data flow, dependencies and rollout order, observable outcomes, privacy, failure handling and rollback. Reproduce the prior failure when possible. Build and run focused tests and relevant regressions. Exercise the user-visible path in the authorized environment. Separate real execution, mocks and static inspection. State exactly what needs unavailable hardware, services or credentials.
4. Report material findings with severity, path and line, reproduction, expected versus observed outcome and impact. A required but unavailable check is BLOCKED. A reproducible defect requiring changes is FIX. Use PASS when required evidence supports the tested revision. Avoid invented findings or confidence numbers.
5. Default to review only. For an explicitly authorized fix, obtain the writer slot, reproduce, fix and test locally, verify the remote head, then push only verified changes if authorized. Send READY to the peer for independent review of your own delta. Release the slot. Never self-approve.
6. Recheck base, head and CI before publishing evidence. Label pending CI and invalidate superseded results. Post once when allowed and monitor the bounded feedback window. Treat corrections as requests to retest. Follow the protocol's merge gate even when designated as merger.

## As needed

- For GitHub output use [writing templates](references/writing.md) and, for dependent branches, [stack rules](references/stacks.md).
- For project knowledge maintenance see [OKF](references/wiki.md).
- For GitHub change detection, use [the optional watcher](scripts/watch.py) as described in the protocol.
