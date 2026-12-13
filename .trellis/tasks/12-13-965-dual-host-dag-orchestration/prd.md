# 支持 guru-orchestrate-issue-dag 及共享编排 SSOT 适配 Codex 与 Antigravity 双宿主并解除启动阻塞 — 整体需求

## 1. 来源与术语

| 标识 | 可解析 locator | 章节 / 条款 | 角色 | 本 Task 用途 |
| --- | --- | --- | --- | --- |
| S1 | `https://github.com/castbox/guru-trellis/issues/965` | 全部章节（背景与问题、目标与范围、行为要求 1-4、验收与验证、审核评论） | 要求（Direct Source） | 本 Task 的唯一权威需求与验收边界 |
| S2 | `castbox/ai-chat-roleplay-backend@de239e4b9`、`castbox/ai-chat-roleplay-backend@fb91f7e25` | `.trellis/spec/workflow/issue-orchestration.md` 与 `guru-orchestrate-issue-dag` 四个文件的实测回写基线 | 约定设计（Design Constraint） | 双宿主适配器、参数映射、观测续跑与启动解除的具体规范基线 |
| S3 | `trellis/presets/guru-team/spec/workflow/issue-orchestration.md` | 现有 Codex 编排共享 SSOT | 现状事实 | 核对回写差额与 `guru-orchestrate-issue-sequence` 兼容性 |
| S4 | `trellis/skills/guru-team/packages/guru-orchestrate-issue-dag/`（`SKILL.md`、`references/dag-contract.md`、`interface.json`） | 现有 DAG Skill 包定义 | 现状事实 | 核对 canonical 包改动与 Interface 1.9 兼容边界 |
| S5 | `trellis/skills/guru-team/runtime/validate.py`、`trellis/skills/guru-team/tests/test_instruction_only_packages.py` | `validate_instruction_package` 与静态校验 | 约束事实 | 确认 `skill-interface-1.9`、7 个 typed exits、frontmatter 与投影校验规则 |

关键术语：
- **Task**：Issue #965 的整体 accepted scope 任务身份（`965-dual-host-dag-orchestration`）。
- **Delivery**：本 Task 下的独立交付切片（本 Task 为单切片全量交付 D1）。
- **双宿主（Codex / Antigravity）**：指分别运行在 Codex 宿主与 Antigravity 宿主下的 `guru-orchestrate-issue-dag` 独立顶层会话编排适配器。
- **Canonical / Dogfood / 发现投影**：`trellis/presets/guru-team/...` 与 `trellis/skills/guru-team/...` 为 canonical 源码；`.trellis/spec/workflow/...` 与 `.trellis/guru-team/skills/packages/...` 为本仓 dogfood 副本；`.agents/skills/guru-orchestrate-issue-dag/` 为 Codex/Antigravity 共用的发现投影。

## 2. 背景与问题

当前 `trellis/presets/guru-team/spec/workflow/issue-orchestration.md` 及 `trellis/skills/guru-team/packages/guru-orchestrate-issue-dag/` 声明为 Codex-only。在 Antigravity 宿主环境下执行跨 Issue DAG 编排（参考 `castbox/ai-chat-roleplay-backend` 提交 `de239e4b9`、`fb91f7e25` 实测）时，存在四类 Skill 层面启动与运行阻塞：

1. **宿主工具限制**：合同强依赖 Codex 专属的 `target.type=project`、`projectId`、`environment.type=worktree`、`wait_threads`（游标 + `timeoutMs`）及 Codex App 项目注册/信任流程，缺少 Antigravity 宿主通过原生 `ConversationService` 启动独立顶层会话的适配器。
2. **模型与宿主模式参数阻塞**：合同禁止非 Codex 参数映射，未覆盖 Antigravity `ConversationService/CreateConversation` 的 `model` 字段（精确模型 ID 与档位别名），且对无独立每会话字段的宿主执行模式词（如 `turbo`）直接阻断创建。
3. **单节点外部硬前置导致整图阻断**：`dag-contract.md` 规定初始 Preflight 只要存在未完成的外部硬前置即返回 `dry_run_blocked`，在默认 `continue_independent` 策略下导致单节点外部前置阻断全部独立就绪节点启动。
4. **后续远端副作用待确认阻塞本地启动**：用户显式发起 live/auto 编排时，尚未授权的后续远端或外部平台副作用（如 `push`、建 PR、`合并PR`、外部配置发布）被当作整图启动前置，阻断已具备执行前提的本地工作区创建与开发流程。

## 3. 目标与非目标

**整体目标与承担范围**：
- 将 `castbox/ai-chat-roleplay-backend` 提交 `de239e4b9`、`fb91f7e25` 中已验证的双宿主改造规范回写到 `guru-trellis` canonical 源：
  - `trellis/presets/guru-team/spec/workflow/issue-orchestration.md`
  - `trellis/skills/guru-team/packages/guru-orchestrate-issue-dag/SKILL.md`
  - `trellis/skills/guru-team/packages/guru-orchestrate-issue-dag/references/dag-contract.md`
  - `trellis/skills/guru-team/packages/guru-orchestrate-issue-dag/interface.json`
- 为 Antigravity 建立基于原生 `ConversationService` 的独立顶层会话适配器，与 Codex 的独立子对话执行模型对齐。
- 解除上述四类启动期误阻塞，同时完整保留 Codex 现有合同语义及 `guru-orchestrate-issue-sequence` 兼容性。
- 同步本仓 dogfood 副本与 `.agents/skills/guru-orchestrate-issue-dag/` 发现投影，更新受影响的包测试与静态校验，并同步必要的仓库 Docs SSOT 差额。

**明确非目标（不承担）**：
- 不修改 `skill-interface-1.9.schema.json` 的破坏性结构，不改变既有 7 个 typed exits 及其 consumer。
- 不探测或依赖未文档化的 Antigravity 内部 RPC 接口。
- 不改变 `guru-orchestrate-issue-sequence` 的单仓严格串行调度合同。
- 不执行完整多平台 Throwaway installer 矩阵（归属专门升级或发版门禁 Issue）。

## 4. 真实调用方、场景与流程

- **SC-1（Antigravity 宿主启动独立顶层会话与隔离 worktree）**：调用方为在 Antigravity 中显式调用 `guru-orchestrate-issue-dag` 的编排器。前置条件为目标仓库本地 checkout 与 GitHub Issue 已核实、`$ANTIGRAVITY_LS_ADDRESS` 与 `$ANTIGRAVITY_CSRF_TOKEN` 可用。触发后编排器通过 `ConversationService/CreateConversation` 为每个就绪 Issue 创建用户侧边栏可见的独立顶层会话，携带 `projectId`、`title`、`tags`、`model`、`prompt`，要求子会话按目标仓工作流建立 Issue 专属 `git worktree` 与独立分支，不得修改共享主工作区，不以 `invoke_subagent` 替代独立会话；若终端沙箱拦截本机 localhost HTTP 调用，仅将该调用移出沙箱重试。
- **SC-2（Antigravity 模型与宿主执行模式解析）**：调用方传入精确模型 ID（如 `gemini-4-neon-medium`）、档位别名（`flash_lite`/`flash`/`pro`）或宿主执行模式词（如 `turbo`）。处理行为：通过 `CreateConversation` 的 `model` 字段直传模型；仅当 `CreateConversation` 拒绝不支持的模型 ID 时阻塞；对 `turbo` 等无独立每会话字段的宿主模式词不阻塞创建，按宿主/项目策略与当前对话授权边界运行，保留仓库强制人工门禁。
- **SC-3（Antigravity 观测、续跑与安全收尾）**：调用方监督已创建的独立顶层会话。处理行为：通过 `GetConversation` 检查 `state.runState` 与 `state.updateTime`；在转为 `RUN_STATE_IDLE` 或更新时间推进后，读取 `$ANTIGRAVITY_APP_DATA_DIR/brain/<conversationId>/.system_generated/logs/transcript.jsonl`（截断时按行读 `transcript_full.jsonl`）及实时 Git/GitHub 状态；运行中或存在外部等待时用 `schedule` 设 60–120 秒单次定时唤醒并结束当前 turn，禁止紧循环轮询或 shell `sleep`；本地委托已覆盖时初始 Prompt 直接下发完整本地执行段；若子会话停在需追加指令边界且不支持 `send_message` 跨顶层投递，按 `Confirmation While Independent Work Remains` 输出可点击 `[<title>](conversation://<conversationId>)` 链接与精确指令，不重复建会话或探测未文档化接口；收尾时通过 `GetConversation` 确认全部子会话空闲、通过 `manage_task` 取消残留定时器，禁止顺带 `DeleteConversation` 或清理子会话工作区。
- **SC-4（Preflight 部分挂起与本地启动放行）**：用户在 `continue_independent` 策略下显式发起 live/auto 编排，图中部分节点存在未完成外部硬前置或后续远端副作用尚未授权。处理行为：未完成外部硬前置仅挂起受影响节点及其下游完成依赖并清晰汇报，独立就绪节点直接启动；仅当无任何就绪节点可推进、策略为 `stop_dispatch` 或显式 `dry-run` 报告阻塞时返回 `dry_run_blocked`。本地启动动作直接放行；未授权远端/外部副作用仅在触及自身动作边界时挂起并并行请求确认。
- **SC-5（Codex 宿主与 Sequence 兼容及包校验）**：Codex 宿主调用 `guru-orchestrate-issue-dag` 或 `guru-orchestrate-issue-sequence`，以及仓库运行 `validate_instruction_package`、`test_instruction_only_packages.py`、`check-dogfood-overlay-drift.sh`。可观察结果：Codex 既有 `target.type=project`/`worktree`/`wait_threads`/`child_model`/`child_thinking` 合同与 `guru-orchestrate-issue-sequence` 合同无回归，canonical、dogfood 与 `.agents/skills/guru-orchestrate-issue-dag/` 一致且通过静态校验与包测试。

## 5. 行为要求

- **R1（双宿主独立会话创建与工作区隔离）**：关联 SC-1、SC-5、S1 行为要求 1。保留 Codex 现有 `target.type=project`、`projectId`、`environment.type=worktree`、显式基线分支与 `wait_threads` 合同；新增 Antigravity `ConversationService/CreateConversation` 独立顶层会话适配器，明确禁止用 `invoke_subagent` 替代独立 Issue 会话（除非用户显式要求），并在初始 Prompt 要求独立 `git worktree` 隔离与沙箱拦截 localhost 时的仅该调用移出沙箱重试策略。
- **R2（模型与宿主执行模式处理）**：关联 SC-2、SC-5、S1 行为要求 2。保留 Codex 结构化 `child_model`/`child_thinking` 校验与禁回退规则；Antigravity 通过 `CreateConversation` 的 `model` 字段直传精确模型 ID 或档位别名，仅拒绝不支持的模型 ID 时阻塞；对 `turbo` 等无独立每会话字段的宿主模式词不阻塞创建，保留仓库强制人工门禁。
- **R3（Antigravity 观测、续跑与安全收尾）**：关联 SC-3、S1 行为要求 3。完整定义 `GetConversation` + `transcript.jsonl`/`transcript_full.jsonl` + 实时 Git/GitHub 观测、`schedule`（60–120s）单次定时唤醒并结束当前 turn、完整本地执行段直发、无文档化 `SendMessage` 时的可点击链接降级与禁止探测/重复建会话，以及收尾空闲校验、`manage_task` 取消残留定时器与禁止顺带 `DeleteConversation`/清理工作区。
- **R4（Preflight 部分挂起与本地启动放行）**：关联 SC-4、S1 行为要求 4。在 `continue_independent` 下仅挂起受未完成外部硬前置影响的节点及下游完成依赖，独立就绪节点直接启动；live/auto 编排直接放行本地启动动作，未授权后续远端/外部副作用仅在触及自身动作边界时挂起并并行请求确认。
- **R5（Canonical、Dogfood、投影与测试一致性）**：关联 SC-5、S1 验收与验证 1-3。四个 canonical 文件、`interface.json`（符合 `skill-interface-1.9.schema.json` 且与 `SKILL.md` frontmatter 字节一致）、本仓 dogfood 副本与 `.agents/skills/guru-orchestrate-issue-dag/` 投影保持一致，且定向包测试与漂移校验通过。

## 6. 约束与依赖

- **Schema 与 Interface 约束**：`guru-orchestrate-issue-dag/interface.json` 必须保持 `schema_version: "1.9"`、既有 7 个 `external_exits` 及其 `consumer`、`platform_destinations: ["codex"]`（匹配 `validate_instruction_package` 与 `.agents/skills/` 双宿主发现路径），且 `SKILL.md` 的 YAML frontmatter `name` 和 `description` 必须与 `interface.json` 字节完全一致。
- **Dogfood 同步约束**：改动 canonical 后必须通过仓库既有受管安装/同步路径同步 dogfood 与 `.agents/skills/` 投影，并运行 `trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh` 验证无漂移。
- **Docs SSOT 约束**：仓库存在 `docs/requirements/current/issue-orchestration.md`、`docs/design/current/issue-orchestration.md`、`docs/test/current/issue-orchestration.md`，若本变更改变了对外行为合同，应在提交前通过原 RDT owner 同步差额。
- **不适用说明**：无数据库迁移、无线上服务部署、无新增 Python 运行时依赖或 CLI wrapper。

## 7. 可观察验收与验证方式

- **AC-1（Canonical 合同与 Schema 合规）**：对应 R1–R4、R5。核对 4 个 canonical 文件内容覆盖全部行为要求 1–4；运行受管 Python 校验 `validate_interface_contract` 与 `validate_instruction_package` 通过 `skill-interface-1.9.schema.json` 及 frontmatter 一致性检查。
- **AC-2（Dogfood 与发现投影无漂移）**：对应 R5。同步 dogfood 副本与 `.agents/skills/guru-orchestrate-issue-dag/` 后，核对 canonical、`.trellis/spec/workflow/issue-orchestration.md`、`.trellis/guru-team/skills/packages/guru-orchestrate-issue-dag/` 及 `.agents/skills/guru-orchestrate-issue-dag/` 内容一致，且 `check-dogfood-overlay-drift.sh` 返回 0。
- **AC-3（定向包测试与兼容无回归）**：对应 R1–R5。运行 `test_instruction_only_packages.py` 及受影响的 preset/skill 契约测试（含 `guru-orchestrate-issue-dag` 与 `guru-orchestrate-issue-sequence` 相关校验），全部通过且无回归。

## 8. 实际未决项

无阻塞进入 `accept_scope` 与 Delivery 规划的实际未决项。
