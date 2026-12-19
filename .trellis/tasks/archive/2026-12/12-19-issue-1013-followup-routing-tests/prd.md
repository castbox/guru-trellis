# 修复 #1010 合入复审问题（#1013）整体需求

## 1. 来源与术语

| 来源标识 | Locator | 章节 / 条款 | 角色 | 本 Task 用途 |
| --- | --- | --- | --- | --- |
| `SRC-01` | `https://github.com/castbox/guru-trellis/issues/1013` | 全文（背景、问题与范围、非目标、验收与验证方式）及评论 `IC_kwDOTMYmk88AAAAB1Pt9cA` | 要求（Direct Source，`exact_source`） | 整体需求、4 项修正边界（AC-01–AC-04）与验证目标（V-01–V-05）唯一权威 |
| `SRC-02` | `trellis/workflows/guru-team/references/routing.md` | `guru-issue-intake-base-router`（L1207–1224） | 约定设计约束 | 固定 `guru-create-issue:created` 经 `Sync` 直进 `existing_issue_intake` 的既有公开路由合同 |
| `SRC-03` | `trellis/skills/guru-team/packages/guru-create-issue/interface.json` & `SKILL.md` | `external_exits.created`（L181–188）、`issue_creation_direct`（L55–61） | 约定设计约束 | 固定 `created -> guru-sync-base` 消费者与仅建单覆盖不足升级完整 Intake 的既有语义 |
| `SRC-04` | `.cursor/hooks/session-start.py` | 输出 JSON 构造（L1065–1071） | 仓库事实（证据） | 证明 Cursor 实际消费顶层 `additional_context` 字段 |
| `SRC-05` | `docs/requirements/current/local-fix-intake.md` | `R819-04 / BEH819-BOUNDARY`（L57–63） | 现行 RDT SSOT | 定位 L61 残留的旧“无Issue讨论仍经原标准调查/Clarify”口径 |
| `SRC-06` | `trellis/workflows/guru-team/workflow.md` | `Guru Team Gate`、`0.5`、`No-Task entry`、`Independent External Operations And Non-Code Ops` | 仓库事实（目标文件） | 定位两处路由冲突、`No-Task entry` 归属与路径 ③ 四步安全边界正文 |
| `SRC-07` | `https://github.com/castbox/guru-trellis/issues/1010` & PR `#1011` / `#1012` | 历史交付 | 历史事实 | 说明本次跟进背景（`Refs #1010`），不改写历史归档 |

**术语**：
- **路径 ①–⑤（Lane 1–Lane 5）**：`#1010` 在 `workflow.md` 中定义的五条互斥无 Task 入口分流。
- **既有流程出口**：已由上游 Skill 正式产出、拥有唯一声明消费者的公开出口（例如 `guru-create-issue:created`，消费者为 `guru-sync-base`）。
- **RDT SSOT**：仓库持久的需求/设计/测试权威目录（`docs/requirements/current/` 等）。

## 2. 背景与问题

`#1010` 经 PR `#1011` 合入 `main`（`292b8fce`）后，独立复审检出 4 项需要修正的具体缺陷（2 项 P2、2 项 P3）：
1. **P2-01（建单与模式选择器两处路由冲突）**：
   - *建单并开工*：`workflow.md`（L171–185）与 `workflow-contract.md`（L530–539）要求建单回读后进入路径 ⑤，且所有未绑定活跃 Task 的路径 ⑤ 请求均调用 `guru-select-workflow-mode`，可能导致低风险改动被自动分流为 `task_free`，跳过 `guru-create-issue/interface.json`（L182–188）与 `routing.md`（L1211–1219）规定的 `created -> Sync -> existing_issue_intake` 开工复核。
   - *仅建单但需完整调查*：路径 ④ 禁止调用 `guru-select-workflow-mode`，`guru-create-issue/SKILL.md`（L55–61）要求局部无法定界时进入完整 Intake，而 `workflow.md`（L265–271、L335–341）又规定初始完整 Intake 须先调用模式选择器，Agent 无法同时满足三条规则。
2. **P2-02（真实 Hook 测试覆盖不足且 Cursor 读取字段不精确）**：`test_no_task_breadcrumb.py`（L37–40）对 Cursor 读取了 `hookSpecificOutput.additionalContext` 而非顶层 `additional_context`；且 `SessionStart` 测试（L110–126）仅校验路径 ① 与 ⑤，误删路径 ②/③/④ 时测试仍可能通过。
3. **P3-01（现行需求 SSOT 与路径 ① 冲突）**：`docs/requirements/current/local-fix-intake.md`（L61）仍要求“无Issue讨论仍经原标准调查/Clarify”，与路径 ① 直接只读执行冲突。
4. **P3-02（手动 Git 与外部运维契约测试存在无效断言）**：`test_manual_git_fallback_contract.py`（L122）仍在简短 `[workflow-state:no_task]` 中检查已迁至 `No-Task entry`（`workflow.md` L1265）的 `missing context is not proof of no task`；且新增的路径 ③ 测试仅检查标题出现，未验证四步边界的先后顺序及写前确认正文。

## 3. 目标与非目标

**整体目标**：
- 完整消除 P2-01、P2-02、P3-01、P3-02 四项复审缺陷，同步受管 dogfood 副本及四平台投影（0 漂移、0 sidecar），并保持全套定向验证通过。

**明确非目标**：
- 不新增任何 `guru-*` Skill、typed exit、JSON Schema/DTO、脚本或独立文本扫描器；
- 不修改任何上游 Trellis hook（`.agents/.claude/.codex/.cursor/hooks/*.py`）；
- 不修改无关的既有基线历史断言（如 `test_current_delivery_public_inventory_is_complete` 的旧数量统计或 `#792` 历史用例）。

## 4. 真实调用方、场景与流程

- **SC-01（建单并开工）**：调用方（AI Agent）在无活跃 Task 时收到“建一个 Issue，然后开工修正低风险改动”请求 → 先进入路径 ④ 调用 `guru-create-issue`（`issue_creation_direct`）完成建单与评论回读 → 产出 `created` 后直接沿其声明消费者进入 `guru-sync-base -> guru-issue-intake-base-router -> guru-review-change-request:existing_issue_intake` → 不二次调用 `guru-select-workflow-mode`，不误分流至 `task_free`。
- **SC-02（仅建单但需完整调查）**：调用方在路径 ④ 中发现局部调查无法界定覆盖范围 → 由 `guru-create-issue` 直接升级至原有 `Sync -> Discovery -> Clarify -> proposed_draft Readiness -> guru-create-issue` 链路 → 不调用 `guru-select-workflow-mode`，建单完成后在 `created` 结束。
- **SC-03（全新路径 ⑤ 仓库变更）**：调用方收到未绑定活跃 Task、无既有流程出口（非 `created` 后续）且无有效既有模式选择结果的仓库变更交付请求 → 调用 `guru-select-workflow-mode` 选择 `standard_intake` 或 `task_free`。
- **SC-04（四平台真实 Hook 注入回归）**：测试运行器执行 `.claude`/`.codex`/`.cursor`/`.agents` 真实 `session-start.py` 与 `inject-workflow-state.py` → Cursor 断言顶层 `additional_context`，其余平台断言各自消费字段 → 验证全部 5 条路径（Lane 1–Lane 5）职责与全新路径 ⑤ 模式选择边界均正确注入。
- **SC-05（查阅现行需求 SSOT）**：维护者或 Agent 读取 `docs/requirements/current/local-fix-intake.md` → 仅对已明确进入完整 Intake 的无 Issue 需求讨论/草稿要求走标准调查/Clarify，未决定变更的探索/排障/方案对比/普通问答直接走路径 ①，同时保留合法 `standalone_request` / `no_issue` 正式交付。
- **SC-06（手动 Git 与外部运维契约回归）**：测试运行器执行 `test_manual_git_fallback_contract.py` → 分别验证 `[workflow-state:no_task]` 的简短导航、`No-Task entry` 的 `missing context is not proof of no task`，以及路径 ③ 四步安全边界的严格先后顺序与写前确认正文。

## 5. 行为要求

- **R1013-01（对应 AC-01 / SC-01, SC-02, SC-03）**：
  - 在 `trellis/workflows/guru-team/workflow.md`、`trellis/presets/guru-team/spec/workflow/workflow-contract.md`、`trellis/skills/guru-team/packages/guru-select-workflow-mode/SKILL.md` 及 `references/contract.md` 中，将 `guru-select-workflow-mode` 的触发条件精确收窄为：仅当路径 ⑤ 属于**全新的仓库变更请求**，且尚无活跃 Task、尚无既有流程出口（如 `guru-create-issue:created`）且无有效既有模式选择结果时，才调用 `guru-select-workflow-mode`。
  - 明确建单并开工在 `guru-create-issue:created` 回读后直接沿既有公开路由进入 `guru-sync-base -> guru-issue-intake-base-router -> guru-review-change-request:existing_issue_intake`。
  - 明确仅建单因局部无法定界而升级完整调查时，由 `guru-create-issue` 直接进入原有 `Sync -> Discovery -> Clarify -> proposed_draft Readiness -> guru-create-issue` 链，不调用 `guru-select-workflow-mode`。
  - 通过 `guru-upgrade-tools` 同步 dogfood 副本及四平台投影（0 漂移、0 sidecar）。
- **R1013-02（对应 AC-02 / SC-04）**：
  - 在 `trellis/skills/guru-team/tests/test_no_task_breadcrumb.py` 中按平台读取实际消费字段（Cursor 读顶层 `additional_context`，Antigravity 读 `injectSteps[0].systemMessage.systemMessage`，Claude/Codex 读 `hookSpecificOutput.additionalContext`）。
  - 在 `SessionStart` 测试中明确校验 Lane 1、Lane 2、Lane 3、Lane 4、Lane 5 各自的职责以及仅全新 Lane 5 调用 `guru-select-workflow-mode` 的条件。
- **R1013-03（对应 AC-03 / SC-05）**：
  - 经 RDT SSOT 流程更新 `docs/requirements/current/local-fix-intake.md` L61：将旧口径收窄为“已明确进入完整 Intake 的无 Issue 需求讨论与草稿编写仍经原标准调查/Clarify；只讨论或草稿在对应结果结束；未决定变更的探索、排障、全仓盘点、方案对比与普通问答直接走 Gate 路径 ① 只读执行”，完整保留 `standalone_request` / `no_issue` 正式交付与 `created -> Sync -> 先行复核`。
- **R1013-04（对应 AC-04 / SC-06）**：
  - 在 `trellis/skills/guru-team/tests/test_manual_git_fallback_contract.py` 中，将 `test_direct_consumers_reference_one_global_owner` 改为在 `[workflow-state:no_task]` 检查简短导航并在 `No-Task entry` 检查 `missing context is not proof of no task`（不触动无关历史数量断言或既有非本次范围断言）。
  - 强化 `test_independent_external_ops_boundary_enforces_rules_and_delegates_git`，校验四步边界（只读检查 → 精确预览 → 写前当前对话确认正文与不持久化授权 → 仅执行已确认操作与实时回读）的严格先后顺序与正文要求，以及脱敏、不隐式串行、不宣称生命周期 gate pass 和 `#manual-gitgithub-operations` 委派。

## 6. 约束与依赖

- **接口与兼容约束**：不修改任何 `interface.json`、schema、typed exit 或公共脚本参数；保持 `guru-create-issue:created -> guru-sync-base` 公开合同不变。
- **受管同步约束**：修改 canonical `workflow.md`、`workflow-contract.md` 及 `guru-select-workflow-mode` 后，必须通过 `guru-upgrade-tools`（本仓受管升级入口）同步 dogfood 与四平台投影，禁止手工复制覆盖。
- **RDT SSOT 约束**：修改 `docs/requirements/current/local-fix-intake.md` 必须经 `guru-maintain-requirements-design-test-ssot` 完成本轮差额核对与同步。
- **上游边界约束**：不修改 `.agents/.claude/.codex/.cursor/hooks/*.py`。

## 7. 可观察验收与验证方式

| AC / 验证 ID | 对应要求 | 验证入口与输入 | 预期可观察结果 | 证据边界 |
| --- | --- | --- | --- | --- |
| `AC-01` / `V-02` | `R1013-01` | `guru-select-workflow-mode` `test_runtime.py` + `test_contract.py`（新增/强化建单并开工与仅建单升级完整调查边界断言） | 全部通过，反证极性成立 | 静态合同与包运行时验证；不替代真实多模型线上会话 |
| `AC-02` / `V-01` | `R1013-02` | `trellis/skills/guru-team/tests/test_no_task_breadcrumb.py` | 4/4 通过，Cursor 读顶层 `additional_context`，四平台 `SessionStart` 校验全部 5 路径 | 真实本地 Hook 注入观察 |
| `AC-03` / `V-04` | `R1013-03` | `guru-maintain-requirements-design-test-ssot` + 人工/独立复审对照 `docs/requirements/current/local-fix-intake.md` L61 与 `workflow.md` | RDT SSOT 与工作流口径零冲突，`no_issue` 正式交付保留 | 权威文档一致性验证 |
| `AC-04` / `V-03` | `R1013-04` | `test_manual_git_fallback_contract.py`（核心 3 项 + 入口导航校验 + 路径 ③ 顺序与写前确认校验） | 对应测试全部通过，顺序颠倒或缺失确认正文可稳定失败 | 静态合同回归 |
| `V-05` | `R1013-01`–`R1013-04` | `guru-upgrade-tools`、`check-dogfood-overlay-drift.sh`、`check-skill-packages.sh`（`source` + `installed`）、`test_active_task_continuation_integration.py`、`test_clear_technical_writing.py`、`git diff --check` | 0 漂移、0 sidecar，全套通过 | `local_candidate` 下 `formal_fork_source_lock` 与完整多平台 Release 矩阵未在本单验证 |

## 8. 实际未决项

无阻塞性未决问题。本次全部 4 项要求、受影响文件、RDT SSOT 范围与验收口径均已明确，可进入整项范围接受与单切片全量规划。
