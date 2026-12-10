# no_task 提示写明先调用 guru-select-workflow-mode 整体需求

## 1. 来源与术语

| 标识 | locator | 章节 | 角色 | 本 Task 用途 |
| --- | --- | --- | --- | --- |
| S1 | https://github.com/castbox/guru-trellis/issues/948 | 背景与问题、目标与范围、行为要求、验收与验证 | 要求（Direct Source，`exact_source`） | 定义整体问题、范围、行为和验收 |
| S2 | 同上 | 设计方案（候选，未定） | 候选 | `PreToolUse` 提示或拦截；用户已于 2026-12-10 在本会话选定不采用 |
| S3 | 同上，Issue 审核评论 | 全文 | 证据 | 范围限定为 no_task 文字；#15、#35、#183、#521 已关闭，本次为复发 |
| S4 | `trellis/workflows/guru-team/workflow.md` | `## Phase Index` 表、`[workflow-state:no_task]` 块 | 当前实现事实 | 唯一文字源头 |
| S5 | `.claude/hooks/inject-workflow-state.py`、`.codex/hooks/inject-workflow-state.py`、`.cursor/hooks/session-start.py` | `parse_workflow_states`、`build_breadcrumb`、`resolve_breadcrumb_key` | 当前实现事实 | hook 在运行时解析 `workflow.md` 的 `[workflow-state:<status>]` 块；Codex `inline` 模式找不到 `no_task-inline` 时回退到 `no_task` |

术语：

- breadcrumb：`UserPromptSubmit` hook 每轮注入的 `<workflow-state>` 文字，正文取自 `workflow.md` 中对应状态块。
- no_task 状态：当前会话没有绑定 Task 时 hook 报告的状态。
- mode selector：`guru-select-workflow-mode`，对没有进入 active-task 路由的改动请求选择 `standard_intake` 或 `task_free`。

## 2. 背景与问题

当前 `[workflow-state:no_task]` 块（S4）全文为：

```text
Load the sole continuation and Guru Team Gate for this request. No current Task
is not task-creation consent; preserve independent and task-free operations.
```

SessionStart 的 Phase Index 对应行为 `Invoke current mode selector; preserve task-free and manual requests.`

两处都没有写出 Skill 名，也没有写“修改文件前”这一时机。S1 记录的实际案例中，一个安装 `0.7.0-castbox.6` 的业务仓库会话处于 no_task，用户直接报 UI 缺陷。Agent 没有调用 `guru-select-workflow-mode`，直接修改代码，三轮才修好。Agent 把“No current Task is not task-creation consent”误读为“可以直接改”。

期望行为：Agent 读到 no_task breadcrumb 时，能直接知道“修改文件前先调用 `guru-select-workflow-mode`，不要直接改代码”，同时保留现有的不建 Task 保护和其它请求路由。

## 3. 目标与非目标

目标：

- G1：no_task breadcrumb 用直接的动作描述写明 Skill 名和调用时机。
- G2：Phase Index 中 no_task 行同样写明 Skill 名，与 breadcrumb 一致。
- G3：canonical workflow、dogfood 安装副本和各平台 hook 输出文字一致。

非目标：

- 不实现 `PreToolUse` 提示或拦截（S2，用户已选定不采用）。
- 不改变 `guru-select-workflow-mode` 的判断规则，不改变 task-free 与 standard Intake 的语义。
- 不改变只读、独立 Git/GitHub、Issue-only 请求的路由。
- 不修改 Trellis 上游 hook 脚本、`node_modules` 或全局安装。
- 不修复 main 上已存在的过期 no_task 测试断言（`test_434_workflow_prose.py`、`test_manual_git_fallback_contract.py`、`test_finish_family_integration.py` 中针对旧长文案的断言在本 Task 开始前已失败）。

整体完成责任：本 Task 交付上述文字修改及其一致性验证后即完成 Issue #948。

## 4. 真实调用方、场景与流程

| 场景 | 调用方 | 前置条件 | 触发动作 | 处理行为 | 可观察结果 |
| --- | --- | --- | --- | --- | --- |
| SC1 | 安装 Guru Team 的仓库中的 Agent | 会话没有 current Task | 用户提出需要修改文件的请求（如修 bug） | hook 注入 no_task breadcrumb | breadcrumb 写明修改文件前先调用 `guru-select-workflow-mode`，不要直接改代码 |
| SC2 | 同上 | 同上 | 用户只问现有事实或只读审查 | 同上 | breadcrumb 写明只读请求保持原路由，不要求建 Task 或进入 Intake |
| SC3 | 同上 | 同上 | 用户要求独立 Git/GitHub 操作或只创建 Issue | 同上 | breadcrumb 写明这些请求保持原路由 |
| SC4 | 同上 | 同上 | 用户明确要求 task-free | 同上 | 仍先经 `guru-select-workflow-mode`，由其直接选择 `task_free`；不强制建 Task |
| SC5 | 新会话 SessionStart | 会话没有 current Task | 会话开始 | SessionStart 摘要输出 Phase Index | no_task 行写明 `guru-select-workflow-mode` |

## 5. 行为要求

- R1（S1 行为要求 1）：`[workflow-state:no_task]` 块必须用直接的动作描述写明：没有 Task 时，修改任何文件前先调用 `guru-select-workflow-mode`；不要直接改代码。该要求必须出现在块的开头，先于保护性语句。
- R2（S1 行为要求 2）：新文字必须保留以下含义：没有 Task 不等于同意创建 Task；只读请求、独立 Git/GitHub 操作、Issue-only 请求和 task-free 请求继续按现有路由处理，不因新文字被强制进入 Intake 或创建 Task。
- R3（S1 行为要求 1 的补充，保持现有语义）：继续已有 Task 或未完成收尾的请求，仍按 workflow 的 sole continuation 恢复，不因 R1 被改送 mode selector。
- R4（S1 目标与范围）：Phase Index 中 `no relevant Task or incomplete closeout` 行把 “current mode selector” 改为写明 `guru-select-workflow-mode`，并保留对 task-free 与手工请求的保护。
- R5（S1 行为要求 3）：canonical `trellis/workflows/guru-team/workflow.md` 与 dogfood `.trellis/workflow.md` 在修改后保持字节一致；Claude、Codex、Cursor 的 hook 在 no_task 状态下输出的 breadcrumb 正文等于该块。
- R6：本 Task 为 R1–R5 增加长期回归断言，防止 no_task 块再次丢失 Skill 名或保护语义。

## 6. 约束与依赖

- 文字源头只有 `workflow.md`；hook 是 Trellis 上游生成文件，不修改。
- `workflow.md` 正文为英文，新文字使用英文，保持仓库语言分工（GTW-012）；Issue 中的中文参考措辞按等义英文表达。
- 不得改变任何 Skill id、typed exit、状态块标签名或 Phase Index 表结构。
- 安装兼容：已安装项目需按现有 workflow 更新路径（`trellis workflow --marketplace ... --template guru-team`）获得新文字；本 Task 不改变安装机制，也不执行完整多平台 throwaway 矩阵（CLAUDE.md 第 6 节）。

## 7. 可观察验收与验证方式

| AC | 对应 | 验证入口与输入 | 预期结果 |
| --- | --- | --- | --- |
| AC1 | R1 | 读取 canonical `workflow.md` 的 no_task 块 | 第一句写明 `guru-select-workflow-mode`、修改文件前调用、不要直接改代码 |
| AC2 | R2、R3 | 同上 | 块中保留“不是建 Task 同意”及只读、独立 Git/GitHub、Issue-only、task-free 保持原路由；保留 sole continuation 恢复 |
| AC3 | R4 | 读取 Phase Index 表 no_task 行，及 SessionStart 输出 | 写明 `guru-select-workflow-mode` |
| AC4 | R5 | `cmp` canonical 与 dogfood；在 no_task 状态下运行 Claude 与 Codex 的 `inject-workflow-state.py` | 文件字节一致；hook 输出正文等于块内容 |
| AC5 | R6 | 运行新增的回归测试 | 测试通过；把块改回旧文字时测试失败 |

## 8. 实际未决项

没有阻塞当前阶段的未决项。

非阻塞观察：S1 复盘的原因 3（每轮重复注入被当作背景）和原因 4（hook 不阻止写入）不由文字修改解决。用户已选定本 Task 不做 `PreToolUse`；如果改字后仍复发，再另开 Issue 评估机械提示。
