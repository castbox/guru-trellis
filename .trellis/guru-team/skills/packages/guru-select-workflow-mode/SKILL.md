---
name: guru-select-workflow-mode
description: Select standard Guru Team intake or a bounded task-free route through one AI-owned semantic decision.
---

# Guru Select Workflow Mode

Before substantive output, read `.trellis/spec/workflow/clear-technical-writing.md`
in full and apply it within this entry's existing scope. Until that read succeeds,
use only short progress messages or concrete missing-dependency diagnostics.
State the current action or missing item; make no unverified claim. If the file
cannot be read, pause substantive output, then read it and resume the same
request when available. No additional approval is needed for that recovery.

Read `.trellis/spec/workflow/workflow-contract.md#interaction-budget` before
any confirmation, choice or clarification. This Skill retains its own action
plan, confirmation boundary and execution/recovery contract.

Run this Skill **only** for two declared entries: (1) **fresh initial** Guru Team
Gate Lane 5 requests — committed repository change delivery (modifying tracked
repository files or starting formal delivery planning for a decided change or
Issue, including committed delivery planning where file writes or resource
creation are deferred) that have no active Task and no still-current mode
selection; or (2) `guru-execute-task-free-change:reselect_mode` as its sole
declared consumer when automatic task-free execution discovers expanded scope or
risk. Initial no-Task request classification (Gate) and declared typed-exit
consumption are separated: already-emitted typed exits always route directly to
their sole declared consumer. Do **not** invoke this Skill for:

- **Lane 1 (Exploration, research, diagnosis, and general inquiry)**: incident
  troubleshooting, root-cause diagnosis, whole-repository thematic read-only
  scans, technical feasibility/option comparisons, answering "why / how to fix /
  whether to do it", or general Q&A (including a brief directional reply after
  option comparison when the user has not yet selected a landing action);
- **Lane 2 (Independent read-only review)**: `guru-review-change`, standalone
  Issue review, or document specialist review;
- **Lane 3 (Independent external operations and non-code ops)**: cloud/AWS,
  K8s/container/image, database/remote-config ops, local tooling, or Manual
  Git/GitHub Operations;
- **Lane 4 (Issue creation and revision)**: Issue-only creation enters
  `guru-create-issue` (`issue_creation_direct`) directly; when local
  investigation cannot bound coverage, `guru-create-issue` escalates directly to
  `Sync -> Discovery -> Clarify -> proposed_draft Readiness ->
  guru-create-issue` without invoking this Skill; for create-and-start,
  `guru-create-issue:created` continues directly to `guru-sync-base ->
  guru-issue-intake-base-router ->
  guru-review-change-request:existing_issue_intake` without re-entering this
  Skill; and existing Issue body revisions follow `guru-clarify-requirements`;
- **Non-selector typed exits and active Tasks**: typed exits whose declared
  consumer is not this Skill (such as `guru-create-issue:created` ->
  `guru-sync-base` or `guru-execute-task-free-change:explicit_choice_required` ->
  `guru-execute-task-free-change` interaction re-entry) and existing relevant
  active Tasks follow their sole declared consumer or original lifecycle.

For qualifying Lane 5 requests, complete this selection before the selected
Guru owner conducts the formal Intake/planning or task-free execution; loading
`trellis-brainstorm` does not replace this entry. Issue presence, current
branch, and task-free wording do not control entry. The AI owns the semantic
decision; scripts only validate a completed selection and serialize the one
typed exit.

Use `task_free` immediately when the user explicitly requests that semantic;
the shortest public expression is `这次走 task-free`. Recognize equivalent
multilingual wording semantically rather than through a keyword table. Neither
`帮我改一下` nor `不要开 Issue` is explicit task-free intent.

A request only to edit a local tracked draft file remains subject to the
ordinary Lane 5 scope and risk decision below.

Without explicit intent, read only the limited live repository and Issue facts
needed for the decision:

- automatically select `task_free` when the boundary is clear, local,
  reversible, and confidently has no obvious high-risk effect;
- ask one concise mode question when task-free is likely but scope or risk
  evidence is insufficient; an affirmative answer selects `task_free` and a
  refusal selects `standard_intake`, with no repeated question for the same
  scope;
- automatically select `standard_intake` when requirements clarification,
  full change planning, complete
  review, or high-risk validation is clearly needed, including material runtime,
  cross-layer contract, public API, schema, CI, install/update, deploy,
  permission, security, or data impact.

An Issue supplies evidence but never decides the mode. File count, paths, and
keywords are weak evidence only and never independent classifiers. Once
selected, mapped exits, ordinary recovery, and same-scope retries reuse the
selection. Material scope, authority, or risk changes require a fresh semantic
decision.

For a local fix, use the actual behavior and unchanged consumers to distinguish
a purchase prompt from pricing, charging or payment-protocol changes. UI
appearance alone does not establish low risk. Apply the concrete impact review
in [the contract](references/contract.md) before selecting the existing owner.

`task_free` selects a bounded change mode, independent of execution location.
Needing a linked worktree does not imply `standard_intake`; branch identity
and isolation alone do not classify scope or risk. This selection never
authorizes Task, worktree, or branch creation,
commit, push, PR, merge, tag, release, installation, or cleanup. Preserve all
unrelated dirty and untracked files. `guru-execute-task-free-change` separately
owns linked non-base checkout suitability and acquisition before the first
write, bounded editing, targeted checks, and post-write risk evolution. Resource
creation consumes its exact independent dialogue-local authorization; no Task
identity or lifecycle is introduced for task-free work. It never reads remote
branch protection and does not add fields to this Skill's public DTO.

The public `scripts/check-env.sh` query provides call-local environment and
configured path facts; it does not select a mode or acquire resources. Read its
[environment contract](references/contract.md#environment-and-configured-path-query)
before using the root or generating a location. The task-free execution owner
and formal Task creation owner retain their respective creation contracts.

The execution Skill re-enters this selector only for automatic scope/risk
expansion. Explicit expansion stays in that Skill's interaction re-entry.
Commit, push, PR, merge, release, installation, cleanup, and Issue closure
remain independent later authorizations.

Return exactly one of `standard_intake`, `task_free`, or `blocked`.

For a selected standard route, consume the public selection through the
workflow's mandatory initial graph before Clarify asks its product question.
Deferred writes and resource creation remain deferred throughout that graph;
they do not waive the selector or the current Guru semantic owner.

Read [references/contract.md](references/contract.md) for the current entry and
public handoff contract.

After the semantic selection, invoke `scripts/invoke.sh` using the
[public invocation contract](references/contract.md#public-invocation).
An inline or stdin `--invocation` object contains `public_input` and
`owner_result`. The separate `--input` and `--owner-result` flags accept JSON
file locators or stdin. Use the referenced original schemas and examples.

Read `.trellis/spec/workflow/companion-scripts.md#intermediate-command-stdout-10` for receipts and `result` projection.
Only the declared public invocation emits a formal exit; follow its consumer and positive-exit conditions.
