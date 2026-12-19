# Delivery D1 实施与验证计划：Guru Team 入口五路径分流与写作规范首读收窄 (#1010)

## 1. 输入与引用

- **整体范围**：`.trellis/tasks/12-19-issue-1010-gate-five-lanes/prd.md`（`accepted_scope` 权威，`REQ-01`–`REQ-05`、`AC-01`–`AC-05`）
- **本批需求与设计**：
  - `deliveries/ab2f4602-d3ea-43d6-979d-a676f81f29cf/prd.md`（D1 全量切片需求与场景）
  - `deliveries/ab2f4602-d3ea-43d6-979d-a676f81f29cf/design.md`（§3 唯一来源设计处置、§4 模块与取舍、§8 验证设计）
- **独立 Architecture 候选结论**：`baseline_current`（`impact_kind=no_architecture_impact`，`freshness_identity=sha256:70d272d513efbf8cbf0807d3f5170bab4e17eab035031db868b29fd874804f42`），含 5 项设计注意事项（保留 `### Manual Git/GitHub Operations` 三级标题、并列新增通用外部运维 `###` 小节、同步收口 `Caller entry details`、保持 `companion-scripts.md#reading-required-contracts-in-full` 在 `clear-technical-writing.md` 之前、保护 `AGENTS_AI_FIRST_BLOCK` 前 6 条标题）。
- **必读共享规范**：
  - `.trellis/spec/workflow/clear-technical-writing.md`（清晰技术写作规范，含本次同步修订的 §2、`GTW-009`、§5）
  - `.trellis/spec/workflow/clean-design-and-anti-defensive-policy.md`（四层反防御边界）
  - `.trellis/spec/workflow/quality-guidelines.md#test-and-validation-value`（行为驱动验证与证据边界）
- **起点**：`main@40364cae77c470395903129b056552034e6fbea6`，工作分支 `codex/1010-gate-five-lanes`，无前序 Delivery。

## 2. 有依赖顺序的步骤与文件责任

| 步骤 ID | 前置依赖 | 责任模块 / 文件 | 具体改动行为 | 完成观察 |
| --- | --- | --- | --- | --- |
| `S-01` | 边界检查通过 | `trellis/workflows/guru-team/workflow.md` | ① 重构 `Guru Team Gate` 初始分类为 5 条互斥路径（明文保留显式维护与编排直入入口），加入“探索 → 交付”防抢跑跃迁规则，明确路径 ① 承接 `guru-qualify-root-cause` 直接故障排查与全仓专题扫描，区分路径 ② 定向审核；② 收窄 `0.5` `discussion, draft-only work` 仅面向完整 Intake 草稿；③ 更新 `Phase Index`、`[workflow-state:no_task]`、`No-Task entry` 与 `Caller entry details`（`trellis-continue:no_current_task` 回程），覆盖 5 路径、压过 `<task-status>` 建 Task 偏置，并收窄 `clear-technical-writing.md` 首读至工程类实质输出（保持 `companion-scripts.md#reading-required-contracts-in-full` 在前）；④ 在 `## Global Integration Boundaries` 新增并列 `### Independent External Operations And Non-Code Ops`，紧接原位保留 `### Manual Git/GitHub Operations`（标题层级、锚点与全部 7 类操作核查表/双报告/自动链停止不变）。 | 文件修改清晰完整，无任何 `guru-skill-invoke`/`guru-skill-exit` 改动。 |
| `S-02` | `S-01` | `trellis/skills/guru-team/packages/guru-select-workflow-mode/SKILL.md`、`references/contract.md`、`trellis/presets/guru-team/spec/workflow/workflow-contract.md` | ① 删除 `guru-select-workflow-mode/SKILL.md` 第 33–39 行 pre-`#887` 建 Issue 须先选 `standard_intake` 条款；② 在三处同步收窄模式选择器仅服务路径 ⑤（明确交付仓库跟踪文件修改或已拍板交付规划，含暂缓写盘），明文排除路径 ① / ③ / ④。 | 零新增/修改 Schema、DTO、runtime 或 eval；建单冲突彻底消除。 |
| `S-03` | `S-01` | `trellis/presets/guru-team/spec/workflow/clear-technical-writing.md`、`trellis/presets/guru-team/scripts/python/preset_managed_inventory.py` | ① 更新 `clear-technical-writing.md` §2、`GTW-009` 与 §5，明确工程说明、需求/设计/测试文档、代码改动解释与注释、审查报告、Issue、PR、任务产物与技术方案类输出首读必读，纯事务性短问答、简单事实查询与非研发通用短回复免读（同会话复用、恢复/压缩重读与子 Agent 独立读取保持）；② 更新 `preset_managed_inventory.py` 中 `AGENTS_AI_FIRST_BLOCK` 的“清晰技术写作”条目（保持前 6 条标题与 `companion-scripts.md#reading-required-contracts-in-full` 在前）。 | 规范本体、受管清单与 `workflow.md` 口径一致；不改动其他 40 个 `guru-*` `SKILL.md`。 |
| `S-04` | `S-01`–`S-03` | 受管同步与 dogfood 投影（`.trellis/workflow.md`、`.trellis/spec/workflow/*`、`.trellis/guru-team/skills/packages/guru-select-workflow-mode/*`、`.agents/.claude/.codex/.cursor/skills/guru-select-workflow-mode/*`、`AGENTS.md`） | 按 `AGENTS.md §7` 使用适用受管同步入口将 canonical 同步到本工作树 dogfood 与平台投影，并核实无 `.new`/`.bak` 残留。 | `check-dogfood-overlay-drift.sh` 返回 0，零漂移。 |
| `S-05` | `S-04` | `trellis/skills/guru-team/tests/test_no_task_breadcrumb.py`、`trellis/skills/guru-team/packages/guru-select-workflow-mode/tests/test_contract.py`、`trellis/skills/guru-team/tests/test_manual_git_fallback_contract.py` | ① 更新 `test_no_task_breadcrumb.py`，通过真实 `session-start.py` 与 `inject-workflow-state.py` 断言 5 路径分流、非变更路径免入模式选择器及覆盖 `<task-status>` 建 Task 偏置；② 在 `guru-select-workflow-mode/tests/test_contract.py` 补齐“建 Issue 不再要求先选 `standard_intake` 且路径 ①/③/④ 排除”的合约回归；③ 核验并按需对齐 `test_manual_git_fallback_contract.py` 中对 `[workflow-state:no_task]` 与路径 ③ 两层结构的断言（保持 `### Manual Git/GitHub Operations` 全部原有断言不弱化）。 | 全部定向单测与回归集绿灯。 |

## 3. 验证入口、输入与预期观察

按依赖顺序执行以下验证（规划阶段不预填通过）：

| 验证 ID | 执行命令（均在隔离 worktree 根目录执行） | 预期观察 | 对应 AC | 未验证边界 |
| --- | --- | --- | --- | --- |
| `V-01` | `python3 -m unittest trellis/skills/guru-team/tests/test_no_task_breadcrumb.py` | 真实 `session-start.py` 与 `inject-workflow-state.py` 注入输出验证通过；canonical 与 dogfood `workflow.md` 字节一致。 | `AC-01` | 不覆盖多模型线上真实对话行为。 |
| `V-02` | `python3 -m unittest trellis/skills/guru-team/packages/guru-select-workflow-mode/tests/test_contract.py trellis/skills/guru-team/packages/guru-select-workflow-mode/tests/test_runtime.py` | 全部用例通过，3 个 `typed_exit` 与公共 DTO 零破坏，去冲突回归通过。 | `AC-02` | 同上。 |
| `V-03` | `python3 -m unittest trellis/skills/guru-team/tests/test_manual_git_fallback_contract.py` 与 `python3 -m unittest trellis.skills.guru-team.tests.test_434_workflow_prose.DeliveryWorkflowProseTest.test_phase_and_manual_routes_do_not_reintroduce_old_chain`（按实际类/方法名执行） + `rg` 锚点核查 | 路径 ③ 两层解耦与既有 Git/GitHub 7 类操作边界、双报告、`#manual-gitgithub-operations` 引用全部通过。 | `AC-03` | 不执行真实外部云端/K8s 写操作。 |
| `V-04` | `python3 -m unittest trellis/presets/guru-team/scripts/python/test_clear_technical_writing.py trellis/skills/guru-team/tests/test_active_task_continuation_integration.py` + `git diff --name-only` 核查 | 写作规范首读收窄全平台安装/reapply 与续接提取校验通过；除 `guru-select-workflow-mode` 外未修改其他 `guru-*` `SKILL.md`。 | `AC-04` | 不覆盖真实上游 `session-start.py` 源码改动。 |
| `V-05` | `bash trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh` + `git diff --check` | 零漂移、零空白/格式问题，exit 0。 | `AC-05` | 完整多平台 Release Throwaway 矩阵由专门 Release Gate Issue 承担。 |

## 4. 停止条件与适用回退点

- **停止条件**：
  - 写前 `check-task-checkout-boundary.sh` 报身份/分支/工作树失配时立即停止并回原 checkout/identity owner；
  - 若受管同步出现预期外 `.new`/`.bak` 或 `skill_installed_validation` 失败，查明根因并按原 owner 修复，不手工绕过；
  - 若出现超出 `#1010` 范围的新需求或架构影响变化，退回原 Clarify 或 Architecture owner，不擅自扩 scope。
- **回退点**：纯隔离 worktree（`codex/1010-gate-five-lanes`）本地文件改动，无数据库迁移、无线上发布副作用；失败可直接在隔离分支定位修订或还原单文件，不影响主分支 `main`。
- **停止验证判据**：`V-01`–`V-05` 全部真实运行并覆盖 `AC-01`–`AC-05` 且无新增缺口后即停止验证，不追加惯例红绿或无关全仓矩阵。

## 5. Delivery Policy（唯一）

- **Policy**：`full`（单次全量 Delivery D1）。
- **覆盖范围与完成条件**：本批一次性完整交付 `#1010` 全部 `REQ-01`–`REQ-05` 与 `AC-01`–`AC-05`，无延期业务切片；实施完成后须依次通过工程自检、本地 `guru-create-task-commit`、独立两波三视角 `guru-review-branch`、`guru-publish-task-delivery`、PR 合并与 `guru-review-task-completion` 整单完成审核，方构成 Task Completion。
- **临时限制**：无新增临时限制；上游 Trellis `session-start.py` `<task-status>` 属于上游仓库边界，本仓通过 `Phase Index` + `[workflow-state:no_task]` 在合法扩展面内覆盖其偏置。

## 6. Docs SSOT Plan（唯一）

- **Strategy**：`no_docs_update_needed`。
- **依据**：独立 Architecture `candidate_assessment` 已确认 `impact_kind=no_architecture_impact`（不新增/退役公共 Skill、typed exit、Schema/DTO 或生命周期阶段，仅在既有扩展面内消除 pre-`#887` 冲突、细化无 Task 入口分流与收窄写作规范首读边界）。规范本体本身（`trellis/workflows/guru-team/workflow.md`、`trellis/presets/guru-team/spec/workflow/{workflow-contract.md,clear-technical-writing.md}`、`trellis/skills/guru-team/packages/guru-select-workflow-mode/{SKILL.md,references/contract.md}`）属于本单直接交付的 canonical 产品文件，随受管投影同步更新；共享 `docs/architecture/**` 与 `docs/requirements|design|test/**` 无需新增或修改单元。
