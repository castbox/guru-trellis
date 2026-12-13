# Delivery D1：双宿主 DAG 编排适配与启动阻塞解除 — 设计

## 1. 设计目标、需求承接与内容基线

- **承接范围**：全量承接本批 `prd.md` 全部需求（R1–R5）、场景（SC-D1-1 至 SC-D1-5）与验收标准（AC-1 至 AC-3）。
- **Development Baseline B**：`main@cccf7453c8609eeb8085560aa85e92383c24f60b`（由 Phase 0 `guru-sync-base` 固定 `git_object` 读取确定）；PR 目标分支为 `castbox/guru-trellis:main`。
- **Architecture Authority 与候选结论**：适用 `docs/architecture/README.md`（`guru-trellis-architecture`）、`docs/architecture/00-foundation/design-constitution.md`、`docs/architecture/06-governance/change-contract.md`。候选评估为 `no_architecture_impact`（`promotion_state=no_change`）：本变更仅在既有 instruction-only Skill 与共享编排 spec 内扩展双宿主适配器与解除误阻塞，不改变系统域边界、运行时架构、Schema 1.9 结构、7 个 typed exits 或公共投影机制。

## 2. 当前系统、边界与目标差额

- **起点状态**：D1 无前序 Delivery。当前 canonical 文件为 Codex-only：
  - `trellis/presets/guru-team/spec/workflow/issue-orchestration.md`
  - `trellis/skills/guru-team/packages/guru-orchestrate-issue-dag/SKILL.md`
  - `trellis/skills/guru-team/packages/guru-orchestrate-issue-dag/references/dag-contract.md`
  - `trellis/skills/guru-team/packages/guru-orchestrate-issue-dag/interface.json`
- **目标差额**：
  1. 将 `castbox/ai-chat-roleplay-backend` 提交 `de239e4b9`、`fb91f7e25` 验证的双宿主改造规范回写至上述 4 个 canonical 文件。
  2. 核对并更新包内静态用例 `trellis/skills/guru-team/packages/guru-orchestrate-issue-dag/tests/forward-cases.md`（例如 E3 中关于未授权远端动作与本地启动放行的表述）以及补充双宿主契约验证测试（验证 canonical 关键双宿主条款与 Interface 1.9 合规）。
  3. 通过受管安装/同步路径同步本仓 dogfood 副本（`.trellis/spec/workflow/issue-orchestration.md`、`.trellis/guru-team/skills/packages/guru-orchestrate-issue-dag/`）与 `.agents/skills/guru-orchestrate-issue-dag/` 发现投影。
  4. 按 Docs SSOT Plan 同步 `docs/requirements/current/issue-orchestration.md`、`docs/design/current/issue-orchestration.md`、`docs/test/current/issue-orchestration.md` 的双宿主与启动放行差额。
- **不改边界**：不修改 `skill-interface-1.9.schema.json`、`registry.json` 的 `supported_platforms: ["codex"]`、`validate.py` 的 `validate_instruction_package` 约束、`guru-orchestrate-issue-sequence` 串行合同或任何非编排 Skill。

## 3. 来源设计处置（唯一）

| 来源 locator / 条款 | 原承诺 | 处置 | 具体正文落点 | 理由 | 影响 | 上游处置 |
| --- | --- | --- | --- | --- | --- | --- |
| `ai-chat-roleplay-backend@de239e4b9,fb91f7e25` — `issue-orchestration.md` 双宿主适配器 | Codex 保留 `target.type=project`/`worktree`/`wait_threads`；Antigravity 使用 `ConversationService/CreateConversation` 独立顶层会话 + 专属 `git worktree` + 禁止 `invoke_subagent` 替代 + 沙箱拦截 localhost 移出沙箱重试 | `retain` | `trellis/presets/guru-team/spec/workflow/issue-orchestration.md`（`Native Children And Async Ownership` / `Antigravity Host Adapter`、`Read-Only Preflight And AI Gate`、`Environment Readiness`） | 直接满足 Issue #965 行为要求 1，复用已实测方案 | 零破坏性变更，Codex 与 Antigravity 职责解耦 | 无需上游变更 |
| `ai-chat-roleplay-backend@de239e4b9,fb91f7e25` — 模型与宿主模式参数 | Codex 保持结构化 `child_model`/`child_thinking`；Antigravity 通过 `CreateConversation.model` 直传精确模型 ID 或档位别名；`turbo` 等宿主模式词不阻塞创建 | `retain` | `trellis/presets/guru-team/spec/workflow/issue-orchestration.md`、`trellis/skills/guru-team/packages/guru-orchestrate-issue-dag/references/dag-contract.md` | 直接满足 Issue #965 行为要求 2 | 消除 Antigravity 启动期参数误阻塞 | 无需上游变更 |
| `ai-chat-roleplay-backend@de239e4b9,fb91f7e25` — Antigravity 观测、续跑与安全收尾 | `GetConversation` + `transcript.jsonl`/`transcript_full.jsonl` + 60–120s `schedule` 单次唤醒并结束 turn；本地完整执行段直发；无 `SendMessage` 时输出可点击链接且禁止探测/重创建；收尾校验空闲、取消定时器、禁删会话/工作区 | `retain` | `trellis/presets/guru-team/spec/workflow/issue-orchestration.md`、`SKILL.md`、`references/dag-contract.md` | 直接满足 Issue #965 行为要求 3，遵循不探测未文档化接口边界 | 与现有 `Confirmation While Independent Work Remains` 无缝衔接 | 无需上游变更 |
| `ai-chat-roleplay-backend@de239e4b9,fb91f7e25` — Preflight 部分挂起与本地启动放行 | `continue_independent` 下外部硬前置仅挂起受影响节点及下游；live/auto 直接放行本地启动动作，未授权远端/外部副作用在动作边界挂起并行确认 | `retain` | `trellis/presets/guru-team/spec/workflow/issue-orchestration.md`、`references/dag-contract.md`、`tests/forward-cases.md`（E3 同步对齐） | 直接满足 Issue #965 行为要求 4 | 避免单节点外部前置或后续远端确认阻断独立就绪节点 | 无需上游变更 |
| `ai-chat-roleplay-backend@fb91f7e25` — `interface.json` 保持 `schema_version=1.9` 与 `platform_destinations=["codex"]` | 仅更新 `description` 与 `entry_preconditions[0]`，保留 7 个 exits 与 `codex` 投影（`.agents/skills/` 被 Codex 与 Antigravity 共同发现） | `retain` | `trellis/skills/guru-team/packages/guru-orchestrate-issue-dag/interface.json`、`SKILL.md` frontmatter | 满足 `validate_instruction_package` 与 Issue #965 非目标约束 | 无需修改 schema 1.9 或 `validate.py` | 无需上游变更 |

## 4. 模块、职责与设计取舍

- **共享编排 SSOT（`trellis/presets/guru-team/spec/workflow/issue-orchestration.md`）**：拥有双宿主适配器（Codex Host Adapter / Antigravity Host Adapter）、模型与宿主模式解析、Preflight/环境就绪表、观测循环与安全收尾规则。不在此复制 DAG 特有调度细节，确保 `guru-orchestrate-issue-sequence` 兼容复用。
- **DAG Skill 包（`trellis/skills/guru-team/packages/guru-orchestrate-issue-dag/`）**：
  - `SKILL.md`：声明双宿主入口职责与观测循环概要，frontmatter `name`/`description` 与 `interface.json` 字节一致。
  - `references/dag-contract.md`：拥有 DAG 特有的 Preflight 外部硬前置部分挂起策略、`DAG Observation` 双宿主实现、多仓绑定字段（Codex `threadId`/`hostId`/cursor 与 Antigravity `conversation.id`/`projectId`/tags）以及输入参数说明。
  - `interface.json`：更新 `description` 与 `entry_preconditions[0]` 的双宿主证据与绑定声明，其余契约保持稳定。
- **取舍说明**：保持 `platform_destinations: ["codex"]` 而非扩展 `registry.json` 与 `validate.py`，原因有三：（1）Antigravity 原生发现 `.agents/skills/`；（2）Issue #965 明确指定同步 `.agents/skills/guru-orchestrate-issue-dag/` 投影且不破坏 `skill-interface-1.9`；（3）以最小充分改动实现双宿主可用且零回归。

## 5. 接口与数据

- **对外接口**：`guru-orchestrate-issue-dag` 仍为 `execution_kind=instruction_only`、`schema_version=1.9`，保留全部 7 个 `external_exits`（`dry_run_ready`、`dry_run_blocked`、`auto_started`、`progressing`、`completed`、`blocked`、`partially_completed`）及其 consumer，无新增或删除字段。
- **Antigravity 本地 API 合同**：仅引用已文档化的 `ConversationService/CreateConversation`、`ListConversations`、`GetConversation`、`UpdateConversation`、`DeleteConversation`（仅禁止顺带调用），不引入任何未文档化 RPC 或持久化状态文件。

## 6. 状态、顺序、正常与失败流程

1. **Preflight 阶段**：校验同源 provider/工具、目标仓绑定（Codex 项目或 Antigravity checkout+`projectId`）、基线与 Issue。若 `continue_independent` 且部分节点存在未完成外部硬前置，仅挂起受影响节点及其下游完成依赖并汇报，对其余独立就绪节点放行；仅当无任何就绪节点可推进、`stop_dispatch` 或显式 `dry-run` 时返回 `dry_run_blocked`。
2. **启动阶段**：live/auto 编排直接放行本地启动动作；Codex 使用项目 worktree chat，Antigravity 调用 `ConversationService/CreateConversation`（若沙箱拦截 localhost 仅将该调用移出沙箱重试），并在本地委托已覆盖时直接下发完整本地执行段。
3. **观测与续跑阶段**：Codex 使用 `wait_threads` 游标等待；Antigravity 使用 `GetConversation` + `transcript.jsonl`/`transcript_full.jsonl` + `schedule`（60–120s）单次定时唤醒并结束当前 turn；需追加指令且不支持 `send_message` 时，按 `Confirmation While Independent Work Remains` 输出可点击 `[<title>](conversation://<conversationId>)` 链接与精确指令，不重复建会话或探测未文档化接口。
4. **安全收尾阶段**：验证全部子会话 `RUN_STATE_IDLE`、通过 `manage_task` 取消残留定时器，禁止顺带 `DeleteConversation` 或清理工作区。

## 7. 恢复、兼容、迁移与集成

- **兼容性**：Codex 现有所有契约（`target.type=project`、`environment.type=worktree`、`wait_threads`、`child_model`/`child_thinking`）与 `guru-orchestrate-issue-sequence` 串行合同完整保留。
- **Dogfood 同步**：通过仓库既有受管安装/同步路径更新 `.trellis/spec/workflow/issue-orchestration.md`、`.trellis/guru-team/skills/packages/guru-orchestrate-issue-dag/` 与 `.agents/skills/guru-orchestrate-issue-dag/`，不手工偏离受管清单，并运行 `check-dogfood-overlay-drift.sh` 校验。
- **迁移说明**：无数据迁移或破坏性 API 迁移，因此不需要新增 `MIGRATION-*.md`。

## 8. 验证设计

遵循 `.trellis/spec/workflow/quality-guidelines.md#test-and-validation-value`，采用最小充分且独立的验证集合：
- **V1（Schema 与包静态校验）**：运行 `bash .trellis/guru-team/runtime/resolve-python.sh . .trellis/guru-team/runtime -m unittest trellis/skills/guru-team/tests/test_instruction_only_packages.py`，验证 `guru-orchestrate-issue-dag` 与 `guru-orchestrate-issue-sequence` 的 Interface 1.9、frontmatter 字节一致性、metadata 及投影规则全部通过。
- **V2（双宿主合同内容与字节一致校验）**：在 `test_instruction_only_packages.py`（或定向单元测试）补充对双宿主关键合同边界的稳定断言，并核对 canonical、dogfood 与 `.agents/skills/guru-orchestrate-issue-dag/` 字节一致。
- **V3（Dogfood 漂移与受管投影检查）**：运行 `bash trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh`，确认 0 漂移。
- **V4（Preset 与平台投影回归测试）**：运行 `test_apply_guru_team_trellis_preset.py`、`test_dogfood_platform_selection.py`、`test_codex_shared_skill_migration.py`，确认安装/重应用/投影无回归。
- **未验证边界**：不执行完整多平台 Throwaway installer 矩阵（归属发版/升级门禁 Issue）；不执行真实跨仓 Antigravity Live 编排回放（已有 `ai-chat-roleplay-backend` 实测基线支撑，本仓仅做确定性合同与安装投影验证）。

## 9. Canonical 引用、本轮差额与实际未决项

- **Docs SSOT 差额**：`docs/requirements/current/issue-orchestration.md`、`docs/design/current/issue-orchestration.md`、`docs/test/current/issue-orchestration.md` 需补充双宿主（Codex / Antigravity）与启动阻塞解除的当前说明（在提交前由原 RDT owner 整合）。
- **Architecture Baseline**：`no_architecture_impact`，无需新建 contribution 或 ADR。
- **实际未决项**：无。
