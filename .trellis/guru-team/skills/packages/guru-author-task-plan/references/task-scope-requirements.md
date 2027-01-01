# Whole-Task requirements, without Task Planning

| Profile | Templates to load and current writing boundary |
| --- | --- |
| task_scope_requirements | [Task PRD](../templates/task-prd.md); complete whole requirements before scope_requirements_ready, then original Clarify reviews for accept_scope. No Delivery solution is required here. |

`task_scope_requirements` consumes original Clarify source_selection and
revision_refs with mode/task_ref. It writes only root `prd.md`: overall
requirements, acceptance responsibilities and concrete source locators. It
never writes root design, implement or context, does not require a Delivery,
and does not assess an implementation mechanism or approve/activate a plan.
Public accepted_scope remains the single acceptance relation; a PRD seed or
file presence cannot establish it.

Review requirement completeness and source commitments, qualify genuine scope
questions with the original requirements_scope_set owner, and return exactly:
`scope_requirements_ready` with task_ref/requirements_locator to the original
Clarify scope continuation; `clarify_scope` for a real unresolved scope choice;
or `blocked` for named missing authority. No candidate qualification cache,
Task Planning state, or second requirements writer is introduced. Clarify
freshly reviews this actual output and original source selection before its
public accept_scope operation. On output loss, rerun this read-only validation
against the current whole requirements; on source-selection loss, refresh
Clarify rather than reconstructing its judgment from the PRD.
