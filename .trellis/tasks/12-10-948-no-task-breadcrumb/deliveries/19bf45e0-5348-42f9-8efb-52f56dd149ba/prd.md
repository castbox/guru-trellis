# D1 no_task 提示写明先调用 guru-select-workflow-mode 需求

## 1. 整体来源与术语

| 来源 | locator | 章节 | 角色 | 本批用途 |
| --- | --- | --- | --- | --- |
| 整体 PRD | `.trellis/tasks/12-10-948-no-task-breadcrumb/prd.md` | 全文（accepted_scope `sha256:66e6dcb4…`） | 要求 | 本批覆盖其 R1–R6、AC1–AC5 |
| Issue | https://github.com/castbox/guru-trellis/issues/948 | 行为要求、验收与验证 | 要求 | Direct Source |
| workflow 合同 | `.trellis/spec/workflow/workflow-contract.md` | 第 30–45 行（commands、breadcrumbs、hooks 不得复述 step-local 合同） | 约束 | breadcrumb 只点名要调用的 Skill 和时机，不复述 selector 内部规则 |
| canonical workflow | `trellis/workflows/guru-team/workflow.md` | `## Phase Index`、`[workflow-state:no_task]` | 当前实现 | 修改对象 |
| dogfood workflow | `.trellis/workflow.md` | 同上 | 安装副本 | 与 canonical 保持字节一致 |

scope_ref：整体 PRD 的 AC1–AC5。planning_root：`deliveries/19bf45e0-5348-42f9-8efb-52f56dd149ba`。术语沿用整体 PRD 第 1 节。

## 2. 整体与本批目标、非目标

背景：no_task breadcrumb 没有写出 `guru-select-workflow-mode`，也没有写“修改文件前”，Agent 把保护性语句误读为可以直接改代码（整体 PRD 第 2 节）。

本批是全量 D1，独立交付整体目标 G1–G3：

- 改写 `[workflow-state:no_task]` 块，开头直接写明修改任何文件前先调用 `guru-select-workflow-mode`，不要直接改代码。
- 保留“不是建 Task 同意”、只读、独立 Git/GitHub、Issue-only、task-free 请求按原路由，以及继续已有 Task/收尾时走 sole continuation。
- Phase Index no_task 行写明 `guru-select-workflow-mode`。
- canonical 与 dogfood 同步，增加长期回归测试。

本批非目标与整体 PRD 第 3 节相同：不做 `PreToolUse`，不改 selector 规则，不改 hook 脚本，不修复既有过期 no_task 测试。

## 3. 本批起点、前序结果、依赖与剩余责任

- 首个 Delivery，没有前序交付。
- 起点：origin/main `400d3d00fe147195aa8b83a798046000d66bf07e`，canonical 与 dogfood `workflow.md` 字节一致。
- 依赖：无外部依赖。hook 在运行时读取 `.trellis/workflow.md`，因此改动后无需改 hook。
- 剩余责任：本批交付 AC1–AC5 后，整体没有剩余需求；整体 Completion 条件为本批合入 main。

## 4. 本批调用方、场景与流程

沿用整体 PRD 场景 SC1–SC5，本批全部覆盖：

| 场景 | 调用方 | 触发 | 本批可观察结果 |
| --- | --- | --- | --- |
| SC1 | no_task 会话中的 Agent | 用户要求修改文件 | breadcrumb 第一句要求先调用 `guru-select-workflow-mode`，不要直接改代码 |
| SC2 | 同上 | 只读请求 | breadcrumb 说明只读请求保持原路由 |
| SC3 | 同上 | 独立 Git/GitHub 或只建 Issue | breadcrumb 说明保持原路由 |
| SC4 | 同上 | 明确 task-free | 仍先调用 selector，由其选 `task_free`；不建 Task |
| SC5 | SessionStart | 会话开始 | Phase Index no_task 行写明 `guru-select-workflow-mode` |

## 5. 完整行为、条件与约束

- B1（R1）：no_task 块第一句为直接动作：没有 current Task 时，修改任何文件前先调用 `guru-select-workflow-mode`；不要直接改代码。
- B2（R2）：随后保留：没有 current Task 不等于同意创建 Task；只读、独立 Git/GitHub、Issue-only 和 task-free 请求保持各自原路由。B1 不改变这些请求的路由；只读请求不修改文件，因此 B1 不适用于它们。
- B3（R3）：继续已有 Task 或未完成收尾的请求，先通过 sole continuation 恢复，不改送 selector。
- B4（R4）：Phase Index 行 `no relevant Task or incomplete closeout` 的 Route 列写明 `guru-select-workflow-mode`，保留 task-free 与 manual 请求的保护；表结构和行标签不变。
- B5（R5）：两个 `workflow.md` 修改后字节一致。
- B6（R6）：新增回归测试，断言 B1–B5。
- 约束：新文字为英文；不复述 selector 的判断规则（workflow-contract 第 39 行）；不改状态块标签、Skill id、typed exit。

## 6. 本批验收、验证方式与未决项

| AC | 要求/场景 | 入口与输入 | 预期观察 |
| --- | --- | --- | --- |
| D1-AC1 | B1 / SC1 | 新增测试读取 canonical no_task 块 | 块的第一句包含 `guru-select-workflow-mode`、修改文件前、不要直接改代码 |
| D1-AC2 | B2、B3 / SC2–SC4 | 同上 | 包含 not task-creation consent、read-only、Git/GitHub、Issue-only、task-free 保持原路由、sole continuation |
| D1-AC3 | B4 / SC5 | 测试读取 Phase Index；运行 `session-start.py` | no_task 行与 SessionStart 输出包含 `guru-select-workflow-mode` |
| D1-AC4 | B5 / SC1 | `cmp` 两个 workflow.md；在无 Task 的临时仓库运行 Claude/Codex `inject-workflow-state.py` | 字节一致；hook 输出正文等于新块 |
| D1-AC5 | B6 | 运行新测试；临时把块改回旧文字再运行 | 新文字下通过，旧文字下失败 |

这些 AC 合起来支持整体 AC1–AC5。没有必要未决项。

## 7. Canonical 引用与本轮差额

- requirement/behavior：`docs/requirements/` 中没有记录 no_task breadcrumb 文字的条目；本轮行为由 Task PRD 承载，无需新增 canonical 需求条目。
- design：`docs/design/evolution/*` 描述的是未来 router 演进（`guru-route-request` 等），不是当前 breadcrumb 文字；本轮无差额。
- test：`docs/test/current/` 没有 no_task breadcrumb 的测试条目；本轮回归测试放在 `trellis/skills/guru-team/tests/`。
- Architecture：`.trellis/spec/workflow/workflow-contract.md` 第 30–45 行约束 breadcrumb 不复述 step-local 合同；本轮只点名 Skill 和调用时机，符合该约束，无需修改该 spec。
