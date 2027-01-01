---
name: guru-create-task
description: Create an independently reviewed Trellis task in the exact acquired checkout, or recover its result without repeating mutation.
---

# Create Task

Before substantive output, read `.trellis/spec/workflow/clear-technical-writing.md`
in full and apply it within this entry's existing scope. Until that read succeeds,
use only short progress messages or concrete missing-dependency diagnostics.
State the current action or missing item; make no unverified claim. If the file
cannot be read, pause substantive output, then read it and resume the same
request when available. No additional approval is needed for that recovery.

Read `.trellis/spec/workflow/workflow-contract.md#interaction-budget` before
any confirmation, choice or clarification. This Skill retains its own action
plan, confirmation boundary and execution/recovery contract.

`judgment_mode=semantic`. Consume only `guru-review-change-request:ready`
with a current complete-chain `target.kind=existing_issue | standalone_request`
or the independent existing-Issue ready result, after actual Sync and Readiness. Never create or select a GitHub Issue here. For an
existing Issue, reread its live identity and accepted scope; for a standalone
request preserve `source.kind=no_issue` without invented closure semantics.
Issue creation input accepts `exact_source | reference_only` and preserves the
reviewed disposition through official creation and result recovery.
`reference_only` does not grant source-Issue closure; `follow_up | parent` remain
unsupported creation inputs.

## Prepare the reviewed input

Before authoring `creation`, read both installed contracts from the repository root:
`.trellis/guru-team/skills/packages/guru-create-task/schemas/public-delivery-task-creation-input-2.0.schema.json`
and `.trellis/guru-team/skills/contracts/task-lifecycle/task-creation-input-3.0.schema.json`.
When entering through a platform discovery copy, resolve the profile schema's
cross-package references from its directory in the shared installation.
Its `allOf` constraints apply together with the
profile's local properties. For `source_profile=existing_issue`, copy the reviewed Issue identity as
`reviewed_source={kind:"issue",repo_ref,number,disposition}`. The disposition is
`exact_source` or `reference_only`; `relation` is not an input field. Read
`.trellis/guru-team/skills/packages/guru-create-task/examples/public-create-issue-input.json` for that normal shape. For
`source_profile=standalone_request`, use `reviewed_source={kind:"no_issue"}` and
`.trellis/guru-team/skills/packages/guru-create-task/examples/public-create-input.json`. In both cases `delivery_target` has the
reviewed `repo_ref` and `branch_ref`. Replace sample facts with the actual
upstream ready/acquisition output and current Task date; examples supply no
semantic review or creation authority.

For independent Issue readiness, copy `issue.repo_ref` and `issue.number`
into the reviewed Issue source. Copy all three `base_source` fields directly
into `creation.reviewed_base_source`. Do not reconstruct `readiness_current`.

For complete-chain readiness, project `ready.transition.base` to the same
three fields. Copy a fixed git_object unchanged; do not invent synced_branch provenance for a read result.
For a synchronized branch,
use `synced_branch`, normalized `selected_base` and `decision_head`.

For either route, require an available commit in this repository and
`acquisition.decision_head=reviewed_base_source.commit`. Keep a fixed object
even if its ref advances. For synced sources require normalized branch
equality with `selected_base_ref`. Only new creation checks the current
local branch HEAD against the synchronized commit. Recovery verifies the
original source and acquisition even after branch advancement.

Choose `selected_base_ref` independently as the reviewed Task integration
branch. It supplies the native writer’s `base_branch` and non-base/non-target
checkout eligibility. `delivery_target` retains its future delivery role.
Choose neither branch from source `selected_ref`. A fixed object requires no clean primary.
The current input removes reviewed_base_head; see
[MIGRATION-813](../../../../presets/guru-team/MIGRATION-813.md) for the matching
consumer cutover and fixed-old-provider result recovery.

## Select the checkout and review side effects

Review the exact TaskId, date-prefixed TaskRef, title, ordinary scope, selected
base and delivery target. Choose one checkout acquisition route:
`adopt_invocation_checkout` for the unique clean registered linked invocation
checkout on a non-base, non-delivery branch at the reviewed decision HEAD,
or `provision_linked_worktree` with
an explicit `new_branch | existing_branch | existing_checkout` disposition.
New Task creation never adopts the primary checkout, including when it already
has a non-base branch. Read live topology, HEAD/ref, dirty/untracked contents
and the current conversation binding before choosing the location. Preserve
existing content and other worktrees; never switch or detach the primary HEAD
to prepare this Task. With no suitable linked location, review the exact path,
branch, source ref/HEAD and creation side effects before acquiring it.
`record-task-plan` and `create-task` reject primary adoption before mutation.
This create-only precondition does not govern read-only recovery of an already
created primary Task; old-Task migration, base Sync and Cleanup retain their
existing owners and clean-checkout requirements.

For a newly provisioned directory (`new_branch` or `existing_branch`), read
live Git topology and the confirmed primary repository's
`.trellis/guru-team/config.yml` before selecting the path. Confirm the primary
with actual toplevel, gitdir and common-dir facts; neither the porcelain first
row nor the common-dir parent alone establishes it. Use the existing
`guru-select-workflow-mode/scripts/check-env.sh --root <invocation-checkout>
--worktree-name <reviewed-name>` public query from the shared installation.
Its `worktree_root` is absolute: empty configuration uses
`<primary-parent>/<primary-name>-worktrees`, relative configuration resolves
from primary, and absolute configuration is used directly. Resolve a real
configuration or anchor conflict through its diagnostic; never overwrite
another checkout's configuration or substitute the current desktop directory.

When the AI generates the new location, set acquisition
`path_source=configured`, `worktree_name` to one reviewed directory name, and
`checkout_root` to the query's absolute `checkout_root` target. Use `--checkout-root <plan>`
with `--worktree-name` to precheck that exact plan. The creation runtime repeats
the configured target comparison before any branch, worktree or Task creation;
a mismatch requires this owner to correct and rereview the plan, never silent
relocation. A caller's genuine explicit location uses `path_source=explicit`
and the original absolute `checkout_root` contract. An absolute value authored
by the AI does not establish explicit caller intent.

Existing published inputs that omit the new fields retain their absolute-path
meaning under [MIGRATION-760](../../../../presets/guru-team/MIGRATION-760.md).
Current AI-generated plans use `configured`. Adopted invocation checkouts,
`existing_checkout`, and result recovery retain their original identity and
location checks; the generation root is not an allowlist for existing or
explicit locations. Recovery finds the verified original binding and location,
even after configuration changes, without relocation or another acquisition.

Review the actual branch and absolute call-local checkout path, plus the five
cleanup ownership projections. Show the exact Task and Git effects and apply
Interaction Budget to this preview, including any explicit first segment,
before invoking the executor.
The reviewed TaskRef must use the current Asia/Shanghai task date. If the date
changes before or during official creation, return `refresh_review` and review
a new TaskRef; do not create a task under a different date. Read-only result
recovery retains the original TaskRef across dates.

Use the `delivery_task_creation` profile. Public input schema `guru-create-task-input-delivery-2.0` retains the removal of retired task
`creator` and `assignee` fields. Rereview an old request and omit those fields;
the closed Delivery schema rejects them before acquisition. The reviewed delivery
target remains call-local and is never added to official `task.json`. The
official creator receives the slug body without its date prefix.

## Execute and verify creation

- **Action.** Run `record-task-plan` for an independent read-only preflight.
  `create-task` opens the target Fork's `task_creation` context. It checks
  TaskId/TaskRef once, checks unresolved resources, then acquires the
  checkout. The callback rechecks the Shanghai date, calls the
  native writer once with the checkout, date prefix, scope, reviewed source,
  schema 2.0 and `no_start=True`, then establishes C4/C5.
- **Boundary.** Require the matching Fork API. If missing, stop and report
  the upgrade needed. The writer checks the target locally. On failure restore
  control state and release only resources created by this attempt. Bind the
  session after leaving the context.
- **Signal.** Use `check-task-creation-result` to verify the same Task,
  binding and ownership. Task retains overall scope and completion responsibility
  without a development status. Route `created` through whole-Task scope
  acceptance and `guru-create-delivery` before D1 Planning.

## Recover the same result

A context key binds through the public schema-3 Task session
with no selected Delivery; without one continue in explicit-task mode. Session failure after
creation does not erase a durable task. If output was lost, use only
`recover-created-task-result`; it rereads the task, branch binding and
resource ownership without creating a second task or checkout. It reads the
current session route first: the same task remains unchanged, a missing record
may retry the official attach, and a different or invalid current route blocks
without overwriting it. Return to `guru-bind-task-session` for an explicit
task switch or rebind. Recovery returns `created` only after the same binding,
a completed missing-record attach, or explicit-task mode is current.

## Return exactly one exit

`created -> guru-task-created`, `refresh_review ->
guru-sync-base` for changed base authority or a stale creation date, `blocked ->
task-creation-blocked`, or `invalid_task_state -> invalid-task-state`.
An unchanged base with invocation branch HEAD mismatch is blocked; a changed
acquisition route requires a new semantic review. Never use task/workspace
mappings, `task.json.branch` or checkout paths as durable identity.

Metadata, occupied-identity and base/acquisition failures may carry one optional `diagnostic`
with `field_path` and `remediation`. The declared stop consumer uses these
call-local facts to explain the exact failing record and its disposition; they
are not task identity or a persisted inventory. Preserve the reason code and
stop. For unsupported old/mixed records, use `guru-upgrade-installation` for
reviewed per-record migration or manual disposition; never silently skip,
convert, or delete the record. Old minimal blocked/invalid outputs remain valid.

Read `.trellis/spec/workflow/companion-scripts.md#intermediate-command-stdout-10` for receipts and `result` projection.
Only the declared public invocation emits a formal exit; follow its consumer and positive-exit conditions.
