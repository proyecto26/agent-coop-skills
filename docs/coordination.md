---
type: decision
title: Authority and shared context
description: Two sessions use the repository for coordination and one human contact for unresolved decisions.
sources:
  - resource: "https://yuzhenmao.github.io/DeLM/"
  - resource: "https://github.com/temporalio-labs/temporal-agent-kit/blob/main/docs/guides/approvals.md"
  - resource: "https://github.com/vinceblank/agent-tempo"
  - resource: "https://cloud.google.com/blog/products/data-analytics/introducing-okf-v0-3"
  - resource: "https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f"
---
# Authority and shared context

## Coordination

[DeLM](https://yuzhenmao.github.io/DeLM/) motivates a shared queue and incremental findings. Each seat sees the same task and can advance it asynchronously. The contact relays decisions while both agents select eligible work. Seat names borrow the player idea from [agent-tempo](https://github.com/vinceblank/agent-tempo). Session identity is separate from provider identity.

## Approval

The [Temporal approval guide](https://github.com/temporalio-labs/temporal-agent-kit/blob/main/docs/guides/approvals.md) motivates opt-in evaluation of actual arguments. Our protocol expresses the rules as agent instructions. Enforcement stays with the host and repository permissions. An uncertain result leaves the action pending. Only the contact surfaces the question. The [walkthrough](handoff.md) illustrates this boundary.

## Knowledge

Following [LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f), keep original evidence and update a linked synthesis when a durable decision changes. Use [OKF 0.3](https://cloud.google.com/blog/products/data-analytics/introducing-okf-v0-3) for the index, concepts, sources and dated log. Keep the operational queue in the tracker. A verified concept can explain a decision but cannot authorize a tool call.
