# 承接上游 castbox/Trellis#75 Hook 能力并完成 #734 追溯收敛整体需求

## 1. 来源与术语

| 标识 | 可解析定位 | 章节 / 条款 | 来源角色 | 本 Task 用途 |
| --- | --- | --- | --- | --- |
| Direct Source `#734` | https://github.com/castbox/guru-trellis/issues/734 | 核心诉求与当前范围、一、范围归属与验收执行、非目标（结合分拆收敛事实） | 要求 | 本 Task 唯一 Direct Source；经分拆收敛后保留的非防御性要求已分派并合入下述子项，本 Task 承接剩余上游采纳与整体追溯收敛 |
| 分拆已交付子项 `#778` | https://github.com/castbox/guru-trellis/issues/778 | 新增范围的 Delivery 归属判断（PR #784 已合并关闭） | 历史事实 / 既有能力 | 承接 `#734` R1 核心新增范围归属与后继片 Policy 合同 |
| 分拆已交付子项 `#779` | https://github.com/castbox/guru-trellis/issues/779 | 委托后的结果承接与干预条件（已合并关闭） | 历史事实 / 既有能力 | 承接 `#734` 协调与委托介入、冲突写入交接合同 |
| 分拆已交付子项 `#975` | https://github.com/castbox/guru-trellis/issues/975 | 新增责任归属边界、独立交付建议与切片职责纯粹性（PR #979 `620b5b0b7`、归档 PR #981 `bced9d227` 已合并关闭） | 历史事实 / 既有能力 | 承接 `#734` R1 补充归属判据、带旧缺口切片独立交付建议与 R2 切片纯粹性（不新增 `scope_too_large` 出口） |
| 分拆已交付子项 `#976` | https://github.com/castbox/guru-trellis/issues/976 | 验收失败归口、运行态证据分离与单一职责子代理协作规范（PR #980 `cec3a54db`、归档 PR #982 `fe7abe508` 已合并关闭） | 历史事实 / 既有能力 | 承接 `#734` R3 失败三类归口与因果纪律、R4 运行态证据分离与跨平台单职责独立上下文子代理规范 |
| 上游已交付子项 `castbox/Trellis#75` | https://github.com/castbox/Trellis/issues/75 / https://github.com/castbox/Trellis/pull/77 | PR #77 合并于 `d58304c6617ef5e5fbf4fc1509decaf2c5ca3cb9`（tree `cb4be58ab9f928d4d7ded60e0807b0fb30619984`、parents `51c4adcfa9358bc0994bd42258fae6fb8a67c222` / `54c031b1b5091c2536642adfea8159d3fc41162b`、push CI `49316054576` success） | 约定设计约束 / 外部交付事实 | 提供 Codex `SessionStart`、Claude Code `SessionStart(resume)` 与移除角色白名单的通用 `SubagentStart`/`inject-subagent-context.py` 模板 |
| 上游退出项 `castbox/Trellis#76` | https://github.com/castbox/Trellis/issues/76 | 已按 `NOT_PLANNED` 关闭（角色白名单移除并入 `castbox/Trellis#75`） | 历史事实 / 排除边界 | 证明大证据 30 KB 整读硬拦截、派工参数守卫等防御性机制已退出范围 |
| 同类采纳先例 `#971` | https://github.com/castbox/guru-trellis/issues/971 / https://github.com/castbox/guru-trellis/pull/972 | 上游锁更新与 `guru-upgrade-tools` 同步 dogfood 四平台投影先例 | 参考建议 | 对照 `trellis-source.json` 锁定字段、pinned inventory 校验范围与 dogfood 同步验证路径 |
| 协调收敛确认 | 当前任务输入（Coordinator `b892eba6-3847-4b22-b05e-8b1a452135b3`） | 明确退出全部 B1–B4 防御性机制，定义本轮唯一剩余交付范围 | 要求 | 固化 `#734` 在 `origin/main@fe7abe5087ae30fde04fdcef4ecfb0b58ed44f1e` 下的收敛验收边界 |

术语说明：
- **上游来源锁（source lock）**：`trellis/presets/guru-team/source/trellis-source.json`（受管安装投影为 `.trellis/guru-team/trellis-source.json`），记录 `castbox/Trellis` 精确 `commit`、`parents`、`tree`、`ci_run_id` 与 `cli_version`。
- **四默认平台投影**：`antigravity`（`.agents/`）、`claude`（`.claude/`）、`codex`（`.codex/`）、`cursor`（`.cursor/`）。
- **已退出防御性机制**：原始 `#734` 草稿中 B1–B4 调用预算、消息台账、20+3 收尾门禁、`handoff-write`、30 KB 整读守卫、派工参数守卫、并发/排他锁、重跑预算、轮询时间阶梯、`scope_too_large` 第五出口及基础设施兜底，已于分拆收敛阶段明确退出。

## 2. 背景与问题

在固定基线 `origin/main@fe7abe5087ae30fde04fdcef4ecfb0b58ed44f1e` 上：
1. `#734` 经分拆收敛后保留的全部非防御性流程规范已分别通过 `#778`、`#779`、`#975`、`#976` 合并至 `castbox/guru-trellis`，且上游生命周期 Hook 与通用子代理注入能力已通过 `castbox/Trellis#75`（PR `#77`）合并至 `castbox/Trellis@d58304c6617ef5e5fbf4fc1509decaf2c5ca3cb9`。
2. 当前 `castbox/guru-trellis` 源码与 dogfood 安装仍存在两项具体缺口：
   - `trellis/presets/guru-team/source/trellis-source.json`（及 `.trellis/guru-team/trellis-source.json`）仍锁定于旧上游提交 `51c4adcfa9358bc0994bd42258fae6fb8a67c222`（tree `e86530eaff4bbb9b41589c211a4aa44d80c03057`，CI `49246005963`），尚未采纳 `d58304c6617ef5e5fbf4fc1509decaf2c5ca3cb9`。
   - 本仓库 dogfood 与四默认平台安装态尚未同步 `castbox/Trellis#75` 产出的上游模板更新（Codex `.codex/hooks.json` 的 `SessionStart` 注册与无白名单 `SubagentStart`、`.codex/hooks/session-start.py` 的 `cwd` 上溯健壮性、Claude `.claude/settings.json` 的 `SessionStart(resume)`、以及四平台 `.agents/.claude/.codex/.cursor/hooks/inject-subagent-context.py` 的全角色通用子代理上下文注入与 Antigravity 显式 `decision: allow`）。
3. `#734` 原始正文尚未在仓库可追溯知识（Task PRD 与 RDT SSOT）中形成逐项收敛映射（区分 `#778`/`#779`/`#975`/`#976`/`castbox/Trellis#75`/本次上游采纳交付/明确退出项），需要补齐该追溯闭环以支撑后续整任务 Completion 与 Closure。

## 3. 目标与非目标

**整体目标：**
1. 在 `castbox/guru-trellis` 中将上游来源锁精确更新至 `castbox/Trellis@d58304c6617ef5e5fbf4fc1509decaf2c5ca3cb9`（tree `cb4be58ab9f928d4d7ded60e0807b0fb30619984`、parents `[51c4adcfa9358bc0994bd42258fae6fb8a67c222, 54c031b1b5091c2536642adfea8159d3fc41162b]`、CI `49316054576`、`cli_version: 0.7.0-castbox.6`），核对 pinned inventory 引用无需无依据改动（`ai-tools.ts` 未在 `d58304c6` 变化）。
2. 通过 `guru-upgrade-tools`（使用隔离构建的精确 `castbox/Trellis@d58304c6` CLI/Core，不改动共享主 checkout）完成本任务 worktree 的 dogfood 与四默认平台（`antigravity`、`claude`、`codex`、`cursor`）投影同步，确保零 drift、零 `.new`/`.bak` sidecar、`.codex/skills/` 干净，且新上游 Hook 模板真实落位。
3. 完成 `#734` 原始条目到已交付子项、本次采纳交付及已退出项的完整可追溯收敛，并通过原 RDT SSOT owner 将本轮上游来源采纳与 `#734` 收敛映射整合至 `docs/{requirements,design,test}/current/native-compatibility.md`（附隔离 contribution）。

**非目标（明确排除）：**
1. 不重新引入任何已退出的防御性机制：B1–B4 调用预算、消息台账、20+3 收尾门禁、`handoff-write`、30 KB 读守卫、派工参数守卫、并发/排他锁、重跑预算、轮询阶梯、`scope_too_large` 第五出口、基础设施失败兜底。
2. 不修改或 patch 上游 `castbox/Trellis` 源码，不改动共享主 checkout `/Users/wumengye/Documents/GoProjects/guru-trellis` 或 `/Users/wumengye/Documents/GoProjects/Trellis`。
3. 不修改公共 Guru Skill Interface、typed exits、schema 或 Task/Delivery 生命周期状态模型。
4. 不执行完整多平台 Release / Throwaway installer 升级矩阵（归专门 Release/兼容性矩阵 Issue）；不执行发版 Tag / npm Release；本执行段在 PR 合并前停止，不执行 PR 合并、Closure、Finish 或 Cleanup。

## 4. 真实调用方、场景与流程

- **SC734-01（上游来源锁更新与校验）**：
  - 调用方：Guru Trellis 维护者与 preset / ownership / source 校验器。
  - 前置条件：`castbox/Trellis#75` PR `#77` 已合并于 `d58304c6617ef5e5fbf4fc1509decaf2c5ca3cb9` 且 push CI `49316054576` 成功；隔离 worktree 位于 `origin/main@fe7abe5087ae30fde04fdcef4ecfb0b58ed44f1e`。
  - 触发动作：更新 `trellis/presets/guru-team/source/trellis-source.json` 至精确上游锁。
  - 处理行为：仅更新来源锁字段，保持未变更的 `ai-tools.ts` pinned inventory 引用（`51c4adcf` / `trellis-ai-tools-2026-12-14`）与现有 22 平台定义一致。
  - 可观察结果：`trellis-source.json` 合法且通过 source/ownership/platform-inventory 校验。
- **SC734-02（Dogfood 与四默认平台投影同步）**：
  - 调用方：`guru-upgrade-tools`（作用于隔离任务 worktree）及本地/CI 校验脚本。
  - 前置条件：独立临时目录中已从 `https://github.com/castbox/Trellis.git` 检出并构建 `d58304c6617ef5e5fbf4fc1509decaf2c5ca3cb9` 的 CLI/Core 包，且未修改 `/Users/wumengye/Documents/GoProjects/Trellis` 主 checkout。
  - 触发动作：经 `guru-upgrade-tools` 的 `preview -> prepare -> invoke` 流程更新本 worktree 的官方工具模板与 Guru 受管资产（保留本 Task 与 session 状态）。
  - 处理行为：上游公开维护 API 更新 `.codex/hooks.json`、`.codex/hooks/session-start.py`、`.claude/settings.json` 及 `.agents/.claude/.codex/.cursor/hooks/inject-subagent-context.py` 与 `.trellis/.template-hashes.json`；Guru preset 同步 `.trellis/guru-team/trellis-source.json` 及四平台投影，保留 `.trellis/tasks/` 与 `AGENTS.md` 用户指令。
  - 可观察结果：`tools_upgraded` 返回；`.trellis/guru-team/trellis-source.json` 与 canonical 一致；四平台新 Hook 模板生效；零 overlay drift、零 sidecar、`.codex/skills/` 无 Guru Skill 残留；`runtime.validate --mode installed` 与相关单测全部通过。
- **SC734-03（`#734` 追溯收敛与 RDT SSOT 整合）**：
  - 调用方：原 RDT SSOT owner（`guru-maintain-requirements-design-test-ssot`）、独立 Branch Review 与后续整任务 Completion。
  - 前置条件：`#778`、`#779`、`#975`、`#976`、`castbox/Trellis#75` 交付事实已核实，且 SC734-01/02 工程验证已完成。
  - 触发动作：编写隔离 contribution（`docs/requirements-design-test-contributions/734-adopt-upstream-hooks-traceability/`）并经原 RDT owner 在 TaskCommit 前整合至 `docs/{requirements,design,test}/current/native-compatibility.md`。
  - 处理行为：记录 `d58304c6` 来源锁接续关系与 `#734` 全量条目收敛映射（保留历史前驱定义，不修改根/current README 导航）。
  - 可观察结果：每个原始 `#734` 条目均有明确唯一归属（已交付子项、本轮采纳或明确退出项），整合后完成全部文件回读并由后续独立 Branch Review 审查。

## 5. 行为要求

- **R734-01（精确上游来源锁定）**：将 `trellis/presets/guru-team/source/trellis-source.json` 更新为 `commit=d58304c6617ef5e5fbf4fc1509decaf2c5ca3cb9`、`parents=["51c4adcfa9358bc0994bd42258fae6fb8a67c222","54c031b1b5091c2536642adfea8159d3fc41162b"]`、`tree=cb4be58ab9f928d4d7ded60e0807b0fb30619984`、`ci_run_id=49316054576`、`cli_version=0.7.0-castbox.6`、`package_manager=pnpm@10.32.1`。由于 `packages/cli/src/types/ai-tools.ts` 在 `51c4adcf..d58304c6` 之间未发生变更，pinned inventory 元数据（`inventory_source`/`inventory_version`/`inventory_sha256`）保持现状不作无依据修改。
- **R734-02（经 `guru-upgrade-tools` 同步 dogfood 与四默认平台投影）**：在不触碰 `/Users/wumengye/Documents/GoProjects/guru-trellis` 与 `/Users/wumengye/Documents/GoProjects/Trellis` 主 checkout 的前提下，通过隔离构建的 `castbox/Trellis@d58304c6` 包与本 worktree 的 `guru-upgrade-tools` 同步 dogfood 及 `antigravity`/`claude`/`codex`/`cursor` 四平台投影，接收上游 `SessionStart`（Codex）、`SessionStart(resume)`（Claude）与无角色白名单的通用 `SubagentStart`/`inject-subagent-context.py` Hook；保留 Task/session 与非受管用户文件；零 `.new`/`.bak` sidecar、零 overlay drift、`.codex/skills/` 无 Guru Skill 投影。
- **R734-03（`#734` 原始条目完整追溯收敛与 RDT SSOT 更新）**：建立 `#734` 全量条目到实际归属的逐项追溯表（见下表），并通过 `guru-maintain-requirements-design-test-ssot`（`delta_first`）将本次上游采纳与 `#734` 追溯收敛整合入 `docs/{requirements,design,test}/current/native-compatibility.md`，不改动共享 README/index。
- **R734-04（严守非防御性收敛边界）**：禁止新增或恢复原始 `#734` 草稿中已退出的防御性机制（B1–B4 预算/台账/20+3/handoff-write/30 KB 守卫/spawn 参数守卫/锁/重跑上限/轮询阶梯/`scope_too_large`/设施兜底）。

### `#734` 原始条目收敛映射总表

| `#734` 原条款 / AC | 收敛归属 | 实证依据 / 处置说明 |
| --- | --- | --- |
| R1 新增责任归属、后继片 Policy/phase 流转 | 已交付：`#778`（PR `#784`）+ `#975`（PR `#979`/`#981`） | Clarify/Author 归属判据、无默认选择、防改写旧锚点、带旧缺口切片独立交付建议与既有缺口处置均已合并至 `origin/main` |
| R2 切片规模复核与 QA 职责纯粹性（非硬上限部分） | 已交付：`#975`（PR `#979`/`#981`） | Creation/Author 按独立用户旅程、依赖、兼容与验收边界评估拆分，独立 QA 扫描矩阵不与功能片混用，复用 `scope_revision_required` / `clarify_scope` |
| R2 `scope_too_large` 第五出口 / 固定 5 锚点硬拦截 | 明确退出 | 分拆收敛阶段退出；不新增公开出口或固定数量硬上限 |
| R3 验收失败三类归口与因果驱动（无新信息不空跑） | 已交付：`#976`（PR `#980`/`#982`） | `quality-guidelines.md` 已落地必需失败/可独立延期/环境条件缺失三类归口与因果驱动纪律 |
| R3 固定重跑上限、轮询时间阶梯（2→4→8→16→30m / 1→2→4→8→16m）、设备排他锁协议与具体栈预检兜底 | 明确退出 | 分拆收敛阶段退出；由单执行者顺序独占与平台异步通知/有界等待替代 |
| R4 原始运行态证据分离至 `.trellis/.runtime/guru-team/<task-id>/evidence/` | 已交付：`#976`（PR `#980`/`#982`） | `workflow-contract.md` 已明确运行态大证据目录与规划正文分离边界 |
| R4 单一职责、显式独立上下文子代理协作与减少无效协调 | 已交付：`#779` + `#976`（PR `#980`/`#982`） | 委托结果承接、介入边界、跨平台单一职责、独立上下文与顺序独占写入均已合并至 `origin/main` |
| B4 注册 Codex `SessionStart`、Claude `SessionStart(resume)`、移除 `SubagentStart` matcher 与注入脚本角色白名单 | 已交付上游：`castbox/Trellis#75`（PR `#77` @ `d58304c6`）；**本轮采纳落地** | 本 Task 锁定 `d58304c6` 并通过 `guru-upgrade-tools` 将上游模板同步至本仓 dogfood 与四默认平台投影 |
| B1–B4 调用预算（300/150）、活动时间/压缩阈值、5 批上限、消息/派工台账、20+3 收尾门禁、`session_budget.py handoff-write`、30 KB 整读守卫、spawn 参数守卫 | 明确退出 | 分拆收敛阶段统一退出；`castbox/Trellis#76` 已按 `NOT_PLANNED` 关闭 |
| AC9 分发与投影验证 | **本轮采纳落地** | 本轮完成定向 source/installed、overlay drift、upstream ownership、dogfood 平台校验、sidecar 与相关单测 |
| AC10 历史重放实验（B/A/C 组含已退出预算/重跑验证） | 已随防御性机制收敛调整边界 | 原始事故统计与多批预算/重跑重放随 B1–B4 退出不再作为本仓机械门禁；保留未验证外部业务仓部署边界说明 |

## 6. 约束与依赖

- **前置依赖均已实证满足**：`castbox/Trellis#75`（PR `#77` @ `d58304c6617ef5e5fbf4fc1509decaf2c5ca3cb9`、CI `49316054576` success）、`#778`、`#779`、`#975`、`#976` 均已关闭并合入对应 `origin/main`。
- **工作区与主 checkout 约束**：仅在隔离 linked worktree `/Users/wumengye/Documents/GoProjects/guru-trellis-worktrees/734-adopt-upstream-hooks-traceability`（分支 `feat/734-adopt-upstream-hooks-traceability`）执行全部修改；`/Users/wumengye/Documents/GoProjects/guru-trellis` 与 `/Users/wumengye/Documents/GoProjects/Trellis` 主 checkout 严禁写入或切换。
- **安装边界约束**：`guru-upgrade-tools` 采纳本地未提交 canonical 变更时按合同声明 `local_candidate` 与 `unverified=[formal_fork_source_lock]`，不伪称 `source_locked`；上游模板完全由上游公有维护 API 写入，不手工 patch 上游文件。
- **公共 API 与数据迁移**：无公共 Guru Skill、typed exit、schema、Task/Delivery 数据模型变更，因此无数据迁移或兼容双读需求。

## 7. 可观察验收与验证方式

- **AC734-01（上游锁与清单一致性，对应 R734-01）**：
  - 入口与输入：检查 `trellis/presets/guru-team/source/trellis-source.json` 与 `.trellis/guru-team/trellis-source.json` 内容，运行 `test_guru_platform_inventory.py`、`test_upstream_ownership.py`、`validate_upstream_ownership.py`。
  - 预期可观察结果：canonical 与 installed `trellis-source.json` 字节一致且精确指向 `d58304c6617ef5e5fbf4fc1509decaf2c5ca3cb9` / tree `cb4be58ab9f928d4d7ded60e0807b0fb30619984` / CI `49316054576`；inventory 与 ownership 校验全部通过。
- **AC734-02（Dogfood 四平台新 Hook 落位与无漂移，对应 R734-02）**：
  - 入口与输入：经 `guru-upgrade-tools` 同步后，检查 `.codex/hooks.json`、`.codex/hooks/session-start.py`、`.claude/settings.json` 及 `.agents/.claude/.codex/.cursor/hooks/inject-subagent-context.py`，运行 `check-dogfood-overlay-drift.sh --repo .`、`runtime.validate --root . --mode installed --json`、`runtime.validate --root . --mode source --json`、`verify_dogfood_platform_selection.py`、`verify_dogfood_upstream_projection.py` 及 `test_dogfood_platform_selection.py` / `test_verify_dogfood_upstream_projection.py` / `test_codex_shared_skill_migration.py`。
  - 预期可观察结果：Codex `SessionStart` 与无白名单 `SubagentStart`、Claude `SessionStart(resume)`、四平台通用 `inject-subagent-context.py` 全部存在且与上游 `d58304c6` 一致；零 drift、零 `.new`/`.bak` sidecar、`.codex/skills/` 无 Guru Skill 残留；全部校验与单测通过。
- **AC734-03（主 checkout 与非防御性边界，对应 R734-02/R734-04）**：
  - 入口与输入：检查 `/Users/wumengye/Documents/GoProjects/guru-trellis` 与 `/Users/wumengye/Documents/GoProjects/Trellis` 的 `git status`/`HEAD`，以及本分支 `origin/main...HEAD` 完整 diff。
  - 预期可观察结果：两个共享主 checkout 保持原 `HEAD` 且完全干净；本分支 diff 不包含任何已退出的防御性机制实现或配置。
- **AC734-04（追溯收敛与 RDT SSOT 一致性，对应 R734-03）**：
  - 入口与输入：检查 Task 根 `prd.md`、`docs/requirements-design-test-contributions/734-adopt-upstream-hooks-traceability/` 与 `docs/{requirements,design,test}/current/native-compatibility.md`（经原 RDT owner 整合与回读）。
  - 预期可观察结果：`#734` 全部原始条款均有准确唯一归属；RDT 三层当前单元及追溯表一致，未修改共享 README 导航。
- **未验证边界声明**：本普通采纳任务不执行完整多平台 Throwaway installer 升级/Release 矩阵、npm/tag 发布或真实外部业务仓库生产部署升级；`guru-upgrade-tools` 的 `local_candidate` 模式保留 `unverified=[formal_fork_source_lock]` 边界。

## 8. 实际未决项

无。本 Task 全部需求与收敛边界已在 Direct Source、已关闭子项及协调确认中明确。
