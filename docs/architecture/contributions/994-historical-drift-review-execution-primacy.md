# `#994` 历史平台/CLI 漂移修复与 `review-execution.md` 首部注意力重排：Architecture 候选贡献

Identity：`architecture-contribution-994-historical-drift-review-execution-primacy`；状态：`proposed`。归属 Task `994-historical-drift-review-execution-primacy/g0`、Delivery `eb8342be-f2da-4a9d-8873-f9efd1e47abe`。用于当前 `final_plan` 独立评估、工程验证后提交前原 Architecture owner 的 `final_integration`／读回与提交后固定 `B..H` 独立 committed Review；本文件保持 `proposed` 状态，不构成 shared-current，也不宣称实现、测试或发布已通过。

## 固定 Authority 与评估依据

- **固定 Before Authority**：Git `36d88b0afa304240de2d0008063cf309ccdde72d` 下的 `docs/architecture/`；`baseline=guru-trellis-architecture`、`constitution=guru-trellis-design-constitution-v1`、`change_contract=guru-trellis-architecture-change-contract-v1`。
- **独立 `candidate_assessment` 结论**（`3df58d89-2f83-443e-9743-a6f03d28b66d`）：`exit_id=baseline_current`、`impact_kind=architecture_impact`、`change_path=target_native`、`adr.required=false`、`freshness_identity=sha256:f804ecc8165751180f8b85242664919b42a9076e906a28ddcf2ee42068f3e7f3`。
- **沿用决策（不新增 ADR）**：`ADR-005`、`ADR-009`、`ADR-ANTIGRAVITY-DEFAULT-PLATFORM`、`ADR-KNOWLEDGE-NAVIGATION-ISOLATION`、`ADR-POSTCOMMIT-INDEPENDENT-REVIEW`、`ADR-EXPLICIT-REVIEW-OBJECT`，以及 `docs/architecture/06-governance/change-contract.md`（`#986` 首尾注意力规则）。
- **两份完整 proposed leaves（严格 leaf-only，不改共享导航或 GAP）**：
  1. [review-execution.md](994-historical-drift-review-execution-primacy/proposed/docs/architecture/04-integrations/review-execution.md) → 对应整合目标 `docs/architecture/04-integrations/review-execution.md`。
  2. [system.md](994-historical-drift-review-execution-primacy/proposed/docs/architecture/01-current/system.md) → 对应整合目标 `docs/architecture/01-current/system.md`。
- **不改共享文件**：不修改 `docs/architecture/README.md`、`docs/architecture/05-gaps/current-to-target.md`、`docs/architecture/adr/README.md` 或任何既有历史隔离贡献文件。

## 目标演进、方案比较与重评条件

1. **`docs/architecture/04-integrations/review-execution.md` 首部注意力重排**：按 `change-contract.md` L92 的 Primacy Zone 原则，将 `## 责任与顺序`、`### 跨仓通用子代理 Hook actual prelude 不变量`、`## 最小写集与单写` 与 `## 失败与恢复` 置于文档标题与 Identity 元数据之后的首部区域；将 `## 知识与证据边界` 与 `## 适用来源与整合边界` 移至文末，100% 保留 `#929` 与 `#734` gen-1 全部规范条款、条件、否定、例外、重评条件、 provenance 与观察截止。
2. **`docs/architecture/01-current/system.md` 四默认平台演进对齐**：
   - `ARCH-CUR-002`：将平台投影表述从 `Shared/Codex/Claude/Cursor` 对齐为 `Shared/Antigravity/Codex/Claude/Cursor`；
   - `ARCH-CUR-035`：完整保留 `#452` 原始历史三平台默认与 `EVD-033` 证据归属，仅在文末追加窄后继注记，明确现已由 `ADR-ANTIGRAVITY-DEFAULT-PLATFORM` 演进为 `Antigravity/Claude/Codex/Cursor` 四默认平台与 dogfood 选择，两层平台 authority 与 22 平台 inventory 保持不变。
3. **非 Architecture Baseline 配套对齐边界（同批 `target_native`）**：
   - `upstream-ownership.{json,schema.json}` 与 `validate_upstream_ownership.py` 作为仅源仓只读校验资产，在 Schema `4.0` 上原位对齐 `target_trellis_cli`（`0.7.0-castbox.4` → `0.7.0-castbox.6`），保留 22 平台 `inventory_source`／`inventory_sha256` 与全部历史测试夹具；
   - `.trellis/spec/preset/{installer,overlay-guidelines}.md`、`check-dogfood-overlay-drift.sh` usage 与 `trellis/presets/guru-team/README.md` 同步收敛四平台默认表述与 `castbox/Trellis#75` 跨平台 Hook 能力索引（不复制 `actual prelude` 正文）。

**方案取舍**：
- **采用 Schema `4.0` 原位对齐而非升版 `5.0` 或双版本兼容分支**：`upstream-ownership` 仅服务源仓只读校验，不安装进业务仓库且未改动任何顶层键、类型或 22 平台契约；升版或双版本分支无真实消费者，违背 `minimum-necessary-complexity`。
- **采用 `ARCH-CUR-035` 保留原文加窄后继注记而非覆盖 `#452` 历史事实**：兼顾历史证据保真与当前四平台准确导航，避免读者误以为三平台仍为现行默认。
- **否决直接编辑共享基线或新增 ADR**：严格遵守 `ADR-KNOWLEDGE-NAVIGATION-ISOLATION` 与 `ADR-POSTCOMMIT-INDEPENDENT-REVIEW`，沿用 6 份既有 ADR，不制造无谓决策文档或导航变更。

**重评条件**：若默认平台集合、上游 `AI_TOOLS` 22 平台契约、`upstream-ownership` 暴露为已安装运行时消费面，或独立审查首读隔离／首尾注意力规则发生变更，原 Author 与 Architecture owner 须重新评估。

## 项目检查九关注点（`guru-trellis-architecture-change-concerns-v1`）

| 关注点 | 本批判断（`applicable` / `not_applicable` 与依据） |
| --- | --- |
| `authority-binding` | `applicable`：Planning 绑定 `guru-maintain-architecture-baseline:planning:3.0`（`candidate_assessment` 与 `final_plan`），非 Planning 整合与提交后判定绑定 `6.0`（Delivery `4.0`）；绑定固定 before authority Git `36d88b0afa304240de2d0008063cf309ccdde72d` 下的 `guru-trellis-architecture`、`guru-trellis-design-constitution-v1` 与 `guru-trellis-architecture-change-contract-v1`。 |
| `constitution-binding` | `applicable`：绑定 `docs/architecture/00-foundation/design-constitution.md`（`guru-trellis-design-constitution-v1`、`current`）；实际命中 `concept-semantic-completeness`（消除过时三平台与 `.4` 漂移）、`cohesion-change-isolation`（leaf-only 隔离贡献与单写整合）、`minimum-necessary-complexity`（Schema `4.0` 原位对齐、不升 `5.0`、不复制 `actual prelude` 正文）与 `debt-one-way-convergence`（`target_native` 直接收敛四平台与 `.6`）。 |
| `boundary-and-decision` | `applicable`：需求权威为 `issue:castbox/guru-trellis#994`、`ADR-ANTIGRAVITY-DEFAULT-PLATFORM#决定` 与 `change-contract.md#当前知识和通用源的项目读取关系`；目标边界为 `review-execution.md`、`system.md`（`ARCH-CUR-002`/`035`）、源仓 `upstream-ownership` 三件套、preset spec、drift usage 与 preset README；唯一路径 `target_native`；沿用 6 份既有 ADR，无决策冲突，无需新 ADR。 |
| `owner-and-single-writer` | `applicable`：原 Architecture maintenance owner 独占 `review-execution.md` 与 `system.md` 的提交前 `final_integration` 单写；`guru-maintain-architecture-baseline/references/contract.md` 继续独占 `actual prelude` 公共合同正文；preset README 仅作能力摘要与索引；源仓 `upstream-ownership` 三件套原子对齐。 |
| `compatibility-and-exit` | `applicable`：`target_native` 不引入 legacy adapter、dual-read 或兼容层；Schema `4.0` 仅源仓只读校验原位对齐 `0.7.0-castbox.6`，保留 22 平台 `inventory_source`／`inventory_sha256` 与全部旧版本历史测试夹具；全部 Public Skill Interface、typed exits、安装 manifest 与运行时命令保持不变。 |
| `gap-and-deviation` | `not_applicable`：本批不新增、不恶化也不关闭任何已登记架构 GAP（保留 `docs/architecture/05-gaps/current-to-target.md` 现状），不引入临时架构偏移。独立评估已披露既有无关历史债（`guru-verify-extension-installation/runtime/owner.py` L1950–1977 残留 `3.0`/`0.6.17` 校验），该历史债不属 `#994` 范围且不由本变更引入。 |
| `parallel-scope` | `applicable`：task-isolated 写集限定为本 Task 目录、`docs/architecture/contributions/994-historical-drift-review-execution-primacy*`、`.trellis/spec/preset/{installer,overlay-guidelines}.md`、`trellis/presets/guru-team/ownership/upstream-ownership.{json,schema.json}`、`trellis/presets/guru-team/scripts/python/validate_upstream_ownership.py`、`trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh`、`trellis/presets/guru-team/README.md` 及定向回归测试；共享基线 `review-execution.md` 与 `system.md` 仅在工程验证后、提交前由原 single-writer 整合；严禁修改共享 `docs/architecture/README.md`、既有历史贡献或主 checkout。 |
| `evidence-and-freshness` | `applicable`：绑定本 Delivery `design.md`、本隔离贡献与两份完整 proposed leaves 的当前字节身份；工程验证覆盖 `check-upstream-ownership.sh --repo . --json`、`check-dogfood-overlay-drift.sh --repo .`、`check-dogfood-overlay-drift.sh --help`、`test_upstream_ownership.py`、`test_verify_trellis_upgrade_contract.py`、`test_apply_guru_team_trellis_preset.py`、`test_434_workflow_prose.py`、`check-skill-packages.sh --root . --mode source/installed --json` 与 `git diff --check`，并诚实保留完整多平台 Throwaway/Release 矩阵与真实 IDE 会话端到端未验证边界。 |
| `review-and-promotion` | `applicable`：绑定本隔离贡献与两份完整 proposed leaves（`adr.required=false`）、固定 `before_authority`（Git `36d88b0afa304240de2d0008063cf309ccdde72d`）与 `expected_current_identity=guru-trellis-architecture`；生命周期严格按 `proposed`（本贡献保持 `proposed`）→ `integrated_pending_review`（工程验证后提交前经 `delivery_promotion(stage=final_integration)` 一次性写入并逐份读回两份共享基线）→ `reviewed_promoted`（`TaskCommit` 后经全新独立 reviewer 审查固定 committed range `B..H` 通过）。 |

本贡献当前仅为候选提案；实际实施、工程验证、共享基线整合与提交后独立 Review 均未由本文件宣称完成。
