---
type: example
title: An export fix
description: A fictional two-player task illustrates escalation, corrections and revision checks.
sources:
  - resource: coordination.md
---
# An export fix

The owner delegates one branch and a PR for empty exports. P1 is the contact. The following is a fictional example of the [coordination rules](coordination.md). Revision letters abbreviate full commit IDs.

| Event | Outcome |
| --- | --- |
| P1 claims the branch for issue 42 | P2 prepares a test fixture in a separate checkout |
| P1 opens PR 17 at A and links it from issue 42 | P1 posts the local verdict. Both sessions follow PR 17 |
| P2 finds ambiguous legacy behavior | P2 sends P1 decision D1 with the failing case, recommendation and impact |
| P1 checks prior decisions | Only P1 asks “Should legacy CSVs keep the old empty-file behavior? I recommend preserving it to avoid breaking nightly imports.” |
| The owner agrees | P1 relays D1 with the decision, scope and source. P2 comments with a failing legacy fixture as the correction needed. P1 owns the fix |
| P1 tests both cases locally and pushes B | P1 posts `approve` for B. P2 checks the diff and CI on B and reports no outstanding findings |
| The owner approves B, then P2 pushes an authorized fix C and says it was not tested locally | P2 stops. P1 tests C independently and posts a fresh verdict. P2 reviews the combined revision. Approval for B cannot authorize a merge of C |
| Thirty minutes pass with no fresh approval | The task stays open with the latest evidence and next owner recorded |

If C had been an unchanged restack, the owner’s approval could carry over only with explicit prior permission for this PR and a matching `git range-diff`. Both players would still have to verify C.

If P2 is the contact, P2 asks D1 directly and P1 waits only on legacy behavior. When both sessions share a GitHub identity, the human answers in the contact's trusted conversation.
