# Delivery D1（`eb8342be`）：#994 历史平台/CLI 漂移修复与 `review-execution.md` 核心不变量置顶 — 设计

## 1. 设计目标、需求承接与内容基线

- **需求承接**：本批（全量 D1）承接公共 `accepted_scope` 全部四项要求 `R994-01..R994-04`、场景 `SC-994-01..SC-994-03` 与验收锚点 `AC-994-01..AC-994-04`。
- **内容基线与固定范围**：
  - Development Baseline `B`：`main@36d88b0afa304240de2d0008063cf309ccdde72d`（经 `guru-sync-base(sync)` 同步确认）。
  - Planning 起点 `H0`：同 `36d88b0afa304240de2d0008063cf309ccdde72d`，位于隔离 worktree `/Users/wumengye/Documents/GoProjects/guru-trellis-worktrees/994-historical-drift-review-execution-primacy`（分支 `feat/994-historical-drift-review-execution-primacy`）。
  - PR 目标分支：`main`；固定候选提交 `H` 将在 Phase 3 由 `guru-create-task-commit` 形成并提交独立 committed Review。
- **Architecture Authority 与独立 `candidate_assessment` 结论**：
  - 适用权威：Git `36d88b0afa304240de2d0008063cf309ccdde72d` 下的 `docs/architecture/`（`baseline=guru-trellis-architecture`、`constitution=guru-trellis-design-constitution-v1`、`change_contract=guru-trellis-architecture-change-contract-v1`）。
  - 独立评估结论（`3df58d89-2f83-443e-9743-a6f03d28b66d`）：`exit_id=baseline_current`、`impact_kind=architecture_impact`、`change_path=target_native`、`adr.required=false`、`freshness_identity=sha256:f804ecc8165751180f8b85242664919b42a9076e906a28ddcf2ee42068f3e7f3`，沿用 `ADR-005`、`ADR-009`、`ADR-ANTIGRAVITY-DEFAULT-PLATFORM`、`ADR-KNOWLEDGE-NAVIGATION-ISOLATION`、`ADR-POSTCOMMIT-INDEPENDENT-REVIEW`、`ADR-EXPLICIT-REVIEW-OBJECT`。

## 2. 当前系统、边界与目标差额

- **前序交付**：无前序 Delivery（本批为第 0 代全量 D1）。
- **现状事实与目标差额**：
  1. `docs/architecture/04-integrations/review-execution.md`（59 行）：当前 L5–11 为 `## 适用来源与整合边界`，L13–25 为 `## 责任与顺序` 与 `### 跨仓通用子代理 Hook actual prelude 不变量`，未遵循 `#986` 首部注意力原则 → 目标：将核心不变量与执行规则置顶，将 `## 知识与证据边界` 与 `## 适用来源与整合边界` 移至文末，语义 100% 保真。
  2. `docs/architecture/01-current/system.md`：L8 `ARCH-CUR-002` 仍写 `Shared/Codex/Claude/Cursor`，L117 `ARCH-CUR-035` 仍仅写 `#452` 时的三平台默认 → 目标：`ARCH-CUR-002` 更新为 `Shared/Antigravity/Codex/Claude/Cursor`；`ARCH-CUR-035` 保留 `#452` 原历史事实与 `EVD-033` 归属并追加 `ADR-ANTIGRAVITY-DEFAULT-PLATFORM` 演进后继注记。
  3. `.trellis/spec/preset/installer.md`（L177、183、243–244、590–591、604、612–615、624、685–687、716–717、804、886–887）与 `.trellis/spec/preset/overlay-guidelines.md`（L68–72、98、150–151、169）、`trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh`（L14）仍残留三平台默认文案 → 目标：将现行默认／dogfood／验证表述对齐为 `Antigravity, Claude, Codex, and Cursor`（4 个 dogfood 入口，其中 Antigravity 与 Codex 复用共享 `.agents/skills`，Antigravity Finish 入口为 `.agents/skills/guru-finish-work/SKILL.md`），严禁使用 `test_verify_trellis_upgrade_contract.py` 的 stale 禁用短语 `"all four platforms"` 或 `"exactly four overlay files"`，并保留 `Retired Task Publication/Finalization` 历史段原文。
  4. `trellis/presets/guru-team/ownership/upstream-ownership.json`（L4）、`upstream-ownership.schema.json`（L27 `const`）与 `trellis/presets/guru-team/scripts/python/validate_upstream_ownership.py`（L53 `TARGET_TRELLIS_CLI`）仍固定为 `"0.7.0-castbox.4"`，而 `trellis/guru-team-extension.json`、`trellis/presets/guru-team/source/trellis-source.json` 与 `.trellis/guru-team/extension.json` 均为 `"0.7.0-castbox.6"` → 目标：三件套在 Schema `4.0` 上原位原子对齐为 `"0.7.0-castbox.6"`，保持 22 平台 `inventory_source`／`inventory_sha256` 与历史夹具不变。
  5. `trellis/presets/guru-team/README.md`（L360–368）记录了 `.14` / `0.7.0-castbox.6` 与 `Trellis #72`，尚未记录 `castbox/Trellis#75`（PR `#77`/`#78`）跨平台 Hook 能力 → 目标：在 L360–364 增补简洁能力摘要与文档指针（不另存 SHA/CI 表、不复制 `actual prelude` 正文）。
- **不改边界**：不修改历史归档、`docs/architecture/README.md`、`docs/architecture/05-gaps/current-to-target.md`、`docs/architecture/adr/README.md`、既有历史贡献、`docs/requirements-design-test-contributions/*`、旧版本测试夹具、无关历史债（`guru-verify-extension-installation/runtime/owner.py` L1950–1977）或主 checkout `/Users/wumengye/Documents/GoProjects/guru-trellis`。

## 3. 来源设计处置（唯一）

| 来源 locator 与条款 | 原承诺 | 处置 | 具体正文落点 | 理由 | 影响 | 上游处置 |
| --- | --- | --- | --- | --- | --- | --- |
| `docs/architecture/06-governance/change-contract.md` §`当前知识和通用源的项目读取关系`（L92） | 核心不变量、行为契约与强制规则置于文档首部 Primacy Zone，来源背景与批次整合说明移至文末 | `retain` | `docs/architecture/contributions/994-historical-drift-review-execution-primacy/proposed/docs/architecture/04-integrations/review-execution.md`（提交前 `final_integration` 写入 `docs/architecture/04-integrations/review-execution.md`） | 消除 `#734` 验收遗留唯一 P3，确保独立审查者首读即见 `## 责任与顺序` 与 `actual prelude` 不变量 | 仅调换章节顺序与补充 `#994` provenance，零规范条款增删 | 无需上游改动 |
| `docs/architecture/adr/antigravity-default-platform.md` §`决定` | 无参数新安装与 `guru-trellis` dogfood 默认平台为 `Antigravity, Claude, Codex, and Cursor`（4 平台），保留两层平台 authority 与 22 平台 inventory | `retain` | `proposed/docs/architecture/01-current/system.md`（`ARCH-CUR-002`/`035`）、`.trellis/spec/preset/{installer,overlay-guidelines}.md`、`check-dogfood-overlay-drift.sh` L14、`test_verify_trellis_upgrade_contract.py` L288/293 | 收敛 `#antigravity-default-platform` 未覆盖的残余三平台文档与帮助文案；`ARCH-CUR-035` 保留 `#452` 历史事实并加注演进 | 零运行时/安装器行为变更，与现有 `apply_guru_team_trellis_preset.py` 及 `upstream-ownership.json` 的 4 平台 dogfood 事实一致 | 无需上游改动 |
| `trellis/guru-team-extension.json` 与 `trellis/presets/guru-team/source/trellis-source.json`（`target_trellis_cli=0.7.0-castbox.6`，`313ff7a0`） | 当前目标 CLI/Core 为 `0.7.0-castbox.6`，包含 `castbox/Trellis#75`（PR `#77`/`#78`）跨平台 Hook 能力 | `retain` | `trellis/presets/guru-team/ownership/upstream-ownership.{json,schema.json}`、`validate_upstream_ownership.py` L53、`trellis/presets/guru-team/README.md` L360–368 | 消除源仓 ownership 三件套 `0.7.0-castbox.4` 版本漂移并在 preset README 补全 `#75` 能力索引 | 仅影响源仓只读校验与 README 文档，不改业务仓安装产物或历史夹具 | 无需上游改动 |
| `issue:castbox/guru-trellis#994`（`R994-04` 关于 `guru-upgrade-tools` 同步 dogfood 的条件说明） | 同步 canonical 改动至 dogfood 与 `.trellis/guru-team/extension.json` | `change` | 本节与第 4、6 节、实施步骤 `S5` | 经实查（与独立 `candidate_assessment` 核实），本批全部改动文件均不位于受管投影源（`trellis/workflows/guru-team/`、`trellis/skills/guru-team/`、`trellis/presets/guru-team/overlays/`、`trellis/presets/guru-team/spec/workflow/`），`.trellis/guru-team/extension.json` 已为 `0.7.0-castbox.6` 且无 `upstream-ownership` 字段；直接以只读校验验证零漂移是最短直接路径，避免制造无实质变化的 dogfood 写入 | 仅当实施中发现任何受管投影源实际变更时才触发 `guru-upgrade-tools`；否则直接通过 `check-upstream-ownership.sh`、`check-dogfood-overlay-drift.sh` 与 `check-skill-packages.sh --mode installed` 证明 dogfood 与 manifest 一致 | 无需上游改动 |

## 4. 模块、职责与设计取舍

1. **Architecture Baseline 维护面（`guru-maintain-architecture-baseline` 单写）**：
   - 负责对象：`docs/architecture/contributions/994-historical-drift-review-execution-primacy.md` 及其 `proposed/docs/architecture/{04-integrations/review-execution.md,01-current/system.md}`。
   - 职责边界：Planning 与 Phase 2 只修改隔离贡献；工程验证完成后、提交前由原 Architecture owner 经 `delivery_promotion(stage=final_integration)` 写入并逐份读回两份共享基线（`integrated_pending_review`）。
2. **源仓 Ownership 只读校验三件套**：
   - 负责文件：`trellis/presets/guru-team/ownership/upstream-ownership.json`、`trellis/presets/guru-team/ownership/upstream-ownership.schema.json`、`trellis/presets/guru-team/scripts/python/validate_upstream_ownership.py`。
   - 设计取舍：在 Schema `4.0` 原位对齐 `target_trellis_cli="0.7.0-castbox.6"`，不升版 Schema `5.0`，不增双版本分支，不改 22 平台 `inventory_source`／`inventory_sha256`（与 `candidate_assessment` 一致）。
3. **本仓 Preset 规范、Drift 帮助文案与 Preset README**：
   - 负责文件：`.trellis/spec/preset/installer.md`、`.trellis/spec/preset/overlay-guidelines.md`、`trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh`、`trellis/presets/guru-team/README.md`，以及文档权威回归断言 `trellis/presets/guru-team/scripts/python/test_verify_trellis_upgrade_contract.py`（L288/293）。
   - 设计取舍：仅修补活跃四默认平台表述与 `#75` 能力摘要；不触碰 `Retired Task Publication/Finalization` 历史段；`README.md` 引用 `source/trellis-source.json` 与 `docs/architecture/04-integrations/review-execution.md`，不复制 `actual prelude` 正文，也不另建 SHA/CI 表。
   - **最短直接路径检查（无无故 dogfood 写入）**：上述文件均不在 `MANAGED_ASSET_PATHS` 或 `trellis/workflows/guru-team/`、`trellis/skills/guru-team/`、`trellis/presets/guru-team/overlays/`、`trellis/presets/guru-team/spec/workflow/` 内，不触发无实质差额的 `guru-upgrade-tools` 写入；若实施中实际触及受管投影源，则严格按 `guru-upgrade-tools` 完整合同同步。

## 5. 接口与数据

- **Public Skill API / Typed Exits / Installed Manifest**：全部保持不变（0 个新增或变更的 Skill ID、exit、runtime 命令或 `.trellis/guru-team/extension.json` 字段）。
- **源仓只读校验契约**：`upstream-ownership.schema.json` 与 `upstream-ownership.json` 保持 `schema_version="4.0"` 与原 10 个顶层键，仅 `target_trellis_cli` 常量与实例值由 `"0.7.0-castbox.4"` 原子更新为 `"0.7.0-castbox.6"`，`validate_upstream_ownership.py` 的 `TARGET_TRELLIS_CLI` 同步更新为 `"0.7.0-castbox.6"`；传入不匹配的 `target_trellis_cli` 时继续通过既有结构化错误列表返回 `status="error"`。
- **CLI Help 输出**：`check-dogfood-overlay-drift.sh --help` L14 输出由 `Claude/Codex/Cursor` 更新为 `Antigravity/Claude/Codex/Cursor`，退出码 `0` 与原有校验顺序不变。

## 6. 执行顺序、正常分支与结构化错误返回

本批采用无状态、最短直接线性完成路径，不新增任何并发控制、锁、幂等键、账本、调用预算、多级 fallback 或自造加解密/签名机制：

1. 修改源仓 ownership 三件套的 `target_trellis_cli` 为 `"0.7.0-castbox.6"`；
2. 修改 `check-dogfood-overlay-drift.sh` L14 usage 文案为 `Antigravity/Claude/Codex/Cursor`；
3. 修改 `.trellis/spec/preset/installer.md`、`.trellis/spec/preset/overlay-guidelines.md` 及 `test_verify_trellis_upgrade_contract.py` L288/293，对齐四默认平台表述并避开 stale 禁用短语、保留历史 Retired 段；
4. 在 `trellis/presets/guru-team/README.md` L360–364 补记 `castbox/Trellis#75`（PR `#77`/`#78`）跨平台 Hook 能力摘要；
5. 运行全部定向校验与受影响单元测试（`check-upstream-ownership.sh`、`check-dogfood-overlay-drift.sh`、`test_upstream_ownership.py`、`test_verify_trellis_upgrade_contract.py`、`test_apply_guru_team_trellis_preset.py`、`test_434_workflow_prose.py`、`check-skill-packages.sh` source+installed、`verify_dogfood_platform_selection.py`、`git diff --check`）；若发现受管资产变动或漂移则按 `guru-upgrade-tools` 合同同步，否则确认 0 drift / 0 sidecar；
6. 调用原 Architecture owner `delivery_promotion(stage=final_integration)` 一次性写入并逐份读回 `docs/architecture/04-integrations/review-execution.md` 与 `docs/architecture/01-current/system.md`（状态 `integrated_pending_review`），再复核 `git diff --check` 与精确字节。

- **业务拒绝与错误分支**：`validate_upstream_ownership.py` 遇 `target_trellis_cli` 不匹配或 schema 违背时返回结构化 `{"status":"error","errors":[...]}` 与非零退出码；`test_verify_trellis_upgrade_contract.py` 遇 stale 短语或缺失四平台权威短语时失败阻断。

## 7. 真实兼容、事务衔接与切片集成（按需）

单一直接路径完成，无需额外恢复、迁移或兼容层。依据：
- `upstream-ownership` 为源仓只读校验文件，不存在已发布的外部业务仓运行时消费者，历史旧版本测试夹具继续原样保留；
- 两份共享 Architecture Baseline 沿用既有 `guru-maintain-architecture-baseline` 单写 `final_integration` 事务与提交后独立 committed Review 契约；
- 本批为全量 D1，无跨 Delivery 切片衔接。

## 8. 验证设计

遵循 `.trellis/spec/workflow/quality-guidelines.md#test-and-validation-value`，以消费者可观察行为与校验结果为准，不在测试中对业务配置 key/value 本身堆叠硬编码断言，亦不引入无因完整多平台 Throwaway/Release 矩阵：

| 验证 ID | 对应需求 / AC | 测试层 | 入口与输入 | 预期观察 | 证据限制与未验证边界 |
| --- | --- | --- | --- | --- | --- |
| `V994-01` | `R994-03` / `AC-994-03` | 确定性源仓 ownership 校验 + 回归单测 | `check-upstream-ownership.sh --repo . --json`；`unittest` 运行 `test_upstream_ownership.py` | 返回 `status="ok"`、`target_trellis_cli="0.7.0-castbox.6"`、`descriptor_count=22`、`dogfood_platforms=["antigravity","claude","codex","cursor"]`、`errors=[]`；单测全通过 | 仅证明当前源仓校验与回归夹具通过，不证明外部业务仓升级 |
| `V994-02` | `R994-02` / `AC-994-02` | 确定性漂移校验 + 规范/文案回归单测 | `check-dogfood-overlay-drift.sh --repo .`、`check-dogfood-overlay-drift.sh --help`；`unittest` 运行 `test_verify_trellis_upgrade_contract.py`、`test_apply_guru_team_trellis_preset.py`、`test_434_workflow_prose.py` | drift 检查退出 0、`--help` 显示 `Antigravity/Claude/Codex/Cursor`、四平台文档权威与既有回归单测全通过、未命中 stale 短语 | 仅证明源仓规范、帮助输出与受影响单测通过 |
| `V994-03` | `R994-04` / `AC-994-04` | 确定性包与平台投影校验 | `check-skill-packages.sh --root . --mode source --json`、`--mode installed --json`、`verify_dogfood_platform_selection.py --repo . --json` | `status="ok"`，0 conflicts，0 sidecars，dogfood 四平台一致，README `#75` 能力摘要已就位且未复制 `actual prelude` 正文 | 不覆盖完整多平台 Throwaway installer / Release 矩阵、npm/tag 发布或真实 IDE 端到端会话 |
| `V994-04` | `R994-01`、`R994-02` / `AC-994-01`、`AC-994-02` | Architecture `final_integration` 读回 + 文本检查 | 原 Architecture owner 写入并读回 `review-execution.md` 与 `system.md`；`git diff --check` | `review-execution.md` 标题后紧跟 `## 责任与顺序` 与 `actual prelude` 不变量、文末保留完整 `## 适用来源与整合边界`；`system.md` 仅更新 `ARCH-CUR-002` 与 `ARCH-CUR-035` 后继注记；零空白/冲突错误 | 整合状态为 `integrated_pending_review`，`reviewed_promoted` 仍待 `TaskCommit` 后独立 committed Review |

- **证据充分停止条件**：`V994-01..V994-04` 全部一次通过且 `git status` 仅包含本批预期写集时，停止新增实验并进入 Phase 3 提交预览。

## 9. Canonical 引用、本轮差额与实际未决项

- **Architecture Baseline**：
  - `docs/architecture/04-integrations/review-execution.md`（Primacy Zone 重排）与 `docs/architecture/01-current/system.md`（`ARCH-CUR-002`/`035` 四平台演进对齐）→ 由隔离贡献 [994-historical-drift-review-execution-primacy.md](../../../../../../docs/architecture/contributions/994-historical-drift-review-execution-primacy.md) 与两份完整 proposed leaves 承接，不新增 ADR，不改共享导航或 GAP；提交前由原 Architecture owner `final_integration` 整合，提交后由独立 committed Review 判定 `reviewed_promoted`。
- **RDT Current Units**：`docs/{requirements,design,test}/current/native-compatibility.md` 已在 `#734` gen-1 完整记录四默认平台与 `0.7.0-castbox.6`，本次不新增或修改 R/D/T 业务行为语义，归类为 `no_docs_update_needed`（详见 `implement.md` §6）。
- **Preset / Spec Canonical**：`.trellis/spec/preset/{installer.md,overlay-guidelines.md}`、`trellis/presets/guru-team/ownership/upstream-ownership.{json,schema.json}`、`trellis/presets/guru-team/scripts/python/validate_upstream_ownership.py`、`trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh`、`trellis/presets/guru-team/README.md`、`trellis/presets/guru-team/scripts/python/test_verify_trellis_upgrade_contract.py`。
- **实际未决项**：无阻塞实施或规划审批的未决问题。
