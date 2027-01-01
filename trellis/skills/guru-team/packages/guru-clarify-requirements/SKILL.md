---
name: guru-clarify-requirements
description: "Review or revise one or more GitHub Issues（审核 Issue、评审 Issue、复审、修订、修改单个或多个 Issue、检查 Issue 需求是否完整，含 #编号、GitHub Issue URL、按审核建议直接修改 issue）. Load this Skill and issue-content.md before review, title/body revision or gh issue edit. Also use for requirements clarification or active-task scope changes."
---

# Guru Clarify Requirements

- **Generate** — Map each Domain, independent contract, consumer and unresolved choice.
- **Boundary** — Separate independent outcomes. Keep confirmed conditions, exceptions and real dependencies together.
- **Verify** — Trace each requirement to a source and an observable result. Verify existing data and readers before deciding retirement.

Before reviewing this owner's object, read `review-sufficiency.md` and
`clean-design-and-anti-defensive-policy.md` in full from the complete Guru
provider (`trellis/presets/guru-team/spec/workflow` in source, or
`.trellis/spec/workflow` after installation; target projects need not install
Trellis to receive external review). Before substantive output, read
`.trellis/spec/workflow/clear-technical-writing.md` in full (using only brief
progress or missing-path diagnostics until loaded). Read
`.trellis/spec/workflow/workflow-contract.md#interaction-budget` before asking
any choice or confirmation, `.trellis/spec/workflow/semantic-retrieval.md`
before repository/duplicate searches (never infer absence from a single-language
zero result).

## Choose the invocation

Run from the repository root. For **every** profile, `invoke.sh` accepts
`--invocation` (JSON file or `-` for stdin) and optional `--json` only.
Never pass `--root`, `--input` or `--owner-result` to this command.

For GitHub reads and confirmed writes use only the shared authenticated,
repo-bound `gh` adapter under `.trellis/spec/workflow/workflow-contract.md`.
There is no App, MCP, connector or browser fallback.

1. **Task scope** — Read [scope-continuation.md](references/scope-continuation.md) in full
   for revision, whole-scope publication and acceptance. Invoke directly from
   the verified Task worktree root, skipping record/check.
2. **Independent read-only review** — Invoke directly without record/check.
   Read [the Issue review boundary](references/contract.md#direct-independent-issue-requirements-review)
   and [the review method](references/standalone-issue-review.md) for
   `standalone_issue_requirements`, or [the wording method](references/wording-review.md)
   for `standalone_wording_review`. Use that method's envelope.
3. **Three-step profiles** — Follow the [reading map](references/contract.md#reading-map)
   in full for every applicable row. For `standard_intake` and `reviewed_plan_intake`
   start with [initial input](references/public-handoff.md#initial-issue-input)
   and [target disposition](references/contract.md#target-disposition).
   Before either qualification confirmation read [its method](references/qualification-confirmation.md).
   For missing context, including first `standalone_review`, apply
   [context repair](references/public-handoff.md#missing-or-stale-context).
   For proposed scope, answers or writing read [proposals](references/contract.md#scope-proposals)
   and [source actions](references/contract.md#source-actions-and-mutation-boundary) first.
   Use the [three commands](#cli-wrappers--transport-plumbing) in order.

On a command failure, preserve the first diagnostic and stop the handoff.
Follow the selected profile's recovery rules. Never infer success from a
partial result or use a private receipt as a public exit.

## Core Semantic Responsibility & Cross-Stack Design Iron Laws

`judgment_mode=semantic`. The current executing AI is this Skill's semantic owner.
`owner_not_yet_executed` means complete the review now, before authoring
or calling commands. It is not a typed stop. Never wait for another agent,
agent ID, subagent evidence or a pre-existing owner result.

For all Issue/draft authoring, revision, scope clarification, and requirements
review, read the shared [Issue content specification](references/issue-content.md)
in full (and [review comment rule](references/issue-review-comment.md) when
publishing or updating a review comment) and apply the shared policy in full. Remove unsupported proposals and derived
obligations this round without turning them into questions or follow-ups.

## Qualification Applicability

At any candidate boundary where a newly observed scenario, proposed mechanism,
or diagnosis/mitigation/repair/protection behavior could affect scope proposals,
questions, findings, or authority actions, first read the short
[normal](../guru-qualify-normal-scenario/references/applicability.md),
[solution](../guru-qualify-solution-mechanism/references/applicability.md), and
[root](../guru-qualify-root-cause/references/applicability.md) conditions before
loading any qualifier body. Judge each independently, adopt still-applicable
conclusions, and explicitly load/invoke only triggered owners with real nonempty
refs under `requirements_scope_set` (root consumes current scenario/authority
judgments and only actually triggered upstream outcomes; untriggered owners emit
no input or skipped result). Rejected normal candidates are final and never
become user questions; `mechanism_revision_required` removes/replaces only that
mechanism and re-enters; root `diagnosis_required` pauses unsupported repair for
bounded gap investigation; `blocked` stops. `normal_scenario_scope_confirmation`
and `solution_mechanism_scope_confirmation` (input 2.0 / private 5.0) consume
only the qualifier's minimal `scope_confirmation_required` projection to ask the
exact authority choice and return to the original owner without re-qualifying.

## Intent Routing & Active Profiles

Apply `issue-content.md` §§2–4 to each Issue independently. In revisions,
remove out-of-scope and defensive additions and restore missing precise code
evidence and boundary branches without losing established details. Re-review
may pass with no changes. Never expand scope to produce a finding. For explicit
review-and-edit requests or converged first-segment sync, use the original
source-action contract (`issue_body_edit` for body edits) with Interaction
Budget confirmation and readback.
In read-only reviews, report gaps without editing.

- For general Issue review read the live Issue and discussion first. Return
  `issue_reviewed` without mutation or Task intake. Status queries are informational.
  Explicit readiness uses `guru-review-change-request`. Read-only Markdown requests
  for wording use `guru-review-change:explicit_files` (`wording_only`).
  Existing `standalone_review` continuations (including authorized review-comment
  publication) retain their original profile and Sync/Discovery prerequisites.
- Standard Intake requires `guru-discover-change-context:context_ready` first
  even with `trellis-brainstorm`. For `issue_readiness_supplement`, read
  [the local method](references/issue-readiness-supplement.md) and resolve
  only the named gap for the same Issue, source and continuation.
- For whole-Task scope before a Delivery use TaskKey. For initial `post-guru-create-task:created` scope use `delivery_task_scope_revision`
  with TaskKey, `source_exit=created` and the Creation resume target. For active
  Delivery scope use `delivery_active_task_scope_change` with the actual DeliveryKey.
  Read the [scope and allocation rules](references/scope-continuation.md#delivery-scope-revision)
  and planning references. Only `task_scope_requirements_acceptance` after
  Author can publish scope.
  Read the single
  Direct Source (`source.repo_ref + number` or legal `no_issue`).
  Only necessary dependency, evidence or completion use makes Related Work
  relevant. Coordination changes alone, informational links, out-of-scope
  follow-ups, repository location and link direction never decide source,
  topology or scope. Route actual Direct Source changes through scope revision.
  See [pinned history](references/historical-migrations.md) only for old records.

After target disposition and evidence checks where applicable, and before any
clarification decision, read the complete
[Questions And Convergence](references/contract.md#questions-and-convergence).

Resolve repository-answerable gaps first. Record only clarification rounds
and answers that actually occurred. Unknown, unasked, or unanswered choices are
not refused, deferred, or answered. Use `blocked` for unobtainable required choices.
Complete `target_disposition` whenever target facts suffice, including on blocked.

## CLI Wrappers & Transport Plumbing

Pre-task and standalone results are stdout-only. Use the complete matching Guru
preset and the same freshness requirements in both modes. This package
has no mutation executor, writes no tracked clarification artifact, and
is not self-contained or portable. AI-owned GitHub writes require exact current
payload confirmation under `.trellis/spec/workflow/workflow-contract.md#interaction-budget`
and live readback. Use the selected profile's public exit. Never persist authorization. Read
`.trellis/spec/workflow/companion-scripts.md#intermediate-command-stdout-10` for
receipts. Only `invoke.sh` emits a formal public DTO. Never hand-write a blocked DTO.

For **three-step profiles only**, before authoring the result read
[recorder and exits](references/contract.md#recorder-checker-and-exits),
[recorder inputs and commands](references/recorder-authoring.md),
[public handoff](references/public-handoff.md#interface-110-public-handoff)
and [recovery](references/public-handoff.md#public-result-and-failure-recovery)
for 3.0, confirmation 5.0 and private 6.0. Use the
[local carriers](references/issue-readiness-supplement.md) for supplements.
Project recorded `result` to check, then send it unchanged to invoke.
Use `--mode standalone` for standalone recording.

```bash
bash .trellis/guru-team/skills/packages/guru-clarify-requirements/scripts/record-requirements-clarification.sh --mode workflow --input - --json
bash .trellis/guru-team/skills/packages/guru-clarify-requirements/scripts/check-requirements-clarification.sh --input - --json
bash .trellis/guru-team/skills/packages/guru-clarify-requirements/scripts/invoke.sh --invocation - --json
```

## Pre-Invoke Semantic Self-Check

Before calling `record` / `invoke.sh`, verify for the selected profile and exit:
1. **Positive ready / scope-acceptance exits**: Live source commitments, single
   responsibility, and outermost within-boundary observable acceptance are
   complete. Apply all four boundaries of the shared policy before proceeding.
2. **Non-ready & closed-schema profile boundaries**: `needs_context`,
   `awaiting_user`, `refresh_context`, `retarget_context`, `withdrawal_required`,
   scope-confirmation, and `blocked` exits record only real clarification rounds
   and actual answers without claiming completed acceptance; schema2 scope
   profiles omit `target_disposition`, standalone read-only profiles use their
   direct wrappers (`issue_reviewed` / wording output), target-bearing profiles
   set `target_disposition` whenever target facts suffice, and no authorization
   wording, timestamp, or digest is serialized anywhere.
