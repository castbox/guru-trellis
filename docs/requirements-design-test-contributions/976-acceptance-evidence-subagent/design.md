# Issue #976 设计增量：规范单写落点、去重衔接与分发维护

适用起点 `origin/main@cec9945db1194a4453a6c8d672c972aced066658`，独立 Architecture `candidate_assessment` 与 `final_plan` 均判定为 `no_architecture_impact`（`promotion_state=no_change`），不修改 `docs/architecture/`、公共 Skill、public DTO、schema、确定性 runtime 或上游 `castbox/Trellis` 资产。

## 归属 `docs/design/current/behavior-validation-method.md`

### D976-01 / CON976-FAILURE-ATTRIBUTION：验收失败归口与因果纪律落点

承接 `R976-01 / BEH976-FAILURE-ATTRIBUTION`。在 `trellis/presets/guru-team/spec/workflow/quality-guidelines.md#failure-attribution-and-infrastructure-limits` 直接补齐三类验收失败职责归口（必需验收失败 / 可独立延期项 / 环境或前置条件缺失）与因果驱动防空跑条款，复用既有 `Test And Validation Value` 与 `#945` 样本前检/批次规则，不另建文件、重跑预算、轮询阶梯或栈特定预检兜底。

## 归属 `docs/design/current/task-delivery-lifecycle.md`

### D976-02 / CON976-EVIDENCE-SUBAGENT：运行态证据与子代理协作落点

承接 `R976-02 / BEH976-RUNTIME-EVIDENCE` 与 `R976-03 / BEH976-SUBAGENT-COLLAB`：
- `trellis/presets/guru-team/spec/workflow/workflow-contract.md#phase-2--implementation-and-check` 独占完整细则：
  1. 规定长输出/原始日志/截图/临时采集落盘 gitignored 的 `.trellis/.runtime/guru-team/<task-id>/evidence/`（已由 `.gitignore`、`reviewed_content.py` 及 preset 事务忽略列表排除），与 `prd.md`/`design.md`/`implement.md` 规划正文分离，明确保留脱敏边界与只读 reviewer 写集边界；
  2. 规定跨平台（Antigravity `invoke_subagent`/`send_message`、Claude Code、Codex、`trellis channel`）单一职责、显式独立上下文派工、按复杂度显式选模型且角色文件不硬编码、顺序独占写/外部资源与事件驱动等待条款，与同节 `#779` 冲突写入暂停/恢复交接平滑衔接，并保留 Architecture/Branch Review 首读隔离。
- `trellis/workflows/guru-team/workflow.md#21-implementation` 仅保留精简入口要求并引用 `workflow-contract.md#phase-2--implementation-and-check`，避免双处复制长段规则，保持 41 active packages / workflow markers 不变。
- 受管 dogfood 副本与 4 个默认平台（`antigravity`、`claude`、`codex`、`cursor`）投影通过 `guru-upgrade-tools`（`install` + `local_candidate`）同步，保留全部 Task/session 状态与 peer 隔离，不手工覆盖受管副本。
