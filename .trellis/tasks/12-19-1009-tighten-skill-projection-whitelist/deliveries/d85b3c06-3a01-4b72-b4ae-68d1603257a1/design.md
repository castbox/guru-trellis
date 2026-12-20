# Delivery D1（全量）：收紧 preset 平台与运行时 Skill 投影白名单设计

## 1. 设计目标、需求承接与内容基线

- **需求承接**：本设计全量承接 Delivery D1 `prd.md` 与根 `prd.md` 的 `REQ-1`–`REQ-4`、`SC-1`–`SC-4` 与 `AC-1`–`AC-4`（来源 Issue #1009），无拆片遗留责任。
- **固定内容基线（Development Base `B`）**：`main` 同步基线提交 `40364cae77c470395903129b056552034e6fbea6`（来源：`guru-sync-base` `synced` 实际输出；Planning 观察点 `H0 = 40364cae77c470395903129b056552034e6fbea6`；PR 目标分支 `main`）。最终实现提交范围由实现完成后的实际 `B..H` 构造。
- **Architecture 权威与候选结论**：
  - 基线：`docs/architecture/README.md`（`guru-trellis-architecture`），设计宪章：`docs/architecture/00-foundation/design-constitution.md`（`guru-trellis-design-constitution-v1`），变更合同：`docs/architecture/06-governance/change-contract.md`（`guru-trellis-architecture-change-contract-v1`）。
  - 独立 `candidate_assessment` 真实结论：`exit_id=baseline_current`、`impact_kind=architecture_impact`、`change_path=target_native`、`decision_refs=[ADR-CODEX-SHARED-SKILLS, ARCH-INT-006, ARCH-INT-012, ARCH-INT-023, ARCH-DOM-005, ARCH-DOM-020]`，配套隔离贡献 [1009-skill-projection-whitelist.md](../../../../../../docs/architecture/contributions/1009-skill-projection-whitelist.md) 与候选 ADR [1009-skill-projection-whitelist-adr.md](../../../../../../docs/architecture/contributions/1009-skill-projection-whitelist-adr.md)。

## 2. 当前系统、边界与目标差额

本批为全量 D1，尚无前序 Delivery。

| 维度 | 当前基线状态（`40364cae7`） | 本批目标状态 | 不变边界 |
| --- | --- | --- | --- |
| 平台 Skill 投影 | `skill_file_projection.py` 与 `runtime/installed.py` 各维护一份黑名单（排除 `{"runtime", "tests", "errors"}`）和 3 个 `PLATFORM_PACKAGE_*` 特例清单，向每个平台目录重复拷贝 `schemas/`、`examples/`、`evals/`、`consumers/`、`interface.json`、`commands.json` | `runtime/installed.py` 唯一定义纯函数白名单（仅 `SKILL.md`、`references/**`、`templates/**`、`agents/**`、声明的公共 `scripts/<wrapper>`）；`skill_file_projection.py` 与 `validate.py` 直接复用；3 个 `PLATFORM_PACKAGE_*` 清单彻底移除 | `launch.sh` 重定向机制、`.agents/skills/` 单一 Codex 共享根、`agents/openai.yaml` 与 22 平台选择逻辑不变 |
| 运行时包安装 | `skill_package_installed_files` 与 `installed.py` 仅排除 `tests`，仍分发 `packages/*/evals/` | 运行时包过滤排除 `{"tests", "evals"}`；`installed.py` 对称校验已安装包不含 `tests/` 与 `evals/` | `.trellis/guru-team/skills/packages/<id>/{runtime,schemas,examples,consumers,commands.json,interface.json,errors}` 运行时 DTO 校验链路不变 |
| 共享离线评测资产 | `apply_guru_team_trellis_preset.py`、`preset_managed_inventory.py`、`skill_runtime_inventory.py` 分发 `adapters/eval/**`、17 个 `skill-eval*.schema.json`、`runtime/eval_runner.py`、`discover-skill-evals.sh`、`run-skill-evals.sh`；脚本与 `eval_runner.py` 含已安装模式分支 | 全部收归 `source-only`；`installed.py` 显式拒绝业务仓残留 `adapters/eval/`、`skill-eval*.schema.json`、`eval_runner.py`；`validate.py` 区分源码内核清单与安装内核清单；删除 eval 脚本和 `eval_runner.py` 中的已安装死分支；`extension.json` 标注 source-only；旧 eval 脚本纳入 `LEGACY_MANAGED_ASSET_HASHES` 优雅退役 | 源码仓 `discover-skill-evals.sh --mode source` 与 `run-skill-evals.sh --mode source` 完整可用；`SKILL_INTEGRATION_TEST_PATHS` 不在本单清理 |
| Skill 文档路径 | 41 个包中有 27 处 Markdown 链接和约 35 处反引号裸路径以相对路径指向 `schemas/`、`examples/`、`consumers/` 等非平台资产 | 全部指向非平台资源的链接与裸路径统一改写为 `.trellis/guru-team/skills/packages/<skill-id>/...` 或 `.trellis/guru-team/skills/consumers/...`，静态扫描零断链 | 留在白名单内的 `references/**`、`templates/**`、`agents/**`、`scripts/<wrapper>` 相对引用及 source-loaded 源码路径说明保持有效 |
| 验证脚本、测试、Spec 与 dogfood | `verify_trellis_compatibility_matrix.py`、`verify_throwaway_python_routing.py`、`verify-managed-python-runtime.sh`、`verify_installed_phase0_transcript.py`、`test_bytecode_hygiene.py`、`test_public_skill_examples.py` 耦合平台 JSON 或业务仓已安装 `evals/` | 验证脚本收敛为直接已安装运行时 smoke；更新受影响测试与受管/本仓 Spec；经 `apply.sh --repo .` 同步 dogfood 零漂移 | 不扩张完整多平台 Throwaway 矩阵；不修改上游 Trellis 源码 |

## 3. 来源设计处置（唯一）

本节是来源约定设计（`SRC-ISSUE-1009-DESIGN`）的唯一处置矩阵，D1 `prd.md` 与 `implement.md` 均引用本节：

| 来源条款 | 原约定承诺 | 处置 | 具体设计落点 | 理由与影响 | 上游处置 |
| --- | --- | --- | --- | --- | --- |
| Issue #1009 行为要求 1 | 在 `runtime/installed.py` 确立单一权威的平台白名单与运行时包过滤纯函数，由 `skill_file_projection.py` 复用；平台仅投影 `SKILL.md`、`references/**`、`templates/**`、`agents/**` 与公共 `scripts/<wrapper>`；移除 3 个 `PLATFORM_PACKAGE_*` 清单，对齐 `validate.py` 与删除/收敛 `test_public_skill_examples.py` | `retain` | `runtime/installed.py` 新增 `RUNTIME_EXCLUDED_PACKAGE_ROOTS = frozenset({"tests", "evals"})`、`PLATFORM_ALLOWED_TOP_LEVEL_DIRS = frozenset({"references", "templates", "agents"})`、`filter_installed_package_files()` 与 `filter_platform_public_files()`；`skill_file_projection.py` 导入复用；`skill_runtime_inventory.py` 删除 3 个 `PLATFORM_PACKAGE_*` 常量；`validate.py` 在 `platform_root` 分支复用 `filter_platform_public_files()`；收敛 `test_public_skill_examples.py` 为白名单投影行为测试 | 消除双份黑名单维护与三平台冗余 JSON 拷贝；遵循 `cohesion-change-isolation` 与 `minimum-necessary-complexity` | 无偏离 |
| Issue #1009 行为要求 2 | 将 `packages/*/evals/`、`adapters/eval/**`、17 个 `skill-eval*.schema.json`、`runtime/eval_runner.py`、`discover-skill-evals.sh`、`run-skill-evals.sh` 收归 source-only；删除脚本与 `eval_runner.py` 已安装死分支；`extension.json` 标注 source-only；更新 `installed.py`、`validate.py` 及 5 个验证脚本/测试 | `retain` | `apply_guru_team_trellis_preset.py` 移除 `adapters` 分发及 2 个 eval 脚本（从 `MANAGED_ASSET_PATHS` 移至 `LEGACY_MANAGED_ASSET_HASHES`）；`preset_managed_inventory.py` 从 `CURRENT_SKILL_SHARED_SCHEMAS` 移除 17 个 `skill-eval*.schema.json` 并补充 2 个 eval 脚本历史哈希至 `LEGACY_MANAGED_ASSET_HASHES`；`skill_runtime_inventory.py` 移除 `eval_runner.py`；`installed.py` 禁止已安装 `evals/`、`adapters/eval/`、`skill-eval*.schema.json` 与 `eval_runner.py`；`validate.py` 分离 `SOURCE_ONLY_KERNEL_FILES = {"eval_runner.py"}`；删除 `discover-skill-evals.sh` / `run-skill-evals.sh` 已安装回退分支与 `eval_runner.py` `--mode installed`；更新 `trellis/guru-team-extension.json` 与 5 个验证脚本/测试 | 彻底清除业务仓离线评测资产与退役死分支；同时通过 `LEGACY_MANAGED_ASSET_HASHES` 保证已有仓库升级时干净删除旧 eval 脚本并具备 `.new` 冲突保护 | 无偏离 |
| Issue #1009 行为要求 3 | 全量修正 41 个 canonical Skill 的 `SKILL.md` 与 `references/*.md` 指向非平台资源的相对链接与反引号裸路径，包内改 `.trellis/guru-team/skills/packages/<id>/...`，共享改 `.trellis/guru-team/skills/consumers/...` | `retain` | 批量精确改写全部命中的 canonical Skill Markdown 文件，并执行全量静态扫描验证零断链且全部目标文件真实存在（同时核对 `guru-upgrade-tools`/`guru-upgrade-installation` 的源码路径语义不受破坏） | 消除移出平台目录 JSON/示例后的文档断链，保持跨平台可读性 | 无偏离 |
| Issue #1009 行为要求 4 | 沿用既有 `previous_manifest` 清理与冲突保护语义（不新增状态字段），更新受管 Spec 并经 `apply.sh --repo .` 同步本仓 dogfood | `retain` | 不新增任何 manifest 字段；复用 `previous_manifest` 差集清理 + `LEGACY_MANAGED_ASSET_HASHES` 清理 + `prune_empty_managed_skill_parents` 空目录回收；更新 `.trellis/spec/preset/installer.md`、`trellis/presets/guru-team/spec/workflow/skill-package-contract.md`、`trellis/presets/guru-team/spec/workflow/companion-scripts.md`；执行 `apply.sh --repo .` 同步 dogfood | 保持零新状态字段与既有冲突保护语义，同时同步受管规范与 dogfood 投影 | 无偏离 |

## 4. 模块、职责与设计取舍

### 4.1 单一权威纯规则函数（`trellis/skills/guru-team/runtime/installed.py`）

- 导出两个纯函数（仅依赖 `Path` 与 `interface` dict，零 I/O 副作用，零 `forbidden_kernel_values` 字面量）：
  - `filter_installed_package_files(package_root: Path, files: list[Path]) -> list[Path]`：过滤掉相对路径任一段位于 `RUNTIME_EXCLUDED_PACKAGE_ROOTS = frozenset({"tests", "evals"})` 的文件。
  - `filter_platform_public_files(package_root: Path, interface: dict[str, Any], files: list[Path]) -> list[Path]`：
    - 从 `interface.get("public_contracts", {}).get("invocation", {}).get("wrapper", "")` 读取声明的唯一公共包装路径（字符串，若为空则不投影任何 `scripts/` 文件）。
    - 仅保留满足以下任一条件的文件：
      1. `rel == Path("SKILL.md")`
      2. `rel.parts[0] in {"references", "templates", "agents"}`
      3. `bool(public_wrapper) and rel.as_posix() == public_wrapper`
    - 显式排除 `schemas/`、`examples/`、`evals/`、`consumers/`、`interface.json`、`commands.json`、`runtime/`、`tests/`、`errors/` 及任何未声明的 `scripts/*`。
- `public_files(package, interface, files)` 直接委托 `filter_platform_public_files(package, interface, files)`。
- 彻底删除 `installed.py` 中的 `PRIVATE_PROJECTION_ROOTS`、`PLATFORM_PACKAGE_REQUIRED_SCHEMA_PATHS`、`PLATFORM_PACKAGE_REQUIRED_PUBLIC_PATHS`、`PLATFORM_PACKAGE_PUBLIC_TEACHING_PATHS`。
- 在 `_validate()` 中增加对称安装态防残留断言（fail closed）：
  1. 已安装包目录与文件不得包含 `tests` 或 `evals`（新增 `package_private_eval_count` 统计或统一报错 `installed package <id> contains source-only evals`）；
  2. 不再遍历 `adapters` 写入 `expected`；若 `skills_root / "adapters"` 下存在任何 `eval` 目录或文件（或 `skills_root / "adapters/eval"` 存在），显式报错 `installed skills contain source-only adapters/eval`；
  3. 若 `skills_root / "schemas"` 存在任何 `skill-eval*.schema.json`，显式报错 `installed schemas contain source-only eval schema`；
  4. 若 `kernel_root / "eval_runner.py"` 存在，显式报错 `installed shared runtime contains source-only eval_runner.py`；
  5. 平台投影目录校验继续对比 `actual_inner != public_inner`（自动覆盖所有非白名单文件拒绝）。

### 4.2 安装器投影复用（`trellis/presets/guru-team/scripts/python/skill_file_projection.py`）

- 保持 `preset -> runtime` 单向依赖：通过相对于 `__file__` 定位的仓库根目录 `Path(__file__).resolve().parents[5] / "trellis/skills/guru-team"`（而非依赖 CWD）加载 `runtime.installed` 中的 `filter_installed_package_files` 与 `filter_platform_public_files`。
- `skill_package_installed_files(package_root)` 调用 `filter_installed_package_files(package_root, skill_package_source_files(package_root))`。
- `skill_platform_public_files(package_root)` 读取 `interface.json` 后调用 `filter_platform_public_files(package_root, interface, skill_package_source_files(package_root))`。
- 删除全部 110+ 行重复黑名单与特例清单代码。

### 4.3 安装清单与旧安装清理（`apply_guru_team_trellis_preset.py`、`preset_managed_inventory.py`、`skill_runtime_inventory.py`）

- `skill_runtime_inventory.py`：
  - 删除 `PLATFORM_PACKAGE_REQUIRED_SCHEMA_PATHS`、`PLATFORM_PACKAGE_REQUIRED_PUBLIC_PATHS`、`PLATFORM_PACKAGE_PUBLIC_TEACHING_PATHS`。
  - 从 `SKILL_RUNTIME_KERNEL_PATHS` 删除 `Path("eval_runner.py")`。
- `preset_managed_inventory.py`：
  - 从 `CURRENT_SKILL_SHARED_SCHEMAS` 删除全部 17 个 `skill-eval*.schema.json`（保留 `production-contract-manifest*`、`skill-interface*`、`skill-registry*`、`skill-commands*`、`intermediate-command-receipt-1.0.schema.json`、`skill-error-catalog.schema.json`）。
  - 向 `LEGACY_MANAGED_ASSET_HASHES` 添加：
    - `Path("scripts/bash/discover-skill-evals.sh")`: 3 个历史/当前受管 SHA-256；
    - `Path("scripts/bash/run-skill-evals.sh")`: 3 个历史/当前受管 SHA-256。
- `apply_guru_team_trellis_preset.py`（注意保持文件行数 `<= 3000`，当前 2777 行）：
  - 从 `MANAGED_ASSET_PATHS` 移除 `Path("scripts/bash/discover-skill-evals.sh")` 与 `Path("scripts/bash/run-skill-evals.sh")`。
  - 两处 `shared_root_name` 遍历（第 1139 行 `("schemas", "adapters", "contracts")` 与第 1882 行 `("schemas", "adapters", "contracts", "consumers")`）移除 `"adapters"`。
  - 验证 `prune_empty_activated_skill_removals` / `prune_empty_managed_skill_parents` 能自动清理被删空目录（`schemas/`、`examples/`、`evals/`、`consumers/`、`adapters/eval/`、`adapters/`），同时不触碰非空目录或平台根。

### 4.4 校验器与源码仓评测死分支清理（`validate.py`、`eval_runner.py`、`discover-skill-evals.sh`、`run-skill-evals.sh`、`trellis/guru-team-extension.json`）

- `trellis/skills/guru-team/runtime/validate.py`：
  - 分离 `INSTALLED_KERNEL_FILES`（不含 `eval_runner.py`）与 `SOURCE_ONLY_KERNEL_FILES = {"eval_runner.py"}`，源码模式校验 `APPROVED_SOURCE_KERNEL_FILES = INSTALLED_KERNEL_FILES | SOURCE_ONLY_KERNEL_FILES`；对比 `skill_runtime_inventory.py` 时将 `actual_python - SOURCE_ONLY_KERNEL_FILES` 与 `declared_python` 严格对齐。
  - `validate(..., platform_root=...)` 分支直接复用 `installed.filter_platform_public_files` 校验实际投影集合与白名单完全一致（关闭原黑名单校验漏洞）。
- `trellis/workflows/guru-team/scripts/bash/discover-skill-evals.sh` 与 `run-skill-evals.sh`：
  - 直接删除 `elif [[ -x "$LAYOUT_ROOT/.trellis/guru-team/runtime/resolve-python.sh" ]]; then ...` 已安装布局回退分支，仅保留源码仓布局。
- `trellis/skills/guru-team/runtime/eval_runner.py`：
  - `main()` 参数 `--mode` 收窄为 `choices=("source",)`；`roots()` 删除已安装模式分支（保留 `source` 路径），删除无用的 `validate_skill_installed` 导入（确认无其他调用方）。
- `trellis/guru-team-extension.json`：
  - 在 `public_api.skill_evals` 增加 `"availability": "source_only"`（或核对 extension schema 允许字段后再精确标注，确保不破坏 schema 2.0 校验），并将 `discover-skill-evals`、`run-skill-evals` 从已安装 `companion_scripts` 移至明确的 `source_only_companion_scripts`（先检查 `extension` schema 与相关单测约束后再落定精确字段名）。

### 4.5 41 个 Skill 文档路径改写

- 扫描 `trellis/skills/guru-team/packages/*/{SKILL.md,references/**/*.md}`：
  - 将指向包内非平台资源（`schemas/...`、`examples/...`、`consumers/...`、`interface.json`、`commands.json` 等）的 Markdown 链接和反引号裸路径统一改写为 `.trellis/guru-team/skills/packages/<skill-id>/...`；
  - 将指向顶层共享目录（`../../../consumers/...`、`consumers/...`）的引用改写为 `.trellis/guru-team/skills/consumers/...`；
  - 保留 `references/**`、`templates/**`、`agents/**`、`scripts/<wrapper>` 的合法相对路径，以及 `guru-upgrade-tools`/`guru-upgrade-installation` 中指向完整源码仓路径的说明。

### 4.6 验证脚本与测试收敛

- `verify_trellis_compatibility_matrix.py`（`_run_installed_smokes`）：移除对 `run-skill-evals.sh --mode installed` 和 `package / "evals/evals.json"` 的调用；改为针对选定 Skill 执行 `check-skill-packages.sh --mode installed`、`discover-skill-contract.sh --mode installed` 以及公共 wrapper / `run-skill-command.sh` 直接已安装运行时 smoke。
- `verify_throwaway_python_routing.py`：同步更新 `_run_installed_smokes` 源码 AST 期望（由 `'wrappers / "run-skill-evals.sh"'` 更新为新的直接运行时 smoke 入口如 `'wrappers / "discover-skill-contract.sh"'` 及 `run-skill-command.sh`，并同步检查 `verify_throwaway_python_routing` 的 caller/inventory 断言）。
- `verify-managed-python-runtime.sh`：移除 `$TARGET` 上已安装 `discover-skill-evals.sh`、`run-skill-evals.sh` 与 `adapters/eval/$adapter_id.sh` 的调用及对应断言；保留 `$SOURCE` 源码仓 `--mode source`（含既有 `GURU_TEAM_DISPATCHER="$TARGET/.trellis/guru-team/scripts/bash/run-skill-command.sh"` 驱动已安装 dispatcher）及源码仓 adapter 探针验证。
- `verify_installed_phase0_transcript.py`：若其 `installed_eval_runs` 依赖已安装 `run-skill-evals.sh --mode installed`，改为调用源码仓 `run-skill-evals.sh --mode source` 搭配 `GURU_TEAM_DISPATCHER` 指向已安装目标仓（或直接驱动已安装公共 wrapper），彻底脱离业务仓已安装 `evals/` 依赖。
- `test_bytecode_hygiene.py`：在 `test_complete_verify_on_real_installed_projections` 中不再假定平台目录下存在 `guru-check-task/evals/files/native-range-boundary.py`（改用真实落在平台白名单或模拟 `.py` 字节码缓存场景测试 dogfood 校验器的 `.pyc`/`.pyo` 忽略行为，同时保留源码包 `test_existing_selectors_and_digest_keep_their_scopes` 对 `evals/` 字节码过滤的覆盖）。
- `test_public_skill_examples.py`：收敛为验证新的平台白名单行为（平台目录仅包含白名单文件，且不含 `schemas/`/`examples/`/`evals/`/`consumers/`/`interface.json`/`commands.json`，而 `.trellis/guru-team/skills/packages/<id>/` 仍完整保留运行时 `schemas/` 与 `examples/`）。
- `test_apply_guru_team_trellis_preset.py` 及其他受影响单测：更新关于 `discover-skill-evals.sh`、`run-skill-evals.sh`、`adapters/eval/*`、`evals/` 与平台白名单投影的断言，并补充已有仓库升级清理（无冲突全量清理 + 本地修改冲突保留）与 `installed.py` 禁止残留 eval 资产的自动化回归用例。

## 5. 接口与数据

- **内部 Python 规则函数接口**（`trellis/skills/guru-team/runtime/installed.py`）：
  - `filter_installed_package_files(package_root: Path, files: list[Path]) -> list[Path]`
  - `filter_platform_public_files(package_root: Path, interface: dict[str, Any], files: list[Path]) -> list[Path]`
  - 生产者：`runtime/installed.py`；直接消费者：`runtime/installed.py`、`runtime/validate.py`、`skill_file_projection.py`。
- **CLI 边界变化**：
  - `eval_runner.py`（`discover-skill-evals` / `run-skill-evals`）：`--mode` 仅接受 `source`，不再接受 `installed`（传 `installed` 返回标准参数错误退出码 2）。
  - `trellis/guru-team-extension.json`：按 schema 2.0 兼容方式标注离线 eval 能力为 source-only。
- **持久化状态与 Schema**：不新增任何 manifest/task/session 字段或 schema 版本。41 个 Skill 业务 DTO Schema 与 typed exits 零变化。

## 6. 执行顺序、正常分支与结构化错误返回

安装与校验均保持单一直接线性路径，无中间协调层、无锁/CAS/TOCTOU 重读、无功能开关、无自造幂等或回执表：

1. **安装路径（`apply.sh` → `apply_guru_team_trellis_preset.py`）**：
   - 遍历 canonical packages → 调用 `skill_package_installed_files`（过滤 `tests`/`evals`）生成 `.trellis/guru-team/skills/packages/<id>/` 投影，调用 `skill_platform_public_files`（显式白名单）生成各已选平台目录投影；
   - 仅分发运行期共享目录 `schemas/`（排除 17 个 eval schema）、`contracts/`、`consumers/` 与不含 `eval_runner.py` 的共享内核；
   - 对比 `previous_manifest` 清理未改动旧投影文件；遍历 `LEGACY_MANAGED_ASSET_HASHES` 清理未改动旧 `discover-skill-evals.sh` / `run-skill-evals.sh`（本地修改则写入 `.new` sidecar 并报告冲突，安全保留原文件）；
   - 激活后通过 `prune_empty_activated_skill_removals` 回收空目录。
2. **校验路径（`check-skill-packages.sh --mode installed` → `installed.py`）**：
   - 验证平台目录集合严格等于 `filter_platform_public_files` 输出；
   - 验证已安装包不含 `tests/` 或 `evals/`；
   - 验证 `.trellis/guru-team/skills/adapters/eval/`、`schemas/skill-eval*.schema.json` 与 `runtime/eval_runner.py` 均不存在；任一违反均返回结构化 `status="failed"` 与具体错误消息列表（退出码 2）。
3. **源码校验路径（`check-skill-packages.sh --mode source` → `validate.py`）**：
   - 校验源码内核等于 `INSTALLED_KERNEL_FILES | SOURCE_ONLY_KERNEL_FILES`，且 `skill_runtime_inventory.py` 严格等于安装内核 Python 文件集合；
   - 传入 `--platform-root` 时复用 `filter_platform_public_files` 校验投影集合一致。

## 7. 真实兼容、事务衔接与切片集成

本批仅存在一处真实已有安装升级兼容边界，直接复用既有机制、不新增兼容层：
- **已有业务仓库升级清理**：旧版本安装记录在 `previous_manifest.skill_packages.files`（旧平台 JSON、旧 `packages/*/evals/`、旧 `adapters/eval/`、旧 17 个 eval schema、旧 `runtime/eval_runner.py`、遗留 `.agent/skills/`）及 `previous_manifest.install.managed_assets` + `managed_asset_hashes`（旧 `discover-skill-evals.sh`、`run-skill-evals.sh`）。新版安装器复用既有 `previous_manifest` 差集清理与 `LEGACY_MANAGED_ASSET_HASHES` 哈希核对机制：未改动旧文件自动删除并裁剪空目录；有手工修改的文件安全保留并生成 `.new` 冲突报告。无外部服务或数据迁移副作用，无需功能开关或回滚协议。

## 8. 验证设计

遵循 `.trellis/spec/workflow/quality-guidelines.md#test-and-validation-value`，每项验证直接观察受支持入口的可观察行为，不写配置键值断言或私有实现绑定：

| 验证 ID | 对应需求 / AC | 验证层级与入口 | 预期可观察结果与证据边界 |
| --- | --- | --- | --- |
| `V1` | REQ-1、REQ-2 / `AC-1` | 代表性干净临时仓库：运行 `trellis/presets/guru-team/scripts/bash/apply.sh --repo <tmp> --platform claude --platform codex --platform cursor`，检查目录树并运行 `check-skill-packages.sh --root <tmp> --mode installed --json` 与平台目录公共 wrapper（如 `.agents/skills/guru-select-workflow-mode/scripts/invoke.sh`） | 平台目录仅含白名单文件（两个 Codex 编排包保留 `agents/openai.yaml`），无任何 `schemas/`/`examples/`/`evals/`/`consumers/`/`interface.json`/`commands.json`；`.trellis/guru-team/` 无任何离线评测资产；安装态校验通过且公共 wrapper DTO 校验返回合法 typed exit |
| `V2` | REQ-4 / `AC-2` | 自动化单测 + 模拟已有仓库升级验证：构造带匹配 `previous_manifest`、旧平台冗余 `.json`、旧离线评测资产（含旧 `discover-skill-evals.sh`/`run-skill-evals.sh`）与遗留 `.agent/skills/` 的仓库，分别测试无冲突升级与含 1 处本地手工修改的升级 | 无冲突场景全部旧冗余文件与空目录被移除且 `check-skill-packages.sh --mode installed --json` 通过；手工修改场景该文件被保留并报告冲突、其余未改旧冗余文件被移除 |
| `V3` | REQ-3 / `AC-3` | 全量 41 个 canonical Skill 文档静态扫描（Python 脚本检查所有 `SKILL.md` 与 `references/*.md` 的 Markdown 链接与反引号裸路径） | 零指向已移出平台目录资源的断链；全部 `.trellis/guru-team/skills/packages/<id>/...` 与 `.trellis/guru-team/skills/consumers/...` 引用均指向源码中实际存在的目标文件 |
| `V4` | REQ-2 / `AC-4` | 源码仓离线评测定向抽样：运行 `trellis/workflows/guru-team/scripts/bash/discover-skill-evals.sh --root . --mode source --skill guru-sync-base --json` 与 `run-skill-evals.sh --root . --mode source --skill guru-sync-base --adapter shared --case skipped-route ...`，并验证传 `--mode installed` 被拒绝 | 源码仓 `--mode source` 发现与抽样执行通过；`--mode installed` 返回非零参数错误 |
| `V5` | REQ-1、REQ-2、REQ-4 / `AC-4` | 本仓 dogfood 同步与完整性校验：`apply.sh --repo .`、`check-dogfood-overlay-drift.sh`、`validate_upstream_ownership.py`、`check-skill-packages.sh --root . --mode source --json`、`check-skill-packages.sh --root . --mode installed --json` | dogfood 零漂移；所有权、源码态与安装态包校验全绿 |
| `V6` | REQ-1、REQ-2、REQ-4 / `AC-4` | 受影响单元测试与脚本检查：`test_apply_guru_team_trellis_preset.py`、`test_public_skill_examples.py`、`test_dogfood_platform_selection.py`、`test_bytecode_hygiene.py`、`test_preset_transaction_installer.py`、`runtime/tests/` 受影响单测、`verify_throwaway_python_routing.py check-inventory`、`verify-managed-python-runtime.sh` | 全部受影响测试与受管运行时验证脚本通过；本单不执行完整多平台 Throwaway 矩阵（留由专门矩阵/Release Gate Issue 承担） |

## 9. Canonical 引用、本轮差额与实际未决项

- **Architecture authority 差额与晋升路径**：
  - 命中 `docs/architecture/04-integrations/distribution.md`（`ARCH-INT-006`、`ARCH-INT-012`）与 `docs/architecture/adr/codex-shared-skills.md`（`ADR-CODEX-SHARED-SKILLS` 公共集合重审）。
  - 隔离贡献位于 `docs/architecture/contributions/1009-skill-projection-whitelist.md`，候选 ADR 位于 `docs/architecture/contributions/1009-skill-projection-whitelist-adr.md`。实现与自检完成后，由原 Architecture owner 在提交前 `final_integration` 将更新整合写入 `docs/architecture/04-integrations/distribution.md` 并落位 `docs/architecture/adr/skill-projection-whitelist.md`，读回确认（`integrated_pending_review`），再由提交后独立 Branch Review 建立 `reviewed_promoted`。
- **RDT authority 差额**：
  - 命中 `docs/requirements/current/codex-skill-distribution.md`（`R724-01` 提及“公共文件集合保持原分发合同”）及对应 `docs/design/current/codex-skill-distribution.md`、`docs/test/current/codex-skill-distribution.md`；在 `final_integration` 前由原 RDT owner 核对是否需同步一行对白名单投影集合的引用（引用 `ADR-SKILL-PROJECTION-WHITELIST` 与受管 Spec），避免与新白名单语义抵触。
- **Managed & Repo Specs 差额**：
  - `.trellis/spec/preset/installer.md`（本仓项目 Spec）
  - `trellis/presets/guru-team/spec/workflow/skill-package-contract.md`（canonical 受管 Spec）
  - `trellis/presets/guru-team/spec/workflow/companion-scripts.md`（canonical 受管 Spec）
- **实际未决项**：无阻塞未决项。
