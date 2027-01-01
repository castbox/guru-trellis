# Bounded continuity

The independent current-only `delivery_base_continuity` profile is entered
only from `guru-reconcile-task-base:review_continuity_required`. Its
`branch_review_commit` is the prior full Branch Review commit and its
`task_head` is the current committed reconciled HEAD. The recorder requires
`task_head == HEAD`, requires the prior review commit and `new_base_head` to be
ancestors of that HEAD, and recomputes the committed tree identity to match the
exact `candidate_tree_sha256`. The profile also binds one exact
`old_base_head...new_base_head` pair, relevant paths, and original resume target.
It reviews only that bounded integration surface; it does not rewrite or replay
the task-content review and its success is not a full Branch Review.

The committed-tree reader consumes the candidate row representation defined by
[`guru-reconcile-task-base`](../../guru-reconcile-task-base/references/contract.md#candidate-and-script-boundary).
It includes `160000`/`commit` gitlinks using their recorded path and OID without
reading child objects or initializing submodules. Blob-backed rows and existing
recorder/checker identity comparisons remain unchanged; this consumer does not
define a separate algorithm or rewrite the producer's candidate token.

Live parent-worktree checks ignore child initialization, HEAD and internal
changes. They still include staged parent gitlink additions, pointer updates,
deletions and type replacements from the parent index. Committed-range and
cached differences retain parent gitlinks even when local Git configuration
ignores submodule worktree changes. No child repository is read or updated.

## Continuity result

Continuity2.0 binds exact prior review, actual committed integration pair/tree
and original resume target. It reviews bounded integration, never writes a new
check or full_review and does not author full-review dimensions or two passing
judgments. Its existing semantic result carries the bounded conclusion.
