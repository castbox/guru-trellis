# #994 修复历史平台/CLI 漂移并按 Primacy Zone 重排 `review-execution.md` 核心不变量 — 整体需求

## 1. 来源与术语

| 标识 | 可解析 locator | 章节 / 条款 | 角色 | 本 Task 用途 |
| --- | --- | --- | --- | --- |
| `SRC-994` | `https://github.com/castbox/guru-trellis/issues/994` | 标题、正文与首条审核评论 | 要求（Direct Source） | 确定本 Task 全部目标、范围与边界 |
| `ADR-AGY` | `docs/architecture/adr/antigravity-default-platform.md` | `决定` | 约定设计 | 确认新仓默认安装与本仓 dogfood 固定为四平台（Antigravity、Claude、Codex、Cursor） |
| `ARCH-CHG` | `docs/architecture/06-governance/change-contract.md` | `当前知识和通用源的项目读取关系`（L92） | 约定设计 | 确立架构文档 Primacy Zone 原则：核心不变量与绝对职责边界置顶，批次来源置底 |
| `EXT-META` | `trellis/guru-team-extension.json` 与 `trellis/presets/guru-team/source/trellis-source.json` | `target_trellis_cli` / `fork` | 历史与现状证据 | 确认当前目标 Trellis CLI 为 `0.7.0-castbox.6`，上游 Fork 锁为 `castbox/Trellis@313ff7a0` |
| `OWN-SSOT` | `trellis/presets/guru-team/ownership/upstream-ownership.{json,schema.json}` 与 `validate_upstream_ownership.py` | `target_trellis_cli` / `TARGET_TRELLIS_CLI` | 现状证据 | 核实三处版本常量滞后于 `0.7.0-castbox.4` |

## 2. 背景与问题

- **当前行为与具体差额**：
  1. `docs/architecture/04-integrations/review-execution.md` 首部 `## 适用来源与整合边界` 位于 `## 责任与顺序` 与 `### 跨仓通用子代理 Hook actual prelude 不变量` 之前，滞后于 `#986` 确立的 Primacy Zone 规则。
  2. `ADR-ANTIGRAVITY-DEFAULT-PLATFORM` 生效后，多处历史未触及文档与脚本帮助文案仍停留在三平台（Claude/Codex/Cursor）描述：`docs/architecture/01-current/system.md`（`ARCH-CUR-002`、`ARCH-CUR-035`）、`.trellis/spec/preset/installer.md`、`.trellis/spec/preset/overlay-guidelines.md` 与 `trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh`（usage 说明）。
  3. `trellis/presets/guru-team/ownership/upstream-ownership.json`、`upstream-ownership.schema.json` 与 `trellis/presets/guru-team/scripts/python/validate_upstream_ownership.py` 三处硬编码 `target_trellis_cli` 仍停留在 `0.7.0-castbox.4`，与 `trellis/guru-team-extension.json` 及 `trellis/presets/guru-team/source/trellis-source.json` 的 `0.7.0-castbox.6` 不一致。
  4. `trellis/presets/guru-team/README.md` 尚未补记上游 `castbox/Trellis#75`（PR `#77`/`#78`、`313ff7a0`）已同步的跨平台 Hook 能力说明。
- **影响**：架构文档首部注意力被历史批次说明稀释，且 ownership 清单、preset 规范、README 与当前四平台 + `0.7.0-castbox.6` 真实实现存在漂移。

## 3. 目标与非目标

- **目标与承担范围**：
  1. 按 Primacy Zone 规则重排 `docs/architecture/04-integrations/review-execution.md`，将核心不变量与责任顺序置顶、历史批次来源与整合边界说明移至文末（保持全部实质语义 100% 完整）。
  2. 将 `docs/architecture/01-current/system.md`（`ARCH-CUR-002` 更新为四平台、`ARCH-CUR-035` 保留 `#452` 历史溯源并注明已由 `ADR-ANTIGRAVITY-DEFAULT-PLATFORM` 演进为四平台）、`.trellis/spec/preset/installer.md`、`.trellis/spec/preset/overlay-guidelines.md` 与 `trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh` usage 中的当前默认平台描述收敛为四平台（Antigravity、Claude、Codex、Cursor）。
  3. 将 `upstream-ownership.json`、`upstream-ownership.schema.json` 与 `validate_upstream_ownership.py` 中的 `target_trellis_cli` 同步更新为 `0.7.0-castbox.6`（不改动 22 平台 `inventory_source`/`inventory_sha256`）。
  4. 在 `trellis/presets/guru-team/README.md` 补记上游 `castbox/Trellis#75`（PR `#77`/`#78`）已同步的跨平台 Hook 能力（Codex `SessionStart`、Claude `SessionStart(resume)`、四平台通用子代理 Hook 注入与 `TRELLIS_CONTEXT_ID` 跨会话隔离、Antigravity `browser`/`image-generator` 纯透传）。
  5. 通过 `guru-upgrade-tools` 同步 canonical 变更至 dogfood 与受管清单 `.trellis/guru-team/extension.json`，保持 0 drift、0 sidecar。
- **非目标与排除项**：
  - 不修改任何历史任务归档（`.trellis/tasks/archive/**`）、旧版 RDT 贡献历史观察或旧版本兼容单元测试夹具中的 `0.7.0-castbox.4`；
  - 不执行完整多平台 Throwaway installer 升级 / Release 矩阵、npm/tag 发布或外部业务仓升级；
  - 不新增公共 Skill API、JSON Schema 版本升级（保留 ownership schema `4.0` 原位对齐）、typed exit 或任何 9 类负向防御机制；
  - 残余远端分支 `origin/feat/734-adopt-upstream-hooks-traceability-gen1` 已由用户确认并作为独立远端 Git 操作清理完毕，不纳入本仓库代码 diff。

## 4. 真实调用方、场景与流程

- **SC-994-01（独立审查者与 AI Agent 读取架构基线）**：调用方读取 `docs/architecture/04-integrations/review-execution.md` 与 `docs/architecture/01-current/system.md` → 前置条件为正常进入独立审查或架构评估 → 触发读取动作 → 首部立即呈现核心执行顺序与跨仓 `actual prelude` 不变量，且 `system.md` 反映当前四默认平台状态 → 可观察结果：无历史批次说明遮挡核心约束，历史溯源完整保留于文末/原注。
- **SC-994-02（所有权校验器与漂移门禁调用方）**：开发者或 CI 执行 `check-upstream-ownership.sh`、`test_upstream_ownership.py` 与 `check-dogfood-overlay-drift.sh` → 前置条件为 canonical 与 dogfood 同步完成 → 触发校验 → `check-upstream-ownership.sh` 报告 `target_trellis_cli: "0.7.0-castbox.6"` 与 `status: "ok"`，`check-dogfood-overlay-drift.sh --help` 显示四平台文案且检查通过。
- **SC-994-03（维护者查阅 preset 规范与 README）**：维护者查阅 `.trellis/spec/preset/{installer,overlay-guidelines}.md` 与 `trellis/presets/guru-team/README.md` → 观察到四平台默认安装/dogfood 契约及上游 `castbox/Trellis#75` 跨平台 Hook 能力准确说明。

## 5. 行为要求

- **R994-01（`review-execution.md` Primacy Zone 重排）**：将 `## 责任与顺序`、`### 跨仓通用子代理 Hook actual prelude 不变量` 及后续规范章节置顶，将原 `## 适用来源与整合边界` 移至文末；逐字保留全部现有规则、不变量、条件、否定、例外与重评条件，不得丢失语义；经原 Architecture owner 隔离贡献与提交前 `final_integration` 写入。
- **R994-02（四平台历史措辞收敛）**：更新 `docs/architecture/01-current/system.md`（`ARCH-CUR-002` 与 `ARCH-CUR-035` 演进注记，同样走 Architecture 隔离贡献与 `final_integration`）、`.trellis/spec/preset/installer.md`、`.trellis/spec/preset/overlay-guidelines.md` 与 `trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh` usage 中的当前默认平台描述为四平台（Antigravity、Claude、Codex、Cursor）；保留 `#452` 等历史事实的原始时间与范围归属。
- **R994-03（`upstream-ownership` `target_trellis_cli` 对齐）**：同步更新 `trellis/presets/guru-team/ownership/upstream-ownership.json`、`upstream-ownership.schema.json` 与 `trellis/presets/guru-team/scripts/python/validate_upstream_ownership.py` 的 `target_trellis_cli` 至 `0.7.0-castbox.6`，不改动 `inventory_source`/`inventory_sha256`、22 平台描述符或历史单测夹具。
- **R994-04（preset `README.md` 补记 `#75` Hook 与受管 dogfood 同步）**：在 `trellis/presets/guru-team/README.md` 补记上游 `castbox/Trellis#75`（PR `#77`/`#78`、`313ff7a0`）跨平台 Hook 能力（含 Antigravity `browser`/`image-generator` 纯透传与跨会话隔离边界），并经 `guru-upgrade-tools` 同步 canonical 变更至 dogfood 副本与 `.trellis/guru-team/extension.json`。

## 6. 约束与依赖

- **Architecture Baseline 治理约束**：`docs/architecture/04-integrations/review-execution.md` 与 `docs/architecture/01-current/system.md` 必须通过 `guru-maintain-architecture-baseline` 隔离贡献、独立规划评估、提交前 `final_integration` 与提交后独立 committed Review 晋升；不新增 ADR（沿用既有 `ADR-ANTIGRAVITY-DEFAULT-PLATFORM`、`ADR-POSTCOMMIT-INDEPENDENT-REVIEW`、`ADR-KNOWLEDGE-NAVIGATION-ISOLATION`、`ADR-EXPLICIT-REVIEW-OBJECT`）。
- **canonical / dogfood 单一源头约束**：`trellis/presets/guru-team/**` 为 canonical 源头，改动后经 `guru-upgrade-tools` 同步至 `.trellis/guru-team/**` 并确保 `check-dogfood-overlay-drift.sh`、`check-upstream-ownership.sh`、`runtime.validate` 零漂移、零 `.new`/`.bak` sidecar。
- **清洁设计与反防御边界**：遵守 `.trellis/spec/workflow/clean-design-and-anti-defensive-policy.md` 6 项正向要求，严禁引入任何 9 类负向信号。

## 7. 可观察验收与验证方式

- **AC-994-01（对应 R994-01）**：读取最终 `docs/architecture/04-integrations/review-execution.md`，确认 `## 责任与顺序` 与 `### 跨仓通用子代理 Hook actual prelude 不变量` 位于文首且原文语义 100% 保留，`## 适用来源与整合边界` 位于文末。
- **AC-994-02（对应 R994-02）**：检视 `system.md`、`installer.md`、`overlay-guidelines.md` 与 `check-dogfood-overlay-drift.sh --help`，确认当前默认平台表述均为四平台（Antigravity/Claude/Codex/Cursor），且保留 `#452` 历史归属。
- **AC-994-03（对应 R994-03）**：运行 `check-upstream-ownership.sh --repo . --json` 返回 `status: "ok"`、`target_trellis_cli: "0.7.0-castbox.6"`、`errors: []`；运行 `test_upstream_ownership.py` 与相关平台/分布单测全部通过。
- **AC-994-04（对应 R994-04）**：检视 `trellis/presets/guru-team/README.md` 含 `#75` Hook 能力说明；运行 `guru-upgrade-tools`、`check-dogfood-overlay-drift.sh --repo .`、`runtime.validate --mode source/installed` 与 `verify_dogfood_platform_selection.py --repo . --json` 全通过，0 drift、0 sidecar。

## 8. 实际未决项

- 当前无阻塞进入 Delivery 规划与实施的未决问题。
- 明确未验证边界（非本 Task 义务）：完整多平台 Throwaway installer 升级 / Release 矩阵、`formal_fork_source_lock`（本地候选同步）、npm/tag 发布与外部业务仓生产升级。
