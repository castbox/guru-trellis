# Delivery revisions

Read the relevant profile in both tables and all applicable sections before
editing. Use [the shared writing rules](authoring.md#profile-specific-body-loading).
For a changed solution, revisit [candidate review](authoring.md#requirements-and-candidate-before-substantive-solution-writing)
before writing. When forming a candidate also read [candidate inputs](authoring.md#candidate-inputs).

| Profile | Templates to load and current writing boundary |
| --- | --- |
| delivery_active_task_scope_change | [Task PRD](../templates/task-prd.md) to read the already published whole requirements, plus [Delivery PRD](../templates/delivery-prd.md) to revise affected slice requirements. Do not republish scope here. |
| delivery_requirements_revision | [Delivery PRD](../templates/delivery-prd.md); converge actual requirements and context before requirements_ready. |
| delivery_content_revision | Load each affected body's [PRD](../templates/delivery-prd.md), [design](../templates/delivery-design.md) or [implement](../templates/delivery-implement.md) template. Equivalent wording refreshes only affected gates; changed mechanism returns to candidate assessment before substantive solution writing. |
| delivery_approval_revision | Load the templates for actual revision_actions: [PRD](../templates/delivery-prd.md), [design](../templates/delivery-design.md), [implement](../templates/delivery-implement.md). Execution-only repair may return plan_ready; requirements/design repair returns to candidate assessment. |
| delivery_delivery_plan_revision | [Delivery implement](../templates/delivery-implement.md) for the same slice Policy; load [PRD](../templates/delivery-prd.md) and [design](../templates/delivery-design.md) when their actual context or delta changes. Preserve remaining responsibility and whole Completion conditions. |
| delivery_architecture_conflict_resolution | [Delivery design](../templates/delivery-design.md) and [Delivery implement](../templates/delivery-implement.md), plus [Delivery PRD](../templates/delivery-prd.md) when requirements are affected. Revise only after the applicable original dependency; a real scope choice returns Clarify. |

| Profile | Actual producer and positive behavior |
| --- | --- |
| delivery_active_task_scope_change | Original Clarify published scope_ready plus selection/revision_refs and affected key; revise only affected slice requirements/candidate after root requirements publication. |
| delivery_content_revision | Actual content change_refs on this same Delivery; equivalent wording or execution-only edits without requirement/design/architecture semantic change return `plan_ready` (routed by `guru-task-plan-ready-router` using objective `final_plan` identity); any substantive requirement, design, mechanism, or architecture contribution change returns `requirements_ready`. |
| delivery_approval_revision | Actual Approval revision_actions, or Check planning_stale/reapprove_plan revision_actions for every current-scope planning repair, including retained current_scope decisions and same-owner recovered or corrected handoff; execution-plan-only fixes or equivalent wording without requirement/design/architecture semantic change return `plan_ready` (routed by `guru-task-plan-ready-router` using objective `final_plan` identity); requirements/design/mechanism/contribution fixes return `requirements_ready` to candidate assessment. |
| delivery_delivery_plan_revision | Publication delivery_policy_gap/revision_refs; revise the same key's actual slice policy (execution-only or semantically equivalent edits return `plan_ready` to `guru-task-plan-ready-router`; substantive design/architecture changes return `requirements_ready`). Completion next_independent_delivery goes to Creation first, then delivery_initial_review on its new UUID. |
| delivery_requirements_revision | Original Clarify source_selection/revision_refs; converge the current slice without a caller-preselected decision. |
| delivery_architecture_conflict_resolution | Actual Architecture purpose/conflict_refs; revise the mechanism, returning to fresh candidate assessment or Clarify for a real requirement choice. |

## Content revision

For delivery_content_revision, first read current change_refs and all necessary
current planning context. Equivalent edits refresh only directly affected content
and judgments. Requirement, mechanism, Architecture or acceptance changes return
to the earliest affected original owner; preserve the Task/Delivery and valid
coverage. It is neither first activation nor an instruction to rerun every stage.

## Findings with a shared mechanism

When findings share a mechanism, revisit the choice behind them before
patching individual symptoms. Trace the affected reads, writes, direct callers
and recovery paths together. Revise the candidate as a whole, removing work
needed only by a discarded choice while preserving every required outcome and
existing caller compatibility. Reuse applicable evidence and refresh the
affected judgments through the original revision profile. Do not start
implementation during Planning.
