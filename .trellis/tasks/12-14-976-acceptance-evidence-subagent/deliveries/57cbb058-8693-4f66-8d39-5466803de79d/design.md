# D2 #976 验收后三项 P2 修复 设计

## 1. 设计目标、需求承接与内容基线

- **需求承接**：本设计全量承接本批 [D2 PRD](prd.md) 的 `REQ-06`、`REQ-07`、`REQ-08`、`REQ-05`、`SC-D2-01..SC-D2-03` 与 `AC-05..AC-07`/`AC-04`。
- **Development Baseline 与固定范围**：
  - `development baseline B` = `b87c24257461109d611225a2159049a0890bf759`（`origin/main`，由 `guru-sync-base` 与 `guru-reactivate-task` 固定）。
  - Planning 观测点 `H0 = b87c24257461109d611225a2159049a0890bf759`。
  - 提交后由原实施协调者通过 `construct-delivery-candidate.sh` 与 `delivery.py begin-check` 绑定固定 `B..H` 业务内容集合，提交独立完整 `guru-review-branch` 审核。
- **Architecture 阶段适用基线与候选评估结论**：
  - Architecture Baseline：`docs/architecture/README.md`（`guru-trellis-architecture`）
  - Design Constitution：`docs/architecture/00-foundation/design-constitution.md`（`guru-trellis-design-constitution-v1`）
  - Change Contract：`docs/architecture/06-governance/change-contract.md`
  - 独立 Architecture `candidate_assessment` 结论：`baseline_current` / `no_architecture_impact`（`freshness_identity=sha256:0b006e7e34270b14c7d4f5bd2913453a882dd7021be894b2f2e946296c033cca`）。不修改 `docs/architecture/`，不创建空 contribution 或 ADR。

## 2. 当前系统、边界与目标差额

- **前序交付**：generation 0 D1（PR `#980`，合并提交 `cec3a54dba33965256d3bae07655d347e5aa3df3`）已交付 `REQ-01..REQ-05`。
- **现状与目标差额**：
  1. `trellis/presets/guru-team/spec/workflow/workflow-contract.md`（L579–582）与 `trellis/workflows/guru-team/workflow.md`（L553）：当前运行态原始证据路径写为 `.trellis/.runtime/guru-team/<task-id>/evidence/`，在 `.trellis/.runtime/guru-team/` 顶级命名空间下与既有控制子目录（`python/`、`owner-checkpoints/`、`task-commit-plans/`、`tools-upgrade/`、`evals/` 等，均属 `ARCH-CUR-045` 合法 `TaskId`）存在结构冲突，且依赖不可强制执行的碰撞警告。**目标**：改为独立子前缀 **`.trellis/.runtime/guru-team/evidence/<task-id>/`** 并移除不可执行的碰撞警告。
  2. `trellis/presets/guru-team/spec/workflow/quality-guidelines.md#failure-attribution-and-infrastructure-limits`（L546–568）：当前缺少 `#734` R3 中既未退役也未落地的两条正常非防御条款。**目标**：补齐（a）查看既有日志与观察后仍无法分类的验收失败，作为可能产品故障交回原 owner 进行有界诊断并说明预计投入；（b）真正修复测试设施机制本身的改动保留其适用正确性与根因判断，不能按文件路径一律豁免。
  3. `trellis/presets/guru-team/spec/workflow/workflow-contract.md`（L935–937、L954）与 `trellis/presets/guru-team/spec/workflow/quality-guidelines.md`（L88、L1858）：直接编辑的两份文件中这四处仍残留过期 3 平台 dogfood 措辞。**目标**：统一对齐当前 4 平台 dogfood 集合（`Antigravity, Claude, Codex, and Cursor` / `four-platform dogfood`，与 `ADR-ANTIGRAVITY-DEFAULT-PLATFORM` 及 `ARCH-DOM-020` 一致），不触动 `quality-guidelines.md` 中其余特定历史测试段落（L1372、L1413、L1706）。
  4. **Dogfood 与 4 平台投影**：通过 `guru-upgrade-tools`（`install` + `local_candidate`）同步 `.trellis/workflow.md`、`.trellis/spec/workflow/{quality-guidelines,workflow-contract}.md`、`.trellis/guru-team/extension.json` 与 `antigravity`/`claude`/`codex`/`cursor` 4 平台受管投影。
  5. **RDT SSOT 单元**：保留 gen-0 隔离贡献（`docs/requirements-design-test-contributions/976-acceptance-evidence-subagent/`）及 `#734` 历史贡献不变，新建 gen-1 隔离贡献 `docs/requirements-design-test-contributions/976-acceptance-evidence-subagent-gen1/`，经原 RDT owner 按 `delta_first` 更新 `docs/{requirements,design,test}/current/{task-delivery-lifecycle,behavior-validation-method}.md`。
- **不改边界**：不修改上游 `castbox/Trellis`；不改动 `/Users/wumengye/Documents/GoProjects/guru-trellis` 或 `/Users/wumengye/Documents/GoProjects/Trellis`；不新增 Skill、public DTO、schema、runtime 或生命周期阶段；不改动 `docs/architecture/`；不引入重跑预算、轮询阶梯或并发锁；不重开 Issue `#976`。

## 3. 来源设计处置（唯一）

| 来源 Locator / 条款 | 原承诺 | 处置 | 具体正文落点 | 理由 | 影响 | 上游处置 |
| --- | --- | --- | --- | --- | --- | --- |
| `#734` 验收 P2-1 / `ARCH-CUR-045` | 消除 `.trellis/.runtime/guru-team/<task-id>/evidence/` 与顶级控制子目录命名空间冲突，移除不可强制执行碰撞警告 | `retain` | `trellis/presets/guru-team/spec/workflow/workflow-contract.md`（L579–582）与 `trellis/workflows/guru-team/workflow.md`（L553）及 RDT `task-delivery-lifecycle.md` | 统一改用独立子前缀 `.trellis/.runtime/guru-team/evidence/<task-id>/`，继续受 `.gitignore`、`reviewed_content.py` 与 preset 排除规则覆盖 | 结构化隔离全部合法 `TaskId`，零运行态脚本改动 | 无变更，完全保留 |
| `#734` R3 / 验收 P2-2 | 补齐“仍无法分类时作为可能产品故障交原 owner 有界诊断并告知预计投入”与“测试设施机制本身修复保留适用正确性与根因判断、不按文件路径豁免”两条正常非防御条款 | `retain` | `trellis/presets/guru-team/spec/workflow/quality-guidelines.md#failure-attribution-and-infrastructure-limits`（L546–568）及 RDT `behavior-validation-method.md` | 落在既有单一权威小节，严守无预算/阶梯/锁边界 | 完整承接 `#734` R3 正常行为要求 | 无变更，完全保留 |
| `#734` 验收 P2-3 / `ADR-ANTIGRAVITY-DEFAULT-PLATFORM` / `ARCH-DOM-020` | 更新直接编辑两份文件中 4 处过期 3 平台 dogfood 措辞为 4 平台 | `retain` | `workflow-contract.md`（L935–937、L954）与 `quality-guidelines.md`（L88、L1858） | 对齐已生效的四默认平台架构，不触动历史测试段落（L1372/L1413/L1706） | 消除当前合同内部平台数量矛盾 | 无变更，完全保留 |
| `AGENTS.md §6–§7` & `Validation Scope Ownership` | 经 `guru-upgrade-tools` 同步 dogfood 与 4 默认平台投影并做定向验证 | `retain` | 本设计第 8 节与 `implement.md` 第 2–3 节 | 保证 canonical/dogfood/4 平台一致、零 sidecar、不扩为完整 Throwaway 矩阵 | 最小充分验证 | 无变更，完全保留 |

## 4. 模块、职责与设计取舍

1. **规范单写落点**：
   - `workflow-contract.md`：更新 L579–582 路径为 `.trellis/.runtime/guru-team/evidence/<task-id>/` 并删除“without colliding with existing runtime control subdirectories”；更新 L935–937 为 `the guru-trellis dogfood set is Antigravity, Claude, Codex, and Cursor`、L954 为 `four-platform dogfood drift`。
   - `workflow.md`：更新 L553 括号内路径引用为 `.trellis/.runtime/guru-team/evidence/<task-id>/`。
   - `quality-guidelines.md`：在 `Failure attribution and infrastructure limits` 末段紧邻因果纪律处追加两条精炼英文条款（遵循 `clear-technical-writing.md` GTW-001..GTW-012）；更新 L88 为 `Antigravity/Claude/Codex/Cursor equality`（或 `four-platform dogfood equality (Antigravity, Claude, Codex, and Cursor)`）、L1858 为 `four-platform dogfood drift`。
2. **关键取舍**：
   - **取舍 A（新建 gen-1 独立 RDT 贡献目录 vs 修改 gen-0 历史贡献）**：遵循独立 Architecture `candidate_assessment` 建议，保留 gen-0 贡献 `976-acceptance-evidence-subagent/` 为不可变历史来源，新建 `docs/requirements-design-test-contributions/976-acceptance-evidence-subagent-gen1/` 承接本代增量并经原 RDT owner 整合至 `docs/{requirements,design,test}/current/{task-delivery-lifecycle,behavior-validation-method}.md`。
   - **取舍 B（`guru-upgrade-tools` `local_candidate` 同步）**：使用 `/Users/wumengye/Documents/GoProjects/Trellis/packages/{cli,core}`（只读读取，绝不修改该目录）以 `local_candidate` 模式同步 dogfood（含 `.trellis/workflow.md`、`.trellis/spec/workflow/*`、`extension.json` 与 4 平台投影），如实披露 `unverified=[formal_fork_source_lock]`。

## 5. 接口与数据

- **无新增或变更的公共 API、Skill Interface、schema、typed exit 或运行态脚本**。
- 运行态原始证据路径统一为 `.trellis/.runtime/guru-team/evidence/<task-id>/`，位于既有 `.trellis/.runtime/` 排除根目录之下（已被 `.gitignore`、`reviewed_content.py`、`apply_guru_team_trellis_preset.py` 排除）。

## 6. 状态、顺序、正常与失败流程

1. 修订三份 canonical 文件（`workflow-contract.md`、`workflow.md`、`quality-guidelines.md`）。
2. 通过 `guru-upgrade-tools`（`preview` → `prepare` → `invoke`，`local_candidate`）在隔离 worktree 内同步 `.trellis/workflow.md`、`.trellis/spec/workflow/*`、`.trellis/guru-team/extension.json` 与 4 个默认平台投影。
3. 运行定向工程检查（`cmp`、零 sidecar、`.codex/skills/`、`check-skill-packages.sh --mode source/installed`、`check-upstream-ownership.sh`、`check-dogfood-overlay-drift.sh`、受管 Python 单测）。
4. 通过原 RDT owner（`guru-maintain-requirements-design-test-ssot`）创建 `976-acceptance-evidence-subagent-gen1/` 贡献并执行 `task_impact_sync(stage=phase2)` → `promotion(stage=final_integration)` 更新两份 current 单元三层文档并完整回读。
5. 经 `guru-create-task-commit` 创建本地提交，经 `construct-delivery-candidate.sh` + `delivery.py begin-check` 绑定固定 `B..H`，派发独立 `guru-review-branch`（含提交后 Architecture 评估）→ Architecture `publication` → `guru-publish-task-delivery` 发布面向 `main` 的 Ready PR（`Refs #976`），等待三平台 `Targeted native CI` 全绿后停在 PR 合并前。

## 7. 恢复、兼容、迁移与集成

- **向后兼容**：仅修正规范文档路径命名空间、补齐遗漏条款与对齐四平台措辞，无数据格式迁移，不破坏任何既有章节锚点、Skill 或测试合同。
- **前后 Delivery 集成**：在 gen-0 D1（PR `#980`）落地成果上增量收敛，与当前 `origin/main@b87c24257` 完全对齐。

## 8. 验证设计

| 验证 ID | 对应要求 / AC | 层级与方式 | 入口与输入 | 预期可观察结果 | 证据边界 |
| --- | --- | --- | --- | --- | --- |
| VAL-D2-01 | REQ-06..REQ-08 / AC-05..AC-07 | AI 独立语义与写作审核 | 通读三份 canonical 文件与 6 份 RDT current 文件完整 diff，对照 `#734` R3、`ARCH-CUR-045`、`ADR-ANTIGRAVITY-DEFAULT-PLATFORM`、`clear-technical-writing.md` | 三项 P2 修复完整准确、无防御性扩张、未误改历史段落 | 静态检查不能替代语义审核，由 Phase 3 独立 reviewer 复核 |
| VAL-D2-02 | REQ-05 / AC-04、AC-07 | 确定性包、归属、漂移与卫生检查 | `cmp` 3 组 canonical/dogfood、`check-skill-packages.sh --mode source/installed`、`check-upstream-ownership.sh --repo . --json`、`check-dogfood-overlay-drift.sh --repo .`、`git diff --check`、递归 `*.new`/`*.bak` 扫描、`.codex/skills/` 检查 | 全部退出码 0，41 active packages / 122 commands，4 默认平台投影零漂移、零 sidecar、`.codex/skills/` 洁净 | 不覆盖完整多平台 Throwaway 升级/Release 矩阵 |
| VAL-D2-03 | REQ-05 / AC-04、AC-07 | 受管 Python 定向单测 + GitHub `Targeted native CI` | `test_dogfood_platform_selection.py`、`test_tools_only_installer.py`、`test_upstream_ownership.py` 与 PR 触发的三平台 `Targeted native CI`（`ubuntu-24.04`、`macos-15`、`windows-2025`） | 全部单测与 3/3 CI 通过 | `formal_fork_source_lock` 与真实多平台 Agent 对照实验记为未验证边界 |

## 9. Canonical 引用、本轮差额与实际未决项

- **RDT SSOT**：新建 `docs/requirements-design-test-contributions/976-acceptance-evidence-subagent-gen1/` 并更新 `docs/{requirements,design,test}/current/{task-delivery-lifecycle,behavior-validation-method}.md`。
- **Architecture Baseline**：独立 `candidate_assessment` 判定 `no_architecture_impact`（`no_change`），待 `final_plan` 复核。
- **实际未决项**：无。
