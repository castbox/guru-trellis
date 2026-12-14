# D1：规划局部修订定向路由、精确 stale_identity 诊断与 final_plan 延续对齐实施与验证计划

## 1. 输入与引用

| 标识 | 路径与章节 | 用途 |
| --- | --- | --- |
| IN-1 | `.trellis/tasks/12-14-964-plan-revision-stale-identity/prd.md`（§1–§8） | 整体 Task 权威需求与完成责任 |
| IN-2 | `.trellis/tasks/12-14-964-plan-revision-stale-identity/deliveries/faed1923-f2f5-471a-be48-6fbfd314e4d6/prd.md`（§1–§7） | D1 完整切片需求、场景与验收标准 |
| IN-3 | `.trellis/tasks/12-14-964-plan-revision-stale-identity/deliveries/faed1923-f2f5-471a-be48-6fbfd314e4d6/design.md`（§1–§9，含 §3 唯一来源设计处置） | D1 完整设计与唯一来源设计处置落点 |
| IN-4 | `docs/architecture/contributions/964-plan-revision-stale-identity.md` | 任务隔离 Architecture 候选贡献（`proposed`），供 `final_plan` 审核与提交前 `final_integration` 晋升 |
| IN-5 | `.trellis/spec/workflow/clear-technical-writing.md` | 全部新增与修改自然语言的清晰写作规范 |
| IN-6 | `.trellis/spec/workflow/quality-guidelines.md#test-and-validation-value` | 定向验证、独立断言与最小充分证据规范 |
| IN-7 | `AGENTS.md`（§2、§2.1、§6、§7） | 确定性脚本边界、诚实协作假设与 canonical/dogfood 同步门禁 |

起点：`feat/964-plan-revision-stale-identity` @ `3111b6d74b2b98144bf3d06ec8d097a87ac70b27`（无前序 Delivery）。

## 2. 有依赖顺序的步骤与文件责任

| 步骤 ID | 前置依赖 | 责任模块 / Owner | 实际文件 | 改动行为 | 可审核产物与完成观察 |
| --- | --- | --- | --- | --- | --- |
| IMP-1 | Delivery 激活 | `guru-approve-task-plan` runtime | `trellis/skills/guru-team/packages/guru-approve-task-plan/runtime/check.py`、`runtime/invoke.py` | `check.py` 按序拆分 `task_ref`、`delivery_key`、`planning_paths`、`reviewed_content_sha256` 四项独立校验并输出精确 `field_path` 与具体修复提示（保留 `typed_exit`）；`invoke.py` 拆分 `planning_paths` 与 `reviewed_content_sha256`（保留 `owner_result` 与 `architecture_assessment`） | 两处脚本简洁清晰，无合并报错 `artifact` 或合并 `planning_paths` |
| IMP-2 | IMP-1 | `guru-approve-task-plan` tests | `trellis/skills/guru-team/packages/guru-approve-task-plan/tests/test_contract.py` | 新增自动化用例覆盖：（a）仅改 `implement.md` 且 `design.md` 未变时沿用匹配 `final_plan` 进入 `delivery_revision_reentry` 成功并产出新 `planning_result_id`；（b）改 `design.md` 后沿用旧 `final_plan` 触发 `stale_identity`（`field_path="architecture_assessment"`）；（c）`check.py` 四类与 `invoke.py` 两类精确 `stale_identity` `field_path` 与非空 `remediation` | `python3 -m unittest` 运行 `guru-approve-task-plan/tests/` 全部通过 |
| IMP-3 | Delivery 激活 | Canonical workflow / spec / Skill contracts | `trellis/workflows/guru-team/references/routing.md`、`trellis/workflows/guru-team/workflow.md`、`trellis/presets/guru-team/spec/workflow/workflow-contract.md`、`trellis/skills/guru-team/packages/guru-author-task-plan/SKILL.md`、`references/authoring.md`、`trellis/skills/guru-team/packages/guru-approve-task-plan/SKILL.md`、`references/contract.md` | 落实 `guru-task-plan-ready-router` 修订路径四项客观前置薄投影分流与 fail-closed 回 `final_plan`；更新 `workflow.md` L1118 去除 `Freshly` 并引用 Architecture 既有独立延续与覆盖复用合同（不复制细则）；同步对齐其余合同表述并保留 `test_contract.py` 既有的契约短语 | 七份 canonical 文档语义一致、符合 `clear-technical-writing.md` 与 SSOT 分层 |
| IMP-4 | IMP-1、IMP-2、IMP-3 | 原工具/投影同步职责方（`guru-upgrade-tools`） | 受管 dogfood 副本（`.trellis/workflow.md`、`.trellis/guru-team/**`、`.trellis/spec/workflow/workflow-contract.md`、`.agents/skills/**` 及声明平台投影） | 在保留当前 Task/session 状态前提下，从完整当前 canonical 源同步受管副本与声明平台投影（`antigravity`、`claude`、`codex`、`cursor`），并执行漂移检查与受影响包测试 | `check-dogfood-overlay-drift.sh`、受影响包测试与安装包校验全部通过 |
| IMP-5 | IMP-4 | 原 Architecture 与 RDT 维护 owner（`final_integration`） | `docs/architecture/01-current/system.md`（`ARCH-CUR-058`）、`docs/architecture/06-governance/change-contract.md`（`Current Planning boundary`）、`docs/requirements/current/task-delivery-lifecycle.md`、`docs/design/current/task-delivery-lifecycle.md`、`docs/test/current/task-delivery-lifecycle.md` | 提交前由原 Architecture owner 整合 `docs/architecture/contributions/964-plan-revision-stale-identity.md` 至两处目标并读回（`integrated_pending_review`）；由原 RDT owner 窄同步 `task-delivery-lifecycle.md` 三层当前单元并读回；不写共享根索引，不新增 ADR | 两类知识整合与读回完成，随后随全部业务代码与测试一同纳入 TaskCommit 供提交后独立 Review 评审 |

## 3. 验证入口、输入与预期观察

| 验证 ID | 实际命令 / 入口 | 对应设计与 AC | 预期观察 | 未验证边界 |
| --- | --- | --- | --- | --- |
| VER-1 | `python3 -m unittest discover -s trellis/skills/guru-team/packages/guru-approve-task-plan/tests -p 'test_*.py' -v` | VAL-1、VAL-2 / D1-AC-1、D1-AC-2 | 全部原有与新增用例通过：含 `implement.md` 局部修订沿用 `final_plan` 通过、`design.md` 变更触发 `architecture_assessment` 失配、`check.py` 4 类与 `invoke.py` 2 类精确 `field_path` 与 `remediation` | 确定性单包行为；不替代 AI 真实路由运行 |
| VER-2 | `python3 -m unittest discover -s trellis/skills/guru-team/packages/guru-author-task-plan/tests -p 'test_*.py' -v` 及 `python3 -m unittest discover -s trellis/skills/guru-team/runtime/tests -p 'test_*.py' -v` | VAL-3 / D1-AC-1、D1-AC-3 | Author 包与共享 runtime 路由发现/退出契约测试全部通过 | 受影响包与 runtime 定向回归 |
| VER-3 | `bash trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh` 与 `bash .trellis/guru-team/scripts/bash/check-skill-packages.sh --root . --mode installed`（及 `--mode source`） | VAL-4 / D1-AC-4 | canonical 与 dogfood、受管投影、源/安装包契约均零漂移、全部退出 `0` | 不扩展为完整多平台 Throwaway 安装/升级/发布矩阵（本单明确非矩阵单） |
| VER-4 | 逐文件 diff 核对（IMP-3 与 IMP-5 全部文档） | VAL-3 / D1-AC-1、D1-AC-3 | `routing.md`、`workflow.md`、`workflow-contract.md`、`guru-author-task-plan`、`guru-approve-task-plan` 合同一致，`workflow.md` 无 `Freshly` 且未复制 step-local 细则，canonical 与 dogfood 字节一致 | 人工/AI 语义一致性审核 |

## 4. 停止条件与适用回退点

- **停止条件**：
  1. 若实测发现 `guru-approve-task-plan` 或其他包测试存在对旧 `field_path="artifact"` 的强依赖且超出本单明确范围，暂停并评估兼容性后再决定；
  2. 若 `guru-upgrade-tools` 同步发现未预期冲突或 `.new`/`.bak` sidecar，按原 owner 规则逐项核对，不手工覆盖或跳过门禁；
  3. 若发现需修改 `plan_ready` public schema 或新增持久化状态，立即停止并回原 Clarify/Architecture 重新评审；
  4. 所有 VER-1..VER-4 证据充分且无未决 finding 时停止追加冗余测试。
- **回退边界**：本批全部改动限于工作树 `feat/964-plan-revision-stale-identity` 内的常规文件，无数据库迁移、无远端服务部署或外部状态写入，本地 `git diff` / `git checkout -- <file>` 即可精确回退；保留无关文件不被触碰。

## 5. Delivery Policy（唯一）

- **Policy 类型**：`full`
- **完整 Task 范围**：Issue #964 全部 `REQ-1`–`REQ-5` 与 `AC-1`–`AC-4`。
- **本 Delivery 切片**：D1（`faed1923-f2f5-471a-be48-6fbfd314e4d6`）一次性覆盖全部需求、runtime 诊断改造、canonical 合同对齐、受管投影同步、定向测试与提交前知识整合。
- **剩余工作与归属**：无拆留给后续 Delivery 的实现项；无临时限制。
- **独立可交付与整体完成条件**：D1 在独立工作树完成实现、工程验证、提交前知识整合、TaskCommit、固定 `B..H` 独立 Branch Review 及 PR 合并至 `main`；Delivery 合并本身不等于 Task Completion，仍须由 `guru-review-task-completion` 对整体接受范围完成终审后再进入 Closure、Finish 与 Cleanup。

## 6. Docs SSOT Plan（唯一）

- **Strategy**：`delta_first`
- **Architecture 权威差额**：
  - 命中单元：`docs/architecture/01-current/system.md`（`ARCH-CUR-058`）、`docs/architecture/06-governance/change-contract.md`（`Current Planning boundary`）。
  - 候选贡献：`docs/architecture/contributions/964-plan-revision-stale-identity.md`。
  - 原 writer：`guru-maintain-architecture-baseline:delivery_promotion(stage=final_integration)`；直接 consumer：提交后独立 committed Branch Review（判定 `reviewed_promoted`）及后续 Planning/Review AI。
  - 晋升时点：实现与工程验证通过后、TaskCommit 前整合写入并读回（`integrated_pending_review`），不写共享根索引，不新增 ADR。
- **RDT 权威差额**：
  - 命中单元：`docs/requirements/current/task-delivery-lifecycle.md`（L38、L245）、`docs/design/current/task-delivery-lifecycle.md`（L217 `D850-03`）、`docs/test/current/task-delivery-lifecycle.md`。
  - 差额内容：同步修订路径 `plan_ready` 按客观标识复用既有合法 `final_plan` 输出进入 `delivery_revision_reentry`、`guru-approve-task-plan` 精确 `stale_identity` 字段诊断及定向验证覆盖。
  - 原 writer：`guru-maintain-requirements-design-test-ssot`；直接 consumer：提交后独立 committed Branch Review 及后续规划/审查 AI。
  - 晋升时点：实现与工程验证通过后、TaskCommit 前整合写入并读回，纳入同一次 TaskCommit。
