# 交付切片 D2：Issue #986 / PR #990 交付后审查问题全量纠错实施与验证计划

## 1. 输入与引用

- **整体范围与当前切片规划**：整体 Task PRD `.trellis/tasks/12-15-986-design-iron-laws/prd.md`（`sha256:3375ed34fc6e575922a20fb2d9df4887c52e352fe7d54dfdb0f6a278301683ef`，`AC01`–`AC03`）、本切片 [prd.md](prd.md)、[design.md](design.md)（唯一来源设计处置见 [design.md §3](design.md#3-来源设计处置唯一)）及第 1 代架构贡献 `docs/architecture/contributions/986-design-iron-laws-gen1.md`。
- **前序起点**：基于 `refs/heads/main@4dcaa4503e0f5c84ff35509ba4c00185c56a34ed` 重开的第 1 代工作树 `/Users/wumengye/Documents/GoProjects/guru-trellis-worktrees/986-design-iron-laws-gen1`（分支 `feat/986-design-iron-laws-gen1`），保留第 0 代 D1（`ef1540a9-9912-4fb6-85b7-65e0e8f978d0`）历史记录与归档证据不覆盖。
- **实施前必读规范与具体章节**：
  - `.trellis/spec/workflow/clear-technical-writing.md`（全文，遵守 `GTW-001`–`GTW-012` 保义改写）；
  - `.trellis/spec/workflow/clean-design-and-anti-defensive-policy.md`（全文，统一四层正负向适用边界基准）；
  - `.trellis/spec/workflow/subtraction-first-compatibility.md`（代码/文档减法优先与触及非生成源码 `<= 3000` 行约束）；
  - `.trellis/spec/workflow/quality-guidelines.md#test-and-validation-value`（精读至 `## Validation Scope Ownership` 前）及 `#validation-scope-ownership`（本仓定向验证边界）；
  - `.trellis/guru-team/skills/packages/guru-upgrade-tools/SKILL.md`（活跃 Task 工作树受管同步合同）。

## 2. 有依赖顺序的步骤与文件责任

| 步骤 ID | 前置依赖 | 责任模块 / Owner | 实际目标文件 | 具体改动行为与可观察完成标志 |
| --- | --- | --- | --- | --- |
| `STEP-01` | 已激活 D2 进入 `implementing` 且 `check-task-checkout-boundary.sh` 通过 | Preset 安装器静态清单拆分（`P2-4`） | `trellis/presets/guru-team/scripts/python/preset_managed_inventory.py`（新增）、`trellis/presets/guru-team/scripts/python/apply_guru_team_trellis_preset.py` | 拆出静态受管规范/源路径、共享 Schema 白名单、历史哈希与受管区块常量至 `preset_managed_inventory.py`；在 `apply_guru_team_trellis_preset.py` 顶层原样保留 `MANAGED_ASSET_PATHS` 字面列表并通过同目录 `importlib.util.spec_from_file_location` 加载重导出原符号。完成后两文件均 `< 3000` 行，`check-upstream-ownership.sh` 通过 |
| `STEP-02` | `STEP-01` | 共享工作流规范与受控静态测试纠错（`P1-3`、`P2-5`、`P3-1`、`EX-1`、`EX-2`） | `trellis/presets/guru-team/spec/workflow/{clean-design-and-anti-defensive-policy.md,quality-guidelines.md,quality-guidelines-historical.md,workflow-contract.md,review-sufficiency.md,clear-technical-writing.md}`、`trellis/skills/guru-team/tests/test_434_workflow_prose.py` | 在受管规范第 1 节汇总四层适用边界；将 `#250/#577/#636` 三节活跃验证合同完整迁回 `quality-guidelines.md` 并从 `quality-guidelines-historical.md` 移除；统一有界读取说明止于 `## Validation Scope Ownership` 前；同步 `41/227/122` 与 `33/191` 实时计数并使 `test_434_workflow_prose.py` 解析 `references/routing.md` 标记；在 `clear-technical-writing.md` 补齐 `GTW-008`“例如”与 §5 副作用权限原 owner 保护句 |
| `STEP-03` | `STEP-02` | 7 个目标 Skill 包与跨包消费者纠错（`P1-1`、`P1-2`、`P1-3`、`P2-1`、`P2-2`、`P2-3`、`P3-1`、`EX-2`、`EX-3`） | `trellis/skills/guru-team/packages/{guru-create-issue,guru-clarify-requirements,guru-review-change-request,guru-author-task-plan,guru-approve-task-plan,guru-maintain-architecture-baseline,guru-execute-task-free-change}/SKILL.md`、`guru-clarify-requirements/references/issue-content.md`、`guru-author-task-plan/{references/authoring.md,references/planning-body.md,templates/delivery-design.md}`、`guru-approve-task-plan/references/contract.md`、`guru-maintain-architecture-baseline/references/adopted-mechanism-review.md`、`guru-review-change/references/review-method.md` | 将各热区长清单浓缩为高密度保义锚点并统一对齐四层正负向适用边界；按各包真实 `profile`、`stage` 与 `typed_exit` 精确限定全部 7 个 `Pre-Invoke Semantic Self-Check`（消除 `issue-review-owner-2.0` 等闭合 Schema 冲突）；恢复 `author_candidate_set`、`implementation_discovery` 直接 prelude 检查、`issue-content.md` 候选设计角色与必需集成/环境验证条件、跨包有界读取终点及全部被删活跃规则 |
| `STEP-04` | `STEP-01`–`STEP-03` | 受管工具与四平台投影同步（`guru-upgrade-tools`） | `.trellis/`、`AGENTS.md` 受管区块（若变更）、`.agents/skills/guru-*/`、`.claude/skills/guru-*/`、`.cursor/skills/guru-*/` | 在仓库外临时目录构建锁定 `castbox/Trellis@d58304c6617ef5e5fbf4fc1509decaf2c5ca3cb9` CLI，调用 `guru-upgrade-tools`（`install` + `local_candidate`）同步本第 1 代工作树受管副本与 4 个默认平台投影，校验后立即清理临时构建目录；零手工覆盖受管副本 |
| `STEP-05` | `STEP-04` | 全套定向工程回归与 13 项真实语义场景验证 | 无新增产品文件修改（若检出回归则回 `STEP-01`–`STEP-04` 闭环修复） | 执行 §3 全部验证命令并核对 `SC01`–`SC13` 真实契约行为、分阶段实际必读行数/字节数度量及 `test_434_workflow_prose.py` 整套逐项归因 |
| `STEP-06` | `STEP-05` | 提交前 RDT 与 Architecture 知识整合读回 | `docs/requirements-design-test-contributions/986-design-iron-laws-gen1/*`、`docs/{requirements,design,test}/current/{issue-content,behavior-validation-method,qualifier-applicability}.md`、`docs/architecture/contributions/986-design-iron-laws-gen1.md`、`docs/architecture/{01-current/system.md,03-domains/ownership.md,04-integrations/distribution.md,06-governance/change-contract.md}` | 分别经 `guru-maintain-requirements-design-test-ssot` 与 `guru-maintain-architecture-baseline:delivery_promotion(stage=final_integration)` 窄更新当前有效单元并逐份读回（更正 `test_review_sufficiency_distribution.py` 三平台+共享规范描述、`test_434_workflow_prose.py` 实测归因、标题与置顶结构），完成后进入 `TaskCommit` 与独立子 Agent `Branch Review` |

本切片无临时功能限制，亦无遗留后继切片维护步骤。

## 3. 验证入口、输入与预期观察

遵循 `.trellis/spec/workflow/quality-guidelines.md#test-and-validation-value`（精读至 `## Validation Scope Ownership` 前）与本仓 `#validation-scope-ownership`，按以下依赖顺序执行验证（规划阶段不预填通过）：

1. **`VAL-01`（源码行数阈值、Python 内存语法与 Shell 语法检查，对应 `D2-AC01`、`D2-AC03`）**：
   - 命令：`wc -l trellis/presets/guru-team/scripts/python/apply_guru_team_trellis_preset.py trellis/presets/guru-team/scripts/python/preset_managed_inventory.py`、受管 Python 内存 `compile(` 检查（含新增 `preset_managed_inventory.py`）、`bash -n trellis/workflows/guru-team/scripts/bash/*.sh trellis/presets/guru-team/scripts/bash/*.sh`、`git diff --check`。
   - 预期观察：两个触及 Python 源码均 `< 3000` 行，零语法错误、零 `.pyc` 污染、零空白格式错误。
2. **`VAL-02`（受管同步、归属校验、四平台漂移与安装器/分发回归，对应 `SC14`、`D2-AC01`、`D2-AC03`）**：
   - 命令：`guru-upgrade-tools/scripts/invoke.sh`（`local_candidate`）、`bash trellis/presets/guru-team/scripts/bash/check-upstream-ownership.sh`、`bash trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh`、`runtime.validate`（`--mode source` 与 `--mode installed`），以及受管 Python 运行 `test_apply_guru_team_trellis_preset.py`、`test_preset_transaction_installer.py`、`test_tools_only_installer.py`、`retired_script_reapply_tests.py`、`guru-upgrade-installation/tests/`、`test_clear_technical_writing.py`、`test_review_sufficiency_distribution.py`、`test_issue_content_distribution.py`、`test_planning_body_distribution.py`、`test_bytecode_hygiene.py`。
   - 预期观察：全部退出码 `0`，零 `.new`/`.bak` sidecar，`MANAGED_ASSET_PATHS` AST 提取、跨源动态加载、共享受管规范哈希与平台投影链接全部一致可达。
3. **`VAL-03`（7 个目标 Skill 包、3 个 Qualifier 包与 `test_434_workflow_prose.py` 整套回归，对应 `SC01`–`SC08`、`SC11`、`D2-AC02`、`D2-AC03`）**：
   - 命令：受管 Python 运行 `guru-create-issue`、`guru-clarify-requirements`、`guru-review-change-request`、`guru-author-task-plan`、`guru-approve-task-plan`、`guru-maintain-architecture-baseline`、`guru-execute-task-free-change`、`guru-review-change` 与 3 个 `guru-qualify-*` 包的 `tests/`，以及 `test_skill_packages.py`、`test_semantic_retrieval_contract.py` 和**整套** `trellis/skills/guru-team/tests/test_434_workflow_prose.py`。
   - 预期观察：全部包与契约套件通过；`test_434_workflow_prose.py` 中与 `#986` 直接相关的 `quality-guidelines`（3/3）及 `workflow-contract`（2/2）全部通过，其余无关存量失败逐项完成源码与提交归因。
4. **`VAL-04`（未参与实现的独立子 Agent 全量语义复审与 `Branch Review`，对应 `SC01`–`SC13`、`D2-AC02`、`D2-AC04`）**：
   - 入口：`TaskCommit` 后启动全新独立子 Agent 执行 `guru-review-branch:delivery_branch_review` 并逐条核验 `SC01`–`SC13` 与受影响未修改消费者。
   - 预期观察：确认 13 个真实语义场景全部成立、零语义损失、零 P0–P3 Finding，正式输出 `passed`。
- **未验证边界**：完整 22 平台外部 Throwaway 升级/Release Gate 矩阵、`formal_fork_source_lock` 正式发布锁定及外部业务仓库运行时统计对比不在本普通修复切片执行，按未验证边界如实报告。

## 4. 停止条件与适用回退点

- **停止条件与原 Owner**：
  - 若发现某项修复需要改动任何闭合 JSON Schema、`interface.json`、typed exit、CLI 参数或超出 `#986` `accepted_scope`，立即停止实施并经 `clarify_scope` 返回 `guru-clarify-requirements`；
  - 若架构边界出现冲突，返回 `guru-maintain-architecture-baseline`；
  - 若 `guru-upgrade-tools` 或 `check-dogfood-overlay-drift.sh` 产生冲突或 `.new`/`.bak` sidecar，立即停止提交，按原安装 owner 排查 canonical 源解决。
- **适用本地回退**：本切片仅涉及本第 1 代隔离 worktree（`/Users/wumengye/Documents/GoProjects/guru-trellis-worktrees/986-design-iron-laws-gen1`）内的纯文本规范、静态清单 Python 模块与文档更新，无数据库或外部服务状态迁移；本地回退只需在该隔离工作树修正对应 canonical 文件并重跑 `guru-upgrade-tools`，主工作树 `main` 不受影响。
- **证据充分停止规则**：当 `VAL-01`–`VAL-04` 全部达成且独立复审无开放 Finding 时停止重复执行；若测试失败，先按既有日志完成因果归因（区分本次回归与无关历史漂移），不在无新信息下盲目重跑，亦绝不弱化断言。

## 5. Delivery Policy（唯一）

- **策略选择**：`full`（第 1 代完整闭环切片）。
- **整体范围与本批覆盖**：Task `986-design-iron-laws` 整体范围为 `AC01`、`AC02`、`AC03`。第 0 代 D1（`ef1540a9-9912-4fb6-85b7-65e0e8f978d0`）已完成初始受管规范、热区植入与瘦身交付；本第 1 代唯一切片 D2（`3db9a302-730f-43e3-b363-56817cd67b8b`）完整覆盖交付后独立审查 10 项 Finding（`P1-1`–`P1-3`、`P2-1`–`P2-5`、`P3-1`–`P3-2`）及全量保义复查全部同源修复，**剩余未分配工作为空（`remaining_work = []`）**。
- **独立可交付与整体 Task Completion 条件**：D2 本身形成自包含、可独立验证合并的修复 PR；D2 PR 合并至 `main` 后，经 `guru-review-task-completion:delivery_completion` 联合核验 D1 + D2 在最新 `main` 上满足整项 `AC01`–`AC03` 且无遗留阻塞项，方可判定整项 Task Completion 并执行 Closure（`already_closed_at_review`）、Finish 与 Cleanup。

## 6. Docs SSOT Plan（唯一）

- **策略选择**：`delta_first`。
- **命中单元、原 Writer 与晋升时点**：
  1. **RDT SSOT（原 Writer：`guru-maintain-requirements-design-test-ssot`）**：新增第 1 代贡献目录 `docs/requirements-design-test-contributions/986-design-iron-laws-gen1/`（保留第 0 代 `986-design-iron-laws/` 历史观察不变），在实施与工程验证完成后、`TaskCommit` 前窄更新 `docs/{requirements,design,test}/current/{issue-content,behavior-validation-method,qualifier-applicability}.md` 并完成 readback。
  2. **Architecture Baseline（原 Writer：`guru-maintain-architecture-baseline`）**：新增第 1 代隔离贡献 `docs/architecture/contributions/986-design-iron-laws-gen1.md`（保留第 0 代 `986-design-iron-laws.md` 不变），在实施与工程验证完成后、`TaskCommit` 前经 `delivery_promotion(stage=final_integration)` 窄更新 `docs/architecture/{01-current/system.md,03-domains/ownership.md,04-integrations/distribution.md,06-governance/change-contract.md}` 并逐份读回（`integrated_pending_review`），不修改共享根 `docs/architecture/README.md`；提交后由固定 `B..H` 一次独立 `guru-review-branch` 审核真实 after 并建立 `reviewed_promoted`。
