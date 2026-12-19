# Delivery D1（全量）：收紧 preset 平台与运行时 Skill 投影白名单实施与验证计划

## 1. 输入与引用

- **整体范围**：`.trellis/tasks/12-19-1009-tighten-skill-projection-whitelist/prd.md`（已由 `accept_scope` 发布）
- **本批 PRD**：`.trellis/tasks/12-19-1009-tighten-skill-projection-whitelist/deliveries/d85b3c06-3a01-4b72-b4ae-68d1603257a1/prd.md`
- **本批 Design 与唯一来源设计处置**：`.trellis/tasks/12-19-1009-tighten-skill-projection-whitelist/deliveries/d85b3c06-3a01-4b72-b4ae-68d1603257a1/design.md`（第 3 节为 `SRC-ISSUE-1009-DESIGN` 唯一处置矩阵）
- **Architecture 候选结论与隔离贡献**：`candidate_assessment` 返回 `architecture_impact` / `target_native`；隔离贡献见 `docs/architecture/contributions/1009-skill-projection-whitelist.md` 与 `docs/architecture/contributions/1009-skill-projection-whitelist-adr.md`
- **实施与自检必读规范**：
  - `.trellis/spec/workflow/clear-technical-writing.md`（清晰技术写作）
  - `.trellis/spec/workflow/clean-design-and-anti-defensive-policy.md`（跨栈清洁设计与反防御）
  - `.trellis/spec/workflow/quality-guidelines.md#test-and-validation-value`（行为驱动验证边界）
- **起点**：`main` 基线 `40364cae77c470395903129b056552034e6fbea6`，工作区 `/Users/wumengye/Documents/GoProjects/guru-trellis-worktrees/12-19-1009-tighten-skill-projection-whitelist`，无前序 Delivery。

## 2. 有依赖顺序的步骤与文件责任

| 步骤 ID | 前置依赖 | 责任模块与文件 | 改动行为 | 完成观察 |
| --- | --- | --- | --- | --- |
| `S1` | 无 | `trellis/skills/guru-team/runtime/installed.py`、`trellis/presets/guru-team/scripts/python/skill_file_projection.py`、`trellis/presets/guru-team/scripts/python/skill_runtime_inventory.py` | 在 `installed.py` 实现纯函数 `filter_installed_package_files`（排除 `{"tests", "evals"}`）与 `filter_platform_public_files`（白名单 `SKILL.md`、`references/**`、`templates/**`、`agents/**`、声明的公共 `scripts/<wrapper>`）；删除 3 个 `PLATFORM_PACKAGE_*` 清单与 `PRIVATE_PROJECTION_ROOTS`；`installed.py` 增加对业务仓残留 `evals/`、`adapters/eval/`、`skill-eval*.schema.json`、`eval_runner.py` 的显式校验失败；`skill_file_projection.py` 单向导入复用 `installed.py` 规则函数；`skill_runtime_inventory.py` 移除 3 个特例清单与 `eval_runner.py` | Python 语法检查通过，零重复投影逻辑，`installed.py` 通过 `forbidden_kernel_values` AST 约束 |
| `S2` | `S1` | `trellis/presets/guru-team/scripts/python/preset_managed_inventory.py`、`trellis/presets/guru-team/scripts/python/apply_guru_team_trellis_preset.py`、`trellis/skills/guru-team/runtime/validate.py`、`trellis/workflows/guru-team/scripts/bash/discover-skill-evals.sh`、`trellis/workflows/guru-team/scripts/bash/run-skill-evals.sh`、`trellis/skills/guru-team/runtime/eval_runner.py`、`trellis/guru-team-extension.json` | 从 `CURRENT_SKILL_SHARED_SCHEMAS` 移除 17 个 `skill-eval*.schema.json`；将 `discover-skill-evals.sh` 与 `run-skill-evals.sh` 从 `MANAGED_ASSET_PATHS` 移至 `LEGACY_MANAGED_ASSET_HASHES`（含全部历史受管哈希）；`apply_guru_team_trellis_preset.py` 停止分发 `adapters`；`validate.py` 分离源码与安装内核清单并在 `platform_root` 复用 `filter_platform_public_files`；删除 eval bash 脚本已安装回退分支与 `eval_runner.py` `--mode installed` 分支；更新 `trellis/guru-team-extension.json` 标注 source-only 能力 | `check-skill-packages.sh --root . --mode source --json` 通过；`eval_runner.py --mode installed` 报错退出；`apply_guru_team_trellis_preset.py` 行数 `<= 3000` |
| `S3` | `S1` | `trellis/skills/guru-team/packages/*/{SKILL.md,references/**/*.md}` | 全量扫描并改写所有指向非平台目录资源（`schemas/`、`examples/`、`consumers/`、`interface.json`、`commands.json` 等）的 Markdown 链接与反引号裸路径，包内统一改写为 `.trellis/guru-team/skills/packages/<skill-id>/...`，共享目录统一改写为 `.trellis/guru-team/skills/consumers/...`；保留白名单内合法相对路径及源码加载说明 | 静态断链扫描 41 个 Skill 全部零断链，所有 `.trellis/guru-team/skills/...` 目标均存在 |
| `S4` | `S2` | `trellis/presets/guru-team/scripts/python/{verify_trellis_compatibility_matrix.py,verify_throwaway_python_routing.py,verify_installed_phase0_transcript.py,test_bytecode_hygiene.py,test_public_skill_examples.py,test_apply_guru_team_trellis_preset.py}`、`trellis/presets/guru-team/scripts/bash/verify-managed-python-runtime.sh` 及 `trellis/skills/guru-team/runtime/tests/` 受影响单测 | 收敛已安装 smoke 验证脚本解耦离线 `evals/`；移除 `verify-managed-python-runtime.sh` 目标仓 eval 调用；更新受影响单测并补充代表性干净安装、旧版升级无冲突清理、本地修改冲突保留及 `installed.py` 拒绝残留 eval 资产的测试 | 所有受影响单元测试与验证脚本通过 |
| `S5` | `S2`、`S3` | `.trellis/spec/preset/installer.md`、`trellis/presets/guru-team/spec/workflow/skill-package-contract.md`、`trellis/presets/guru-team/spec/workflow/companion-scripts.md` 及本仓 dogfood 副本 | 更新受管/本仓 Spec 中的白名单投影、运行时排除 `evals/` 与 eval 命令 source-only 描述；运行 `trellis/presets/guru-team/scripts/bash/apply.sh --repo .` 同步本仓 dogfood 副本 | `check-dogfood-overlay-drift.sh`、`validate_upstream_ownership.py`、`check-skill-packages.sh`（source + installed）全绿 |
| `S6` | `S4`、`S5` | Architecture & RDT `final_integration` 目标（`docs/architecture/04-integrations/distribution.md`、`docs/architecture/adr/skill-projection-whitelist.md` 及核对后的 `docs/{requirements,design,test}/current/codex-skill-distribution.md`） | 工程自检完成后、本地 `TaskCommit` 前，由原 Architecture 与 RDT maintenance owners 重读目标并整合读回（状态 `integrated_pending_review`），随后进入 `TaskCommit` 与独立 Branch Review | 真实 after 目标整合读回无漂移，准备就绪进入 `TaskCommit` |

## 3. 验证入口、输入与预期观察

| 验证 ID | 对应设计 / AC | 实际命令 / 入口 | 预期观察 | 未验证边界 |
| --- | --- | --- | --- | --- |
| `V1` | `design.md` §8 V1 / `AC-1` | 在干净临时 Git 仓库执行 `trellis/presets/guru-team/scripts/bash/apply.sh --repo <tmp> --platform claude --platform codex --platform cursor`，检查目录树并运行 `<tmp>/.trellis/guru-team/scripts/bash/check-skill-packages.sh --root <tmp> --mode installed --json` 与 `.agents/skills/guru-select-workflow-mode/scripts/invoke.sh` | 平台目录仅含白名单文件（`guru-orchestrate-issue-dag`/`sequence` 保留 `agents/openai.yaml`），无冗余 JSON/evals；`.trellis/guru-team/` 无任何离线评测资产；安装态校验通过且 wrapper 返回有效 typed exit | 代表性单仓库干净安装，不含全平台 Throwaway 矩阵 |
| `V2` | `design.md` §8 V2 / `AC-2` | 在带匹配 `previous_manifest`（含旧平台 `.json`、旧离线评测、旧 eval bash 脚本、遗留 `.agent/skills/`）的模拟仓库分别执行无冲突更新与含 1 处本地手工修改更新 | 无冲突场景自动移除全部旧冗余文件与空目录且安装态校验通过；手工修改场景保留被改文件并报告冲突、其余未改冗余被移除 | 模拟已有仓库升级验证 |
| `V3` | `design.md` §8 V3 / `AC-3` | Python 静态扫描全部 41 个 Skill 包的 `SKILL.md` 与 `references/*.md`（Markdown 链接与反引号裸路径） | 零指向已移除平台目录资源的断链；全部 `.trellis/guru-team/skills/...` 目标真实存在 | 静态引用完整性检查 |
| `V4` | `design.md` §8 V4 / `AC-4` | 源码仓执行 `trellis/workflows/guru-team/scripts/bash/discover-skill-evals.sh --root . --mode source --skill guru-sync-base --json`、`run-skill-evals.sh --root . --mode source --skill guru-sync-base --adapter shared --case skipped-route --run-root <tmp> --json`，以及 `--mode installed` 负例检查 | `--mode source` 发现与抽样执行通过；`--mode installed` 返回非零参数错误 | 定向抽样评测，不跑全量 41 包所有 LLM 原生评测 |
| `V5` | `design.md` §8 V5 / `AC-4` | 本仓执行 `apply.sh --repo .`、`trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh`、`python3 trellis/presets/guru-team/scripts/python/validate_upstream_ownership.py`、`check-skill-packages.sh --root . --mode source --json`、`check-skill-packages.sh --root . --mode installed --json` | 全部命令退出码 0，dogfood 零漂移，源码态与安装态校验全绿 | 本仓 dogfood 回归 |
| `V6` | `design.md` §8 V6 / `AC-4` | 执行受影响单元测试（`test_apply_guru_team_trellis_preset.py`、`test_public_skill_examples.py`、`test_dogfood_platform_selection.py`、`test_bytecode_hygiene.py`、`test_preset_transaction_installer.py`、`runtime/tests/` 受影响单测）、`verify_throwaway_python_routing.py check-inventory`、`verify-managed-python-runtime.sh` 与内存 Python 语法检查 | 全部测试与脚本通过，零新 `.pyc`/`.pyo` 残留 | 不运行完整多平台兼容性矩阵 |

## 4. 停止条件与适用回退点

- **停止条件**：
  - 若 `trellis/guru-team-extension.json` schema 校验对 `skill_evals` / `companion_scripts` 存在未预期硬约束且改变公共 API 兼容边界，暂停改动并核对 `extension` schema 与所有调用方后再继续；
  - 若 `V1`–`V6` 任一验收失败，先定位根因并修复，严禁篡改断言碰绿；
  - 若发现范围外需求分歧，返回原 `guru-clarify-requirements`。
- **回退边界**：本批仅在独立 worktree 分支 `codex/1009-tighten-skill-projection-whitelist` 上执行本地文件与 dogfood 变更，无外部数据库迁移或线上发布副作用；失败时在本地分支直接修正即可。证据覆盖全部 `V1`–`V6` 且无未决缺陷时停止追加实验。

## 5. Delivery Policy（唯一）

- **Selected Policy**：`full`
- **覆盖范围**：全量交付 Task `issue-1009-skill-projection-whitelist` 的全部要求（`REQ-1`–`REQ-4`）与全部验收标准（`AC-1`–`AC-4`），无后续 D2 切片。
- **完成条件**：`V1`–`V6` 全部真实执行通过 → `final_integration` 完成 Architecture/RDT 整合与读回 → `TaskCommit` 形成固定本地候选 → 独立 Branch Review 通过 → Publication 发布 PR 并合并至 `main` → Completion 审核通过并关闭 Issue #1009。单次合并仍须经 Completion 独立判断后方完成 Task。

## 6. Docs SSOT Plan（唯一）

- **Selected Strategy**：`delta_first`
- **命中 Canonical 引用与差额**：
  1. **Architecture（原 writer：`guru-maintain-architecture-baseline:delivery_promotion(stage=final_integration)`）**：
     - 隔离贡献：`docs/architecture/contributions/1009-skill-projection-whitelist.md`、`docs/architecture/contributions/1009-skill-projection-whitelist-adr.md`
     - 目标正文：`docs/architecture/04-integrations/distribution.md`（更新 `ARCH-INT-006` 平台投影白名单定义与 `ARCH-INT-012` 源码仓离线评测/目标仓直接运行时 smoke 边界）、新增 `docs/architecture/adr/skill-projection-whitelist.md`
     - 晋升时点：实现与工程自检完成后、本地 `TaskCommit` 前整合写入并读回（`integrated_pending_review`），提交后由独立 Branch Review 建立 `reviewed_promoted`。
  2. **RDT（原 writer：`guru-maintain-requirements-design-test-ssot`）**：
     - 命中正文：`docs/requirements/current/codex-skill-distribution.md`、`docs/design/current/codex-skill-distribution.md`、`docs/test/current/codex-skill-distribution.md`（同步引用新平台白名单投影集合，保持 `.agents/skills/` 单一根与 `agents/openai.yaml` 原定义）
     - 晋升时点：同上，在本地 `TaskCommit` 前经原 RDT maintenance owner 整合读回。
  3. **Managed & Repo Specs（由本实施步骤直接更新并经 `apply.sh --repo .` 同步）**：
     - `.trellis/spec/preset/installer.md`
     - `trellis/presets/guru-team/spec/workflow/skill-package-contract.md`
     - `trellis/presets/guru-team/spec/workflow/companion-scripts.md`
