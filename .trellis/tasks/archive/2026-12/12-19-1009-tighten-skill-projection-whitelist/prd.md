# 收紧 preset 平台与运行时 Skill 投影白名单整体需求

## 1. 来源与术语

| 稳定标识 | 可解析 locator | 章节 / 条款 | 角色 | 本 Task 用途 |
| --- | --- | --- | --- | --- |
| `SRC-ISSUE-1009` | `https://github.com/castbox/guru-trellis/issues/1009` | 背景与问题、目标与范围、真实调用方与场景、行为要求、验收与验证、实际未决项 | 要求（Direct Source） | 本 Task 唯一需求来源与验收边界 |
| `SRC-ISSUE-1009-DESIGN` | `https://github.com/castbox/guru-trellis/issues/1009` | 行为要求 1–4（`runtime/installed.py` 单一权威、离线 `evals/` source-only、Skill 文档权威路径统一、`previous_manifest` 清理） | 约定设计（`design_constraint`） | 约束单一真值归属、减法删除边界与清理机制，具体落点在选定 Delivery `design.md` 第 3 节核对 |
| `SRC-SPEC-INSTALLER` | `trellis/presets/guru-team/spec/preset/installer.md` | preset 投影、受管清单与 `previous_manifest` 清理规则 | 证据 / 待同步规范 | 核对受管安装规范并同步更新投影与 `evals/` 分发描述 |
| `SRC-SPEC-SKILL-PKG` | `trellis/presets/guru-team/spec/workflow/skill-package-contract.md` | Skill 包结构、平台投影与 `evals/` 分发约定 | 证据 / 待同步规范 | 核对包契约并同步更新受管规范 |
| `SRC-SPEC-COMPANION` | `trellis/presets/guru-team/spec/workflow/companion-scripts.md` | 伴随脚本与评测入口约定 | 证据 / 待同步规范 | 核对 `discover-skill-evals` / `run-skill-evals` source-only 约定 |
| `SRC-HISTORY-449` | `https://github.com/castbox/guru-trellis/issues/449` | Skill `tests/` 视为 package-private 并停止分发到业务仓库 | 历史 | 说明本 Task 延续的减法方向，不派生额外功能 |

术语说明：

- **平台目录**：业务仓库中供不同 AI 平台发现和读取 Skill 的目录，包括 `.agents/skills/<id>/`、`.claude/skills/<id>/`、`.cursor/skills/<id>/` 等已声明平台目录。
- **运行时安装目录**：业务仓库中承载受管运行时与完整包资源的 `.trellis/guru-team/`（含 `.trellis/guru-team/skills/packages/<id>/` 与 `.trellis/guru-team/skills/consumers/`）。
- **离线评测资产**：仅用于 `guru-trellis` 源码仓离线评测的文件集合，包括包内 `skills/packages/*/evals/`、顶层 `skills/adapters/eval/`、17 个 `skills/schemas/skill-eval*.schema.json`、`runtime/eval_runner.py`、`scripts/bash/discover-skill-evals.sh` 与 `scripts/bash/run-skill-evals.sh`。

## 2. 背景与问题

基于 `origin/main`（`40364cae7`）核对，当前 Guru Team preset 安装器会向目标业务仓库写入大量非运行期必需的文件：

1. **平台目录重复拷贝大量冗余文件**：默认安装向 `.agents/skills/`、`.claude/skills/`、`.cursor/skills/` 各重复拷贝大量 `schemas/`、`examples/`、`evals/`、`consumers/`、`interface.json` 与 `commands.json` 副本（3 平台合计约 8,872 个 `.json` / 33.2 MB；含遗留 `.agent/skills/` 时更高）。
2. **业务仓库被分发整套离线评测基础设施**：安装器将包内 `evals/`、顶层 `adapters/eval/`、17 个 `skill-eval*.schema.json`、`runtime/eval_runner.py`、`discover-skill-evals.sh` 与 `run-skill-evals.sh` 写入业务仓 `.trellis/guru-team/`，而业务仓运行时 DTO 校验仅依赖各 Skill 包装脚本经 `launch.sh` → `command.py` → `runtime/*.py` → `schema.py` 校验 `.trellis/guru-team/skills/packages/<id>/schemas/` 与 `contracts/`，运行期对离线评测资产无调用。
3. **规则双份维护且黑名单存在漏洞**：`trellis/presets/guru-team/scripts/python/skill_file_projection.py` 与 `trellis/skills/guru-team/runtime/installed.py` 各自维护黑名单投影逻辑（仅排除 `{"runtime", "tests", "errors"}`）和 3 个 `PLATFORM_PACKAGE_*` 特例清单，且运行时包过滤仅排除 `tests`、未排除 `evals`；`apply_guru_team_trellis_preset.py`、`preset_managed_inventory.py` 与 `skill_runtime_inventory.py` 仍将离线评测资产列入受管安装清单。

## 3. 目标与非目标

### 目标与承担范围

1. 在 `trellis/skills/guru-team/runtime/installed.py` 确立单一权威（SSOT）的平台白名单投影规则与运行时包过滤规则，由 `trellis/presets/guru-team/scripts/python/skill_file_projection.py` 直接复用，消除平台目录冗余 JSON/评测副本，同时保留 Codex 原生显式调用策略文件 `agents/**`。
2. 将整套离线评测资产收归 source-only，停止分发至业务仓库，直接删除脚本与运行器中的已安装模式死回退分支，并在 `trellis/guru-team-extension.json` 标注其 source-only 能力边界。
3. 全量修正 41 个 canonical Skill 包的 `SKILL.md` 与 `references/*.md` 中指向已移出平台目录资源的相对路径与反引号裸路径，按目标归属统一改写为 `.trellis/guru-team/skills/packages/<skill-id>/...` 或 `.trellis/guru-team/skills/consumers/...`。
4. 同步更新校验器（`installed.py`、`validate.py`）、受影响的验证脚本与单元测试、受管 Spec 文档，并通过 `apply.sh --repo .` 同步本仓 dogfood 副本。

### 明确排除项（非目标）

- 不修改现有 41 个业务/流程 Skill ID、typed exits、业务 JSON Schema 协议或工作流阶段顺序。
- 不改变业务仓运行时 DTO 校验链路（`.trellis/guru-team/skills/packages/<id>/{runtime,schemas,examples,consumers,commands.json,interface.json}` 与 `.trellis/guru-team/skills/contracts/**` 继续保留）。
- 不处理历史旧版本业务 Schema 清理、`.trellis/tasks/archive/` 迁移或 `SKILL_INTEGRATION_TEST_PATHS` 独立清理。
- 不修改上游 Trellis 源码，不新增功能开关、兼容垫片/双轨或完整多平台 Throwaway 矩阵验收。

## 4. 真实调用方、场景与流程

### SC-1 新业务仓库安装 preset

- **调用方**：在新业务仓库中执行 `apply.sh` 安装 Guru Team preset 的研发人员或安装脚本。
- **前置条件**：干净 Git 仓库，已初始化基础 Trellis 配置或按 README 安装路径执行。
- **触发动作**：运行 preset installer 安装所选平台（如 `.agents/skills/`、`.claude/skills/`、`.cursor/skills/`）与 `.trellis/guru-team/`。
- **处理行为**：安装器复用 `runtime/installed.py` 的平台白名单规则投影平台目录，复用运行时包过滤规则安装 `.trellis/guru-team/skills/packages/<id>/`，不写入任何离线评测资产。
- **可观察结果**：平台目录仅包含白名单文件（其中 `guru-orchestrate-issue-dag` 与 `guru-orchestrate-issue-sequence` 在 `.agents/skills/` 保留 `agents/openai.yaml`）；`.trellis/guru-team/` 不含离线评测资产；`check-skill-packages.sh --mode installed --json` 通过；从平台目录调用 Skill 公共 wrapper 正常完成 JSON DTO 校验。

### SC-2 已有业务仓库升级并清理旧冗余资产

- **调用方**：已安装旧版 Guru Team preset 的业务仓库维护者。
- **前置条件**：仓库包含匹配 `previous_manifest` 的旧版平台冗余 `.json`、旧离线评测资产及记录在 `previous_manifest` 中的遗留 `.agent/skills/`。
- **触发动作**：使用新版 preset installer 执行正规更新。
- **处理行为**：沿用 `apply_guru_team_trellis_preset.py` 既有 `previous_manifest` 清理与冲突保护逻辑，比对旧清单与当前清单差异及文件修改状态。
- **可观察结果**：无本地修改时，所有旧平台冗余文件、旧离线评测资产与遗留 `.agent/skills/` 均被自动移除且安装态校验通过；若某待清理旧文件存在本地手工修改，该文件被安全保留并报告冲突，其余未修改旧冗余文件被移除，不静默覆盖。

### SC-3 AI 跨平台读取 Skill 文档并调用入口脚本

- **调用方**：在 `.agents/skills/`、`.claude/skills/` 或 `.cursor/skills/` 中读取 Skill 的 AI Agent。
- **前置条件**：目标仓库已安装新版 preset。
- **触发动作**：AI 读取任意 Skill 的 `SKILL.md` 与 `references/*.md` 并按文中引用定位 schema/example/consumer 或执行公共 wrapper。
- **处理行为**：文档路径直接指向 `.trellis/guru-team/skills/packages/<skill-id>/...` 或 `.trellis/guru-team/skills/consumers/...`；公共 wrapper 经 `launch.sh` 路由至 `.trellis/guru-team/skills/packages/<id>/` 执行校验。
- **可观察结果**：全部 41 个 Skill 文档中无指向已移出平台目录资源的断链，所有权威路径均指向真实存在文件；Codex 编排 Skill 通过 `agents/openai.yaml` 保持显式调用策略。

### SC-4 `guru-trellis` 源码仓离线评测与验证脚本运行

- **调用方**：在 `guru-trellis` 源码仓运行评测与回归验证的开发者或 CI。
- **前置条件**：处于 `guru-trellis` 源码仓工作区。
- **触发动作**：执行 `discover-skill-evals.sh --mode source`、`run-skill-evals.sh --mode source`、已安装 smoke 验证脚本、本仓 dogfood 同步及单元测试。
- **处理行为**：离线评测仅在 `--mode source` 下运行；兼容性矩阵与路由自检对已安装目标仓执行直接运行时 smoke；`verify-managed-python-runtime.sh` 仅保留源码仓 `--mode source`（含既有 `GURU_TEAM_DISPATCHER`）验证。
- **可观察结果**：源码仓离线评测定向抽样通过；已安装运行时 smoke 与全部受影响单元测试、dogfood 漂移与所有权校验通过。

## 5. 行为要求

### REQ-1 单一权威白名单投影与安装态校验（关联 SC-1、SC-3，来源 `SRC-ISSUE-1009` 行为要求 1）

1. 在 `trellis/skills/guru-team/runtime/installed.py` 唯一定义平台白名单投影规则与运行时包过滤规则（纯规则函数），`trellis/presets/guru-team/scripts/python/skill_file_projection.py` 直接复用该规则，消除双份重复维护。
2. 平台目录（所有已声明平台）仅投影：`SKILL.md`、`references/**`、`templates/**`、`agents/**`（覆盖 `guru-orchestrate-issue-dag` 与 `guru-orchestrate-issue-sequence` 的 `agents/openai.yaml`）以及 `interface.json` 声明的公共入口脚本 `scripts/<wrapper>`。
3. 平台目录不得包含 `schemas/`、`examples/`、`evals/`、`consumers/`、`interface.json`、`commands.json`、`runtime/`、`tests/` 或 `errors/`。
4. 彻底移除 `skill_runtime_inventory.py` 与 `installed.py` 中的 `PLATFORM_PACKAGE_REQUIRED_SCHEMA_PATHS`、`PLATFORM_PACKAGE_REQUIRED_PUBLIC_PATHS`、`PLATFORM_PACKAGE_PUBLIC_TEACHING_PATHS` 及对应分支，删除或收敛绑定旧平台 JSON 拷贝的过时单测（如 `test_public_skill_examples.py`）；同步更新 `validate.py` 的 `platform_root` 校验与白名单一致。

### REQ-2 离线评测资产收归 source-only 与死分支清理（关联 SC-1、SC-4，来源 `SRC-ISSUE-1009` 行为要求 2）

1. 运行时包过滤排除 `{"tests", "evals"}`；`installed.py` 对称校验业务仓已安装包不含 `evals/`（与 `#449` 禁止 `tests/` 一致）。
2. 修改 `apply_guru_team_trellis_preset.py`、`preset_managed_inventory.py` 与 `skill_runtime_inventory.py`，停止向业务仓分发 `skills/adapters/eval/**`、17 个 `skill-eval*.schema.json`、`scripts/bash/discover-skill-evals.sh`、`scripts/bash/run-skill-evals.sh` 与 `runtime/eval_runner.py`。
3. 更新 `installed.py`（不再预期已安装 `adapters`，并禁止业务仓残留 `adapters/eval/` 与 `eval_runner.py`）和 `validate.py`（源码仓保留 `eval_runner.py` 与 `evals/` 校验，与业务仓安装内核清单清晰分离）。
4. 删除退役死分支：`discover-skill-evals.sh` 与 `run-skill-evals.sh` 移除 `.trellis/guru-team` 已安装布局回退分支，`eval_runner.py` 移除 `--mode installed` 分支，并在 `trellis/guru-team-extension.json` 明确标注 `discover-skill-evals`、`run-skill-evals` 与 `skill_evals` 为 source-only 能力；源码仓 `--mode source` 评测保持完整可用。
5. 更新本仓受影响验证脚本与测试：
   - `verify_trellis_compatibility_matrix.py`（`_run_installed_smokes`）与 `verify_throwaway_python_routing.py` 改为直接已安装运行时 smoke（`check-skill-packages.sh --mode installed`、`discover-skill-contract.sh --mode installed` 与公共 wrapper / `run-skill-command.sh`），彻底解耦离线 `evals/`；
   - `verify-managed-python-runtime.sh` 移除 `$TARGET` 上对已安装 `discover-skill-evals.sh`、`run-skill-evals.sh` 与 `adapters/eval/*` 的调用，保留源码仓 `--mode source`（含既有 `GURU_TEAM_DISPATCHER` 驱动已安装 dispatcher）验证；
   - `verify_installed_phase0_transcript.py` 与 `test_bytecode_hygiene.py` 脱离对业务仓已安装 `evals/` 文件的依赖。

### REQ-3 Skill 文档权威路径统一（关联 SC-3，来源 `SRC-ISSUE-1009` 行为要求 3）

1. 全量扫描并更新 `trellis/skills/guru-team/packages/*` 中全部 41 个 Skill 的 `SKILL.md` 与 `references/*.md` 指向已移出平台目录资源（`schemas/`、`examples/`、`consumers/`、`interface.json`、`commands.json` 等）的相对路径，覆盖 Markdown 链接与反引号内裸路径（含 `.md` 教学示例，如 `../examples/issue-content/*/process.md`、`../examples/planning-body/*/process.md` 与 `guru-create-task/SKILL.md` 裸路径）。
2. 按目标实际位置改写：包内资源改为 `.trellis/guru-team/skills/packages/<skill-id>/...`；顶层共享目录引用改为 `.trellis/guru-team/skills/consumers/...`，达到静态扫描零断链。

### REQ-4 已有仓库清理、受管 Spec 更新与本仓 dogfood 同步（关联 SC-2、SC-4，来源 `SRC-ISSUE-1009` 行为要求 4）

1. 沿用 `apply_guru_team_trellis_preset.py` 既有的 `previous_manifest` 清理与冲突保护语义，不新增状态字段或清理机制；升级已有仓库时自动删除未改动的旧平台冗余文件、旧离线评测资产与记录在 `previous_manifest` 中的遗留 `.agent/skills/`，安全保留本地手工修改文件并报告冲突。
2. 同步更新受管规范文档（`trellis/presets/guru-team/spec/preset/installer.md`、`trellis/presets/guru-team/spec/workflow/skill-package-contract.md`、`trellis/presets/guru-team/spec/workflow/companion-scripts.md`）中的投影与 `evals/` 分发描述。
3. 通过 `trellis/presets/guru-team/scripts/bash/apply.sh --repo .` 同步本仓 dogfood 副本，确保无漂移并通过所有权与安装态校验。

## 6. 约束与依赖

- **规范性约束**：本 Task 遵循 `AGENTS.md`（Markdown 定义流程、脚本执行确定性动作；canonical 源与 dogfood 副本同步；非 hack 扩展）、`.trellis/spec/workflow/clean-design-and-anti-defensive-policy.md`（纯减法与单一真值，不新增开关、兼容双轨或配置键值断言）及 `.trellis/spec/workflow/clear-technical-writing.md`。
- **兼容约束**：不改变 41 个 Skill ID、typed exits、业务 JSON Schema 或运行时 DTO 校验链路；`previous_manifest` 清理必须保持既有本地修改冲突保护语义。
- **验证范围约束**：按 `AGENTS.md` 第 6 节与 Issue #1009 约定，本 Task 执行 1 个代表性干净临时仓库安装验证、模拟已有仓库升级清理验证、41 个 Skill 文档断链静态扫描、源码仓离线评测定向抽样与本仓定向回归，不扩张为完整多平台 Throwaway 矩阵。
- **无外部阻塞依赖**：所需 canonical 源码、Python 运行时与本仓测试环境均在本地就绪。

## 7. 可观察验收与验证方式

| AC ID | 对应要求 / 场景 | 验证入口与输入 | 预期可观察结果 | 适用证据边界 |
| --- | --- | --- | --- | --- |
| `AC-1` | REQ-1、REQ-2 / SC-1 | 在 1 个代表性干净临时仓库执行 `apply.sh` 安装所选平台（`.agents/skills/`、`.claude/skills/`、`.cursor/skills/`），再执行 `check-skill-packages.sh --root <repo> --mode installed --json` 并调用至少 1 个平台目录公共 wrapper | 平台目录仅含白名单文件（Codex 两个编排 Skill 保留 `agents/openai.yaml`），无 `schemas/`、`examples/`、`evals/`、`consumers/`、`interface.json`、`commands.json`；`.trellis/guru-team/` 无任何离线评测资产；安装态校验通过且公共 wrapper DTO 校验正常 | 代表性干净临时仓库（不扩张完整多平台矩阵） |
| `AC-2` | REQ-4 / SC-2 | 构造带匹配 `previous_manifest`、包含旧平台冗余 `.json`、旧离线评测资产与遗留 `.agent/skills/` 的模拟已有仓库，分别执行无冲突更新与含 1 处本地手工修改的更新 | 无冲突场景自动移除所有旧冗余文件、旧离线评测资产与遗留 `.agent/skills/` 且 `check-skill-packages.sh --mode installed --json` 通过；本地修改场景安全保留修改文件并报告冲突，其余未修改旧冗余文件被移除 | 模拟已有仓库升级验证 |
| `AC-3` | REQ-3 / SC-3 | 对全部 41 个 Skill 的 `SKILL.md` 与 `references/*.md` 执行静态扫描（覆盖 Markdown 链接与反引号裸路径） | 零指向已移除平台目录资源的断链；全部 `.trellis/guru-team/skills/packages/<id>/...` 与 `.trellis/guru-team/skills/consumers/...` 引用均指向真实文件 | 全量 41 个 Skill 文档静态扫描 |
| `AC-4` | REQ-1、REQ-2、REQ-4 / SC-4 | 在源码仓执行 `discover-skill-evals.sh --mode source` 与 `run-skill-evals.sh --mode source` 定向抽样；在本仓执行 `apply.sh --repo .`、`check-dogfood-overlay-drift.sh`、`validate_upstream_ownership.py`、`check-skill-packages.sh`（`--mode source` 与 `--mode installed`）及受影响的投影、安装、校验、路由与字节码单元测试 | 源码仓离线评测定向抽样通过；dogfood 零漂移；所有权校验、源码态与安装态包校验及全部受影响单元测试通过 | 本仓源码与 dogfood 回归 |

## 8. 实际未决项

无阻塞未决项。所有行为要求、减法边界、单一真值落点与验收口径均已在 Issue #1009 明确，可进入 `guru-clarify-requirements:task_scope_requirements_acceptance` 审查并发布 `accept_scope`。
