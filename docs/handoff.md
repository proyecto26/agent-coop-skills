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
| P1 opens PR 17 at A and links it from issue 42 | Both sessions follow PR 17 |
| P2 finds ambiguous legacy behavior | P2 sends P1 decision D1 with the failing case, recommendation and impact |
| P1 checks prior decisions | Only P1 asks “Should legacy CSVs keep the old empty-file behavior? I recommend preserving it to avoid breaking nightly imports.” |
| The owner agrees | P1 relays D1 with the decision, scope and source. P2 comments with a failing legacy fixture as the correction needed. P1 owns the fix |
| P1 pushes B and says “addressed” | P1 reruns both cases locally. P2 checks the diff and CI on B and comments that no in-scope findings remain |
| The owner approves B but a new commit C arrives | Both players discard approval for the current head and recheck C. Neither merges B or C. A restack whose range-diff shows the PR's commits unchanged would keep the approval |
| Ten minutes pass with no fresh approval | The task stays open with the latest evidence and next owner recorded |

If P2 is the contact, P2 asks D1 directly and P1 waits only on legacy behavior. When both sessions share a GitHub identity, the human answers in the contact's trusted conversation.
