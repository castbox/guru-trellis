# Delivery D1：收敛标准续跑调用方的重复解析与同会话合同重复加载 实施与验证计划

## 1. 输入与引用

- 整体 accepted scope：`.trellis/tasks/12-14-944-continuation-caller-convergence/prd.md`（REQ-01–REQ-05、AC-01–AC-03）。
- 本批 PRD：`.trellis/tasks/12-14-944-continuation-caller-convergence/deliveries/ac0a86c2-4318-4ddb-8e61-de54b2489953/prd.md`（B1–B5）。
- 本批 Design：`.trellis/tasks/12-14-944-continuation-caller-convergence/deliveries/ac0a86c2-4318-4ddb-8e61-de54b2489953/design.md`（含 §3 唯一来源设计处置矩阵与 §8 验证设计）。
- 独立 Architecture `candidate_assessment`（第 3 轮，`06531995-cb10-4cdf-9607-facdb3630f43`）：`baseline_current`（`no_architecture_impact`，`guru-trellis-architecture`、`guru-trellis-design-constitution-v1`）。
- 必读共享规范：
  - `.trellis/spec/workflow/clear-technical-writing.md`（全部写作与改写语言规则 GTW-001–GTW-012）；
  - `.trellis/spec/workflow/companion-scripts.md#reading-required-contracts-in-full`（长读法与同会话正文复用边界）；
  - `.trellis/spec/workflow/quality-guidelines.md#test-and-validation-value`（验证边界与最小充分证据）；
  - `.trellis/spec/workflow/workflow-contract.md#platform-and-ownership-boundary`（上游与 Guru 所有权边界）。
- 起点：`main@d239bc2094e668d577930b30a72ba64fbe3942f1`，隔离分支 `feat/944-continuation-caller-convergence`，尚无前序 Delivery。

## 2. 有依赖顺序的步骤与文件责任

| 步骤 ID | 前置依赖 | 原责任模块 / owner | 实际文件 | 改动行为 | 可审核产物与完成观察 |
| --- | --- | --- | --- | --- | --- |
| STEP-01 | Plan 批准并激活（`guru-activate-delivery`） | 全局 workflow canonical owner | `trellis/workflows/guru-team/workflow.md` | 1) 更新 9 个活动态 `[workflow-state:*]` 块（8 个常规活动态明确同会话无变化直接复用 + 首次/变化/丢失 `Load the sole continuation`；`task_error` 明确加载诊断并仅同错误上下文未变时复用已核实诊断；保留非门禁通过语义）；2) 更新 `Phase Index`、`[trellis-continuation]` 与 `Caller entry details` 的共享合同加载提示，呼应同会话完整正文复用（含同会话切换 Skill）与丢失/新会话/子 Agent 独立读取底线，保持短读法在 `clear-technical-writing.md` 之前；3) 更新 `Explicit receiving-session continuation`：派发说明补充“已知 `task_ref` 时一并传入”；接收流程改为先调用 `read-continuation-context.sh --root .`，当返回 `no_current_task` 且未持有 `task_ref` 时先调用 `guru-ensure-task-checkout`（仅需 `task_id` 与 `lifecycle_generation`，失败出口交原 owner，成功 `checkout_resolved` 取得已校验 `task_ref` 与 `checkout_path`），再以 `continue_session` 显式 Task 三元组查询（不带 `delivery_id`），按已匹配复用、仅缺 Delivery 选择以 `--root <checkout_path>` 直进 `delivery_selection`、`binding_required` 按需补齐 Ensure（或 `task-carrier-recovery`）+ Identity（`--root <checkout_path>`）后再进 Bind、`mode=explicit` 需显式 DeliveryKey 时同时校验目标 Delivery 记录/profile/阶段的单步表执行。 | `git diff trellis/workflows/guru-team/workflow.md` 语义完整、符合 GTW 规范，未触碰 `[workflow-state:no_task]` 与独立 Architecture `final_plan` 例外。 |
| STEP-02 | STEP-01（可与 STEP-01 同批审校一致性） | `guru-bind-task-session` 与 `guru-establish-task-branch-binding` canonical 包 owner | `trellis/skills/guru-team/packages/guru-bind-task-session/SKILL.md`、`trellis/skills/guru-team/packages/guru-establish-task-branch-binding/references/task-carrier-recovery.md` | 将绑定成功后（`SKILL.md` L63-69）与载体恢复第 6 节（`task-carrier-recovery.md` L169-186）中的 `task.py current --json` + `delivery.py current --json` + 无条件 `get_context.py --mode continuation` 统一改为 `bash .trellis/guru-team/scripts/bash/read-continuation-context.sh --root .`（需门禁适用性时辅以 `--delivery-record -`），并注明仅当前会话尚未持有 `[trellis-continuation]` 正文时按需加载 `python3 .trellis/scripts/get_context.py --mode continuation`。保留不创建空 Delivery、保留历史缺口与非门禁通过声明。 | 两处文件均不再包含 `task.py current --json` / `delivery.py current --json` 旧拼接；包结构与 `interface.json` 保持不变。 |
| STEP-03 | STEP-01、STEP-02 | `guru-upgrade-tools`（受管工具同步唯一写者） | `.trellis/workflow.md`、`.trellis/guru-team/skills/packages/**`、`.agents/skills/`、`.agent/skills/`、`.claude/skills/`、`.cursor/skills/` 及 `.trellis/guru-team/extension.json` | 从当前工作树 canonical 源加载 `guru-upgrade-tools`（`install` + `local_candidate`，指向本地已构建 `@mindfoldhq/trellis@0.7.0-castbox.6` 维护包，依次执行 `preview.sh` → `prepare.sh` → `invoke.sh`，保留全部 Task/session 状态，如实记录 `unverified=[formal_fork_source_lock]`），由原安装写者统一同步 dogfood、4 个声明平台投影与 `.trellis/guru-team/extension.json`，不手改清单或手写复制脚本。 | `guru-upgrade-tools` 返回 `tools_upgraded`；`check-skill-packages.sh --mode source/installed`、`check-upstream-ownership.sh`、`check-dogfood-overlay-drift.sh` 全部通过且零 sidecar。 |
| STEP-04 | STEP-01、STEP-02、STEP-03 | 续接与接收会话定向回归测试 | `trellis/skills/guru-team/tests/test_active_task_continuation_integration.py`、`trellis/skills/guru-team/tests/test_read_continuation_context.py`（或既有接收会话/包合同测试） | 补充具备独立缺陷检出价值的定向断言：1) 活动态面包屑区分无变化复用与变化/丢失加载，`task_error` 保留诊断入口，`[trellis-continuation]` 呼应同会话共享合同复用与丢失重读；2) 已绑定 `no_current_delivery` 场景下，直接消费 `read-continuation-context.sh` 返回的 `task_ref` 与 `checkout_path` 驱动 `guru-create-delivery:delivery_selection` 成功选中同一 Delivery，随后 `read-continuation-context.sh` 返回 `current` 且与 `--delivery-record -` 一致，无需前置 Identity/Ensure/Bind；3) 核验 Bind `SKILL.md` 与 `task-carrier-recovery.md` 已统一收敛到 `read-continuation-context.sh` 且不再存在旧双命令拼接。 | 定向测试全部通过，无自证测试或固定性能阈值。 |
| STEP-05 | STEP-04 | RDT 知识整合（`guru-maintain-requirements-design-test-ssot`，`delta_first`） | `docs/requirements/current/task-delivery-lifecycle.md`、`docs/design/current/task-delivery-lifecycle.md`、`docs/test/current/task-delivery-lifecycle.md` | 在本地 TaskCommit 前通过原 RDT owner 整合 `## R944`、`## D944`、`## T944` 并读回核对；不改共享导航或 Architecture Baseline。 | 三份 RDT current 文档更新准确、可追溯到 Issue #944 与实际定向验证结果。 |

本批不存在临时限制，不增设解除维护步骤。

## 3. 验证入口、输入与预期观察

按依赖顺序执行以下验证（遵循 `quality-guidelines.md#test-and-validation-value`）：

| 验证 ID | 命令 / 入口 | 输入与环境 | 预期观察 | 对应设计 / AC | 未验证边界 |
| --- | --- | --- | --- | --- | --- |
| VAL-04A | `bash .trellis/guru-team/scripts/bash/check-skill-packages.sh --json --mode source` 与 `--mode installed` | 当前任务工作树 | 均返回 `status: "passed"`，`errors: []` | design §8 VAL-04 / AC-03 | 不替代多平台 Throwaway 安装矩阵 |
| VAL-04B | `bash trellis/presets/guru-team/scripts/bash/check-upstream-ownership.sh --repo . --json` 与 `bash trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh` | 当前任务工作树 | 均返回 `status: "ok"`，dogfood 与声明平台投影零漂移 | design §8 VAL-04 / AC-03 | 仅覆盖声明 dogfood 4 平台 |
| VAL-01 | `GURU_UPSTREAM_DELIVERY_SCRIPTS=.trellis/scripts python3 -m unittest trellis/skills/guru-team/tests/test_active_task_continuation_integration.py`（若本地 `shared-hooks/inject-workflow-state.py` 位于 `/Users/wumengye/Documents/GoProjects/Trellis` 则通过真实上游脚本路径运行；如缺失上游 hook 路径则明确记录并验证 `get_context.py` 与提取器） | 隔离临时 Git 仓库 + canonical `workflow.md` | 全部用例通过，真实 `inject-workflow-state.py` / `get_context.py` 输出符合 REQ-01/REQ-02 | design §8 VAL-01 / AC-01 | 证明原生提取与注入文本，不宣称全宿主长期统计比例 |
| VAL-02 | `python3 -m unittest trellis/presets/guru-team/scripts/python/test_clear_technical_writing.py` | 隔离临时仓全平台安装测试 | 全部用例通过，短读法导航顺序与 41 个活跃 Skill 引用均有效，零 `.new`/`.bak` | design §8 VAL-02 / AC-01、AC-03 | 静态分发与引用校验，不替代真实 Agent 对话行为 |
| VAL-03 | `python3 -m unittest trellis/skills/guru-team/tests/test_read_continuation_context.py trellis/skills/guru-team/packages/guru-author-task-plan/tests/test_receiving_session.py trellis/skills/guru-team/packages/guru-bind-task-session/tests/test_contract.py trellis/skills/guru-team/packages/guru-establish-task-branch-binding/tests/test_contract.py` | 真实临时 Git 工作树与已安装 Delivery API | 全部用例通过，覆盖 `#899` 已匹配复用、仅缺 Delivery 选择直进 `delivery_selection`、`binding_required` 保留 `#912` 前置及旧双命令消除 | design §8 VAL-03 / AC-02 | 不为本项重跑整套多代理独立审查流水线 |
| VAL-04C | `git diff --check` | 当前任务工作树全部变更 | 退出码 0，无空白符或格式冲突 | AC-03 | — |

## 4. 停止条件与适用回退点

- **停点与原 owner**：
  - 每次写入前执行 `check-task-checkout-boundary.sh`；若身份或 worktree 边界漂移，立即 fail-closed 停止，不继续写入。
  - 若 `test_active_task_continuation_integration.py`、`test_clear_technical_writing.py` 或 `test_receiving_session.py` 暴露与既有合同的真实冲突，停止并回到原受影响规划/设计步骤核对，不削弱既有测试断言。
  - 若发现超出 Issue #944 范围的新需求或需要修改 `read-continuation-context.sh` 公开接口/runtime，停止实现并返回原 `guru-clarify-requirements` 或 `guru-maintain-architecture-baseline(stage=implementation_discovery)`。
- **回退说明**：本批仅涉及本地工作树内 Markdown 文档、投影副本、`extension.json` 摘要与 Python 测试文件，无持久化数据迁移或外部服务发布副作用；如本地修改失败，可直接通过 `git checkout -- <path>` 回退单文件且不触碰无关改动。
- **证据充分停止条件**：VAL-01 至 VAL-04C 全部获得真实命令输出并确认通过，且 RDT `delta_first` 整合读回无误后，即停止额外实验，进入 `guru-create-task-commit` 与独立 committed `guru-review-branch`。

## 5. Delivery Policy（唯一）

- **策略**：`full`
- **覆盖说明**：本 Delivery D1 全量覆盖 Issue #944 及 Task 根 `prd.md` 的全部需求（REQ-01–REQ-05）、三类正交角色行为（SC-01–SC-05）、受管同步与三项可观察验收（AC-01–AC-03），无延后切片或临时限制。
- **完成边界**：Delivery D1 的 PR 合并仅代表本次 Delivery 交付事实，不自动代表整体 Task Completion；整体完成仍须经 `guru-review-task-completion` 独立核对全部 accepted scope、实际交付与验证证据后，再由 `guru-complete-task-closure`、`guru-finish-task` 与 `guru-cleanup-task-resources` 收尾。

## 6. Docs SSOT Plan（唯一）

- **策略**：`delta_first`
- **RDT Canonical 差额与整合**：
  - 命中文件：`docs/requirements/current/task-delivery-lifecycle.md`、`docs/design/current/task-delivery-lifecycle.md`、`docs/test/current/task-delivery-lifecycle.md`（紧随 `R899/R912/R929/R942/R960` 之后新增 `## R944`、`## D944`、`## T944`）。
  - 原 writer：`guru-maintain-requirements-design-test-ssot`（在 Phase 2 实施与定向验证完成后、本地 `guru-create-task-commit` 前整合写入并读回）。
  - 直接 consumer：提交后的独立 `guru-review-branch`（核对真实 after 与前驱一致性）及后续续接与维护任务。
  - 不修改共享导航 `docs/{requirements,design,test}/README.md` 与 `docs/architecture/README.md`。
- **Architecture Baseline**：独立 `candidate_assessment` 已判定 `no_architecture_impact`；本批不创建 Architecture contribution 或 ADR，提交后由独立 `guru-review-branch` 复核 before/after 无架构影响。
