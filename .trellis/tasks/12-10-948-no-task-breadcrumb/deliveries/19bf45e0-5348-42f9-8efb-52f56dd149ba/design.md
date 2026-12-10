# D1 no_task 提示写明先调用 guru-select-workflow-mode 设计

## 1. 设计目标、需求承接与内容基线

- 承接本批 PRD B1–B6、D1-AC1–D1-AC5，覆盖整体 PRD R1–R6。
- development baseline B：origin/main `400d3d00fe147195aa8b83a798046000d66bf07e`，来源为本 Task 的 Readiness 固定 git_object 基线；Planning H0 同为该提交。PR 目标为 `castbox/guru-trellis` 的 `main`。
- Architecture：独立 candidate_assessment 结论为 `no_architecture_impact`（`baseline_current`）。依据是 `workflow.md` 仍是 breadcrumb 唯一来源，hook 解析与标签名不变，不改变 owner、typed exit、public API、持久化或 Architecture 决定。命中原则 `cohesion-change-isolation`、`minimum-necessary-complexity`。

## 2. 当前系统、边界与目标差额

现有能力（事实）：

- `trellis/workflows/guru-team/workflow.md` 与 `.trellis/workflow.md` 字节一致。no_task 块位于第 334–337 行，Phase Index 的 no_task 行位于第 323 行。
- `.claude/hooks/inject-workflow-state.py` 与 `.codex/hooks/inject-workflow-state.py` 用 `_TAG_RE` 解析 `[workflow-state:<status>]…[/workflow-state:<status>]`，在无 Task 时输出 `no_task` 块正文；Codex `inline` 模式找不到 `no_task-inline` 时回退到 `no_task`。找不到块时输出通用文案 `Refer to workflow.md for current step.`。
- `.claude/hooks/session-start.py` 输出的 Phase Index 取自 `workflow.md`。

目标状态（计划）：

- no_task 块改为：

  ```text
  No current Task: invoke `guru-select-workflow-mode` before editing any file; do
  not edit code directly. Resume an existing Task or incomplete closeout through
  the sole continuation instead. No current Task is not task-creation consent:
  read-only, independent Git/GitHub, Issue-only and task-free requests keep their
  existing routes.
  ```

- Phase Index no_task 行 Route 列改为：``Invoke `guru-select-workflow-mode` before editing files; preserve task-free and manual requests.``

不改边界：hook 脚本、其它状态块、Phase Index 其它行、`guru-select-workflow-mode` 包、selector 判断规则、安装器。全量 D1，没有前序。

## 3. 来源设计处置（唯一）

Issue #948 的规范性要求是行为要求 1–3，不包含规范性技术设计。“设计方案（候选，未定）”中的 `PreToolUse` 是候选（advisory）。用户已在本会话选定不采用，整体 PRD 第 3 节已列为非目标。因此本节没有需要 retain/change/reject 的规范性来源设计，不建处置矩阵。

## 4. 模块、职责与设计取舍

| 模块 | 职责 | 本批改动 |
| --- | --- | --- |
| canonical `trellis/workflows/guru-team/workflow.md` | breadcrumb 与 Phase Index 的唯一源头 | 改写 no_task 块与 Phase Index no_task 行 |
| dogfood `.trellis/workflow.md` | 本仓库运行副本 | 复制 canonical，保持字节一致 |
| 平台 hook（Trellis 上游生成） | 运行时读取并注入 | 不改 |
| 新增 `trellis/skills/guru-team/tests/test_no_task_breadcrumb.py` | 长期回归 | 通过真实 hook 验证注入结果 |

取舍：

- 采用英文措辞，保持 `workflow.md` 的现有语言（GTW-012）。Issue 的中文参考措辞“没有 Task：先调用 `guru-select-workflow-mode`，不要直接改代码”等义表达为第一句。
- 动作句放在块首，先于保护句，解决复盘原因 1、2（没有写 Skill 名；保护句被误读）。
- 新增 sole continuation 句保留旧文字“Load the sole continuation”的含义，避免继续已有 Task 或收尾的请求被改送 selector。
- 不复述 selector 的判断规则，满足 `workflow-contract.md` 第 30–45 行。
- 替代方案 `PreToolUse` 已由用户否决，不预留机制。

## 5. 接口与数据

没有新 API、字段或 schema。已有接口承接方式：

- `[workflow-state:no_task]` 标签名与闭合格式不变 → hook `_TAG_RE` 继续解析 → `<workflow-state>` 输出 `Status: no_task` 与新正文。
- Phase Index 表列数与行标签不变 → SessionStart 摘要输出新 Route 文字。

## 6. 状态、顺序、正常与失败流程

没有状态转换。执行顺序：先改 canonical → 复制到 dogfood → 运行回归测试与 hook 观察。

失败结果：如果块标签被误改或正文为空，hook 输出通用文案；回归测试会因找不到 `guru-select-workflow-mode` 而失败。

## 7. 恢复、兼容、迁移与集成

- 兼容：只改文字，标签、表结构、Skill id 不变，已发布 consumer（hook、SessionStart）无需迁移。
- 已安装项目：通过现有 workflow marketplace 更新路径获得新 `workflow.md`；本批不改变安装机制。
- `.template-hashes.json`：`workflow.md` 由 workflow marketplace 管理，canonical 变更是正常版本内容变化，不涉及 `.new`/`.bak` 新语义。
- 恢复：文字修改可直接 `git revert`；没有数据或发布副作用，不需要回滚协议。

## 8. 验证设计

| ID | 对应 | 层级 | 入口与输入 | 预期观察 |
| --- | --- | --- | --- | --- |
| V1 | B1、B2、B3 / D1-AC1、AC2 | 集成（真实 hook） | 临时 git 仓库，复制 canonical `workflow.md`、仓库 `.trellis/scripts`、Claude 与 Codex 的 `inject-workflow-state.py`；无 Task、无会话 id 运行 hook | `additionalContext` 中 `Status: no_task` 后的正文：第一句含 `guru-select-workflow-mode`、`before editing any file`、`do not edit code directly`；含 sole continuation、`not task-creation consent`、read-only、Git/GitHub、Issue-only、task-free 保持原路由；两平台正文相同 |
| V2 | B4 / D1-AC3 | 集成（真实 SessionStart） | 同一夹具运行 `.claude/hooks/session-start.py` | 输出中 `no relevant Task or incomplete closeout` 行包含 `guru-select-workflow-mode` |
| V3 | B5 / D1-AC4 | 确定性 | 比较 canonical 与 dogfood 字节 | 一致 |
| V4 | B6 / D1-AC5 | 临时诊断 | 在夹具中把块换回旧文字后运行 V1 断言 | 断言失败（证明测试能发现回退）；不作为长期测试 |

依据 Test And Validation Value：V1/V2 经真实 hook 入口观察注入效果，而不是比较常量本身；V3 是 canonical/dogfood 漂移检查；V4 只做一次性诊断。既有过期 no_task 测试不在本批范围（整体 PRD 第 3 节）。

## 9. Canonical 引用、本轮差额与实际未决项

- requirement/behavior、design、test canonical：没有记录 breadcrumb 文字的条目，本轮无差额（Delivery PRD 第 7 节）。
- Architecture：no_architecture_impact，无 contribution 或 ADR 候选。
- 未决项：无。
