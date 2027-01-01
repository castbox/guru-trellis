# D2 — 本仓正式采用（v0.7.0-guru.20）需求

## 1. 整体来源与术语

| 稳定标识 | 可解析 locator | 章节/条款 | 角色 | 本批用途 |
| --- | --- | --- | --- | --- |
| `SRC-TASK-PRD` | `.trellis/tasks/01-02-1089-release-v070-guru20/prd.md` | `REQ-05`、`REQ-06`、`AC-03` | 公共 `accepted_scope` 权威 | 承接本批 `scope_ref` 锚点 `REQ-05`、`AC-03` |
| `SRC-ISSUE-1089` | `https://github.com/castbox/guru-trellis/issues/1089` | 阶段一：D2 — 本仓正式采用、范围边界 | 要求（Direct Source） | 定义 D2 通过 `guru-upgrade-tools` `source_locked` 完成本仓采用与核验边界 |
| `SRC-RELEASE-CONTRACT` | `.agents/skills/release-guru-trellis-version/references/contract.md` | Complete Source Before Actual Adoption | 约定设计（`design_constraint`） | 规定 D2 必须读取 D1 真实已交付干净源码并通过 `guru-upgrade-tools` `source_locked` 升级 |
| `SRC-D1-MERGED` | `https://github.com/castbox/guru-trellis/pull/1090`（`17a21feae72dbf89a413f8c680601ab5d79c2671`） | D1 合并提交 | 前序交付事实 | 提供干净、已交付且匹配的 `0.7.0-guru.20` 规范源码 |

当前交付切片 `planning_root`：`.trellis/tasks/01-02-1089-release-v070-guru20/deliveries/49c0201a-994b-4ba4-9d0c-9d3eaeb91a97`。

## 2. 整体与本批目标、非目标

- **本批（D2）独立交付目标**：基于 D1 已正式合入 `main` 的干净匹配源码（`17a21feae72dbf89a413f8c680601ab5d79c2671`）与锁定 Fork（`castbox/Trellis@93f0a8492147d572af65e51057be86bf29e51426`），通过 `guru-upgrade-tools`（`dependency_mode=source_locked`）将本仓受管安装正式升级至 `0.7.0-guru.20`，核验安装清单、受管运行时、四平台投影、原生模板、来源锁、执行权限与入口，完整保留现有 Task、历史归档、会话、工作区与用户配置，经独立 Branch Review 后以 `Refs #1089` 合入 `main`。
- **本批覆盖的整体要求**：`REQ-05`、`AC-03`。
- **本批排除项**：不修改规范源码（已由 D1 完成）、不修改 `.trellis/.version`（保持 `0.7.0-castbox.6`）、不转换历史 Task 归档、不使用普通 `apply.sh` 替代 `guru-upgrade-tools`、不打标签、不发布 Release、不关闭 `#1089`。

## 3. 本批起点、前序结果、依赖与剩余责任

- **前序交付事实**：D1（`d5329675-2772-445e-b6eb-2a6b054b7f4c`，PR `#1090`，head `5ef9511f78fba492b4a16eb3d8ce909ea5a08c92`）已通过三平台 Targeted native CI 与独立 Branch Review 并合并至 `main`（合并提交 `17a21feae72dbf89a413f8c680601ab5d79c2671`）。
- **本批起点**：D1 交付头 `5ef9511f78fba492b4a16eb3d8ce909ea5a08c92`（当前工作区分支 `chore/1089-release-v070-guru20` HEAD）。
- **依赖**：干净已同步的源工作区 `/Users/wumengye/Documents/GoProjects/guru-trellis`（`main@17a21feae72dbf89a413f8c680601ab5d79c2671`）与已构建的干净 Fork `/Users/wumengye/Documents/GoProjects/Trellis`（`93f0a8492147d572af65e51057be86bf29e51426`）。
- **剩余责任与整体 Completion 关系**：D2 合入 `main` 后，阶段一全部业务准备要求（`REQ-01`–`REQ-05`）即完成，进入整项 Task Completion（`completed`）、`reference_only` Closure（`no_mutation`）与 Finish 归档记账（`REQ-06`）。

## 4. 本批调用方、场景与流程

- **SCN-D2-01（`guru-upgrade-tools` `source_locked` 正式升级与核验）**：
  - 调用方：本仓维护者与阶段二候选门禁。
  - 前置条件：D1 已合入 `main@17a21feae`；本工作区 `.trellis/guru-team/extension.json` 当前仍为 `0.7.0-guru.19`。
  - 触发动作：从干净源工作区 `/Users/wumengye/Documents/GoProjects/guru-trellis`（`17a21feae`）加载 `guru-upgrade-tools`，按 `preview.sh` → `prepare.sh` → `invoke.sh`（`dependency_mode=source_locked`）升级当前任务工作区。
  - 处理行为：仅更新受管扩展清单与受管升级包/投影，完整保留活动 Task、历史归档、会话、工作区、用户配置与 `AGENTS.md` 自定义正文。
  - 可观察结果：`guru-upgrade-tools` 返回 `tools_upgraded`（`unverified=[]`），`.trellis/guru-team/extension.json` 指向 `0.7.0-guru.20` 且来源干净可证，`.trellis/.version` 保持 `0.7.0-castbox.6`，`check-skill-packages.sh --mode installed`、`check-upstream-ownership.sh`、`check-dogfood-overlay-drift.sh` 与 `git diff --check` 全部通过。

## 5. 完整行为、条件与约束

- **D2-REQ-01（对应 `REQ-05`）**：使用干净已交付源 `17a21feae72dbf89a413f8c680601ab5d79c2671` 与锁定 Fork `93f0a8492147d572af65e51057be86bf29e51426` 执行 `guru-upgrade-tools`（`dependency_mode=source_locked`）升级本任务工作区；严禁手工编辑受管副本或绕过历史任务守卫。
- **D2-REQ-02（对应 `REQ-05`）**：升级后核验 `.trellis/guru-team/extension.json`（`extension.version=0.7.0-guru.20`、`source.commit=17a21feae72dbf89a413f8c680601ab5d79c2671`、`source.tree_state=clean`）、`.trellis/.version=0.7.0-castbox.6`、受管包与四平台投影、归属、漂移及执行权限；确认活动 Task、历史归档、会话、工作区与用户配置零破坏。

## 6. 本批验收、验证方式与未决项

- **D2-AC-01（对应 `AC-03`）**：`guru-upgrade-tools` 返回 `tools_upgraded`；运行 `./.trellis/guru-team/scripts/bash/check-skill-packages.sh --root . --mode installed --json`、`./trellis/workflows/guru-team/scripts/bash/check-skill-packages.sh --root . --mode source --json`、`./trellis/presets/guru-team/scripts/bash/check-upstream-ownership.sh --repo . --json`、`./trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh --repo .` 与 `git diff --check` 全部通过；独立 Branch Review 无未关闭 P0–P3 发现，PR 通过三平台 Targeted native CI 并以 `Refs #1089` 合入 `main`。
- **未决项**：无。

## 7. Canonical 引用与本轮差额

- `docs/architecture/README.md`、`docs/architecture/00-foundation/design-constitution.md`、`docs/architecture/06-governance/change-contract.md`：本批仅执行受管工具同步采用，不新增模块或改变架构边界，预期为 `no_architecture_impact`。
