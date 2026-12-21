---
name: guru-rebind-task-branch
description: Rebind one active task branch at a reviewed clean and base-contained boundary, with exact read-only recovery.
---

# Rebind Task Branch

Before substantive output, read `.trellis/spec/workflow/clear-technical-writing.md`
in full and apply it within this entry's existing scope. Until that read succeeds,
use only short progress messages or concrete missing-dependency diagnostics.
State the current action or missing item; make no unverified claim. If the file
cannot be read, pause substantive output, then read it and resume the same
request when available. No additional approval is needed for that recovery.

Read `.trellis/spec/workflow/workflow-contract.md#interaction-budget` before
any confirmation, choice or clarification. This Skill retains its own action
plan, confirmation boundary and execution/recovery contract.

Review the exact active task, current branch and ownership, target branch,
clean checkout and selected base. Record one call-local plan. Rebind only if
the current HEAD is contained in the reviewed target base; no uncommitted or
undelivered content moves through this owner. Show the branch/worktree effects
before execution. Existing caller-owned resources remain caller-owned.

For `same_checkout_new_ref`, the current checkout may have only unstaged
changes to exact tracked files in its `.trellis/guru-team/config.yml`
`preserved_worktree_paths` list. Keep the full pre-state and preserve those
bytes and index entries. For `existing_target`, apply the same rule separately
to the current and target checkouts using each checkout's own list. Staged
or unlisted changes still block. Missing or empty lists grant no exception.
Recovery uses the original plan and the same target cleanliness rule.
Cleanup still uses raw Git status and cannot remove a dirty worktree.

Use `scripts/record-plan.sh` to capture the exact pre-state and
`scripts/invoke.sh --root <repository> --input -` to execute or recover.
After lost output, recover from the same plan without executing again. Never
persist checkout paths in task identity, branch binding or session state.

Read `.trellis/spec/workflow/companion-scripts.md#intermediate-command-stdout-10` for receipts and `result` projection.
Only the declared public invocation emits a formal exit; follow its consumer and positive-exit conditions.

## Delivery API 迁移

公共 profile 为 `delivery_task_branch_rebind`；旧 profile 只保留历史 schema，不能执行。分支绑定属于 Task 的资源事实，公共输入不再携带 Task stage/status。executor 从已安装公共 Task schema 2 校验身份和 generation，并保留 clean/base-contained、原 plan 与输出丢失只读恢复条件；不会创建或修改 Delivery Planning/gate。
