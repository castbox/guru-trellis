# D1 补齐验收失败归口、运行态证据分离与单一职责子代理协作规范 实施与验证计划

## 1. 输入与引用

| 标识 | 路径与章节 | 用途 |
| --- | --- | --- |
| IN-01 | `.trellis/tasks/12-14-976-acceptance-evidence-subagent/prd.md`（全文） | Task 整体已接受范围（`sha256:5166e99396f8bdb4a6a889be34bbf752991b61ee5410ed1181764129a11da274`） |
| IN-02 | `.trellis/tasks/12-14-976-acceptance-evidence-subagent/deliveries/462672ec-3e81-4457-b9a2-b3758a0a7002/prd.md`（全文） | 本批 D1 需求、场景与验收标准 |
| IN-03 | `.trellis/tasks/12-14-976-acceptance-evidence-subagent/deliveries/462672ec-3e81-4457-b9a2-b3758a0a7002/design.md`（全文，特别是第 3 节唯一来源设计处置） | 本批详细落点、去重约束与验证设计 |
| IN-04 | `.trellis/spec/workflow/clear-technical-writing.md`（全文） | 所有英文规范条款与中文报告的清晰技术写作要求 |
| IN-05 | `.trellis/spec/workflow/quality-guidelines.md`（`#test-and-validation-value`、`#failure-attribution-and-infrastructure-limits`、`#validation-scope-ownership`） | 目标编辑基线与最小充分验证方法 |
| IN-06 | `.trellis/spec/workflow/workflow-contract.md`（`#phase-2--implementation-and-check`、`#validation`） | 目标编辑基线与验证清单 |
| IN-07 | `.trellis/workflow.md`（`#### 2.1 Implementation`） | 目标编辑基线与 Phase 2 执行合同 |
| IN-08 | `.trellis/guru-team/skills/packages/guru-maintain-requirements-design-test-ssot/references/current-knowledge.md` | RDT `delta_first` 整合与回读方法 |

本批起点：`origin/main@cec9945db1194a4453a6c8d672c972aced066658`，无前序已合并 Delivery，在专属隔离 worktree `/Users/wumengye/Documents/GoProjects/guru-trellis-worktrees/976-acceptance-evidence-subagent`（分支 `feat/976-acceptance-evidence-subagent`）内执行。

## 2. 有依赖顺序的步骤与文件责任

| 步骤 ID | 前置依赖 | 责任 Owner / 模块 | 目标文件 | 改动行为 | 完成观察 |
| --- | --- | --- | --- | --- | --- |
| STEP-01 | 规划批准与 Delivery 激活 | 实施协调者（canonical spec） | `trellis/presets/guru-team/spec/workflow/quality-guidelines.md` | 在 `### Failure attribution and infrastructure limits` 补齐三类验收失败职责归口（必需失败 / 可独立延期项 / 环境前置缺失）与无新信息不重复空跑、先日志归因、不因单次环境/超时草率改产品代码的因果纪律；不引入重跑次数预算或栈特定预检兜底 | 完整通读 diff 与上下文，确认英文表达清晰准确且与 `#735`/`#826`/`#945` 无重复矛盾 |
| STEP-02 | STEP-01 | 实施协调者（canonical contract & workflow） | `trellis/presets/guru-team/spec/workflow/workflow-contract.md`、`trellis/workflows/guru-team/workflow.md` | 在 `workflow-contract.md` 的 `### Phase 2 — Implementation and check` 补齐：（a）运行态原始证据统一写 gitignored `.trellis/.runtime/guru-team/<task-id>/evidence/` 与规划正文分离（含安全路径段、脱敏、索引非长期证据、原 gate 最小结果归原 owner、不扩大只读 reviewer 写集）；（b）跨平台单一职责与独立上下文子代理派工、顺序独占写/资源与事件驱动等待（覆盖 Antigravity `invoke_subagent`/`send_message`、Claude Code、Codex 与 `trellis channel`，与 `#779` 冲突写交接衔接，保留独立审核首读隔离）。在 `workflow.md` 的 `#### 2.1 Implementation` 添加精简入口条款并引用 `workflow-contract.md` | 完整通读两份文件 diff 与上下文，确认无长文双写、无与 `#779` 口径冲突、无新增 Skill/DTO/marker |
| STEP-03 | STEP-02 | 实施协调者（dogfood & 4 平台同步） | `.trellis/workflow.md`、`.trellis/spec/workflow/quality-guidelines.md`、`.trellis/spec/workflow/workflow-contract.md` 及 4 平台受管投影 | 将 canonical `trellis/workflows/guru-team/workflow.md` 同步到 `.trellis/workflow.md`；通过适用工具/preset 入口（`guru-upgrade-tools` `local_candidate` 或满足前置的 `apply.sh --repo .`）同步受管 spec 与 `antigravity`/`claude`/`codex`/`cursor` 4 默认平台投影；核对并消除任何 `.new`/`.bak` sidecar | `cmp` 确认三份文件 canonical 与 dogfood 字节一致，`check-dogfood-overlay-drift.sh --repo .` 退出码 0，零 `.new`/`.bak` |
| STEP-04 | STEP-03 | 实施协调者（定向工程自检） | 无文件修改（只读验证） | 按第 3 节依次执行 `VAL-02`、`VAL-03`、`VAL-04` 与自检 `VAL-01` | 所有校验命令与定向单测退出码 0，记录实际命令输出与未验证边界 |
| STEP-05 | STEP-04 | 原 RDT Owner（`guru-maintain-requirements-design-test-ssot`） | `docs/requirements-design-test-contributions/976-acceptance-evidence-subagent/*`、`docs/requirements/current/{behavior-validation-method,task-delivery-lifecycle}.md`、`docs/design/current/{behavior-validation-method,task-delivery-lifecycle}.md`、`docs/test/current/{behavior-validation-method,task-delivery-lifecycle}.md` | 按 `delta_first` 生成隔离贡献并通过 `task_impact_sync(stage=phase2)` -> `promotion(stage=final_integration)` 整合写入三层 current SSOT 并完成全部写后回读，状态标为 `integrated_pending_review` | RDT `promotion` 返回 `ssot_current`，全部写入文件已读回核对 |
| STEP-06 | STEP-05 | TaskCommit & 独立 Branch Review & Publication | 本地提交、远端分支与 PR（停于 merge 前） | 复跑受影响检查确认工作区状态符合预期；调用 `guru-create-task-commit:delivery_pre_review_commit` 形成本地提交并 `begin_check` 绑定固定 `B..H`；派发独立完整 `guru-review-branch` reviewer（含 committed Architecture 评估）；通过后执行 Architecture `publication` 资格与 `guru-publish-task-delivery` 推送并创建面向 `main` 的 `Refs #976` PR；在 PR merge 前停止并汇报协调者 | 独立 Branch Review `passed`，PR 成功创建，candidate HEAD 与校验结果完整可复核 |

每次在 worktree 内修改任何源码、测试或任务文件前，均先执行只读 `check-task-checkout-boundary.sh --json --task .trellis/tasks/12-14-976-acceptance-evidence-subagent` 确认边界有效。

## 3. 验证入口、输入与预期观察

遵循 `.trellis/spec/workflow/quality-guidelines.md#test-and-validation-value` 与 `#validation-scope-ownership`（不新增锁定文档自然语言字面值的自证单测，不扩为完整多平台 Throwaway 矩阵）：

| 验证 ID | 执行顺序 | 实际命令 / 入口 | 预期可观察结果 | 对应设计与 AC | 未验证边界 |
| --- | --- | --- | --- | --- | --- |
| VAL-01 | 1 | 逐段通读 `git diff` 与上下文，对照 Issue `#976`、`#779`/`#945`、`clear-technical-writing.md` | 三项约定完整准确、无重复/矛盾、无预算/阶梯/锁/特定栈兜底、无新 Skill/DTO/生命周期 | 设计第 3–4 节 / AC-01..AC-03 | 最终语义放行由 Phase 3 独立 reviewer 判定，不以自检代替 |
| VAL-02 | 2 | `bash .trellis/guru-team/scripts/bash/check-skill-packages.sh --json --mode source`；`bash .trellis/guru-team/scripts/bash/check-skill-packages.sh --json --mode installed`；`bash trellis/presets/guru-team/scripts/bash/check-upstream-ownership.sh --repo . --json` | 全部退出码 0，包清单、workflow marker、schema、上游归属校验通过 | 设计第 5、8 节 / AC-04 | 静态结构检查不证明真实多平台 Agent 运行时行为 |
| VAL-03 | 3 | `bash trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh --repo .`；`find . -path ./.git -prune -o \( -name '*.new' -o -name '*.bak' \) -print`；`cmp` 比对 3 对 canonical/dogfood 文件 | 漂移检查输出匹配且退出码 0，4 默认平台（`antigravity`/`claude`/`codex`/`cursor`）投影一致，零 `.new`/`.bak` 文件，3 对文件字节一致 | 设计第 4、8 节 / AC-04 | 仅验证本仓 dogfood 与 4 平台投影，未执行完整多平台 Throwaway installer 矩阵 |
| VAL-04 | 4 | `python3 -m unittest trellis/presets/guru-team/scripts/python/test_dogfood_platform_selection.py trellis/presets/guru-team/scripts/python/test_upstream_ownership.py trellis/presets/guru-team/scripts/python/test_clear_technical_writing.py trellis/presets/guru-team/scripts/python/test_tools_only_installer.py`（以及 `test_apply_guru_team_trellis_preset.py` 中 reapply/managed-spec 定向用例） | 全部用例通过，证明 preset reapply、managed-spec 同步与 4 平台投影逻辑无回归 | 设计第 8 节 / AC-04 | 未执行完整 Throwaway upgrade/release 矩阵与真实多平台端到端 Agent 对照实验 |

## 4. 停止条件与适用回退点

- **边界与依赖停点**：若 `check-task-checkout-boundary.sh` 失败或发现工作区/分支漂移，立即停止写入并返回原身份/checkout owner；若同步受管副本时出现意外冲突或 `.new`/`.bak` sidecar，立即停止并核对冲突差异后再按原 owner 处理。
- **范围与机制停点**：若实施中发现超出批准计划的需求歧义或需改动 Skill/schema/runtime，立即停止编辑并返回原 Clarify 或 Architecture `implementation_discovery`。
- **验证停点**：VAL-01..VAL-04 任一失败时先基于既有输出定位归因并修复受影响点，不无新信息重复空跑；若全部通过且证据充分即停止额外实验，进入 TaskCommit 与独立 Branch Review。
- **执行边界停点（协调者指令）**：完成 PR 创建并验证远端状态后，**在 PR merge 前停止**，向协调者汇报 PR URL、candidate HEAD、已完成门禁、检查/审核汇总与合并就绪状态。
- **回退说明**：本批仅涉及仓库内文档与受管副本同步，无数据库迁移、无线上配置变更、无不可逆远端发布副作用；若本地提交前需回退，直接撤销对应工作区改动即可；已创建 PR 若需修订，沿原 Publication/rework 路径在同 PR 上追加后继提交并重审。

## 5. Delivery Policy（唯一）

- **策略**：`full`
- **整体范围覆盖**：本批 D1 全量覆盖 Task 已接受范围 `REQ-01..REQ-05` 与 `AC-01..AC-04`，无拆分延期切片。
- **完成条件**：三份 canonical 文件、RDT SSOT 增量、dogfood 与 4 默认平台投影全部完成并通过定向验证（VAL-01..VAL-04），完成本地提交、独立完整 `guru-review-branch`（含 committed Architecture 评估）通过、Architecture `publication` 资格通过与 `Refs #976` PR 发布（停于 merge 前等待协调者处置）。
- **与 Task Completion 关系**：D1 为全量切片，但 PR 发布或后续合并本身不自动等于 Task Completion；最终整体完成仍须在 PR 合并后由 `guru-review-task-completion` 独立判断。

## 6. Docs SSOT Plan（唯一）

- **策略**：`delta_first`
- **实际差额与目标文件**：
  1. `behavior-validation-method.md`（`docs/requirements/current/`、`docs/design/current/`、`docs/test/current/`）：补充 `#976` 验收失败三类归口与因果驱动防空跑增量，关联 `R735`/`R747`/`R826`/`R945`。
  2. `task-delivery-lifecycle.md`（`docs/requirements/current/`、`docs/design/current/`、`docs/test/current/`）：补充 `#976` 运行态原始证据分离与单一职责独立上下文子代理协作增量，关联 `R779`。
  3. 隔离贡献目录：`docs/requirements-design-test-contributions/976-acceptance-evidence-subagent/`（`manifest.yaml`、`requirements.md`、`design.md`、`test.md`、`traceability.md`）。
- **Architecture Baseline**：独立 `candidate_assessment` 已判定 `no_architecture_impact`（`no_change`），不更新 `docs/architecture/`，不创建空 contribution 或 ADR。
- **写入方、直接 consumer 与晋升时点**：由原 RDT owner（`guru-maintain-requirements-design-test-ssot`）在 STEP-04 定向验证通过后、STEP-06 本地 `TaskCommit` 前完成 `task_impact_sync(stage=phase2)` 与 `promotion(stage=final_integration)` 写入并全部回读（状态 `integrated_pending_review`），随后纳入同一次本地提交，由独立 `guru-review-branch` 审核最终 committed after 内容。直接 consumer 为后续实施、审核与维护者读取的 RDT current SSOT。
