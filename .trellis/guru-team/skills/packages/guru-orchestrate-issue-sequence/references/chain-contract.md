# Strict Serial Chain Contract

## Input And Order

Normalize in the current conversation:

| Input | Contract |
| --- | --- |
| `repository` | Exact GitHub `owner/repo`; one repository per run. |
| `project_path` | Absolute path to the saved Codex project’s primary repository or the verified Antigravity local repository checkout. |
| `base_branch` | Optional explicit integration base; use the live default only when omitted, under the shared selected-base rule. |
| `issues` | Ordered nonempty list of unique positive Issue numbers; arbitrary length 1..N. |
| `mode` | `dry-run`, `auto` or `live`; omitted means `auto`. |
| `child_model`, `child_thinking` | Resolve before live effects through the active adapter. Apply host mode hints such as `turbo` under the shared policy. |
| `completion_overrides` | Optional per-Issue accepted extra gates, such as exact published tag, Release, package or smoke. |
| `coordinator_role` | `coordinator` in this chat; no extra coordinator chat is created. |
| `resume` | Optional explicit recovery/adoption selection; fresh ownership and completion proof are required. |

The shared per-node repository/project/base/environment rules resolve to this
one repository. Environment recovery never expands Sequence into a multi-repository
DAG or admits a later Issue before the current one fully completes.

Preserve supplied order exactly. Numeric order and example length add no
requirements. Keep the same selected base through child creation, reconciliation,
PRs, merge and completion proof. Apply the shared two-segment rule in
`issue-orchestration.md` to explicit processing requests and additions.
Check added Issues and order constraints against the current position and
remaining dependencies. Admit compatible additions to the chain in the same
turn without launching ahead. Execution limits stay in the human conversation.

The current Issue is the earliest selected Issue without fresh full completion
proof. Keep one child or pending creation for it. A current child waiting on a
phase, merge, repair, release, closeout or external operation still owns that
position. Do not pre-create, bind or begin a later Issue as a convenience.

## Dependencies And Preflight

Apply the shared whole-run read-only preflight and AI Gate. For each referenced
predecessor classify current accepted meaning: hard completion prerequisite,
preferred order, informational context or superseded. Only accepted hard
prerequisites constrain readiness; preserve the user's explicit strict order.
Do not revive superseded references as gates.

An included hard predecessor must occur earlier in the chain or already have
fresh full completion proof. An external hard predecessor must independently
pass the same current proof before launch and be rechecked before admission.
Use `issue-orchestration.md#overall-responsibility-and-active-unblocking`
before declaring an external prerequisite or proposing an order change.
If a verified prerequisite contradicts the supplied order, report the exact
conflict before creating a child. Do not reorder, add or skip Issues
silently.

Detect overlap by selected `repository + Issue`, including coordinators with
different lists or ordering. Current context must prove ownership; a similar
title alone is insufficient. An unrelated active Task is not a current conflict.
On resume, recover the original child/Task/Delivery instead of creating a duplicate.

Apply `complete-before-next`. For an explicit earlier endpoint, first read
Earlier Endpoint Compatibility and check the whole remaining order.

## Serial Advancement And Failure

Use the shared method for child creation, async result recovery, Active
Unblocking and wait validity. Follow the chosen disposition through the current
child's actual results. A work-scoped input holds only its consuming work within
that Issue. Keep its position during that hold, supported recovery or a legal
subsequent operation. Creation occupies the position before its
tool call. An unresolved result never permits another creation. Bind the formal child and
immediately snapshot it; later waits retain its native observation identity.

Fresh full Issue completion proof is the sole advancement gate. Check its
required Task closeout and every accepted override, including published-version
proof for a release Issue. Verify the platform's actual resulting commits for
squash/rebase, rather than requiring the old feature HEAD to be an ancestor.
Only after that proof may the coordinator create or adopt the next Issue child.

When base evolution triggers integration under the shared method, use the current child's original
reconciliation owner and refresh affected gates. Verify actual merge-result
reachability on that selected base; a run targeting `dev` does not require
another branch's update or delivery unless accepted scope explicitly requires it.
A reported complete/completed status, a merge alone or a closed Issue without correct delivery does not release the position.

Ordinary rework, supported recovery, pending creation and bounded waits retain
the current owner. Temporary model capacity retries preserve the same child
and settings under the shared rule. A genuine block stops serial advancement;
never skip to a later Issue. There is no `continue_independent` policy here.

## Settlement

Apply the shared safe child and operation settlement proof. A terminal result
requires inactive safely disposed children, no unresolved creation or operation,
and verified operation disposition. Until those facts pass, return `progressing`
with the exact unfinished settlement rather than claiming a terminal outcome.

- `chain_completed`: all selected Issues freshly satisfy full completion proof.
- `chain_stage_completed`: the earlier-endpoint compatibility rule holds; all
  prior selected Issues are fully complete and the last selected Issue reaches
  the explicitly requested earlier stage. State its remaining Issue/Task work.
- `chain_blocked`: the shared terminal-block test establishes that the requested
  endpoint remains unmet and the current position has no permitted continuation;
  the current child has a verified safe disposition. Use the shared gap, checked
  directions, missing condition and resume explanation, with the completed
  prefix and remaining Issues. A child's “waiting for confirmation” text alone
  is no block, and later Issues cannot substitute for completing this position.

Resume the same chain after the concrete blocker is resolved. Recover the
current position, exact child and current proofs. Do not ask again for existing
recoverable delegation or broaden it from an assistant statement. No later Issue
starts merely because observation resumed.

## Public Conversation Contract

Return exactly one primary exit, directly in the current conversation. These
outputs are action/results for their sole consumer, not persistent artifacts.
The stage exit is additive; `chain_completed` retains full-completion meaning.
Apply the same-provider shared method's `Quiet Notifications` section to
delivery of these results. Keep routine `auto_started` and `progressing`
results within the active observation loop; a necessary handback preserves their
original next-observation consumer and remaining obligations. The shared timer
migration applies to existing old-run automations only.

| Exit | Minimal output and sole consumer |
| --- | --- |
| `dry_run_ready` | Normalized chain/settings, live identities, per-Issue gate/dependency summary, first current Issue, prospective effects and limits; dry-run response to the user. Auto/live consume ready preflight internally rather than emitting another final exit. |
| `dry_run_blocked` | Actual failed preconditions or missing choice with useful available facts; user resolves them before same-chain preflight re-entry. |
| `auto_started` | Current Issue/formal or pending child binding and its immediate native observation condition; next observation cycle in this coordinator. |
| `progressing` | Changed current-Issue result, exact remaining prerequisite/settlement and next observation condition; next coordinator cycle. |
| `chain_blocked` | Current Issue, genuine blocker, completed prefix, remaining Issues and verified child/operation disposition; user resolves it before same-chain resume. |
| `chain_stage_completed` | Fully completed prefix, last Issue's stage proof, its remaining Issue/Task work and safe child/operation settlement; user receives the requested stage result. |
| `chain_completed` | Per-Issue verified delivery, applicable release identity, validation limits and safe operation settlement; user receives full completion. |

Unknown, multiple or unmapped exits stop here. Do not import `dag_*` outcomes
or allow DAG slot rules to weaken strict serial advancement.

## Conditional Chain Rules

### Earlier Endpoint Compatibility

Full Issue completion remains the goal. Resolve any explicit human earlier-stage
limit before launch using the shared method. A missing merge or other action
permission is an action gap, not an earlier-stage selection. This Skill's strict
complete-before-next rule remains in force for every step.
An earlier-stage result, including a reviewed ready PR, does not release the
next sequence position even when the Issues have no technical dependency.

A requested earlier endpoint is compatible when every selected Issue before
the last has already passed fresh full completion proof and the last selected
Issue is the only remaining work item. A single-Issue chain is the simplest
case. Verify the remaining Issue's requested stage and safe inactive disposition,
then use `chain_stage_completed`; do not claim full Issue completion. This
existing exit retains its segment-only meaning. Retain the last Issue's owner
and unfinished completion obligations for same-chain resume when the limit ends.

If the human asks for an earlier endpoint for multiple still-incomplete Issues,
show the concrete conflict during preflight. For example, “publish PRs for A
then B without merging A” cannot satisfy this strict serial contract. Ask only
whether to change the endpoint/selection or explicitly choose an appropriate
DAG run; do not silently switch Skills, weaken advancement or start A first
while postponing the decision. Return `dry_run_blocked` while unresolved.

If the human changes the endpoint during a live run, assess the remaining
selection through the same rule. Hold affected mutations and report a genuine
choice. Keep already admitted work safe and retain its owner; do not present
completion of only a prefix as stage completion for the whole selected chain.
