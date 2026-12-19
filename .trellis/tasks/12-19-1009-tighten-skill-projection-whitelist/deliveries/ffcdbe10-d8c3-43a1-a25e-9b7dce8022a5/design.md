# Delivery D2（gen 1）：修复 Issue #1009 合并后评审 8 项回归与残留设计

## 1. 设计目标、需求承接与内容基线

- **需求承接**：本设计全量承接 Delivery D2 `prd.md` 的 8 项已核实 Findings（`P1-1`–`P1-4`、`P2-1`–`P2-3`、`P3-1`），严格落入 Issue #1009 既定 `accepted_scope`（`REQ-1`、`REQ-2`、`REQ-4`、`AC-4`）。
- **固定内容基线（Development Base `B`）**：`main` 提交 `2222c7cca43432f819ed2842f916dbe4b4a860ca`（PR #1017 与 PR #1018 合并后的当前基线；Planning 观察点 `H0 = 2222c7cca43432f819ed2842f916dbe4b4a860ca`；PR 目标分支 `main`）。
- **Architecture 权威与候选结论**：
  - 基线：`docs/architecture/README.md`（`guru-trellis-architecture`），设计宪章：`docs/architecture/00-foundation/design-constitution.md`（`guru-trellis-design-constitution-v1`），变更合同：`docs/architecture/06-governance/change-contract.md`（`guru-trellis-architecture-change-contract-v1`），分发合同：`docs/architecture/04-integrations/distribution.md`（`ARCH-INT-006`、`ARCH-INT-012`）与 `docs/architecture/adr/skill-projection-whitelist.md`（`ADR-SKILL-PROJECTION-WHITELIST`）。
  - 独立 `candidate_assessment` 真实结论：`exit_id=baseline_current`、`impact_kind=no_architecture_impact`（无需新增 Architecture contribution 或 ADR）。

## 2. 当前系统、边界与目标差额

前序 Delivery D1（`d85b3c06-3a01-4b72-b4ae-68d1603257a1`，PR #1017，`8571e85473da62af9f50eaa8696b1eb2cf742993`）已在 `trellis/skills/guru-team/runtime/installed.py` 确立单一权威白名单与 source-only evals 收敛，并同步了本仓 dogfood。D2 修复合并后独立评审发现的 8 处消费者遗漏、死分支与校验分叉：

| 项 | 当前基线状态（`2222c7cca`） | 目标状态 | 不变边界 |
| --- | --- | --- | --- |
| `P1-1` | `guru-verify-extension-installation/runtime/owner.py:1190-1197` 对包源目录做原始 `rglob("*")` 导致包含 `evals/` 与 `tests/` | 复用 `runtime.installed.filter_installed_package_files(package_source_root, package_sources)` 过滤，并补齐含 `evals/` 与 `tests/` 的回归单测 | `owner.py` 其他资产校验与 typed exits 不变 |
| `P1-2` | `delivery_production.py:222`、`production_fixtures.py`（6 处）、`archived_fixtures.py:209` 读取已安装 `package / "evals/evals.json"`；`check_legacy_fixture.py:28` 与 `branch_authoring.py:57-58` 从已安装 fixture 读 `evals/files/*` | 前 3 个文件仅比对 `interface.json`（与 `owner_staging.py` 一致）；后 2 个文件改为从源码包路径读取评测夹具；补充生产 staging 回归用例 | `adapters/eval/` 保持 source-only |
| `P1-3` | `test_preset_transaction_installer.py:116-126` 在 `.agents/skills`、`.cursor/skills`、`.claude/skills` 读取已移出白名单的 `interface.json` | 仅在 `self.install_dst / "skills/packages"` 断言 `interface.json`，3 个平台目录改为断言 `SKILL.md` 存在且 `interface.json` 不存在 | 事务原子性与回滚断言不变 |
| `P1-4` | `test_verify_trellis_upgrade_contract.py:1965-1968` 硬编码 `len(skill_package_files_and_modes) > 4000`（实盘为 3,131） | 断言非空、数量等于当前 `.trellis/guru-team/extension.json` 中 `skill_packages.files` 数量，且不含平台冗余 `.json` 或离线 `evals/` 路径 | 不越界改动历史遗留的第 1957 行 `skill_invokes == 36` |
| `P2-1` | `filter_platform_public_files` 未先排除嵌套 `tests`/`evals`；`validate.py:390-399` 仅收集普通文件，漏检 symlink 与空禁用目录 | `filter_platform_public_files` 先调用 `filter_installed_package_files(package, files)`；`validate.py` 遍历 `projection.rglob("*")` 显式拒绝 symlink、非白名单顶层目录及空禁用目录 | 保持 `installed.py` 单一过滤权威 |
| `P2-2` | `adapters/eval/{shared,codex,claude,cursor}.sh` 含已安装布局 `elif` 回退分支；`run_stage_result_chain.py` 暴露 `--mode installed` | 删除 4 个 `.sh` 已安装回退分支并改为源码仓修复提示（保持末行 `exec` 形式兼容 `throwaway-python-callers.json`）；移除 `run_stage_result_chain.py` 的 `--mode installed` 分支 | 源码模式 `--mode source` 与 `throwaway-python-callers.json` 兼容不变 |
| `P2-3` | `test_python_matrix_runs_installed_smokes_through_target_resolver` 未断言 `discover-skill-contract.sh` / `run-skill-command.sh` 实际调用次数，也无 `MatrixError` 负例 | 显式断言 3 次 `discover-skill-contract.sh` 与 1 次 `run-skill-command.sh` 调用，新增 profile 不匹配与 extension 状态非 `ok` 抛出 `MatrixError` 负例 | 不引入配置键值断言 |
| `P3-1` | `installed.py` 对 `wrapper: null` 执行 `str(...)` 得到 `"None"`；保留无外部消费者单行别名 `public_files`；仅禁 `skills_root / "adapters/eval"`；`eval_runner.py`/`eval_support.py` 局部硬编码常量 | `isinstance` 安全提取 `wrapper`；内联删除 `public_files`；禁止整个 `skills_root / "adapters"`（同步核对测试错误文案）；`eval_runner.py` 与 `eval_support.py` 复用 `RUNTIME_EXCLUDED_PACKAGE_ROOTS` 与 `SOURCE_ONLY_KERNEL_FILES` | 不改变外部公共 API 或 schema |

## 3. 来源设计处置（唯一）

本批无新增规范性外部来源设计；全部 8 项修复均严格收敛至 D1 `design.md` 第 3 节已保留的 Issue #1009 原承诺（`REQ-1`、`REQ-2`、`REQ-4`、`AC-4`）及已晋升的 `ARCH-INT-006`、`ARCH-INT-012`、`ADR-SKILL-PROJECTION-WHITELIST`，零偏离、零新矩阵。

## 4. 模块、职责与设计取舍

1. **单一规则权威（`trellis/skills/guru-team/runtime/installed.py`）**：
   - `filter_platform_public_files(package, interface, files)`：先调用 `installed_files = filter_installed_package_files(package, files)` 排除任一路径段位于 `RUNTIME_EXCLUDED_PACKAGE_ROOTS`（`{"tests", "evals"}`）的文件；再以 `isinstance` 安全读取 `public_contracts.invocation.wrapper`（非字符串时取 `""`），避免 `wrapper: null` 被 `str()` 转为 `"None"`。
   - 内联删除无外部消费者的 `public_files()` 单行包装，在 `_validate()` 第 503 行直接调用 `filter_platform_public_files(package, entry["interface_data"], files)`。
   - 将 `_validate()` 第 386–387 行 `os.path.lexists(skills_root / "adapters/eval")` 收紧为 `os.path.lexists(skills_root / "adapters")`，报错文案明确指出 `installed skills contain source-only adapters`（同时更新 `test_public_skill_examples.py` 对应子串断言，并确认该断言同时覆盖 `adapters/eval` 与顶层 `adapters/`）。
2. **源码校验器对齐（`trellis/skills/guru-team/runtime/validate.py`）**：
   - 在 `platform_root` 分支（第 390–399 行）遍历 `projection.rglob("*")` 时：
     - 任一路径满足 `path.is_symlink()` 直接抛出 `CommandError("projection_invalid", str(path), ...)`；
     - 任一非缓存目录（非 `__pycache__` / `.pytest_cache`）若顶层目录名不在 `PLATFORM_ALLOWED_TOP_LEVEL_DIRS | {"scripts"}`（即非 `references`/`templates`/`agents`/`scripts`），或相对路径任一段位于 `RUNTIME_EXCLUDED_PACKAGE_ROOTS`（`{"tests", "evals"}`），或目录为 `scripts` 但该包无声明公共脚本（或目录为空），显式抛出 `CommandError("projection_invalid", ...)`。
3. **扩展安装验证器消费统一过滤（`trellis/skills/guru-team/packages/guru-verify-extension-installation/runtime/owner.py`）**：
   - 在 `extension_verification_installed_asset_facts()` 导入并调用 `from runtime.installed import filter_installed_package_files`，用 `package_sources = filter_installed_package_files(package_source_root, package_sources)` 过滤掉 `tests/` 与 `evals/`，与安装器行为完全一致。
   - 在 `trellis/skills/guru-team/packages/guru-verify-extension-installation/tests/test_contract.py` 补充含 `evals/evals.json`、`evals/files/...` 与 `tests/test_dummy.py` 的夹具回归测试，验证已安装目标不含这些目录时 `asset_inventory["complete"]` 为 `True`。
4. **离线评测适配层与常量复用（`trellis/skills/guru-team/adapters/eval/`、`runtime/eval_runner.py`）**：
   - `delivery_production.py:222`、`production_fixtures.py`（6 处：`1113-1114`、`1185-1186`、`1330-1331`、`1512-1513`、`1746-1747`、`1956-1957`）、`archived_fixtures.py:209`：移除对已安装 `package / "evals/evals.json"` 的读取，保留 `interface.json` 哈希校验。
   - `check_legacy_fixture.py:28`：从 `Path(request["package_root"]) / "evals/files/legacy-control-retirement-source-gate.json"` 读取（`request["package_root"]` 即源码包路径）。
   - `branch_authoring.py:56-58`：通过 `Path(request["package_root"]).parent / phase2_authoring.ARCHITECTURE / "evals/files/branch-review-independent-native-input.json"` 从源码包路径读取（需确认 `stage_branch_review` 函数签名及 `request` 传入点；若未传入 `request_package`，通过源码仓根或 `Path(__file__).resolve().parents[2] / "packages" / phase2_authoring.ARCHITECTURE` 读取，确保确定且无外部依赖）。
   - `adapters/eval/{shared,codex,claude,cursor}.sh`：删除 `elif [[ -x "$SCRIPT_DIR/../../../runtime/resolve-python.sh" ]]` 已安装回退分支并改为源码仓修复提示，保留末行 `exec "$RUNTIME_ASSETS/resolve-python.sh" ...` 形式不变。
   - `adapters/eval/run_stage_result_chain.py`：移除 `--mode installed`（收窄 `--mode` 为 `choices=('source',)` 或固定源码布局），删除 `.trellis/guru-team/skills` 死分支。
   - `runtime/eval_runner.py:601` 与 `adapters/eval/eval_support.py:85-86`：直接导入复用 `RUNTIME_EXCLUDED_PACKAGE_ROOTS` 与 `SOURCE_ONLY_KERNEL_FILES`（来自 `runtime.installed`）。
5. **回归测试修复与补强（`trellis/presets/guru-team/scripts/python/`）**：
   - `test_preset_transaction_installer.py:116-126`：`assert_stage0_contract_state` 仅在 `self.install_dst / "skills/packages"` 断言 `interface.json`，在 `.agents/skills`、`.cursor/skills`、`.claude/skills` 断言 `(root / skill_id / "SKILL.md").is_file()` 且 `not (root / skill_id / "interface.json").exists()`。
   - `test_verify_trellis_upgrade_contract.py`：
     - `test_capability_projection_is_compact_and_complete()`：用当前 `.trellis/guru-team/extension.json` 中 `skill_packages.files` 数量替代 `> 4000`，同时断言无平台冗余 `.json` 或离线 `evals/` 路径（保持第 1957 行不动，避免越界改动历史遗留）。
     - `test_python_matrix_runs_installed_smokes_through_target_resolver()`：统计 `invoked.call_args_list` 中 `discover-skill-contract.sh`（恰好 3 次）与 `run-skill-command.sh`（恰好 1 次）的实际调用；新增独立测试方法覆盖 `discovered_profiles != declared_profiles` 与 `guru_team_extension.status != "ok"` 抛出 `MatrixError`。

## 5. 接口与数据

- 内部纯函数签名保持不变：`filter_installed_package_files(package_root: Path, files: list[Path]) -> list[Path]`、`filter_platform_public_files(package_root: Path, interface: dict[str, Any], files: list[Path]) -> list[Path]`。
- 删除无外部消费者的模块私有别名 `runtime.installed.public_files`（修改前全仓 grep 确认无外部引用）。
- CLI 边界：`adapters/eval/run_stage_result_chain.py` 移除 `--mode installed`，与 `eval_runner.py` 保持一致。
- 持久化状态与 Schema：零新增字段、零 Schema 版本变更。

## 6. 执行顺序、正常分支与结构化错误返回

全部修改遵循最短直接路径，无新开关、无锁、无兜底兼容层：
1. 修改 `runtime/installed.py` 与 `runtime/validate.py`（收口白名单、嵌套排除、symlink/空禁用目录拒绝、null wrapper、删除 `public_files`、收紧 `skills/adapters` 校验）。
2. 修改 `guru-verify-extension-installation/runtime/owner.py` 与其单测 `test_contract.py`。
3. 修改 `adapters/eval/` 下 5 个 staging 模块、4 个 `.sh` wrapper、`run_stage_result_chain.py`、`eval_support.py` 与 `runtime/eval_runner.py`，并补充生产 staging 测试。
4. 修改 `test_preset_transaction_installer.py`、`test_verify_trellis_upgrade_contract.py`、`test_public_skill_examples.py` 与相关单测。
5. 通过 `guru-upgrade-tools` 同步本仓 dogfood 副本，确保 canonical 与 `.trellis/guru-team/` 零漂移。

## 7. 真实兼容、事务衔接与切片集成

单一直接修复路径，无新持久化字段、无数据迁移或兼容垫片；已有安装通过标准 `guru-upgrade-tools` 同步即可获得最新 `installed.py`、`validate.py` 与 `guru-verify-extension-installation/runtime/owner.py`。

## 8. 验证设计

| 验证 ID | 对应 Finding / AC | 验证层级与入口 | 预期可观察结果 |
| --- | --- | --- | --- |
| `V-R1` | `P1-1` / `AC-R1` | `unittest` 运行 `trellis/skills/guru-team/packages/guru-verify-extension-installation/tests/test_contract.py`（含新增 `evals/` + `tests/` 夹具用例） | 全量通过，`asset_inventory["complete"] is True` |
| `V-R2` | `P1-2`、`P2-2`、`P3-1` / `AC-R2` | `unittest` 运行 `adapters/eval/` 受影响测试（含新增生产 staging 回归用例，覆盖不含已安装 `evals/` 的 fixture）+ `verify_throwaway_python_routing.py check-inventory` + `discover-skill-evals.sh --mode source` / `run-skill-evals.sh --mode source` | 生产 staging 与全部受影响单测通过；`check-inventory` 通过；`run_stage_result_chain.py --mode installed` 被拒绝 |
| `V-R3` | `P1-3`、`P1-4`、`P2-3` / `AC-R3` | 在提供真实 `GURU_UPSTREAM_DELIVERY_SCRIPTS` 条件下运行 `test_preset_transaction_installer.py` 全量测试，以及 `test_verify_trellis_upgrade_contract.py` 目标测试与新增 `MatrixError` 负例 | `test_preset_transaction_installer.py` 全部通过；`_run_installed_smokes` 正负行为测试全绿；`skill_package_files_and_modes` 新断言直接核验通过 |
| `V-R4` | `P2-1`、`P3-1` / `AC-R4` | `test_public_skill_examples.py`、`test_skill_packages.py`、`test_apply_guru_team_trellis_preset.py`、`test_dogfood_platform_selection.py`、`test_bytecode_hygiene.py`（含新增嵌套 `tests/`/`evals/`、symlink、空禁用目录、`instruction_only` null wrapper、`skills/adapters` 残留用例） | 全量通过 |
| `V-R5` | 全部 / `AC-R4` | `guru-upgrade-tools` 同步本仓 dogfood → `check-dogfood-overlay-drift.sh`、`validate_upstream_ownership.py`、`check-skill-packages.sh`（`source` + `installed`）、`verify-managed-python-runtime.sh` | dogfood 零漂移，全部门禁与受管 Python 运行时检查返回 `ok`/`passed` |

## 9. Canonical 引用、本轮差额与实际未决项

- **Architecture / RDT / Managed Specs 差额**：无。本批严格遵守已晋升的 `ARCH-INT-006`、`ARCH-INT-012`、`ADR-SKILL-PROJECTION-WHITELIST` 与 `codex-skill-distribution.md`，不改动共享架构或 RDT 文档。
- **实际未决项**：无阻塞未决项。
