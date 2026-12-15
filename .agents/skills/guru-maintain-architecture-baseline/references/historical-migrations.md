# `guru-maintain-architecture-baseline` — Historical Migrations Reference

This reference retains historical version cutover notes moved out of routine
runtime reading (`SKILL.md` and `references/contract.md`). Load only when
maintaining legacy schema validation fixtures or inspecting pinned-old task history.

## Historical Schema & Cutover Boundaries

- **`MIGRATION-292` (Purpose-bound Planning 3.0)**: Retired purpose-less
  task-impact planning 2.0 inputs without a legacy dual reader; interrupted old
  planning fresh re-enters `guru-author-task-plan`. Historical `schema_version="3.0"`
  Task-level Planning examples remain validation assets only; current Delivery
  Planning uses `delivery_task_impact_sync` (`schema_version="delivery-1.0"`).
- **`MIGRATION-638` & `MIGRATION-794` (Nonplanning 6.0 / Delivery 4.0 &
  Post-Commit Independent Review)**: Retired pre-commit candidate-Check /
  independent Phase 2 implementation Architecture prerequisites and old
  nonplanning `4.0 / 5.0` (`delivery-2.0 / delivery-3.0`) inputs. Those older
  schema files and contribution schemas (`4.0 / 5.0`) remain immutable
  validation assets only and are rejected at current runtime invocation; old
  Task development inputs require a pinned complete old installation.
