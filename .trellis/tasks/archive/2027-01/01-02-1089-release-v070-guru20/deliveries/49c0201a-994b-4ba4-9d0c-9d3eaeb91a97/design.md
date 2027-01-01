# D2 — 本仓正式采用（v0.7.0-guru.20）设计

## 1. 设计目标、需求承接与内容基线

本设计承接整体 Task PRD（`.trellis/tasks/01-02-1089-release-v070-guru20/prd.md`）中的 `REQ-05`、`AC-03` 及 D2 PRD（`deliveries/49c0201a-994b-4ba4-9d0c-9d3eaeb91a97/prd.md`）的 `D2-REQ-01`、`D2-REQ-02`、`D2-AC-01`。

- **Development baseline `B`**：`5ef9511f78fba492b4a16eb3d8ce909ea5a08c92`（前序已交付 D1 head，为当前工作区 HEAD 的祖先提交）。
- **Planning `H0`**：`5ef9511f78fba492b4a16eb3d8ce909ea5a08c92`；**PR 目标分支**：`castbox/guru-trellis:main`。
- **Architecture 候选评估结论**：独立架构评审子代理已判定 D2 为 `no_architecture_impact`（`baseline_current`，宪法 `guru-trellis-design-constitution-v2`，基线 `guru-trellis-architecture`，变更合同 `guru-trellis-architecture-change-contract-v1`）。

## 2. 当前系统、边界与目标差额

- **前序交付**：D1（`d5329675-2772-445e-b6eb-2a6b054b7f4c`，PR `#1090`）已合入 `main`（`17a21feae72dbf89a413f8c680601ab5d79c2671`），规范源码与公开 README 已为 `0.7.0-guru.20`。
- **当前状态**：本任务工作区 `.trellis/guru-team/extension.json` 与受管升级包仍为 `0.7.0-guru.19`。
- **目标状态与本批差额**：从干净主工作区 `/Users/wumengye/Documents/GoProjects/guru-trellis`（`main@17a21feae72dbf89a413f8c680601ab5d79c2671`）与锁定 Fork `/Users/wumengye/Documents/GoProjects/Trellis`（`93f0a8492147d572af65e51057be86bf29e51426`）调用 `guru-upgrade-tools`（`dependency_mode=source_locked`），将本任务工作区的受管安装同步至 `0.7.0-guru.20`（`source.commit=17a21feae72dbf89a413f8c680601ab5d79c2671`、`source.tree_state=clean`）。
- **不改边界**：不修改 `trellis/` 规范源码、不修改 `.trellis/.version`（保持 `0.7.0-castbox.6`）、不转换历史 Task 归档、不修改用户配置与 `AGENTS.md` 自定义正文。

## 3. 来源设计处置（唯一）

| 来源 locator 与条款 | 原承诺 | 处置 | 具体正文落点 | 理由 | 影响 | 上游处置 |
| --- | --- | --- | --- | --- | --- | --- |
| `.agents/skills/release-guru-trellis-version/references/contract.md#complete-source-before-actual-adoption` | D1 正式交付后，D2 读取干净匹配源码，通过 `guru-upgrade-tools`（`dependency_mode=source_locked`）预览、准备、执行并核验本仓采用 | `retain` | 本设计第 2、4、6、8 节与 `implement.md` 第 2、3 节 | 保证受管产物由原工具 owner 原子生成并完整保留 Task/archive/session/用户配置 | 禁止手工编辑受管副本或用普通 `apply.sh` 替代 | 无需上游变更 |
| `.agents/skills/release-guru-trellis-version/references/contract.md#whole-preparation-completion-and-reference-only-closure` | D2 PR 仅使用 `Refs #1089`，不关闭发版单 | `retain` | 本设计第 5 节与 `implement.md` 第 5 节 | 保留阶段二独立候选门禁与关单边界 | D2 PR 正文仅引用 `#1089` | 无需上游变更 |

## 4. 模块、职责与设计取舍

完全复用既有工具维护 owner `guru-upgrade-tools`（从干净源 `/Users/wumengye/Documents/GoProjects/guru-trellis/trellis/skills/guru-team/packages/guru-upgrade-tools` 加载）：
1. `scripts/preview.sh`：只读预览当前任务工作区的上游原生模板、旧 Guru 清单、受管差异、四平台选择与指针状态。
2. `scripts/prepare.sh`：冻结唯一公开工具维护计划（`dependency_mode=source_locked`，锁定 `17a21feae72dbf89a413f8c680601ab5d79c2671` 与 Fork `93f0a8492147d572af65e51057be86bf29e51426`，保留 `AGENTS.md` 自定义正文）。
3. `scripts/invoke.sh`：执行并校验升级，返回 `tools_upgraded`（`unverified=[]`）。

不新增模块、脚本、开关或兼容层。

## 5. 接口与数据

- 使用 `guru-upgrade-tools` 既有 `install` profile（`dependency_mode=source_locked`、`checkout=/Users/wumengye/Documents/GoProjects/guru-trellis-worktrees/1089-release-v070-guru20`、`source_ref=17a21feae72dbf89a413f8c680601ab5d79c2671`）。
- 预期受管文件变化集中于 `.trellis/guru-team/extension.json` 与 `.trellis/guru-team/skills/` 中同步至 `0.7.0-guru.20` 的受管升级包文件。
- PR 仅使用 `Refs #1089`。

## 6. 执行顺序、正常分支与结构化错误返回

1. 运行源仓 `guru-upgrade-tools/scripts/preview.sh` 获取只读事实。
2. 构造 `private-prepare` 并运行 `scripts/prepare.sh` 冻结计划，核验计划无越界写删与 `AGENTS.md` 幂等。
3. 运行 `scripts/invoke.sh` 执行升级并核实返回 `tools_upgraded`（`unverified=[]`）。
4. 运行 `VAL-D2-01`–`VAL-D2-03` 全部校验；任一失败或返回恢复出口则按 `guru-upgrade-tools` 原 owner 合同处理，不手工覆盖受管文件。

## 7. 真实兼容、事务衔接与切片集成（按需）

- **前序衔接（D1 → D2）**：D2 消费 D1 已合入 `main` 的干净提交 `17a21feae72dbf89a413f8c680601ab5d79c2671` 作为 `source_locked` 源。
- **单一直接路径**：由 `guru-upgrade-tools` 原事务与预映像备份机制承接，无需新增兼容层、迁移或开关。

## 8. 验证设计

| 验证 ID | 对应要求/AC | 测试层 | 入口与输入 | 预期可观察结果 | 证据限制 |
| --- | --- | --- | --- | --- | --- |
| `VAL-D2-01` | `D2-REQ-01` / `D2-AC-01` | 工具升级 owner 输出 | `guru-upgrade-tools` `invoke.sh` 返回 `tools_upgraded` | `exit_id=tools_upgraded`、`unverified=[]`，`.trellis/guru-team/extension.json` 中 `extension.version=0.7.0-guru.20`、`source.commit=17a21feae`、`source.tree_state=clean`，`.trellis/.version=0.7.0-castbox.6` | 证明本任务工作区完成 `source_locked` 升级 |
| `VAL-D2-02` | `D2-REQ-02` / `D2-AC-01` | 安装、源码与归属校验 | `./.trellis/guru-team/scripts/bash/check-skill-packages.sh --root . --mode installed --json`、`./trellis/workflows/guru-team/scripts/bash/check-skill-packages.sh --root . --mode source --json`、`./trellis/presets/guru-team/scripts/bash/check-upstream-ownership.sh --repo . --json` | 全部退出码 0，0 冲突、0 sidecar，受管路径与归属合规 | 静态与已安装清单校验 |
| `VAL-D2-03` | `D2-REQ-02` / `D2-AC-01` | 漂移与卫生检查 | `./trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh --repo .` 与 `git diff --check` | 退出码 0，无 overlay 漂移与空白错误，活动 Task/历史归档/用户配置完好保留 | PR 后仍需三平台 Targeted native CI 覆盖 |

## 9. Canonical 引用、本轮差额与实际未决项

- `docs/architecture/README.md`、`docs/architecture/00-foundation/design-constitution.md`、`docs/architecture/06-governance/change-contract.md`：无架构变更，不创建 Architecture contribution 或 ADR。
- 实际未决项：无。
