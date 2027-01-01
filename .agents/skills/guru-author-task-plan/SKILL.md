---
name: guru-author-task-plan
description: Author current task planning through source-design convergence, whole-Task requirements and eight independent Delivery planning profiles.
---

# Author Task Plan

- **Generate** — Model routes, upper-level entries and contracts by axis of change. Plan shared atomic operations below them.
- **Boundary** — Keep each slice independently verifiable. Establish actual readers and data before retiring a contract.
- **Verify** — Specify the dependency check, contract comparison, read-only counts or package results that can disprove each claim.

Before substantive output, read `.trellis/spec/workflow/clear-technical-writing.md`
in full (using only brief progress or missing-path diagnostics until loaded) and read
`.trellis/spec/workflow/clean-design-and-anti-defensive-policy.md` in full. Read
`.trellis/spec/workflow/workflow-contract.md#interaction-budget` before asking
any choice or confirmation. Use the [reading map](references/authoring.md#reading-map)
and complete all applicable reads before the judgment or action they govern.
Before writing, read [the shared planning-body contract](references/planning-body.md)
and [selected templates](references/authoring.md#profile-specific-body-loading).
Links and seeds cannot establish completion.

- `task_scope_requirements` → [whole-Task requirements](references/task-scope-requirements.md).
- Every Delivery → [Delivery identity](references/authoring.md#eight-delivery-profiles).
  For revisions or conflicts read [affected profiles](references/delivery-revisions.md) before editing.
- For candidate formation or consumption read [candidate review](references/authoring.md#requirements-and-candidate-before-substantive-solution-writing).
  When forming a candidate (`delivery_initial_review` or applicable revision) also read [candidate inputs](references/authoring.md#candidate-inputs).
  For `delivery_solution_planning` consume the actual assessment before writing.
  For solution or execution writing read [solution and Policy](references/authoring.md#solution-writing-and-complete-positive-capability).
- Before selecting context read [official context](references/planning-gate.md#context-selection).
  For missing output, changed inputs or re-entry read [recovery](references/planning-gate.md#recovery-and-re-entry).

For a Delivery, read [fixed range selection](references/delivery-candidate-operations.md#fixed-delivery-range)
before recording B. After TaskCommit, the implementation owner follows that
same reference to construct the Candidate and enter `checking`.

## Core Planning Responsibility & Cross-Stack Design Iron Laws

`judgment_mode=semantic`. This is the sole planning writer:
`task_scope_requirements` writes only whole-Task root `prd.md`; eight
`delivery_<profile>` entries write that selected Delivery's `planning_root`
(`prd.md`, `design.md`, `implement.md` and official context JSONL). Architecture
owns independent assessment; Approval owns semantic approval (`trellis-brainstorm`
may supply an exploration method, never a second writer).

Apply the full policy and [adopted-mechanism review](../guru-maintain-architecture-baseline/references/adopted-mechanism-review.md)
to candidates and planning bodies. Remove unsupported mechanisms this round.

## Qualification Applicability

For Delivery profiles at this Skill's candidate boundary, first read the short
[normal](../guru-qualify-normal-scenario/references/applicability.md),
[solution](../guru-qualify-solution-mechanism/references/applicability.md), and
[root](../guru-qualify-root-cause/references/applicability.md) conditions before
loading any qualifier body. Judge each independently, adopt still-applicable
conclusions, and explicitly load/invoke only triggered owners with real nonempty
sets under `author_candidate_set` (input 2.0, loading
[explicit-target contract](../guru-qualify-normal-scenario/references/contract.md#explicit-taskdelivery-target)
and [file-set identity](../guru-qualify-normal-scenario/references/contract.md#file-set-identity)
only when a current invocation is required, supplying `target.delivery_key` after
receiving-session checks; root consumes current scenario/authority judgments and
only actually triggered upstream outcomes; untriggered owners emit no input or
skipped result). `task_scope_requirements` never calls `requirements_scope_set`
itself—return genuine whole-scope disputes via `clarify_scope` to
`guru-clarify-requirements`.

## Receiving Session, Invocation & Typed Exits

For each Delivery profile, execute the workflow's `Explicit receiving-session
continuation` first (restoring missing Task binding via Identity/Ensure/Bind and
missing Delivery selection via `guru-create-delivery:delivery_selection`; only
confirmed no-context uses explicit-task projection) and reread key/generation,
phase, scope, and `planning_root` before writing or invoking. Complete forward
writing, semantic review, and any real choice confirmation, then invoke
`scripts/invoke.sh --root <checkout> --input <json|-> --owner-result <json>`
(creating no persistent Author checkpoint or authorization record):

- `scope_requirements_ready`: `guru-task-scope-requirements-ready-router` -> Clarify `task_scope_requirements_acceptance`.
- `requirements_ready`: `guru-task-plan-requirements-ready-router` -> Architecture `candidate_assessment`.
- `plan_ready`: `guru-task-plan-ready-router` -> direct `guru-approve-task-plan:delivery_revision_reentry` when matching `final_plan` `baseline_current` and `design.md`/contribution bytes are objectively unchanged on revision profiles, otherwise Architecture `final_plan`.
- `clarify_scope`: `guru-task-plan-clarify-scope-router` -> Clarify for unresolved requirement choice.
- `blocked`: stop at `task-plan-author-blocked` with concrete missing refs.

## Pre-Invoke Semantic Self-Check

Before returning, read [preservation](references/planning-gate.md#content-and-semantic-preservation),
[the gate](references/planning-gate.md#gate-typed-exits-and-recovery) and
[the self-check](references/planning-gate.md#pre-invoke-semantic-self-check)
through [invocation and exits](references/planning-gate.md#invocation-and-exits).
Apply them to this stage and exit before calling the wrapper.
