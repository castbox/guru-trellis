# D1 补齐验收失败归口、运行态证据分离与单一职责子代理协作规范 设计

## 1. 设计目标、需求承接与内容基线

- **需求承接**：本设计全量承接本批 [D1 PRD](prd.md) 的 `REQ-01..REQ-05`、`SC-D1-01..SC-D1-04` 与 `AC-01..AC-04`，对应整体 Task PRD 的 `REQ-01..REQ-05`（Issue `#976`）。
- **Development Baseline 与固定范围**：
  - `development baseline B` = `cec9945db1194a4453a6c8d672c972aced066658`（来源：`origin/main`，由 `guru-sync-base operation=read` 固定，经 `guru-create-task` 记录）。
  - Planning 观测点 `H0 = cec9945db1194a4453a6c8d672c972aced066658`（与最终提交的候选 `H` 和 PR 目标分支 `main` 区分）。
  - 本地提交后由原实现协调者通过 `construct-delivery-candidate.sh` 绑定固定 `B..H` 业务内容集合，提交独立完整 `guru-review-branch` 审核。
- **Architecture 阶段适用基线与候选评估结论**：
  - Architecture Baseline：`docs/architecture/README.md`（`guru-trellis-architecture`，`active`）
  - Design Constitution：`docs/architecture/00-foundation/design-constitution.md`（`guru-trellis-design-constitution-v1`，`current`）
  - Change Contract：`docs/architecture/06-governance/change-contract.md`（`guru-trellis-architecture-change-contract-v1`，`guru-trellis-architecture-change-concerns-v1`）
  - 独立 Architecture `candidate_assessment` 结论：`baseline_current` / `no_architecture_impact`（`freshness_identity=sha256:f29facf25098bb1796653e20fd86902045471d848cc5a277c66363e08444cbc2`）。不创建 Architecture contribution 或 ADR，不触动共享 Architecture Baseline。

## 2. 当前系统、边界与目标差额

- **前序交付**：无（D1 为首个且唯一全量 Delivery）。
- **现状与目标差额**：
  1. `trellis/presets/guru-team/spec/workflow/quality-guidelines.md`（`### Failure attribution and infrastructure limits`）：目前仅区分行为失败与编译/依赖/fixture/未触达失败，并在基础设施反复失败时重评复现方式。**差额**：缺少三类验收失败职责归口（必需验收失败 / 可独立延期项 / 环境或前置条件缺失）以及“构建、输入与环境未变且无新诊断假设或观察目标时不重复空跑、先日志归因、不因单次环境/超时草率向产品代码注入诊断改动”的因果纪律。
  2. `trellis/presets/guru-team/spec/workflow/workflow-contract.md`（`### Phase 2 — Implementation and check`）：目前仅说明配置好的 implement/check agent 的终态结果为临时工程证据、不创建 implementation handoff artifact，以及 `#779` 的委托后自主执行、介入条件与冲突写入暂停交接。**差额**：
     - 缺少运行态原始证据（长命令输出、原始日志、截图、临时采集结果）统一写入 gitignored `.trellis/.runtime/guru-team/<task-id>/evidence/` 与 `prd.md`/`design.md`/`implement.md` 规划正文分离的明确合同；
     - 缺少面向所有支持平台（Antigravity `invoke_subagent`/`send_message`、Claude Code、Codex 与 `trellis channel`）的单一职责解耦、显式独立上下文派工（含不隐式继承主会话历史、按复杂度选模型且角色定义不硬编码模型）、顺序独占写/独占外部资源与事件驱动等待约定。
  3. `trellis/workflows/guru-team/workflow.md`（`#### 2.1 Implementation`）：目前第 547 行已加载 `workflow-contract.md#phase-2--implementation-and-check`，第 598–630 行定义派工上下文与计划外发现交回规则。**差额**：缺少简洁的单一职责与独立上下文子代理派工边界提示（需与 `workflow-contract.md` 单写边界一致，不复制长段条款）。
  4. **Dogfood 与 4 平台投影**：当前 `.trellis/workflow.md`、`.trellis/spec/workflow/quality-guidelines.md`、`.trellis/spec/workflow/workflow-contract.md` 及 4 个默认平台（`antigravity`/`claude`/`codex`/`cursor`）受管投影与 canonical 一致；canonical 修改后需经适用安装/工具更新路径同步并验证零漂移、零 sidecar。
  5. **RDT SSOT 单元**：`docs/requirements/current/behavior-validation-method.md`、`docs/design/current/behavior-validation-method.md`、`docs/test/current/behavior-validation-method.md`（对应 `#735/#747/#826/#945`）与 `docs/requirements/current/task-delivery-lifecycle.md`、`docs/design/current/task-delivery-lifecycle.md`、`docs/test/current/task-delivery-lifecycle.md`（对应 `#779`）需通过原 RDT owner 按 `delta_first` 整合 `#976` 增量及隔离贡献目录 `docs/requirements-design-test-contributions/976-acceptance-evidence-subagent/`。
- **不改边界**：不修改上游 `castbox/Trellis` 拥有路径（`trellis-start`/`trellis-continue`/`trellis-finish-work`、official hooks/agents）；不新增或修改任何 `guru-*` Skill `interface.json`、schema、public DTO、确定性 Python runtime 或 `guru-skill-invoke`/`guru-skill-exit` marker；不改动 `.gitignore`（已包含 `.trellis/.runtime/`）；不触动 `docs/architecture/`。

## 3. 来源设计处置（唯一）

| 来源 Locator / 条款 | 原承诺 | 处置 | 具体正文落点 | 理由 | 影响 | 上游处置 |
| --- | --- | --- | --- | --- | --- | --- |
| `Issue #976` 行为要求 1（验收失败职责归口与因果驱动验证） | 明确必需验收失败、可独立延期项、环境/前置缺失三类归口，以及构建/输入/环境未变且无新诊断假设时不空跑、先日志归因、不草率改产品代码 | `retain` | `trellis/presets/guru-team/spec/workflow/quality-guidelines.md` `### Failure attribution and infrastructure limits` | 直接落在既有失败归因小节，与 `#735`/`#826`/`#945` 衔接无重复 | 零新章节膨胀，无预算/阶梯/锁/特定栈兜底 | 无变更，完全保留 |
| `Issue #976` 行为要求 2（运行态原始证据与规划正文分离） | 长输出/原始日志/截图/临时采集写 gitignored `.trellis/.runtime/guru-team/<task-id>/evidence/`；`prd.md`/`design.md`/`implement.md` 只放规范性内容/结论/索引且索引不冒充长期证据；原 gate 最小结果归原 owner | `retain` | `trellis/presets/guru-team/spec/workflow/workflow-contract.md` `### Phase 2 — Implementation and check`（证据存放与规划正文边界段） | `.trellis/.runtime/` 已由 `.gitignore`、`reviewed_content.py`、`apply_guru_team_trellis_preset.py` 排除；补充安全路径段、脱敏（GTW-008/AGENTS §11）与不扩大只读 reviewer 写集说明 | 避免污染 tracked 规划文档或 reviewed-content 摘要，不新增持久账本/DTO | 无变更，完全保留 |
| `Issue #976` 行为要求 3（单一职责与独立上下文子代理协作） | 实现/只读调查/独立审核分离、实现者不审自身候选、计划内自主/计划外交回；显式交付物/输入/范围/检查/退出条件、独立上下文（如 Codex `fork_turns=none`、Antigravity 原生独立子会话）、按复杂度显式选模型且角色文件不硬编码；写与独占外部资源由单一执行者顺序持有且无并发抢锁、只读自然并行、优先异步通知或平台有界等待且不高频空轮询、只围绕阻塞/决策/交接通信；跨平台中性（含 Antigravity `invoke_subagent`/`send_message`、Claude Code、Codex、`trellis channel`） | `retain` | 完整条款单写于 `trellis/presets/guru-team/spec/workflow/workflow-contract.md` `### Phase 2 — Implementation and check`；`trellis/workflows/guru-team/workflow.md` `#### 2.1 Implementation` 写精简入口约束并引用该节 | 保持 `workflow-contract.md` 单一细则源、`workflow.md` 精简路由与边界声明；与 `#779` 冲突写入交接平滑衔接，明确保留独立审核首读隔离 | 避免同节口径矛盾或双处长文重复；零新 Skill/调度器/锁 | 无变更，完全保留 |
| `Issue #976` 非目标与 `AGENTS.md §2.1` | 不引入重跑次数预算、轮询阶梯、并发排他锁、特定技术栈预检兜底、新 Skill/DTO/生命周期，不改上游 Trellis | `retain` | 全部三份修改正文及 RDT 增量设计说明 | 满足诚实协作与 `minimum-necessary-complexity` | 杜绝防御性过度设计 | 无变更，完全保留 |
| `AGENTS.md §6–§7` 与 `quality-guidelines.md#validation-scope-ownership` | canonical 变更通过适用安装/维护路径同步 dogfood 与 4 默认平台投影，运行定向验证而非完整多平台 Throwaway 矩阵 | `retain` | 本设计第 8 节与 `implement.md` 第 2–3 节 | 保持抗漂移门禁与最小充分验证边界 | 保证 dogfood 与 4 平台投影字节一致、零 sidecar | 无变更，完全保留 |

## 4. 模块、职责与设计取舍

1. **规范单写职责分工**：
   - `trellis/presets/guru-team/spec/workflow/quality-guidelines.md`：独占质量与验证方法正文，本次仅在 `### Failure attribution and infrastructure limits` 内追加两段精炼英文条款（与全文件英文体例一致）：第一段定义三类验收失败的职责归口；第二段定义无新信息不重复空跑、先基于已有日志与观察定位归因、不因单次环境/超时现象草率向产品代码注入诊断改动。
   - `trellis/presets/guru-team/spec/workflow/workflow-contract.md`：独占 Phase 2 执行证据存放与子代理协作完整细则，在 `### Phase 2 — Implementation and check` 内新增两个清晰子主题段落（或紧凑小节）：
     - **运行态原始证据与规划正文分离**：规定 `.trellis/.runtime/guru-team/<task-id>/evidence/` 存放长命令输出、原始日志、截图与临时采集结果；限定 `<task-id>` 为单一安全路径段且不占用既有 runtime 子目录（`python/`、`owner-checkpoints/`、`task-commit-plans/`、`agent-recovery/`、`finish/`、`evals/` 等）；`prd.md`/`design.md`/`implement.md` 仅承载规范性需求、设计合同、必要结论与定位索引，不混入原始大日志，索引不替代长期验收证据或 gate pass；原 gate 直接 consumer 最小结果归原 owner；遵循脱敏与权限边界（`clear-technical-writing.md` GTW-008 / `AGENTS.md §11`），且不扩大只读 reviewer 的最小写集。
     - **单一职责与独立上下文子代理协作**：定义三类职责解耦（实现 / 只读调查 / 独立审核，实现者不审自身候选）、显式独立派工合同（目标交付物、输入位置、改动范围、必要检查、退出条件；独立上下文不隐式继承主会话历史，如 Codex `fork_turns=none` 与 Antigravity 原生独立子会话；按复杂度显式选平台受支持模型且角色定义文件不硬编码模型）、顺序独占写与事件驱动协作（同一 checkout/可变目标的写操作与独占外部资源由单一执行者顺序持有，不设计多写代理并发写或抢锁调度；只读调查/审核与无冲突隔离工作自然并行，若主协调者仍需对执行者活跃写目标写入则按紧邻的 `#779` 暂停/恢复交接处理；等待优先异步完成通知或平台有界等待，不高频空轮询；仅围绕真实阻塞、共同决策或结果交接通信；跨平台中性覆盖 Antigravity `invoke_subagent`/`send_message`、Claude Code、Codex 与 `trellis channel`；不弱化 Architecture/Branch Review 既有首读隔离规则）。
   - `trellis/workflows/guru-team/workflow.md`：在 `#### 2.1 Implementation` 保留简明入口要求，说明委派子代理遵循 `workflow-contract.md#phase-2--implementation-and-check` 的单一职责、独立上下文、顺序独占写/资源与事件驱动协作规则，以及运行态原始证据与规划正文分离规则；不复制长文，确保与 `workflow-contract.md` 零漂移。
2. **关键设计取舍**：
   - **取舍 A（直接在既有章节补齐 vs 新建独立 spec 文件）**：选择在既有三份文件中补充紧凑条款而非新增 spec 文件，直接符合 Issue `#976` 目标范围与 `minimum-necessary-complexity`，不引入新的加载路径或分发清单变更。
   - **取舍 B（`workflow-contract.md` 单写细则 + `workflow.md` 精简引用 vs 两处并写全文）**：选择前者，遵循 `AGENTS.md §3.1` 与独立 Architecture `candidate_assessment` 建议，避免后续维护双处漂移。
   - **取舍 C（Dogfood 同步路径）**：因为当前 worktree 存在活动 Task/session（含本 Task 及仓库历史活动 Task），依据 `AGENTS.md §7` 与 `check-dogfood-overlay-drift.sh` 说明：
     - `.trellis/workflow.md` 由 workflow marketplace 路径管理（preset `apply.sh` 不修改该路径），需将 canonical `trellis/workflows/guru-team/workflow.md` 同步到 `.trellis/workflow.md` 并确保字节一致；
     - preset 托管 spec（`.trellis/spec/workflow/quality-guidelines.md`、`.trellis/spec/workflow/workflow-contract.md`）与 4 默认平台投影优先通过适用安装/工具维护路径（`guru-upgrade-tools` `local_candidate` 或满足前置的 `apply.sh --repo .`）同步并验证无漂移与无 `.new`/`.bak` sidecar，避免手工破坏受管元数据。

## 5. 接口与数据

- **无新增或变更的公共 API、Skill Interface、schema 字段、typed exit、持久化文件格式或运行态控制文件**。
- 已有路径与边界承接：
  - 运行态原始证据目录：`.trellis/.runtime/guru-team/<task-id>/evidence/`（已由 `.gitignore` 的 `.trellis/.runtime/` 忽略，且已由 `trellis/skills/guru-team/runtime/reviewed_content.py` 的 `REVIEWED_CONTENT_METADATA_PREFIXES` 排除在 reviewed-content 摘要之外）。
  - 现有 38 active packages / 187 exits / 114 commands / 36 mandatory workflow invocations / 180 external exits 保持不变。

## 6. 状态、顺序、正常与失败流程

本批无新生命周期状态机，实施与验证按以下确定顺序执行：
1. 修订三份 canonical 文件（`quality-guidelines.md`、`workflow-contract.md`、`workflow.md`）。
2. 通过原 RDT owner（`guru-maintain-requirements-design-test-ssot`）编写隔离贡献 `docs/requirements-design-test-contributions/976-acceptance-evidence-subagent/` 并完成 `task_impact_sync` -> `promotion(stage=final_integration)` 整合写入与回读（更新 `behavior-validation-method.md` 与 `task-delivery-lifecycle.md` 三层文档）。
3. 同步 dogfood 副本（`.trellis/workflow.md` 及通过适用工具/preset 入口同步 `.trellis/spec/workflow/` 与 4 默认平台投影）。
4. 运行定向工程检查：package（source/installed）、upstream-ownership、dogfood-overlay-drift（含 4 平台投影检查）、相关 Python 单测（含 `test_clear_technical_writing.py`、`test_dogfood_platform_selection.py`、`test_upstream_ownership.py`、`test_apply_guru_team_trellis_preset.py` 定向用例或全量）及零 `.new`/`.bak` sidecar 扫描。
5. 若任一校验失败或出现未预期 `.new`/`.bak` sidecar，立即停止并定位具体原因修复后重跑受影响校验；若同步路径因既有活动 Task 拒绝 `apply.sh`，按 `AGENTS.md §7` 改走 `guru-upgrade-tools` 完整源合同而不绕过门禁。

## 7. 恢复、兼容、迁移与集成

- **向后兼容**：三份文档仅做向后兼容的规范补齐，不改变任何既有公共名称、锚点、schema 或脚本行为；已有消费方对 `#failure-attribution-and-infrastructure-limits`、`#phase-2--implementation-and-check` 和 `#21-implementation` 的引用继续有效。
- **迁移与恢复**：无数据格式或旧任务迁移，不需新增 `MIGRATION-*.md`；若 `apply.sh` 或 `guru-upgrade-tools` 产生 `.new`/`.bak` 冲突文件，逐个核对差异并通过原 owner 解决至零 sidecar。
- **前后 Delivery 集成**：本批为全量单一 Delivery，无后继切片接口耦合。

## 8. 验证设计

遵循 `.trellis/spec/workflow/quality-guidelines.md#test-and-validation-value` 与 `#validation-scope-ownership`：

| 验证 ID | 对应要求 / AC | 层级与方式 | 入口与输入 | 预期可观察结果 | 证据边界 |
| --- | --- | --- | --- | --- | --- |
| VAL-01 | REQ-01..REQ-04 / AC-01..AC-03 | AI 独立语义与写作审核 | 通读三份 canonical 文件完整 diff 及邻近上下文，对照 Issue `#976`、`#779`/`#945` 既有条款、`clear-technical-writing.md` 与 `review-sufficiency.md` | 三项约定完整准确，无重复/矛盾，无预算/阶梯/并发锁/特定栈兜底，无新增 Skill/DTO/生命周期 | 静态命令不能证明规范语义；由 Phase 3 独立 `guru-review-branch` reviewer 独立复核 |
| VAL-02 | REQ-05 / AC-04 | 确定性包与归属检查 | `.trellis/guru-team/scripts/bash/check-skill-packages.sh --json --mode source` 与 `--mode installed`；`trellis/presets/guru-team/scripts/bash/check-upstream-ownership.sh --repo . --json` | 全部退出码 0，38 active packages / 36 workflow invocations / 180 exits 与上游归属全部通过 | 证明包、workflow marker、schema 与归属有效，不替代语义审核 |
| VAL-03 | REQ-05 / AC-04 | Dogfood 与 4 平台投影漂移及 sidecar 检查 | `trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh --repo .`；递归查找 `*.new` / `*.bak`；`cmp` 核对 canonical 与 `.trellis/` 字节一致 | 退出码 0，`selected_platforms=["antigravity","claude","codex","cursor"]` 全部匹配，零 `.new`/`.bak` 残留 | 覆盖本仓 dogfood 与 4 平台投影，不覆盖完整多平台 Throwaway 升级/发布矩阵 |
| VAL-04 | REQ-05 / AC-04 | 定向 Python 单元测试 | `python3 -m unittest` 运行 `test_dogfood_platform_selection.py`、`test_upstream_ownership.py`、`test_clear_technical_writing.py`、`test_tools_only_installer.py` 及 `test_apply_guru_team_trellis_preset.py`（reapply/spec 分发相关测试） | 全部测试通过，证明 managed spec 分发、reapply 幂等与 4 平台投影逻辑正常 | 属于普通规范变更定向验证；完整多平台 Throwaway installer 矩阵明确记为未验证边界 |

- **长期回归与临时诊断区分**：上述检查均为复用现有确定性校验与单测，不新增锁定纯自然语言字面值的脆弱自证测试（遵循 `Test And Validation Value` 第 1 条）。
- **停止条件**：VAL-01..VAL-04 全部覆盖且无未决缺陷时停止验证，进入本地提交与独立完整 Branch Review。

## 9. Canonical 引用、本轮差额与实际未决项

- **Requirements / Design / Test SSOT**：
  - `docs/requirements/current/behavior-validation-method.md`、`docs/design/current/behavior-validation-method.md`、`docs/test/current/behavior-validation-method.md`：本轮新增 `#976` 验收失败三类归口与因果驱动防空跑增量。
  - `docs/requirements/current/task-delivery-lifecycle.md`、`docs/design/current/task-delivery-lifecycle.md`、`docs/test/current/task-delivery-lifecycle.md`：本轮新增 `#976` 运行态原始证据分离与单一职责独立上下文子代理协作增量。
  - 隔离贡献目录：`docs/requirements-design-test-contributions/976-acceptance-evidence-subagent/`，按 `delta_first` 在 TaskCommit 前经原 RDT owner 整合与回读。
- **Architecture Baseline**：`docs/architecture/README.md`、`docs/architecture/00-foundation/design-constitution.md`、`docs/architecture/06-governance/change-contract.md`——经独立 `candidate_assessment` 判定为 `no_architecture_impact`，无 contribution 或 ADR 候选，待独立 `final_plan` 复核。
- **实际未决项**：无。
