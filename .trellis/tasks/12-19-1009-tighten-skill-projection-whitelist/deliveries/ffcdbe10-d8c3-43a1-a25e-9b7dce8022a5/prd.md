# Delivery D2（gen 1）：修复 Issue #1009 合并后评审发现的 8 项回归与残留需求

## 1. 整体来源与术语

- **公共 `accepted_scope`**：`.trellis/tasks/12-19-1009-tighten-skill-projection-whitelist/prd.md`（`sha256:dbf0c816dfcdccea596b9c004ebca51b6d6c47bb7684db19e598dc6cc3ee165b`）
- **当前 Delivery 身份**：`task_id=issue-1009-skill-projection-whitelist`，`lifecycle_generation=1`，`delivery_id=ffcdbe10-d8c3-43a1-a25e-9b7dce8022a5`，`delivery_profile=pull_request`
- **当前 `planning_root`**：`.trellis/tasks/12-19-1009-tighten-skill-projection-whitelist/deliveries/ffcdbe10-d8c3-43a1-a25e-9b7dce8022a5`
- **当前 `scope_ref.anchors`**：`REQ-1`、`REQ-2`、`REQ-4`、`AC-4`

| 稳定标识 | 可解析 locator | 章节 / 条款 | 角色 | 本批用途 |
| --- | --- | --- | --- | --- |
| `SRC-TASK-PRD` | `.trellis/tasks/12-19-1009-tighten-skill-projection-whitelist/prd.md` | `REQ-1`、`REQ-2`、`REQ-4`、`AC-4` | 已接受整体需求 | 本批回归修复所遵循的既定需求权威 |
| `SRC-D1-PR` | `https://github.com/castbox/guru-trellis/pull/1017` | 合并提交 `8571e85473da62af9f50eaa8696b1eb2cf742993`（候选 `91795a521`） | 前序 Delivery 事实 | D1 已交付平台白名单与 source-only evals 收敛，本批修复 D1 遗留的 8 项消费者回归与残留 |
| `SRC-POST-REVIEW` | 当前会话用户提供的独立合并后评审报告 | `P1-1`–`P1-4`、`P2-1`–`P2-3`、`P3-1` | 缺陷报告（已有范围内回归） | 逐项对应 D1 既有合同落点的 8 项可执行缺陷 |
| `SRC-ARCH-DIST` | `docs/architecture/04-integrations/distribution.md`、`docs/architecture/adr/skill-projection-whitelist.md` | `ARCH-INT-006`、`ARCH-INT-012`、`ADR-SKILL-PROJECTION-WHITELIST` | Architecture 权威 | 本批严格收敛既有架构合同，不引入架构变更 |

术语沿用根 `prd.md` 第 1 节定义（平台目录、运行时安装目录、离线评测资产）。

## 2. 整体与本批目标、非目标

本批为重新激活后的 `gen 1` Delivery D2（`full` 覆盖本次 gen 1 全部修复范围），一次性闭环修复 PR #1017（`91795a521`）合并后独立评审发现的全部 8 项可执行 Findings，不扩张 Issue #1009 原始需求范围：

1. **`P1-1`（扩展安装验证器消费统一过滤规则）**：修复 `trellis/skills/guru-team/packages/guru-verify-extension-installation/runtime/owner.py` 中 `extension_verification_installed_asset_facts()` 直接原始 `rglob("*")` 导致包含 `evals/` 与 `tests/` 从而在真实 throwaway 安装验证时必然失败的回归，统一复用 `runtime.installed.filter_installed_package_files()` 并补齐含 `evals/` 与 `tests/` 的回归单测。
2. **`P1-2`（离线评测 staging 适配层解耦已安装 `evals/`）**：修复 `trellis/skills/guru-team/adapters/eval/` 下 `delivery_production.py`、`production_fixtures.py`、`archived_fixtures.py`、`check_legacy_fixture.py` 与 `branch_authoring.py` 仍从已安装 fixture 读取 `evals/evals.json` 或 `evals/files/...` 导致核心 `PRODUCTION_SKILLS` 源码评测报错 `FileNotFoundError` 的回归，并补齐生产 staging 回归验证。
3. **`P1-3`（事务安装器回归测试对齐平台白名单）**：修复 `trellis/presets/guru-team/scripts/python/test_preset_transaction_installer.py` 中 `assert_stage0_contract_state()` 仍在 `.agents/skills`、`.cursor/skills`、`.claude/skills` 下读取已移出白名单的 `interface.json` 导致 4 个核心事务测试必然失败的回归。
4. **`P1-4`（升级合同测试移除过时硬编码 `> 4000` 阈值）**：修复 `trellis/presets/guru-team/scripts/python/test_verify_trellis_upgrade_contract.py` 中 `test_capability_projection_is_compact_and_complete()` 硬编码 `len(skill_package_files_and_modes) > 4000`（当前白名单瘦身后为 3,131）导致的必然失败，改为与实际 `extension.json` 数量一致且不含平台冗余 JSON 或离线 evals 路径的行为断言（不越界改动历史上游预存在的 `skill_invokes == 36` 行）。
5. **`P2-1`（`validate.py` 与 `installed.py` 平台白名单校验收口）**：在 `filter_platform_public_files()` 内先执行 `filter_installed_package_files()` 防止白名单目录下嵌套 `tests/`/`evals/` 穿透；在 `validate.py` 的 `platform_root` 校验中显式拒绝 symlink 与非白名单顶层目录或空禁用目录。
6. **`P2-2`（清理剩余离线评测已安装模式死分支）**：移除 `trellis/skills/guru-team/adapters/eval/{shared,codex,claude,cursor}.sh` 的已安装布局回退分支并更新修复提示（保持末行 `exec` 形式以兼容 `throwaway-python-callers.json`）；移除 `trellis/skills/guru-team/adapters/eval/run_stage_result_chain.py` 的 `--mode installed` 分支。
7. **`P2-3`（补强 `_run_installed_smokes` 行为测试与 `MatrixError` 拒绝负例）**：在 `test_verify_trellis_upgrade_contract.py` 中断言 `invoked` 实际执行 3 次 `discover-skill-contract.sh` 与 1 次 `run-skill-command.sh`，并补充针对 profile 不匹配与 extension 状态非 `ok` 抛出 `MatrixError` 的负例测试。
8. **`P3-1`（`installed.py` 与评测辅助模块清洁度收紧）**：修复 `filter_platform_public_files()` 对 `instruction_only` 包（`wrapper: null`）将 `None` 转为字符串 `"None"` 的隐患；内联删除无外部消费者的 `public_files()` 单行别名；将已安装残留校验从 `skills_root / "adapters/eval"` 收紧为整个 `skills_root / "adapters"`；让 `eval_runner.py` 与 `eval_support.py` 直接复用 `runtime.installed` 常量。

非目标：不修改历史遗留的 `test_capability_projection_is_compact_and_complete` 第 1957 行 `skill_invokes == 36`（与 Issue #1009 无关）；不改变 41 个 Skill 业务协议或 Architecture 既有决策；不扩张完整多平台 Throwaway 矩阵。

## 3. 本批起点、前序结果、依赖与剩余责任

- **前序交付事实**：`gen 0` Delivery D1（`d85b3c06-3a01-4b72-b4ae-68d1603257a1`）已通过 PR #1017（合并提交 `8571e85473da62af9f50eaa8696b1eb2cf742993`）合入 `main`，并经 PR #1018（`2222c7cca43432f819ed2842f916dbe4b4a860ca`）归档。
- **开发基线（Development Base `B`）**：`main` 基线提交 `2222c7cca43432f819ed2842f916dbe4b4a860ca`。
- **当前起点与输入**：隔离 worktree `/Users/wumengye/Documents/GoProjects/guru-trellis-worktrees/12-20-1009-skill-projection-whitelist-gen1`，分支 `codex/1009-skill-projection-whitelist-gen1`，目标合并分支 `main`。
- **外部依赖**：无外部待交付依赖；本地具备 Trellis Fork `GURU_UPSTREAM_DELIVERY_SCRIPTS` 与受管 Python 运行时。
- **剩余责任与整体 Completion 关系**：本批一次性修复上述全部 8 项 Findings 并同步本仓 dogfood；D2 合入并通过 gen 1 Completion、Closure 与 Finish 后，整个重新激活任务即闭环完成，无后续切片。

## 4. 本批调用方、场景与流程

- **SC-R1（扩展安装自检）**：开发者在源码仓执行 `guru-verify-extension-installation` 对真实干净 throwaway 仓做扩展安装验证 → `extension_verification_installed_asset_facts()` 复用 `filter_installed_package_files()` 过滤 `evals/` 与 `tests/` → `asset_inventory["complete"]` 为 `True` 且校验通过。
- **SC-R2（源码仓生产 staging 评测）**：开发者在源码仓运行 `PRODUCTION_SKILLS`（`guru-approve-task-plan`、`guru-check-task`、`guru-create-task-commit`、`guru-review-branch`、`guru-verify-extension-installation`、`guru-reconcile-task-base` 等）的 `--mode source` staging → 仅核对已安装包 `interface.json`，夹具文件从源码包读取 → 不再因已安装 fixture 缺少 `evals/` 报 `FileNotFoundError`。
- **SC-R3（事务安装与升级合同回归测试）**：CI 或开发者在提供 `GURU_UPSTREAM_DELIVERY_SCRIPTS` 条件下运行 `test_preset_transaction_installer.py` 与 `test_verify_trellis_upgrade_contract.py` → 平台目录断言符合白名单（含 `SKILL.md`、无 `interface.json`），文件数断言与当前 `extension.json` 一致，`_run_installed_smokes` 的正负行为路径均被测试捕获。
- **SC-R4（源码态与安装态包校验器一致性）**：调用 `validate.py` 校验 `platform_root` 或 `installed.py` 校验已安装仓库 → 任何 symlink、空禁用目录、嵌套 `tests/`/`evals/` 或残留 `skills/adapters` 均 fail-closed 报错；`adapters/eval/*.sh` 与 `run_stage_result_chain.py` 仅支持源码模式。

## 5. 完整行为、条件与约束

1. **`P1-1`**：`trellis/skills/guru-team/packages/guru-verify-extension-installation/runtime/owner.py` 中 `extension_verification_installed_asset_facts()` 必须调用 `filter_installed_package_files(package_source_root, package_sources)` 过滤 `package_sources`，不再将 `evals/` 与 `tests/` 纳入 `skill_manifest` 期望；并在 `guru-verify-extension-installation/tests/test_contract.py` 补充含 `evals/` 与 `tests/` 目录的回归测试。
2. **`P1-2`**：`delivery_production.py`、`production_fixtures.py`（6 处）与 `archived_fixtures.py` 移除对已安装 `package / "evals/evals.json"` 的哈希读取，保留 `interface.json` 一致性核验；`check_legacy_fixture.py` 与 `branch_authoring.py` 改为从源码包路径（`Path(request["package_root"])` 或源码 `packages/` 目录）读取评测夹具文件；补充覆盖生产 staging 的回归测试。
3. **`P1-3`**：`test_preset_transaction_installer.py` 中 `assert_stage0_contract_state()` 仅在 `self.install_dst / "skills/packages"` 下读取并断言 `interface.json`，在 `.agents/skills`、`.cursor/skills`、`.claude/skills` 下断言 `SKILL.md` 存在且 `interface.json` 不存在。
4. **`P1-4`**：`test_verify_trellis_upgrade_contract.py` 中 `test_capability_projection_is_compact_and_complete()` 移除 `> 4000` 硬编码断言，改为断言 `skill_package_files_and_modes` 非空、数量等于当前 `.trellis/guru-team/extension.json` 的 `skill_packages.files` 数量，且不含平台冗余 `.json` 或离线 `evals/` 路径。
5. **`P2-1`**：`installed.py:filter_platform_public_files()` 先调用 `filter_installed_package_files(package, files)` 再执行白名单匹配；`validate.py` 在 `platform_root` 分支遍历 `projection.rglob("*")` 时显式拒绝任何 symlink、非白名单顶层目录及空禁用目录（如 `schemas/`、`examples/`、`evals/`、`consumers/`、`runtime/`、`tests/`、`errors/`）。
6. **`P2-2`**：`adapters/eval/{shared,codex,claude,cursor}.sh` 删除已安装布局 `elif` 回退分支并改为源码仓修复提示，保留末行 `exec` 形式以兼容 `throwaway-python-callers.json`；`adapters/eval/run_stage_result_chain.py` 移除 `--mode installed` 选项与对应分支，仅支持 `source`。
7. **`P2-3`**：`test_verify_trellis_upgrade_contract.py` 中 `test_python_matrix_runs_installed_smokes_through_target_resolver()` 显式断言 `invoked` 实际调用了 3 次 `discover-skill-contract.sh` 与 1 次 `run-skill-command.sh`，并新增针对 `discovered_profiles != declared_profiles` 与 `guru_team_extension.status != "ok"` 抛出 `MatrixError` 的精简负例测试。
8. **`P3-1`**：`installed.py:filter_platform_public_files()` 以 `isinstance` 安全提取 `wrapper` 字符串，避免 `None` 变成 `"None"`；内联删除无外部消费者的 `public_files()` 别名；已安装残留校验收紧为 `os.path.lexists(skills_root / "adapters")`；`eval_runner.py` 与 `eval_support.py` 直接复用 `runtime.installed` 中的 `RUNTIME_EXCLUDED_PACKAGE_ROOTS` 与 `SOURCE_ONLY_KERNEL_FILES`。
9. **Dogfood 同步**：凡修改 canonical runtime、packages 或 preset 脚本后，通过 `guru-upgrade-tools` 同步本仓 dogfood 副本，确保 `check-dogfood-overlay-drift.sh` 零漂移。

## 6. 本批验收、验证方式与未决项

- `AC-R1`：`guru-verify-extension-installation/tests/test_contract.py` 新增含 `evals/` 与 `tests/` 的用例通过，且 `owner.py` 通过 `filter_installed_package_files` 过滤。
- `AC-R2`：受影响的 `adapters/eval/` 单测及新增生产 staging 回归用例通过；源码仓 `adapters/eval/*.sh` 与 `run_stage_result_chain.py` 无已安装死分支且通过 `verify_throwaway_python_routing.py check-inventory`。
- `AC-R3`：在提供合法 `GURU_UPSTREAM_DELIVERY_SCRIPTS` 条件下运行 `test_preset_transaction_installer.py` 全量通过；`test_verify_trellis_upgrade_contract.py` 中 `test_python_matrix_runs_installed_smokes_through_target_resolver`、新增 `MatrixError` 负例与 `skill_package_files_and_modes` 断言（验证文件数对齐 `extension.json` 且无冗余路径）通过。
- `AC-R4`：`installed.py` 与 `validate.py` 单元测试覆盖嵌套 `tests/`/`evals/` 拒绝、symlink 与空禁用目录拒绝、`instruction_only` `wrapper: null`、`skills/adapters` 残留拒绝；本仓 dogfood 经 `guru-upgrade-tools` 同步后通过 `check-dogfood-overlay-drift.sh`、`validate_upstream_ownership.py`、`check-skill-packages.sh`（source + installed）与 `verify-managed-python-runtime.sh`。

实际未决项：无阻塞未决项。

## 7. Canonical 引用与本轮差额

| Authority 类别 | 命中 locator 与章节 | 本轮实际差额 / 影响判断 |
| --- | --- | --- |
| Requirement | `docs/requirements/current/codex-skill-distribution.md`、`.trellis/tasks/12-19-1009-tighten-skill-projection-whitelist/prd.md` | **无差额**：严格修复已有需求内的 8 项回归与残留，不改需求基线。 |
| Design & Test | `docs/design/current/codex-skill-distribution.md`、`docs/test/current/codex-skill-distribution.md` | **无差额**：既有设计与测试边界保持不变。 |
| Architecture | `docs/architecture/04-integrations/distribution.md`（`ARCH-INT-006`、`ARCH-INT-012`）、`docs/architecture/adr/skill-projection-whitelist.md` | **无架构变化（待独立 `candidate_assessment` 核定）**：仅让遗漏消费者与测试收敛到已晋升的既有架构合同，不改架构决策或单写者边界。 |
