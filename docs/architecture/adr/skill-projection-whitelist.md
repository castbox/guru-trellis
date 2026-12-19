# ADR-SKILL-PROJECTION-WHITELIST：平台 Skill 投影白名单与离线评测 source-only 收敛

状态：`integrated_pending_review`（归属 Task `issue-1009-skill-projection-whitelist` / Delivery `d85b3c06-3a01-4b72-b4ae-68d1603257a1`，经提交后独立 Branch Review 确认后成为 `accepted`）。
来源：`https://github.com/castbox/guru-trellis/issues/1009`。
适用基线：`40364cae77c470395903129b056552034e6fbea6`；Architecture identity 保持 `guru-trellis-architecture`。

## 通用原则与绝对边界（置顶）

1. **平台目录最小白名单原则**：业务仓库各声明平台目录（`.agents/skills/<id>/`、`.claude/skills/<id>/`、`.cursor/skills/<id>/` 等）仅承载 AI 发现、阅读、原生策略与入口调用所需文件：`SKILL.md`、`references/**`、`templates/**`、`agents/**` 与 `interface.json` 声明的公共入口脚本 `scripts/<wrapper>`；严禁向平台目录投影 `schemas/`、`examples/`、`evals/`、`consumers/`、`interface.json`、`commands.json`、`runtime/`、`tests/` 或 `errors/`。
2. **规则单一权威（SSOT）与单向依赖**：平台白名单与运行时包排除（`{"tests", "evals"}`）纯规则函数唯一定义在 `trellis/skills/guru-team/runtime/installed.py`；`skill_file_projection.py`（安装器）与 `validate.py`（校验器）单向复用同一规则，禁止维护第二份投影清单或包级特例覆写表。
3. **离线评测资产 source-only 边界**：离线评测基础设施（`packages/*/evals/`、`adapters/eval/**`、17 个 `skill-eval*.schema.json`、`runtime/eval_runner.py`、`discover-skill-evals.sh`、`run-skill-evals.sh`）仅在 `guru-trellis` 源码仓通过 `--mode source` 使用，不再分发到业务仓库，也不保留已安装模式回退分支；业务仓运行时校验目录 `.trellis/guru-team/skills/packages/<id>/` 完整保留 `runtime/`、`schemas/`、`examples/`、`consumers/`、`interface.json`、`commands.json` 与 `errors/`。

## 问题与采用决策

旧实现采用黑名单排除（仅排除 `{"runtime", "tests", "errors"}`）叠加三张跨文件重复维护的包级覆盖表（`PLATFORM_PACKAGE_*`），导致默认安装向多个平台目录重复拷贝数千个非运行期 JSON 与离线评测副本，同时向业务仓 `.trellis/guru-team/` 分发整套离线评测基础设施。经核实，`launch.sh` 已将平台目录公共 wrapper 重定向至 `.trellis/guru-team/skills/packages/<id>/` 完成 JSON DTO 校验，平台目录与业务仓运行期均不依赖离线评测资产。

采用 `target_native` 直接减法方案：
- 在 `runtime/installed.py` 建立纯函数白名单（`filter_platform_public_files`）与运行时排除规则（`filter_installed_package_files`），`skill_file_projection.py` 与 `validate.py` 单向复用，并删除三张 `PLATFORM_PACKAGE_*` 特例表；
- 停止分发所有离线评测资产，删除 `discover-skill-evals.sh`、`run-skill-evals.sh` 与 `eval_runner.py` 中的已安装模式回退死分支；在 `installed.py` 显式 fail-closed 禁止业务仓残留 `evals/`、`adapters/eval/`、`skill-eval*.schema.json` 与 `eval_runner.py`，在 `validate.py` 区分源码内核清单与安装内核清单，在 `trellis/guru-team-extension.json` 标注评测能力 `source_only`；
- 统一将 41 个 Skill 文档指向非平台资源的相对路径与裸路径改写为 `.trellis/guru-team/skills/packages/<id>/...` 或 `.trellis/guru-team/skills/consumers/...`；
- 沿用既有 `previous_manifest` 差集清理与 `LEGACY_MANAGED_ASSET_HASHES` 冲突保护机制清理旧安装冗余文件与旧 eval bash 脚本，不新增任何状态字段、双读层或功能开关。

## 窄替代范围与保留不变项

- **窄替代**：更新 `ARCH-INT-006` 中平台公共投影集合（由黑名单改为最小白名单），并更新 `ARCH-INT-012` 中关于已安装业务仓运行离线 evals 的旧表述（收敛为源码仓 `--mode source` 离线评测 + 已安装目标仓直接运行时 smoke）。同时补充 [ADR-CODEX-SHARED-SKILLS](codex-shared-skills.md) 的公共集合重审结果：保留其 `.agents/skills/` 单一根、`agents/openai.yaml` 及精确平台选择合同不变，仅收窄投影文件集合。
- **保持不变**：`ARCH-DOM-005`、`ARCH-DOM-020`、`ARCH-INT-023`、41 个 Skill ID/typed exits/业务 Schema、`.trellis/guru-team/skills/packages/<id>/` 运行时 DTO 校验链路及 `previous_manifest` 冲突保护语义均保持不变。

## 替代方案、成本与重审条件

- **替代方案比较**：仅向黑名单补充 `"evals"` 会遗留 `schemas/`/`examples/`/`consumers/`/`interface.json`/`commands.json` 的跨平台重复拷贝及双份维护风险；新增功能开关或双轨投影违背 `minimum-necessary-complexity` 与反防御规范。显式白名单 + source-only 减法是满足全部约束的最短直接路径。
- **成本与重审条件**：一次性更新 41 个 Skill 文档路径、相关测试、验证脚本与 dogfood 副本；后续若受支持平台新增必须在平台根直接发现的元数据目录（类比 `agents/**`），经新需求在单一权威白名单中评审增补。

## 验证与生效

按 Task `issue-1009-skill-projection-whitelist` D1 的 `V1`–`V6` 验收矩阵完成验证（代表性干净安装、旧版升级清理与本地修改冲突保护、41 包断链静态扫描、源码仓 `--mode source` 评测抽样、本仓 dogfood 同步及漂移/所有权/单元测试），并由提交后独立 Branch Review 核对固定区间后生效。
