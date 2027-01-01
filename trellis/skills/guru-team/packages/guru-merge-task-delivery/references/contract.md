Read and apply `.trellis/spec/workflow/workflow-contract.md#candidate-applicability-and-coverage`
for shared candidate coverage, engineering facts and recovery. This package
retains its own current judgment, formal result and action boundary.

## Public Delivery integration 1.0

### Current JSON input carriers

Current Delivery merge commands read `--input` and `--review-input` from an
existing regular, non-symlink UTF-8 JSON file or `-` for stdin. Inline JSON is
unsupported. Absolute file paths identify that file. Relative paths resolve
under `--root` first, then under this package. Use stdin for only one JSON
parameter in a call. The current profiles are `delivery_ready_for_merge`,
`delivery_merged_recovery`, `delivery_adopt_merged_pr`, `delivery_scope_withdrawal` and
`delivery_scope_revision`; each retains its own input and review schema.

For a current Delivery, validate the live PR against the same PublicationFact,
expected HEAD, target and current readiness. The active checkout must retain
the reviewed commit and target. Its local branch name can differ from the PR
head branch. The legacy profile retains its local branch name check.

For a new expected-head merge, load the current profile/schema/example through
the Interface. Author the real Publication/Delivery input and save it to a
call-local file, such as `.trellis/.runtime/merge-call/input.json`. Then preview:

```bash
bash .trellis/guru-team/skills/packages/guru-merge-task-delivery/scripts/preview-task-delivery-merge.sh --root . --input .trellis/.runtime/merge-call/input.json
```

Consume the intermediate receipt's `result.facts`. Complete this owner's
six-dimensional semantic review and confirm the action under
`.trellis/spec/workflow/workflow-contract.md#interaction-budget`. Save the semantic review, without authorization fields, to a
regular file and invoke the original owner:

```bash
bash .trellis/guru-team/skills/packages/guru-merge-task-delivery/scripts/invoke.sh --root . --input .trellis/.runtime/merge-call/input.json --review-input .trellis/.runtime/merge-call/review.json
```

The same current call can supply input through stdin with
`--input - --review-input <regular-review-file> < <regular-input-file>`.
An existing regular input file can likewise accompany `--review-input -`.
The original parser, schema, semantic gate, expected-head transaction and
same-result recovery apply to both carriers. The private `--gate` locator
retains its original package-owned file contract.

An unsupported inline value or an ordinary file probe/read failure returns
the existing `unsafe_path` error at `input` or `review_input`. Write the JSON
to a readable regular non-symlink file, or supply stdin, then rerun the original
command. JSON syntax/object errors retain their original entry-specific
diagnostics. Schema and live fact errors retain their existing diagnostics.

Formal `legacy_control_retirement` and `legacy_history_verification` dispatch
to their original legacy owner. They retain inline JSON, a regular UTF-8 file
or stdin. The separate `legacy-maintenance` port retains that same carrier
domain. History queries and private migration keep their separate contracts.

### Manual MERGED recovery

`delivery_merged_recovery` is a terminal-only semantic profile of this original
owner. Its input is mode, TaskRef, public DeliveryKey, repo and PR number. The
actual existing public Publication is required; no old handoff, pre-merge
review, executor receipt, authorization or trailers are reconstructed. This
profile calls no remote merge and owns no new ledger or public model.

Read the exact public Task/generation/Delivery and unique Publication relation,
authenticated repository/PR/base/head/mergedAt/merge commit, two parents and
current target-base first-parent ancestry. Missing association, multiple
Publications for that PR, wrong selection or ordinary mismatch returns
`merge_blocked` with its specific gap. An unmerged PR stays here without a
mutation. Only ordinary two-parent merge commits are supported; squash/rebase
returns `unsupported_manual_merge_method`. Deleted head branches, advancing
base and a different current HEAD do not invalidate immutable attribution.
The executor may fetch missing exact commit objects from the selected repo;
it never changes branches, working files or remote refs.

Before invoking, the AI independently reviews attribution, actual content and
authority, verification truth and the original Completion boundary. Inspect
the complete PR and Publication-to-actual delta, including paths absent from
candidate.paths. Review actual CI/reviews: green, pending, cancelled, missing
and failed all remain observable facts. No status mandates a rerun merely to
record MERGED; no failure becomes pass. Author the separate call-local
`manual-merged-review-1.0` result binding key, Publication result, actual
repo/PR/head/merge/target, observed checks, content-impact judgment and affected
original owners. Its AI gate concerns truthful recovery, never current
readiness or Task completion. It is not persisted. A blocked AI gate stays
with Merge; a stale factual observation requires fresh same-owner review.

Invoke the same `scripts/invoke.sh --input ... --review-input ...`. The
validator checks those exact facts after the AI judgment and uses installed
`candidate_content_ref` on temporary immutable Git bytes/modes/deletions.
Read the full unfiltered delta separately; a paths hash is not a complete PR
impact review. Record actual head/candidate through public
`record_delivery(historical_success=true)` only. Upstream wire `reviewed_head`
names that candidate head; it does not establish a semantic review pass.
Original Publication and gate candidates remain unchanged.

Already recorded exact facts recover the same `delivered` DTO read-only,
including record/projection/output loss. A different existing result is never
overwritten. Archived exact facts are readable; missing archived facts retain
the prospective Plan2 migration prerequisite, without reopen/private writes.
No authorization or review checkpoint is created. `delivered` goes only to
original Completion, which rereads full current scope, actual content/authority
impact and scope-required evidence. Same/equivalent content may reuse only
still-applicable results; changed content returns through affected original
owners. Missing necessary evidence, actual remaining work and changed
authority retain their original incomplete/revision routes. A reliable merge
record neither suppresses a business defect nor completes the whole Task.

### Adopt a merged PR

Use `delivery_adopt_merged_pr` when the original Delivery has no Publication.
The user selects the repository, PR number, TaskRef and DeliveryKey. If the
selected Delivery has a Publication, use `delivery_merged_recovery`. The
standalone and workflow modes use the same facts and review.

Before first recording, use the original registered Task checkout. If the
current session has a different Task or Delivery selection, resolve it through
the original identity or selection owner.

The Merge owner reads the public Task and Delivery. Verify the TaskId,
generation, source, target branch, Delivery profile, planning root and slice.
Read GitHub's actual PR, merge commit, two parents, PR head and current target
branch. The first-parent history of the target must include the merge commit.
The second merge parent must equal the PR head.

Read the original Task record and accepted scope artifact at the PR head and
merge commit. The Task, selected Delivery and accepted scope must match the
current public record. Compare with the unique merge base of the first merge
parent and PR head. Require the PR to introduce the selected Delivery or change
its relation or matching planning evidence. Inherited Task metadata supplies no
PR-specific relation. For a relocated Task, use its public artifact origin to
locate the historical record. Incomplete or ambiguous evidence stops before
recording.

The Merge AI reviews the complete merge-base-to-PR-head and
first-parent-to-merge ranges and actual PR-head checks. Assess whether the PR
effect belongs to the selected Delivery. Keep failed, pending and missing
checks as observed. Review both ranges when they differ. The merge commit
identifies the landed content, including merge edits. The public Candidate
identifies the PR head and its supported paths after the normal Candidate
metadata exclusions. Inspect both complete ranges before those exclusions.

Pass the profile input and separate `adopt-merged-pr-review-1.0` through
`scripts/invoke.sh --input ... --review-input ...`. The review binds the
selected DeliveryKey and scope, PR identity and observed checks. The validator
rereads the objective facts. If they match a passed Merge review, it records
through the original public `record_delivery(historical_success=true)` operation.
The review is call-local. The record uses the existing DeliveryFact and PR
evidence. It carries neither synthetic Publication nor prior gate results.
The invocation performs no remote mutation.

Match an existing identical fact and return the same `delivered` handoff. If a
different fact is already present, keep it and report the mismatch. Only
existing facts can be recovered from an archived Task. Completion reads the
recorded PR head Candidate, the full landed merge and the checks against the
accepted whole scope. Completion owns the evidence and adequacy judgment.

### Public recorded history query 2.0

`discover-task-deliveries` query2 adds TaskRef to the stable Task/repo/base
query. Read only existing public pull-request Delivery facts via the installed
Task2 parser, verify immutable candidate bytes, actual PR/head/merge/two
parents and fixed-cutoff first-parent order, then deduplicate with legal
schema1/2 trailers. Public/trailer identity mismatch stops; a recorded merge
absent from the cutoff cannot be silently omitted: first validate the actual
PR, merge, parents, head and candidate. Exclude it only if its complete
first-parent chain contains B1 and it is a genuine successor after B1.
Unrelated ancestry, incomplete or inconsistent facts fail specifically.
This attribution check never changes the cutoff or scans that successor for
additional Deliveries. General bookkeeping has
neither a public Delivery fact nor lawful trailers and is excluded.
This command never creates/imports or writes Task/Delivery facts. Its actual
temporary Git and candidate-snapshot writes are defined below.
Completion directly reads the public aggregate; it need not rediscover a fact
from a commit message first. Query1 remains trailer-only for its existing
legacy/migration/standalone callers; new manual-fact consumers select query2
explicitly. Existing expected-head/Guru schema1/schema2 paths keep their
original contracts. MIGRATION-557 defines the complete matching adoption.

### Bounded private historical merge migration

The original Merge owner reviews the exact schema-1 gate/cycle and actual
Task/generation/PR/head/body/message/parents plus the public Publication fact.
Only then call owner-private `scripts/migrate-delivery-transaction.sh` with
private `historical_merge_migration` input and actual migration review. For an
already MERGED PR it validates original three-field message bytes and parents,
records only `historical_success`, and retains the minimal key/Publication
result/original gate locator for same-result formal output recovery. The old
gate is a historical source, never a currently passing six-dimension review.
An OPEN PR returns `fresh_merge_review_required` without copying a gate or
performing a merge; the original owner performs current review/confirmation.
No historical message is rewritten into schema-2. Upgrade consumes only the
intermediate receipt and exact owner-private writes for recovery/rollback.
New merges continue to require the five-field schema-2 trailer contract.

`--preview` checks the same actual historical message, parents and target-base
ancestry without writing. It reports only the exact association and any
necessary public-record write. A normal archive move changes `task_ref`, not
the original gate's stable Task identity/generation. MERGED recovery reads that
identity and actual PR facts without requiring an active binding or current
HEAD; an OPEN source still requires fresh current Merge review before mutation.

The installed public store permits archived history reads, not a new
`record_delivery` write. If the reviewed Plan2 target record already contains
the exact historical Delivery fact, this owner validates it and recovers output
without another public apply. If it is missing, stop with the explicit
`delivery_result` migration prerequisite: the original Merge owner must supply
its reviewed historical result in the prospective Plan2 target record. Required
fields are result/owner IDs, minimal PR/merge evidence, pull_request profile,
the exact public Publication candidate, repo/PR/reviewed HEAD/merge SHA/target
ref. No reopen, direct aggregate write or current gate pass substitutes for it.

This current Skill consumes the target installation's reviewed Delivery API
1.0 and Task schema 2.0 through a thin projection. `task_ref` is a locator;
`delivery_key` is the opaque public identity. Read the current `interface.json`
profile schema and its exact exit consumer before invoking. Do not derive an
identity from branch, worktree, legacy cycle, PR, or Task status. D1 and later
Deliveries use the same entry and lifecycle. The public phase never proves a
semantic pass. Historical facts never prove a currently applicable gate.

Read the Delivery's public `planning_root` for its three planning documents and
context JSONL; Task-root PRD remains overall scope. Rework keeps the Delivery
identity and returns through the real current stage owner's public operation to
the earliest affected role. Invalidate only the affected results. Unchanged,
still-applicable execution facts need not be rerun. A successful recorder is
objective evidence only; the AI must actually perform this Skill's full review.
Missing public API or an unmigrated old record stops with precise migration
remediation. Do not install a private alternative, select a source fallback,
convert a legacy checkpoint into pass, or switch an old installation before
upstream migration/default-cutover qualification.

### Expected-head merge and historical recovery

Apply the shared candidate contract to current readiness and publication.
This owner judges its six dimensions, actual payload/Issue semantics, candidate
and live merge facts. It consumes applicable content review without repeating
unchanged business-design review. Expected HEAD, required checks and terminal
readback remain mandatory for their respective entry.

`delivery_ready_for_merge` consumes the exact public Publication result and
current readiness applicability before a new remote merge. Preserve all six
semantic dimensions, real CI/reviews/policy, expected HEAD, exact merge method,
message and first-parent evidence. New merge messages use schema-2 trailers:

```text
Guru-Task-Identity: <stable-task-id>
Guru-Delivery-Schema: 2
Guru-Delivery-Head: <reviewed-head>
Guru-Delivery-Identity: <public-delivery-id>
Guru-Task-Generation: <lifecycle-generation>
```

Schema-1 three-field history remains readable; its attribution must be judged
and migrated by the history owner, never guessed from a cycle. Schema-2 history
returns explicit public identity in its separately versioned result.

Read actual MERGED PR, exact message/parents and current-base ancestry before
projecting `record_delivery(historical_success=true)`. Public projection failure
retains the same recovery input/gate; retries never repeat an already successful
merge and do not demand a current gate to record historical fact. `delivered`
contains only `task_ref` and `task_key` beside the exit; whole-task Completion
rereads all public facts, and Merge never declares overall completion.
`review_refresh_required.reason_code` goes to `guru-publication-review-router`;
implementation re-entry uses this fixed delivery owner and public rework.

### Scope withdrawal in the current stage

`delivery_scope_withdrawal` is an independent semantic entry with mode,
`task_ref` and `delivery_key`. Before authoring its separate review input,
read the current whole-scope decision and selected undelivered slice; judge
that its full scope was withdrawn/replaced, with no remaining obligations in
that slice. Partial changes use ordinary same-Delivery rework. This package
uses only its fixed public role and expected phase; it never accepts a role
parameter or selects an owner from phase. Record the actual reason,
`scope_decision` and minimum evidence through public `stop`, then release the
selection. `delivery_stopped` hands Task identity to whole-task Completion.
Stop preserves commits/PR/resources; PR close and cleanup require their actual
owners and any necessary current side-effect confirmation. Lost output retries
the identical stored stop result and releases selection without another stop.

## Preserved semantic and transaction duties

The pre-merge duties below apply to `delivery_ready_for_merge` and its expected-head
transaction. Terminal-only `delivery_merged_recovery` follows its separate entry
above; historical data is read only by its named recovery or migration owner.

# Contract

## Ownership

`guru-merge-task-delivery` is the sole owner of Delivery merge readiness,
confirmation, expected-head mutation, merge-message trailers, and terminal
recovery. For a new merge it consumes the reviewed publication handoff plus live
facts; manual MERGED recovery consumes the existing public Publication relation
and its own current terminal-fact review.
It does not own readiness, publication, task completion, Issue closure,
archive, Finish, Reactivate, or cleanup.

The current production graph invokes this owner after Publication execution and
routes `delivered` to Completion. Its other exits have the unique workflow or
stop consumers declared by the active interface.

## Public Input

Current `delivery_ready_for_merge` consumes the exact Publication result,
Delivery key, repository/PR/head and actual PR-body revision. New remote
mutation requires current public readiness and candidate, active unique Task
checkout, full semantic Merge review and the exact dialogue-local action.
Historical MERGED recovery reads the actual PR, parents, base ancestry and
trailers before projection; it does not require current HEAD or gate pass.

## Semantic Gate: delivery_ready_for_merge

The AI reviews exactly six dimensions: `active_task`, `pr_identity`,
`checks_and_reviews`, `mergeability`, `repository_policy`, and
`message_and_delivery_boundary`. The reviewed route is one of:

- `delivered`: all dimensions pass, no objective blocker exists, merge commit
  policy is supported, and the exact subject/body/trailers are reviewed;
- `merge_blocked`: a current external, provider, policy, permission, checks,
  or mergeability blocker prevents mutation;
- `implementation_required`: a current-slice task-work finding requires Phase
  2 and carries concrete `finding_refs`;
- `review_refresh_required`: current Delivery review authority is stale and
  carries a concrete `reason_code`.

Only this profile's `delivered` route reaches the new-merge confirmation boundary. The private
gate stores current facts, semantic results, exact message bytes,
an action digest bound to the target branch name, and actual observed facts.
The current private gate is 2.0; the original 1.0 gate's base observation is
validated only for its same-owner migration (MIGRATION-567). It never stores authorization.

## Expected-head Mutation And Recovery

The executor calls exactly:

```text
gh pr merge <number> --repo <owner/repo> --merge \
  --match-head-commit <expected-head> --subject <subject> \
  --body-file <owner-private-temporary-file>
```

There is no squash/rebase fallback. The body file is removed after every
attempt. A successful post-read requires:

- PR state `MERGED` and one merge commit SHA;
- commit subject/body equal the reviewed bytes;
- exactly two actual parents, with second parent `expected_head_sha`; the
  first parent is the target actually used by GitHub, which may have advanced
  since the pre-merge observation;
- remote target base ref equals the merge commit immediately after mutation,
  or, on read-only output-loss recovery after a normal base advance, the exact
  merge commit is proven an ancestor of current base HEAD by GitHub compare;
- trailer Task/Delivery identity, schema `2`, generation and reviewed head are exact;
- the PR body still has no closing keyword;
- the active task identity remains current.

If mutation succeeded but stdout, post-read, or result projection was lost,
the same input and semantic review perform one read-only reconstruction. A
retained gate is checked when present. If the gate was already retired, parent
1 supplies the historical pre-merge base only after every other terminal fact
matches. Unknown or ambiguous terminal state fails closed and never triggers a
second merge.

## Delivery History Discovery: query 1.0

`discover-task-deliveries` is a deterministic package command. Its
closed query contains only the stable task identity, repository, and target
base. It scans the fixed target-base cutoff's complete first-parent history, ignores merge
commits without Delivery trailers, and reads exact schema-1 or schema-2 trailer
block for every matching task Delivery.

Each matching merge is cross-checked against exactly one GitHub merged PR:
same repository, target base, merge commit, reviewed head, and two-parent merge
identity. The command returns only immutable Delivery facts in target-base
order. It never reads a PR body, current task branch, worktree binding, task
creation branch, or ledger. Duplicate or drifted task/head/PR/merge identity
fails closed. Deleting an old head branch or changing the current active
binding therefore does not change historical Delivery identity, while a
bookkeeping merge without the trailers is excluded.

### Fixed cutoff, Git preparation and result 3.0

The original owner authenticates and reads the selected repo/base remote commit
B1 once. It reuses caller data only when the full first-parent history to the
real root and required merge/head/candidate objects are readable. A reachable
shallow boundary is incomplete even when rev-list succeeds. Missing data is
prepared in a call-local temporary bare Git directory from the selected repo,
using immutable SHA fetches without destination refs and with
`--no-write-fetch-head --no-tags --no-recurse-submodules --no-auto-maintenance`.
Only B1 and the finite immutable targets needed for selected public facts are
prepared, each at most once. Every scan and candidate verification uses that
actual Git context. There is no fetch into caller/shared objects or shallow
metadata, ref update, checkout change, merge/rebase, sync commit or Reconcile.

The command is `git_write`: initialization metadata/config/objects/pack and
existing candidate temporary snapshots are real writes, removed on success or
failure. Business/Task/Delivery facts, caller and peer HEAD/index/workfiles,
shared refs/objects/shallow/FETCH_HEAD/tags and remote resources stay unchanged.
Failed preparation, incomplete history or invalid identity returns a concrete
error; the recovery is this query after restoring transport/data access, not a
new business gate or an empty result. No moving-base comparison restarts B1.

Both query1 and query2 now return `delivery-history-result-3.0` with only
schema_version/status/task_identity/repo_ref/base_ref/cutoff_commit/deliveries.
The cutoff is the actual full B1 SHA. Query1 remains trailer-only, query2 keeps
public-record/trailer fusion and deduplication. Result1/2 schemas remain
historical validation assets, never current output fallback. MIGRATION-569
owns the synchronized controlled-consumer adoption.

The original Completion/independent/recovery consumer checks public
repo/base/task/cutoff against its query and current evidence needs, without
producer-private state. Unrelated B2 is directly compatible. Known same-Task
new Delivery or required-evidence changes cause a bounded new query for missing
facts and only affected conclusions, without replaying old business gates.
Lost stdout reenters this producer using explicit query identity; the new
operation returns its own observed cutoff rather than reconstructing lost B1.
History remains optional where Completion already has sufficient public facts.

## Typed Outputs

`delivered` contains only `exit_id`, `task_ref` and `task_key`. Completion
reads the public aggregate and current authority to review all actual Delivery
facts and whole Task responsibilities. Historical facts remain facts; current
The single committed Review, readiness and Completion still require their
own actual conclusions. The Review projects both public check/full_review
results; Merge does not invoke an independent Check or repeat Architecture.

`implementation_required` contains `task_ref`, `finding_refs`, and
`resume_target=phase-2`. `review_refresh_required` contains `task_ref` and a
reason code. `merge_blocked` contains repository/PR identity plus a reason and
remediation. No output mutates task or Issue lifecycle state.

## Current-stage scope revision

`delivery_scope_revision` is this existing owner's semantic re-entry after original
Clarify has published the changed whole-Task scope. Read actual accepted scope,
selected Delivery and obligations; review the retained slice anchors and original
source_selection/revision_refs. Complete the AI gate before invoking this profile.
Do not require stale Planning/Check/Review/Readiness evidence to revise scope.
Project only the reviewed current scope_ref through upstream rework to planning;
invalidate planning/check/full_review/readiness and retain identity, candidate and
historical publication/delivery facts. No new acceptance or approval is inferred.
`delivery_scope_revised` goes only to guru-delivery-scope-revised-router and the
same Delivery Author active_task_scope_change. A retry after lost output reads
matching public scope, planning phase and cleared results; it returns the same
minimal handoff, without replaying rework or installing an approval token.
A new change receives fresh original Clarify and this owner judgment.

## Target advancement and real server blockers

Separate current reviewed content, actual GitHub merge eligibility and target
ancestry. Behind alone is not a blocker. Consume this original flow’s actual
mergeability/checks and confirmed existing server update requirement; do not
add Ruleset/branch-protection queries. A real server refusal requiring update
returns the same Delivery/PR through original bounded integration owners.

The reviewed action binds repo/PR/expected head/target name/method/message, not
an earlier target SHA. Recheck current concrete blockers and material PR/task/
payload/policy facts at mutation. Ordinary target advancement does not alone
repeat semantic gates. Terminal readback verifies actual two merge parents,
exact reviewed head, message, merge identity and reachability from current
target; its first parent is the real server result, not an old observed SHA.
