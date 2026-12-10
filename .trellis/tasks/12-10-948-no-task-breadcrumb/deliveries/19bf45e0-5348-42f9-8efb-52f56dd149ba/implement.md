# D1 no_task 提示写明先调用 guru-select-workflow-mode 实施与验证计划

## 1. 输入与引用

- 整体 PRD：`.trellis/tasks/12-10-948-no-task-breadcrumb/prd.md`（R1–R6）。
- 本批 PRD：同目录 `deliveries/19bf45e0-5348-42f9-8efb-52f56dd149ba/prd.md`（B1–B6）。
- 本批 design：第 2 节目标文字、第 3 节（无规范性来源设计）、第 8 节验证设计。
- 约束：`.trellis/spec/workflow/workflow-contract.md` 第 30–45 行；`.trellis/spec/workflow/quality-guidelines.md#test-and-validation-value`。
- 起点：B = `400d3d00fe147195aa8b83a798046000d66bf07e`，没有前序 Delivery。

## 2. 有依赖顺序的步骤与文件责任

| 步骤 | 依赖 | 文件 | 改动 | 完成观察 |
| --- | --- | --- | --- | --- |
| I1 | 无 | `trellis/workflows/guru-team/workflow.md` | 按 design 第 2 节替换 no_task 块正文与 Phase Index no_task 行 Route 列 | 块标签与表结构不变 |
| I2 | I1 | `.trellis/workflow.md` | 复制 canonical | `cmp` 无差异 |
| I3 | I1 | `trellis/skills/guru-team/tests/test_no_task_breadcrumb.py` | 新增 unittest，实现 design V1–V3 | 新文字下通过 |
| I4 | I3 | 无（临时） | 执行 V4 诊断 | 旧文字下 V1 断言失败 |

不需要临时限制或维护步骤。

## 3. 验证入口、输入与预期观察

| ID | 命令 | 预期 |
| --- | --- | --- |
| T1 | `python3 -m unittest trellis/skills/guru-team/tests/test_no_task_breadcrumb.py -v` | 全部通过（V1–V3） |
| T2 | V4：在临时副本中把块恢复为旧文字后运行同一测试 | V1 相关断言失败 |
| T3 | `cmp trellis/workflows/guru-team/workflow.md .trellis/workflow.md` | 无输出，退出码 0 |
| T4 | `python3 -m unittest trellis/skills/guru-team/tests/test_434_workflow_prose.py trellis/skills/guru-team/tests/test_manual_git_fallback_contract.py trellis/skills/guru-team/tests/test_finish_family_integration.py` | 失败集合与基线 B 相同（基线：11 项中 6 失败、1 错误、2 跳过），不新增失败 |

未验证边界：真实 Agent 是否因新文字而先调用 selector，不在本批可确定性验证范围；不执行完整多平台 throwaway 安装矩阵（CLAUDE.md 第 6 节）。

## 4. 停止条件与适用回退点

- T1 失败：回到 I1/I3 修正，不扩大范围。
- T4 出现基线之外的新失败：停止并判断是否由本批引起；属本批则修正，否则记为既有问题。
- 发现 hook 需改动才能注入：停止，回 Architecture/Author（与独立评估结论不符）。
- 没有数据或发布副作用；本地回退用 `git checkout -- <file>`。

## 5. Delivery Policy（唯一）

`full`：本批覆盖整体 R1–R6 与 AC1–AC5，完成条件为 T1–T4 达到预期并合入 `main`。没有剩余责任。Delivery 合并后仍由 Completion owner 判断 Task Completion。

## 6. Docs SSOT Plan（唯一）

`no_docs_update_needed`：`docs/requirements`、`docs/design`、`docs/test` 与 Architecture authority 中没有记录 no_task breadcrumb 文字的条目（Delivery PRD 第 7 节）。行为由 `workflow.md` 自身承载，README 中也没有复述该文字。
