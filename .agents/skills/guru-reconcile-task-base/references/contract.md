# `guru-reconcile-task-base` Contract

## Actual integration entry

Only the original stage owner invokes this Skill for actual merge conflict,
concrete required-check integration failure, this original merge flow’s
confirmed existing server update requirement, explicit dependency/requirement
incorporation, or user-requested synchronization. Behind/base SHA alone never
triggers it. guard-task-base-pair and its default edges are retired.

Retain the six Delivery profiles and resolved-candidate entry. Select one fixed
target OID before invocation and supply it as selected_base_ref; every candidate,
executor, recorder/checker and recovery uses that same object. Pre-review
old-base computation reads only that fixed pair’s unique merge base; it does
not observe a moving remote ref. Content baseline B remains separate.

## Common causal authority impact

Read `.trellis/spec/workflow/causal-completion-semantics.md` when judging the
exact base delta's dependency impact. If that authority or mechanism/evidence
assumptions changed semantically, identify the earliest affected original owner
and use this profile's existing planning, implementation or review-continuity
route. An unchanged applicable mechanism reuses its qualification while the
current stage still reviews its own evidence. Unrelated bytes or a version
identity alone do not require all-stage requalification; runtime/digests do not
make that semantic choice. The common spec owns no integration route.

## Bounded Reconciliation Owner

This Skill owns only the semantic impact judgment for one exact caller-supplied
task and old/new base pair. It consumes the current task authority and planning,
the exact base delta, candidate validation facts, and qualified base-impact
candidates. It does not own or consume the broad Guru semantic retrieval SSOT,
construct a repository-wide concept family, or infer absence from an unbounded
search. A repository-searchable negative conclusion not established by these
closed inputs is insufficient evidence and fails closed.

The AI reviews three independent dimensions:

1. authority impact from live Issue, accepted requirements, Docs SSOT and scope;
2. task-content impact on approved planning, task code, tests and documentation;
3. integration impact for the exact candidate pair, conflicts and affected
   validations.

These dimensions carry two independent clocks. The exact old/new base pair is
the integration clock. Live Issue authority, accepted scope, approved planning
assumptions, and task content form the authority/task-content clock. Advancing
the integration clock alone never makes planning stale and never changes the
caller's closed `resume_target`. If authority and task content remain unchanged
and the exact candidate is compatible, `delivery_post_plan`, `delivery_post_check`, and
`delivery_post_commit` create one checked local reconciliation merge commit before
returning `reconciled`. `delivery_post_plan` preserves `delivery_activation`; `delivery_post_check`
and `delivery_post_commit` both route to bounded candidate/Check applicability re-entry. The three post-review profiles
also return `reconciled` when the candidate preserves the reviewed-content
identity. When that identity must advance, only those three profiles may return
`review_continuity_required`. Bounded continuity does not itself require a new
full Branch Review or provide a public gate pass. Its workflow consumer rereads
public Check and full-review applicability for the reconciled candidate:
missing/stale Check reenters the original bounded candidate/Check owner;
missing/stale full review returns to the original Branch Review owner to judge
prior complete coverage plus actual integration delta. `planning_stale` is valid only when current live
authority or an approved planning assumption has actually changed; it carries
exact reason refs for that change.

Base identity or path overlap alone is not a finding, stale result, pass, or
block. Insufficient applicable evidence fails closed. A semantic conclusion is
recorded only after the AI has bound the pair, reviewed scope, key delta,
validation adequacy, findings, remaining boundaries, and exactly one exit.

The AI first follows
[Qualification Applicability](../SKILL.md#qualification-applicability) for the
exact base delta. When normal requires a current invocation, form its actual
nonempty candidate-only set and invoke
`guru-qualify-normal-scenario:base_impact_candidate_set`. Candidate inputs carry
observation and live locators only, never impact classification, severity,
route, or a caller-authored normal-path conclusion. `classified` returns to this
owner before impact/severity/route work; `scope_confirmation_required` enters
requirements clarification; `mechanism_revision_required` returns here for
remove/replace and a fresh candidate round; `blocked` stops. Rejected candidates
cannot become validation obligations, findings, implementation, planning stale,
or clarification. The base checkpoint records only this owner's final
direct-consumer result and never embeds or references qualification state.

## Candidate And Script Boundary

`execute-base-candidate` creates a detached temporary worktree, merges the task
HEAD into the new base without committing or updating a persistent ref, runs
only closed argv-array validation commands, records objective return codes and
candidate tree identity, and removes the worktree. It never selects commands,
interprets failures, resolves conflicts, or chooses a route. Arbitrary shell
strings are rejected.

Candidate and persistent reconciliation use the same stage-0 index identity
owner, `index_tree_digest`. In Git index order, each `160000` gitlink contributes
`path_bytes + NUL + b"160000" + NUL + index_oid_ascii + NUL`.
The recorded pointer participates directly: no `cat-file` call, initialized
submodule, local child commit object, credentials, or remote download is needed.

Parent cleanliness, pending-work preservation and resolved integration-path
checks use the same parent-only status projection. Child initialization, HEAD
or internal changes do not trigger a stash or block reconciliation. Staged
parent gitlink additions, updates, deletions and type changes remain visible;
resolved-path validation compares exact parent index entries.
All blob-backed entries retain
`path_bytes + NUL + sha256(blob_bytes).hexdigest().encode() + NUL`, including
ordinary files, executable files, and symlink target blobs. The final identity
is SHA-256 of the concatenated rows. This does not expand blob-backed mode-only
identity semantics or change their existing read-failure behavior.

Each scan requests unique blob OIDs once through one `cat-file --batch`, with
both request and response carried by temporary files. Content hashing reads
bounded chunks; only per-OID digests remain in memory. Original index order
still owns the final rows. A public invocation shares only the committed-tree
digest, keyed by repository and freshly resolved immutable HEAD tree, between
its two full result validations. Independent calls and mutable indexes share
no cache; both results retain their own identity, receipt and digest checks.

Trees without gitlinks retain byte-identical digests and existing successful
short-lived evidence. The previous implementation could not produce successful
candidate evidence for a gitlink tree. Rerun those failed attempts with the
updated complete preset/runtime; do not migrate errors into candidate tokens.
There is no digest/schema version bump, fallback, or dual-read path. Existing
managed-copy consistency and live candidate-tree comparisons remain in force
when updating between candidate validation and persistent reconciliation.

For every compatible pre-review result and every post-review continuity result,
the AI completes the semantic gate before any persistent Git write. It then
displays the exact branch, prior task HEAD, operation-scoped old/new pair,
candidate tree, commit message, and the fact that no push or remote mutation
will occur. A post-review continuity action also displays the prior full-review
commit. Current-dialogue confirmation under
`.trellis/spec/workflow/workflow-contract.md#interaction-budget` authorizes only
that displayed invocation and stays out of requests, results, checkpoints and DTOs.

`execute-base-reconciliation` is package-private. It requires a uniquely
branch-bound task worktree at the exact prior task HEAD and binds the
fixed selected OID to the exact operation target. For pre-review profiles it re-derives the
old base from the live merge base. For post-review profiles it validates the
adjacent old-base ancestry and prior full-review ancestry. It creates one local
`--no-ff` merge commit and verifies exact parent order, result ancestry,
candidate tree identity, and final cleanliness for post-review profiles.
Read `preserved_worktree_paths` from the task checkout's
`.trellis/guru-team/config.yml`. Only unstaged local changes to exact tracked
files qualify. Before merging, reject staged changes to listed paths. If
listed local changes coexist with other pending changes, leave all files
in place and require the caller to handle the other changes first. With
only qualifying changes, preview the resulting tree with
`git merge-tree --write-tree`. Merge directly without a stash or Git autostash.
If the merge would replace a local change or restore a locally deleted
file, stop before merging and report the paths. Save the changes separately
and reconcile with upstream, or revise the project policy and task scope
before retrying. Recovery and result checks use the same exception.

With no local changes to listed files, including when the list is empty
or absent, pre-review changes may be staged, unstaged, or untracked.
The executor temporarily shelves them, commits only the reviewed
base merge tree, then restores their index and worktree state before returning.
Its checker reads the committed tree rather than the restored dirty index.
An unsuccessful merge or candidate mismatch aborts back to the prior HEAD and
restores pending changes; if restoration fails, the exact stash remains for
manual recovery and the route stops. The executor never pushes or records user authorization.

The recorder and checker validate the AI-authored result and live Git facts.
They do not generate semantic retrieval terms or infer impact/route. The
ignored `base-reconciliation.json` checkpoint contains only the exact pair,
selected exit, minimal consumer fields, and local digest. It is deleted after a
successful same-owner public invocation; stale state is removed before a fresh
review rather than chained.

## Managed manifest conflict continuation

This is part of the existing Git conflict resolution, before either resolved
candidate entry. It applies when two normal canonical changes and their
installer outputs conflict at `.trellis/guru-team/extension.json`, so the tools
inventory cannot parse the working file. It adds no public profile or exit.

1. Read the actual Task/Delivery, branch, checkout and any existing PR identity.
   Fix the prior task HEAD `H`, selected integration target and active
   `MERGE_HEAD`. Read `H:.trellis/guru-team/extension.json` with ordinary
   `git show`, and its mode with `git ls-tree`. Establish that this is the
   complete old installer-generated manifest for the prior installation.
2. Restore only that complete blob and mode to the manifest's working file.
   Keep its original source/provenance and every managed hash. Preserve the
   merge operation, index conflict stages and unrelated work. The working file
   now supplies an old inventory preimage; it is not the combined installation
   or a final stage-0 candidate.
3. Resolve the actual canonical conflicts under their original owners. Load
   [the original tools owner](../../guru-upgrade-tools/SKILL.md) from the
   complete combined canonical source and follow its
   [manifest preimage contract](../../guru-upgrade-tools/references/contract.md#managed-manifest-preimage).
   The AI reviews each affected managed path; the original installer produces
   the final manifest and projections from that combined source.
4. Read the actual final installation results, both sides' retained behavior,
   target resolver, installed/native/drift checks, sidecars and modes. Only
   then stage the final generated manifest and resolved paths under the
   existing resolution procedure. Verify zero unmerged entries and construct
   the reviewed final tree/index digest. Compare the generated inventory and
   installed bytes, not just `installed_at`, to establish that the temporary
   preimage is no longer the candidate.

If `H` has no complete usable manifest, provenance is unclear, or a relevant
unfinished operation overlaps, stop at the original source/tools/transaction
owner. Do not splice JSON, fill old hashes with successor hashes, relax the
parser, or reconstruct a manifest. Unknown mutation resumes the original
operation before another prepare. No preimage ledger or new recovery state is
written. This step preserves the same Task/Delivery, branch, checkout and PR;
the existing resolved executor alone owns parent/tree checks and its exact
current-Task dirty metadata exception.

## Pre-Implementation Resolved Baseline

The two private candidate/reconciliation requests add the closed optional
`resolved_candidate` object with exactly `stage0_tree` and `integration_paths`.
Omitting it retains the ordinary clean-merge algorithm. Persistent consumption
is restricted to `delivery_post_plan` with `resume_target=delivery_activation`;
it creates no new public input, exit, checkpoint, or downstream gate.

This owner reads the current live source, approved planning and exact base
delta for the same Task generation and Delivery, resolves the genuine document
conflict, and selects the integration paths. In a temporary index, build the
stage-0 candidate from the resolved live index and restore every unselected
entry to the prior task HEAD. Path selection, preservation of both authorities,
planning applicability, resolution sufficiency and validation choice remain AI
judgments. The real index/worktree are never rewritten by candidate building.

`execute-base-candidate` verifies current HEAD, one active selected-base
`MERGE_HEAD`, zero unmerged entries, no other sequencer, and the reviewed
candidate path set. Every prior-HEAD-to-candidate change must be selected;
selected live index mode/oid/stage entries must equal the candidate, and
selected paths must have no unstaged changes except the listed local
changes kept outside the stage-0 tree. For both resolved routes, reject
staged edits to listed files. A listed entry produced by Git's merge of
the committed parents may remain in the reviewed integration tree.

The executor loads that exact tree into a temporary detached checkout,
runs the AI-supplied argv-array baseline checks,
returns the original candidate facts using `index_tree_digest`, and removes
the checkout. Baseline validation proves integration and planning applicability;
unimplemented business scope is not a prerequisite and receives no Check pass.

After the baseline semantic gate, display the exact Task/Delivery, branch,
prior HEAD, live operation pair, `MERGE_HEAD`, selected paths, tree/digest,
message, parent order `[prior_task_head,new_base_head]` and zero remote effects.
Confirm this Git invocation under Interaction Budget before writing.
No authorization is present in a request, schema, result or checkpoint.

`execute-base-reconciliation` rechecks the branch-bound Task/Delivery, selected
ref and unique old merge base, active merge facts and candidate equality. It
loads the reviewed tree into a temporary `GIT_INDEX_FILE` and uses ordinary
`git commit`. The real index, unrelated staged/unstaged/untracked content and
parallel pending planning remain intact; no stash or reset occurs. Commit
readback verifies exact parents, tree, message, digest and terminal merge state.
The original receipt then enters record/check/invoke and returns `reconciled`
to the original Activation owner for the same Task generation and Delivery.

If stdout is lost, the same request may recover only the current HEAD with
those exact parents/tree/message/digest, the same selected base/old pair and a
terminal Git operation state. Unrelated pending changes remain allowed only
when no preserved local changes coexist. The receipt identifies the existing
commit. Recovery never commits or amends.
Ordinary HEAD/base/tree/index changes, unresolved conflicts or changed reviewed
paths stop without altering the existing state and require this owner's fresh
read/re-entry. Actual authority/planning changes follow its existing semantic
exits. This route does not call business Check, Task Commit, Branch Review or
readiness; those owners run after implementation.

## Post-Implementation Conflict-Resolved Candidate

The `delivery_resolved_candidate` profile is entered only from
the original Reconcile owner's actual resolved-integration judgment. Its public input binds the
actual committed candidate anchor, active `MERGE_HEAD`, selected new base, stage-0
tree object, index-tree digest, exact parent order, branch, and commit message.
It never consumes the ordinary Task Commit path.

`execute-resolved-base-reconciliation` accepts only the exact branch-bound task
worktree with `HEAD == committed_candidate_anchor`, one `MERGE_HEAD == new_base_head`,
zero unresolved entries, no untracked paths and no other Git sequencer.
Keep only the qualifying unstaged local changes described above and the
following metadata exception outside the tree. Only the exact current
`task_ref/task.json`, already validated through
the public Task/Delivery identity, may retain an unstaged regular-file metadata
update from the original workflow. Other Task records and arbitrary metadata
paths receive no exception. Preserve that file's exact worktree bytes and index
entry before and after execution; never stage, reset, or include the update in
the reviewed tree. The stage-0 tree and index digest must equal the reviewed input
before one local merge commit is created. It performs no push or remote
mutation.

If stdout is lost after that commit, the same request may recover only when
current `HEAD` has the exact reviewed parents, tree, and message in a terminal
Git state with the same preserved-file and current-Task metadata exceptions.
Recovery preserves the current bytes and index entries of those files.
It returns the existing commit and never creates a
second commit. The executor records no public Check gate and does not advance the public
Delivery phase. The original implementation owner retains fixed B, legally
re-enters implementation when required and binds the actual reconciled HEAD
with begin_check. It does not repeat an independent pre-review Check.
`project-resolved-full-review` consumes the version2.0 resolved input/result,
explicit Review authoring and actual candidate. It verifies checking phase,
exact reconciled HEAD/base, complete fixed B, and current candidate content.
It emits Review input2.0 without check_result_id. Conflict resolution, both
parents, combined semantics and affected unchanged consumers remain in the
single committed Review's complete scope. This projection is deterministic;
it is not a Review pass or a Reconcile external exit. Old version1.0 inputs and
Check-bound projections require the pinned complete provider in MIGRATION-794.

## Exits

- `reconciled`: the workflow router receives task/current-base identity and the
  checked resume target. `delivery_post_plan` preserves Delivery activation; `delivery_post_check`
  and `delivery_post_commit` retain the `phase2` transport discriminator for
  bounded implementation/Check reentry over the actual delta and affected
  dependencies; it never means unconditional replay or another commit.
  Post-review profiles preserve their
  closed target when no bounded continuity review is needed.
- `review_continuity_required`: Branch Review receives the exact old/new pair,
  prior full-review commit, current reconciled task HEAD, candidate tree token,
  semantically relevant paths, and original route for bounded continuity. This
  exit is invalid for `delivery_post_plan`, `delivery_post_check`, and `delivery_post_commit`, and cannot
  substitute for the first complete Branch Review.
- `implementation_required`: implementation receives exact finding refs and
  resumes the affected downstream graph.
- `planning_stale`: Planning receives exact reason refs for changed live
  authority or an invalidated approved planning assumption; a base advance by
  itself is not sufficient.
- `scope_confirmation_required`: Requirements Clarification receives exact
  proposal refs; any user confirmation remains dialogue-local.
- `blocked`: stop with zero public payload.

Unknown, multiple, stale, consumer-mismatched, or structurally invalid results
fail closed.

## Compatibility

The continuity output and private result are direct current-only 2.0 contracts.
Older continuity output/private checkpoints require original-owner fresh review,
not a fabricated DTO. Missing content/authority facts return to their original
producer without forcing an unnecessary Reconcile. The package never reads another Skill's private
checkpoint, restores the retired shared compatibility dispatcher, rewrites
tracked task artifacts, or creates a remote ref or commit.
