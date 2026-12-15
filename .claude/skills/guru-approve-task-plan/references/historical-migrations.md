# `guru-approve-task-plan` — Historical Migrations Reference

This reference retains historical migration notes moved out of routine runtime
reading (`SKILL.md` and `references/contract.md`). Load only when maintaining
legacy validation fixtures or inspecting pre-Delivery task history.

## Historical Planning Approval Cutovers (`MIGRATION-292` / `MIGRATION-531`)

- **`MIGRATION-292`**: Retired Approval's old self-writing revision edge and
  private 3.0 checkpoint; `guru-author-task-plan` is the sole planning writer,
  receiving concrete `revision_actions` via `guru-task-plan-approval-revision-router`.
- **Delivery 2.0 vs. Legacy Inputs**: Prior Task-root planning/activation inputs
  and older `Delivery1.0` approval inputs without an actual adjacent `final_plan`
  producer remain immutable validation assets for pinned-old installations and
  fail closed at current runtime invocation. For selected legacy control
  inspection/retirement, use `references/legacy-maintenance.md` and
  `scripts/legacy-maintenance.sh`.
