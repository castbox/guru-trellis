# Delivery D1（`eb8342be`）：#994 历史平台/CLI 漂移修复与 `review-execution.md` 核心不变量置顶 — 需求

## 1. 整体来源与术语

- **公共 `accepted_scope`**：`.trellis/tasks/12-15-994-historical-drift-review-execution-primacy/prd.md`（已由 Clarify `accept_scope` 发布）
- **DeliveryKey**：`task_id=994-historical-drift-review-execution-primacy`，`lifecycle_generation=0`，`delivery_id=eb8342be-f2da-4a9d-8873-f9efd1e47abe`
- **Planning Root**：`deliveries/eb8342be-f2da-4a9d-8873-f9efd1e47abe`
- **Scope Anchors**：`R994-01..R994-04`、`AC-994-01..AC-994-04`

| 来源 locator | 章节 / 条款 | 角色 | 本批用途 |
| --- | --- | --- | --- |
| `https://github.com/castbox/guru-trellis/issues/994` | 完整正文与首条审核评论 | 要求 | 本批全部功能与文档边界权威 |
| `docs/architecture/adr/antigravity-default-platform.md` | `决定` | 约定设计 | 四平台默认安装与 dogfood 契约权威 |
| `docs/architecture/06-governance/change-contract.md` | `当前知识和通用源的项目读取关系`（L92） | 约定设计 | 架构文档 Primacy Zone 排版原则 |
| `trellis/guru-team-extension.json` 与 `trellis/presets/guru-team/source/trellis-source.json` | `target_trellis_cli` / `fork` | 现状证据 | 目标 CLI `0.7.0-castbox.6` 与上游 Fork `313ff7a0` |

## 2. 整体与本批目标、非目标

- **本批目标（全量 D1）**：在单次闭环 Delivery 内交付 `#994` 全部四项要求（`R994-01..R994-04`）：
  1. 重排 `docs/architecture/04-integrations/review-execution.md`，核心不变量置顶、批次来源置底；
  2. 将 `docs/architecture/01-current/system.md`（`ARCH-CUR-002`/`035`）、`.trellis/spec/preset/{installer,overlay-guidelines}.md` 与 `check-dogfood-overlay-drift.sh` usage 中的当前默认平台描述收敛为四平台（Antigravity/Claude/Codex/Cursor）；
  3. 对齐 `upstream-ownership.json`、`upstream-ownership.schema.json` 与 `validate_upstream_ownership.py` 的 `target_trellis_cli` 至 `0.7.0-castbox.6`；
  4. 在 `trellis/presets/guru-team/README.md` 补记 `castbox/Trellis#75` 跨平台 Hook 能力，并经 `guru-upgrade-tools` 同步 dogfood 与受管清单。
- **非目标与排除项**：保持整体非目标（不修改历史归档、旧版 RDT 贡献历史观察或旧版本测试夹具；不执行完整多平台 Throwaway installer/Release 矩阵或 npm/tag 发布；不新增任何 9 类负向防御机制）。

## 3. 本批起点、前序结果、依赖与剩余责任

- **前序交付**：无前序 Delivery（本批为第 0 代全量 D1）。
- **起点基线**：已同步 `main@36d88b0afa304240de2d0008063cf309ccdde72d`（专用隔离 worktree `/Users/wumengye/Documents/GoProjects/guru-trellis-worktrees/994-historical-drift-review-execution-primacy`，分支 `feat/994-historical-drift-review-execution-primacy`）。
- **依赖**：无外部待合入依赖；Architecture Baseline 修改须经 `guru-maintain-architecture-baseline` 独立规划评估、隔离贡献与提交前 `final_integration`。
- **剩余责任与 Completion 关系**：D1 覆盖全部 `accepted_scope` 锚点，无预留后继业务切片；但单次 Delivery 合并后仍须经原 Architecture `acceptance_finish`、`guru-review-task-completion`、`guru-complete-task-closure` 与 `guru-finish-task` 完成整任务归档。

## 4. 本批调用方、场景与流程

- **SC-994-01（独立审查者与 AI 读取架构基线）**：读取 `review-execution.md` 立即获得 `## 责任与顺序` 与 `actual prelude` 不变量，文末可追溯 `#929`/`#734` 批次来源；读取 `system.md` 获得四默认平台现行状态与 `#452` 演进溯源。
- **SC-994-02（所有权与漂移校验调用方）**：运行 `check-upstream-ownership.sh --repo . --json`、`test_upstream_ownership.py` 与 `check-dogfood-overlay-drift.sh --repo .` 观察到 `target_trellis_cli="0.7.0-castbox.6"`、`status="ok"` 与四平台 usage 帮助文案。
- **SC-994-03（维护者查阅 preset 规范与 README）**：读取 `.trellis/spec/preset/{installer,overlay-guidelines}.md` 与 `trellis/presets/guru-team/README.md`，获得四默认平台规范与 `castbox/Trellis#75` 跨平台 Hook 能力说明。

## 5. 完整行为、条件与约束

- **R994-01**：`review-execution.md` 将 `## 责任与顺序`、`### 跨仓通用子代理 Hook actual prelude 不变量`、`## 最小写集与单写` 等核心规范置顶，原 `## 适用来源与整合边界` 整体移至文末并保留 100% 原意、条件、否定、例外与重评条件。
- **R994-02**：`system.md` 更新 `ARCH-CUR-002` 为 `Shared/Antigravity/Codex/Claude/Cursor`，并在 `ARCH-CUR-035` 保留 `#452` 原始历史事实同时注明“现已由 `ADR-ANTIGRAVITY-DEFAULT-PLATFORM` 演进为 Antigravity/Claude/Codex/Cursor 四默认平台”；`.trellis/spec/preset/installer.md`、`.trellis/spec/preset/overlay-guidelines.md` 与 `check-dogfood-overlay-drift.sh` usage 均对齐四默认平台；保留历史快照段落不篡改。
- **R994-03**：`trellis/presets/guru-team/ownership/upstream-ownership.json`、`upstream-ownership.schema.json` 与 `validate_upstream_ownership.py` 三处 `target_trellis_cli` 同步更新为 `0.7.0-castbox.6`；22 平台描述符、`inventory_source` 与 `inventory_sha256` 保持不变。
- **R994-04**：`trellis/presets/guru-team/README.md` 补记 `castbox/Trellis#75`（PR `#77`/`#78`、`313ff7a0`）跨平台 Hook 能力（Codex `SessionStart`、Claude `SessionStart(resume)`、四平台通用子代理 Hook 注入与 `TRELLIS_CONTEXT_ID` 跨会话隔离、Antigravity `browser`/`image-generator` 纯透传）；经 `guru-upgrade-tools` 同步 canonical 改动至 dogfood 与 `.trellis/guru-team/extension.json`。
- **来源设计承诺引用**：本批遵循 `ADR-ANTIGRAVITY-DEFAULT-PLATFORM` 与 `change-contract.md` L92，具体逐项落点将在本批 `design.md` 第 3 节唯一处置矩阵展开。

## 6. 本批验收、验证方式与未决项

- **AC-994-01（R994-01）**：检查 `docs/architecture/04-integrations/review-execution.md` 首部核心不变量顺序与文末来源节完整度。
- **AC-994-02（R994-02）**：检查 `system.md`、`installer.md`、`overlay-guidelines.md` 与 `check-dogfood-overlay-drift.sh --help` 的四平台表述与 `#452` 历史溯源保留。
- **AC-994-03（R994-03）**：运行 `check-upstream-ownership.sh --repo . --json`（验证 `status="ok"`、`target_trellis_cli="0.7.0-castbox.6"`、`errors=[]`）及 `test_upstream_ownership.py` 等受影响单测通过。
- **AC-994-04（R994-04）**：检查 `trellis/presets/guru-team/README.md` 与 `guru-upgrade-tools` 同步结果，运行 `check-dogfood-overlay-drift.sh --repo .`、`runtime.validate --mode source/installed` 与 `verify_dogfood_platform_selection.py --repo . --json` 通过，0 drift、0 sidecar。
- **未决项**：无阻塞当前规划的未决问题。

## 7. Canonical 引用与本轮差额

- **Architecture Baseline**：`docs/architecture/04-integrations/review-execution.md`（Primacy Zone 重排）与 `docs/architecture/01-current/system.md`（`ARCH-CUR-002`/`035` 四平台演进对齐）→ 经 `guru-maintain-architecture-baseline` 隔离贡献与提交前 `final_integration` 写入，不新增 ADR。
- **RDT Current Units**：本次仅修补历史平台/CLI 措辞与文档排版，不改变既有 R/D/T 业务需求行为语义（`docs/{requirements,design,test}/current/native-compatibility.md` 已在 `#734` gen-1 完整记录四平台与 `0.7.0-castbox.6`），预期为 `no_docs_update_needed`（具体于 `implement.md` 第 6 节展开）。
- **Preset / Ownership Canonical**：`trellis/presets/guru-team/{ownership/upstream-ownership.{json,schema.json},scripts/python/validate_upstream_ownership.py,scripts/bash/check-dogfood-overlay-drift.sh,README.md}` 与 `.trellis/spec/preset/{installer.md,overlay-guidelines.md}` → canonical 改动后经 `guru-upgrade-tools` 同步 dogfood 副本。
