# `guru-clarify-requirements` — Historical Migrations Reference

This reference retains pinned-old and cutover notes moved out of routine runtime
reading (`SKILL.md` and `references/contract.md`). Load only when maintaining
legacy compatibility fixtures or inspecting pre-schema2 task history.

## Historical Active-Task Scope Change (`private 4.0 / scope_ready 1.0`)

Current schema2 installations use the independent Delivery/whole-scope writer
and `scope_ready` 2.0 contract (`delivery_active_task_scope_change`,
`delivery_task_scope_revision`, `task_scope_requirements_acceptance`) and do not
invoke the old Task-status `active_task_scope_change` path.

The retained `requirements-clarification-active-task-4.0.schema.json` and
`scope_ready` 1.0 assets remain validation fixtures for pinned-old complete
installations:

- Private 4.0 recorded current context/authority, terminal proposals, the
  compact owner-result `decision_trail` (final classification decisions plus
  remote authority locator and content checksum, with no authorization, planning
  hashes, or `reentry_owners`), `source_selection`, and AI-selected `revision_refs`.
- `scope_ready` 1.0 projected `exit_id`, `mode`, `task_ref`, `source_selection`,
  and `revision_refs` through `guru-requirements-clear-router` into legacy
  `profile=active_task_scope_change`.
- Historical private 3.0, public `clear` 3.0, and workflow `clear` consumer 2.0
  retain immutable bytes. Historical successful active 3.0/4.0 results never
  convert into a current schema2 pass; migrated installations re-enter the
  current scope/Delivery owner afresh.

## Synchronization Cutovers (`MIGRATION-250` / `MIGRATION-811` / `MIGRATION-850`)

- `MIGRATION-250.md`: retired `initial_change_request` in favor of independent
  `standard_intake` and `reviewed_plan_intake` profiles and established
  `source_selection` relay to Planning.
- `MIGRATION-811.md`: switched qualification confirmation inputs to 2.0 and
  private confirmation owner schema to 5.0 with explicit Task/Delivery target
  binding while preserving old published schema bytes as validation assets.
- `MIGRATION-850.md`: retired standalone default Wording gate/scanner while
  retaining `standalone_wording_review` for explicit read-only Issue/draft
  wording requests.
