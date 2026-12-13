# Delivery D1：双宿主 DAG 编排适配与启动阻塞解除 — 需求

## 1. 整体来源与术语

- **公共 `accepted_scope`**：`.trellis/tasks/12-13-965-dual-host-dag-orchestration/prd.md`（`revision: sha256:e45d2c6485632381aaa6347b8da88b173d41cdbd7f021b3b38c405c3b1ba0607`）
- **当前 DeliveryKey**：`task_id=965-dual-host-dag-orchestration`，`lifecycle_generation=0`，`delivery_id=35d71fdf-2593-4a22-8fde-88232b35406f`
- **当前 `planning_root`**：`.trellis/tasks/12-13-965-dual-host-dag-orchestration/deliveries/35d71fdf-2593-4a22-8fde-88232b35406f`

| 标识 | Locator | 章节 / 条款 | 角色 | 本批用途 |
| --- | --- | --- | --- | --- |
| S1 | `https://github.com/castbox/guru-trellis/issues/965` | 行为要求 1–4、目标与范围、验收与验证 | 要求 | 本批权威需求与验收标准 |
| S2 | `castbox/ai-chat-roleplay-backend@de239e4b9,fb91f7e25` | 四个受改文件的实测回写基线 | 约定设计 | Antigravity 适配器、参数映射、观测续跑与启动放行的具体规范落点 |
| S3 | `.trellis/tasks/12-13-965-dual-host-dag-orchestration/prd.md` | 整体需求 R1–R5、AC-1–AC-3 | 整体 Scope | 对齐本批全量覆盖范围 |
| S4 | `docs/requirements/current/issue-orchestration.md`、`docs/design/current/issue-orchestration.md`、`docs/test/current/issue-orchestration.md` | R731/R761/R883 跨 Issue 编排现状规范 | Canonical Authority | 核对 Docs SSOT 差额与兼容性 |

## 2. 整体与本批目标、非目标

本批 D1 为**全量单切片交付**，覆盖整体需求 R1–R5 与 AC-1–AC-3：
- 将 `castbox/ai-chat-roleplay-backend` 提交 `de239e4b9`、`fb91f7e25` 的双宿主改造回写到 `guru-trellis` 四个 canonical 文件：
  - `trellis/presets/guru-team/spec/workflow/issue-orchestration.md`
  - `trellis/skills/guru-team/packages/guru-orchestrate-issue-dag/SKILL.md`
  - `trellis/skills/guru-team/packages/guru-orchestrate-issue-dag/references/dag-contract.md`
  - `trellis/skills/guru-team/packages/guru-orchestrate-issue-dag/interface.json`
- 同步本仓 dogfood 副本与 `.agents/skills/guru-orchestrate-issue-dag/` 发现投影。
- 核对并更新受影响的包测试/静态用例及仓库 RDT Docs SSOT 差额。

保留整体非目标：不破坏 `skill-interface-1.9.schema.json` 或既有 7 个 typed exits 及其 consumer；不探测未文档化 Antigravity 内部 RPC；不改变 `guru-orchestrate-issue-sequence` 串行调度合同；不执行完整多平台 Throwaway installer 矩阵。

## 3. 本批起点、前序结果、依赖与剩余责任

- **前序交付**：无（本批为 D1 首次交付）。
- **起点基线**：`main@cccf7453c8609eeb8085560aa85e92383c24f60b`，当前 canonical 四个目标文件为 Codex-only 状态，`test_instruction_only_packages.py` 基线 4/4 通过。
- **剩余责任与整体 Completion 条件**：D1 全量覆盖 AC-1、AC-2、AC-3；D1 合并并完成 Task Completion 审查后，整体 Task 即可闭环，无延期到后续切片的责任。

## 4. 本批调用方、场景与流程

- **SC-D1-1（Antigravity 独立顶层会话创建与隔离）**：Antigravity 编排器读取 canonical 安装后的 `SKILL.md`、`dag-contract.md` 与 `issue-orchestration.md`，对每个就绪 Issue 调用 `ConversationService/CreateConversation`（携带 `projectId`、`title`、`tags`、`model`、`prompt`），要求子会话在专属 `git worktree` 与独立分支工作，不修改共享主工作区，不用 `invoke_subagent` 替代；若终端沙箱阻断本机 localhost HTTP 调用，仅将该调用移出沙箱重试。
- **SC-D1-2（模型与宿主模式解析）**：Antigravity 传入精确模型 ID（如 `gemini-4-neon-medium`）或档位别名（`flash_lite`/`flash`/`pro`），仅当 `CreateConversation` 拒绝不支持的模型 ID 时阻塞；对 `turbo` 等无独立每会话字段的宿主执行模式词不阻塞创建，保留仓库强制人工门禁。Codex 保持结构化 `child_model`/`child_thinking` 校验与禁回退规则。
- **SC-D1-3（Antigravity 观测、续跑与收尾）**：通过 `GetConversation`（`state.runState`、`state.updateTime`）与 `$ANTIGRAVITY_APP_DATA_DIR/brain/<conversationId>/.system_generated/logs/transcript.jsonl`（截断时按行读 `transcript_full.jsonl`）加实时 Git/GitHub 状态观测子会话；运行中或存在外部等待时通过 `schedule` 设 60–120 秒单次定时唤醒并结束当前 turn，禁止紧循环轮询或 shell `sleep`；本地委托已覆盖时初始 Prompt 直接下发完整本地执行段；需要追加指令且不支持 `send_message` 跨顶层投递时，不重复建会话或探测未文档化接口，输出可点击 `[<title>](conversation://<conversationId>)` 链接与精确指令，继续推进其他独立会话；收尾时验证全部子会话空闲并用 `manage_task` 取消残留定时器，禁止顺带 `DeleteConversation` 或清理工作区。
- **SC-D1-4（Preflight 部分挂起与本地放行）**：在 `continue_independent` 策略下，初始未完成外部硬前置仅挂起受影响节点及下游完成依赖并清晰汇报，其余独立就绪节点直接启动；仅无任何就绪节点可推进、策略为 `stop_dispatch` 或显式 `dry-run` 时返回 `dry_run_blocked`。用户显式发起 live/auto 编排时，本地启动动作直接放行；未授权后续远端/外部副作用在触及自身动作边界时挂起并并行请求确认。
- **SC-D1-5（Dogfood 同步与回归校验）**：通过受管同步路径更新 dogfood 副本与 `.agents/skills/guru-orchestrate-issue-dag/`，执行 `check-dogfood-overlay-drift.sh`、`test_instruction_only_packages.py` 及相关 preset/skill 测试，验证 Codex 与 `guru-orchestrate-issue-sequence` 无回归。

## 5. 完整行为、条件与约束

- 完整承接整体需求 R1–R5。
- 约定设计 S2（`de239e4b9`、`fb91f7e25`）的逐项处置见本批 `design.md` 第 3 节唯一矩阵。
- `interface.json` 必须满足 `skill-interface-1.9.schema.json`，保持 `platform_destinations: ["codex"]`（确保通过 `validate_instruction_package` 且 `.agents/skills/guru-orchestrate-issue-dag/` 同时被 Codex 与 Antigravity 发现），保持 7 个 `external_exits` 不变，且 `SKILL.md` frontmatter 的 `name`/`description` 与 `interface.json` 字节完全一致。

## 6. 本批验收、验证方式与未决项

- **AC-1**：4 个 canonical 文件完整落实 R1–R4，且 `validate_interface_contract`、`validate_instruction_package` 与 `skill-interface-1.9.schema.json` 校验通过。
- **AC-2**：dogfood 副本（`.trellis/spec/workflow/issue-orchestration.md`、`.trellis/guru-team/skills/packages/guru-orchestrate-issue-dag/`）与 `.agents/skills/guru-orchestrate-issue-dag/` 与 canonical 一致，且 `check-dogfood-overlay-drift.sh` 通过。
- **AC-3**：`test_instruction_only_packages.py` 与受影响的 preset/skill 契约测试全部通过，Codex 契约与 `guru-orchestrate-issue-sequence` 现有测试无回归。
- **未决项**：无。

## 7. Canonical 引用与本轮差额

- `docs/requirements/current/issue-orchestration.md`、`docs/design/current/issue-orchestration.md`、`docs/test/current/issue-orchestration.md`：现有文档声明 Codex-only 及启动前挂起策略，本轮需要补充双宿主（Codex / Antigravity）适配与启动阻塞解除的差额记录（在提交前由原 RDT owner 整合）。
- `docs/architecture/03-domains/dag-local-dispositions.md`、`docs/architecture/adr/dag-local-dispositions.md`：关注 DAG 局部授权与同轮观察，无新增架构域或破坏性接口变更，经 Architecture `candidate_assessment` 与 `final_plan` 核定影响。
