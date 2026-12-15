# Delivery D1（`eb8342be`）：#994 历史平台/CLI 漂移修复与 `review-execution.md` 核心不变量置顶 — 实施与验证计划

## 1. 输入与引用

- **整体 `accepted_scope`**：`.trellis/tasks/12-15-994-historical-drift-review-execution-primacy/prd.md`（Clarify `accept_scope` 已发布）。
- **本批 PRD 与设计**：本目录 `prd.md` 与 `design.md`（尤其 `design.md` §3 唯一来源设计处置矩阵与 §8 验证设计）。
- **独立 Architecture `candidate_assessment`**：`3df58d89-2f83-443e-9743-a6f03d28b66d` 返回 `baseline_current`（`impact_kind=architecture_impact`、`change_path=target_native`、`adr.required=false`、`freshness_identity=sha256:f804ecc8165751180f8b85242664919b42a9076e906a28ddcf2ee42068f3e7f3`）。
- **必要规格引用**：
  - `.trellis/spec/workflow/clear-technical-writing.md`（全文）：保持全部文档改写保义、证据分层与字面准确；
  - `.trellis/spec/workflow/clean-design-and-anti-defensive-policy.md`（全文）：零 9 类负向防御机制、最短直接路径；
  - `.trellis/spec/workflow/quality-guidelines.md#test-and-validation-value`（至 `## Validation Scope Ownership`）：行为驱动验证与最小可靠验证范围；
  - `docs/architecture/06-governance/change-contract.md`（L92 及隔离贡献／`final_integration` 合同）：首部注意力顺序与双目标 leaf-only 单写整合；
  - `docs/architecture/contributions/994-historical-drift-review-execution-primacy.md` 及其两份完整 proposed leaves：提交前 `final_integration` 输入。
- **起点与前序**：无前序 Delivery；起点为已同步 `main@36d88b0afa304240de2d0008063cf309ccdde72d` 的隔离 worktree `/Users/wumengye/Documents/GoProjects/guru-trellis-worktrees/994-historical-drift-review-execution-primacy`。

## 2. 有依赖顺序的步骤与文件责任

| 步骤 ID | 前置依赖 | 责任模块 / Owner | 实际文件 | 改动行为 | 可审核产物与完成观察 |
| --- | --- | --- | --- | --- | --- |
| `S1` | Delivery 激活（`delivery_started`） | 源仓 Ownership 维护面 | `trellis/presets/guru-team/ownership/upstream-ownership.json`（L4）、`upstream-ownership.schema.json`（L27）、`trellis/presets/guru-team/scripts/python/validate_upstream_ownership.py`（L53） | 在 Schema `4.0` 原位将三处 `target_trellis_cli` 由 `"0.7.0-castbox.4"` 同步更新为 `"0.7.0-castbox.6"`，保持 22 平台 `inventory_source`/`inventory_sha256` 不变 | `git diff` 仅含三处版本对齐，运行 `check-upstream-ownership.sh --repo . --json` 返回 `status="ok"` 且 `target_trellis_cli="0.7.0-castbox.6"` |
| `S2` | `S1` | Drift 脚本与 Preset 规范维护面 | `trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh`（L14）、`.trellis/spec/preset/installer.md`、`.trellis/spec/preset/overlay-guidelines.md`、`trellis/presets/guru-team/scripts/python/test_verify_trellis_upgrade_contract.py`（L288/293） | 将活跃默认/dogfood/验证表述与 `--help` 文本对齐为四默认平台（`Antigravity, Claude, Codex, and Cursor`，4 个 dogfood 入口），避开 stale 禁用词 `"all four platforms"` / `"exactly four overlay files"`，保留 `Retired` 历史段原文 | `check-dogfood-overlay-drift.sh --help` 输出四平台；受影响 3 组回归单测全通过 |
| `S3` | `S2` | Preset 文档维护面 | `trellis/presets/guru-team/README.md`（L360–368） | 在 `.14` / `0.7.0-castbox.6` 段落补记 `castbox/Trellis#75`（PR `#77`/`#78`）跨平台 Hook 能力摘要（Codex `SessionStart`、Claude `SessionStart(resume)`、四平台通用子代理 Hook 注入与 `TRELLIS_CONTEXT_ID` 跨会话隔离、Antigravity `browser`/`image-generator` 纯透传）并指向 `source/trellis-source.json` 与 `review-execution.md`，不另存 SHA/CI 表、不复制 `actual prelude` 正文 | `README.md` 段落清晰准确，保留未验证边界说明 |
| `S4` | `S1..S3` | 验证与投影确认面 | 无新增源码文件（条件性：若发现任何受管投影源变化则加载 `guru-upgrade-tools` 同步） | 运行 `V994-01..V994-03` 全部确定性校验与回归单测，确认受管投影与 `.trellis/guru-team/extension.json` 零漂移、零 sidecar | 全部命令退出 0，无 `.new`/`.bak` 残留 |
| `S5` | `S4` 通过 | 原 Architecture maintenance owner（`guru-maintain-architecture-baseline`） | `docs/architecture/04-integrations/review-execution.md`、`docs/architecture/01-current/system.md` | 调用 `delivery_promotion(stage=final_integration)` 消费完整隔离贡献与两份 proposed leaves，一次性写入并逐份读回两份共享基线（`integrated_pending_review`），随后复跑 `V994-04` 与 `git diff --check` | 两份共享基线读回与 proposed leaves 精确一致，`review-execution.md` 核心不变量置顶、来源置底，`system.md` 仅改 `ARCH-CUR-002`/`035` |

## 3. 验证入口、输入与预期观察

所有验证均在隔离 worktree `/Users/wumengye/Documents/GoProjects/guru-trellis-worktrees/994-historical-drift-review-execution-primacy` 中执行，使用仓库受管 Python 解析器 `.trellis/guru-team/runtime/resolve-python.sh`：

| 验证 ID | 实际命令与输入 | 对应设计 / AC | 预期观察 | 证据分层与未验证边界 |
| --- | --- | --- | --- | --- |
| `V994-01` | `trellis/presets/guru-team/scripts/bash/check-upstream-ownership.sh --repo . --json`；`.trellis/guru-team/runtime/resolve-python.sh . .trellis/guru-team/runtime -m unittest discover -s trellis/presets/guru-team/scripts/python -p test_upstream_ownership.py -v` | `R994-03` / `AC-994-03` | `status="ok"`、`target_trellis_cli="0.7.0-castbox.6"`、`errors=[]`；全部单测通过 | 确定性源仓校验与单测；不覆盖外部业务仓升级 |
| `V994-02` | `trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh --repo .`；`trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh --help`；`.trellis/guru-team/runtime/resolve-python.sh . .trellis/guru-team/runtime -m unittest trellis/presets/guru-team/scripts/python/test_verify_trellis_upgrade_contract.py trellis/presets/guru-team/scripts/python/test_apply_guru_team_trellis_preset.py trellis/skills/guru-team/tests/test_434_workflow_prose.py` | `R994-02` / `AC-994-02` | drift 退出 0、`--help` 显示 `Antigravity/Claude/Codex/Cursor`、3 组回归单测全通过 | 确定性漂移与回归测试；不替代完整 Release 矩阵 |
| `V994-03` | `trellis/skills/guru-team/scripts/bash/check-skill-packages.sh --root . --mode source --json`；`--mode installed --json`；`.trellis/guru-team/runtime/resolve-python.sh . .trellis/guru-team/runtime trellis/presets/guru-team/scripts/python/verify_dogfood_platform_selection.py --repo . --json` | `R994-04` / `AC-994-04` | 全部 `status="ok"`、0 conflicts、0 sidecars、四平台 dogfood 精确一致 | 确定性 source/installed 校验；完整多平台 Throwaway/Release 矩阵、npm/tag 发布与真实 IDE 生产会话保持为未验证边界 |
| `V994-04` | 读回 `docs/architecture/04-integrations/review-execution.md` 与 `docs/architecture/01-current/system.md` 并核对首尾顺序与 `ARCH-CUR-002`/`035`；`git diff --check` | `R994-01`、`R994-02` / `AC-994-01`、`AC-994-02` | `review-execution.md` 首部紧跟 `## 责任与顺序` 与 `actual prelude` 不变量、文末保留完整来源与整合边界；`system.md` 精确更新且保留 `#452` 历史；`git diff --check` 退出 0 | 仅证明提交前 `integrated_pending_review` 整合一致；`reviewed_promoted` 须经 Phase 3 `TaskCommit` 与独立 committed Review |

- 已有覆盖复用：直接复用上述 4 组既有单测与 4 个确定性检查脚本；仅同步收紧 `test_verify_trellis_upgrade_contract.py` L288/293 的两处四平台期望短语，不新增冗余测试文件。

## 4. 停止条件与适用回退点

- **停点与原 owner**：
  - 若 `V994-01`–`V994-03` 任一检查发现意外依赖 `0.7.0-castbox.4` 或受管投影源漂移，立即停止继续推进，先定位真实消费方或按 `guru-upgrade-tools` 完整合同处理，不绕过校验或强行放宽断言；
  - 若发生范围扩张、架构决策冲突或来源变化，停止实施并回原 Clarify / Architecture owner；
  - 设施反复失败超过两次且非本批修改导致时，停止重试并如实记录未解决缺口，不得预填通过；
  - `V994-01..V994-04` 全部通过后停止新增实验，汇总精确文件列表与提交预览，在获得用户确认前不执行 `git commit`、`git push`、PR 创建或合并。
- **回退说明**：本批仅涉及隔离 worktree 内文档、规范与源仓只读校验文件修改，无数据迁移或远端发布副作用，无需额外回滚协议；主 checkout `/Users/wumengye/Documents/GoProjects/guru-trellis` 全程零写入。

## 5. Delivery Policy（唯一）

- **策略**：`full`
- **覆盖与完成条件**：本批 D1 一次性完整覆盖 `accepted_scope` 全部四项要求（`R994-01..R994-04`）与全部验收锚点（`AC-994-01..AC-994-04`），无拆分延后的业务切片或临时限制。本批实施完成且 `V994-01..V994-04` 通过仅证明当前候选准备就绪，不等于验收通过；后续仍须完成 Phase 3 `TaskCommit`、独立 committed `guru-review-branch`、Publication、Merge、Architecture `acceptance_finish`、`guru-review-task-completion`、`guru-complete-task-closure` 与 `guru-finish-task` 方可完成整项 Task。

## 6. Docs SSOT Plan（唯一）

- **RDT Current Units 策略**：`no_docs_update_needed`
  - **依据**：`docs/{requirements,design,test}/current/native-compatibility.md` 已在 `#734` gen-1 完整记录四默认平台（Antigravity/Claude/Codex/Cursor）与 `0.7.0-castbox.6` / `castbox/Trellis#75` 跨平台 Hook 契约。本批仅收敛历史残留文案、源仓 ownership 版本字面值、preset README 索引与 `review-execution.md` 章节排版顺序，不改变任何业务需求、系统设计或测试验证行为语义，故无需修改 RDT current units 或新建 RDT 贡献。
- **Architecture Baseline 整合计划（独立单写 owner）**：
  - **命中单元**：`docs/architecture/04-integrations/review-execution.md`、`docs/architecture/01-current/system.md`（不改 `README.md`、`05-gaps/current-to-target.md` 或 `adr/README.md`，`adr.required=false`）。
  - **原 writer 与直接 consumer**：由原 `guru-maintain-architecture-baseline` owner 消费隔离贡献 `docs/architecture/contributions/994-historical-drift-review-execution-primacy.md` 及两份完整 proposed leaves，在工程验证后、本地 `TaskCommit` 前经 `delivery_promotion(stage=final_integration)` 写入并完整读回（`integrated_pending_review`），随后由提交后全新独立 committed Review 消费固定 `B..H` 判定 `reviewed_promoted`。
- **Project-local Preset Spec 与 Preset README**：`.trellis/spec/preset/{installer.md,overlay-guidelines.md}` 与 `trellis/presets/guru-team/README.md` 在 Phase 2 直接按 `design.md` 同步更新并随本 Delivery 提交审核。
