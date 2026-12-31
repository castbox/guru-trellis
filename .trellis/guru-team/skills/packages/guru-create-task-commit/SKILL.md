---
name: guru-create-task-commit
description: Create a fixed local Delivery candidate before independent complete Review.
---

# Create Task Commit

Before substantive output, read `.trellis/spec/workflow/clear-technical-writing.md`
in full and apply it within this entry's existing scope. Until that read succeeds,
use only short progress messages or concrete missing-dependency diagnostics.
State the current action or missing item; make no unverified claim. If the file
cannot be read, pause substantive output, then read it and resume the same
request when available. No additional approval is needed for that recovery.

Read `.trellis/spec/workflow/workflow-contract.md#interaction-budget` before
any confirmation, choice or clarification. This Skill retains its own action
plan, confirmation boundary and execution/recovery contract.

Read and apply `.trellis/spec/workflow/workflow-contract.md#candidate-applicability-and-coverage`
for shared candidate coverage, engineering facts and recovery. This package
retains its own current judgment, formal result and action boundary.

Read [references/contract.md](references/contract.md) completely before execution.
Use the current Delivery aggregate3.0 and its two pre-review profiles. Read the
selected planning_root and Task accepted scope. Complete implementation,
engineering self-checks and necessary knowledge integration/readback first.
This semantic gate judges the exact local commit action; independent complete
implementation review remains pending.

For dirty work, verify the isolated task worktree with
`check-task-checkout-boundary.sh` and exclude base and Delivery target branches.
On a checkout mismatch, nonstandard commit, `unreviewed-blocking` or
`ambiguous-blocking` path, stop for the user's decision. With only
`task-reviewed` and protected `unrelated-preserved` paths, complete semantic
review and run the installed complete package's `scripts/prepare-task-commit.sh`
once. Show the exact repository, branch, HEAD, reviewed paths and structured
Chinese message. Directly invoke
`scripts/invoke.sh --candidate-artifact <prepared-locator>` for that unchanged
action without a separate prompt. Preserve unrelated paths and index.
No authorization enters public input, runtime, Task state or archive.

For clean committed reentry, use `scripts/invoke.sh --input <input.json>
--owner-result <semantic-review.json>`. Both arguments are regular JSON file
locators; one may be stdin `-`. This validates the actual committed candidate
without stage, hooks or a new commit. Read the contract's Plan2 source rules.

The exact executor, hooks, isolated index, path checks and same-commit recovery
remain in force. Candidate4.0 and receipt3.0 are owner-private ignored state.
Only the public invocation emits a formal exit. Return exactly one of
`pre_review_committed`, `revision-required` or `blocked`. The first exit goes
only to the fixed-candidate router, never directly to Publication.
Hand `task_ref`, `delivery_key` and `branch_review_commit` to that router.
The implementation owner follows
[Candidate construction and public operations](../guru-author-task-plan/references/delivery-candidate-operations.md#fixed-delivery-range)
in the Task worktree root. Even a clean commit requires `--head` and
`--paths` with at least one reviewed content file.

Old final Check-bound and early Draft profiles are retired from current calls.
Use MIGRATION-794 and the complete pinned old provider to recover actual old
operations. Do not synthesize a new pass from their results.
