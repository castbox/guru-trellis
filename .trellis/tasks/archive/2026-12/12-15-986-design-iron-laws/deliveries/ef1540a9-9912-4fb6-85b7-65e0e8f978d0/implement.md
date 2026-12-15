# 交付切片 D1：强化需求与规划链路跨技术栈正负向设计铁律及注意力布局重构实施与验证计划

## 1. 输入与引用

- **整体范围与切片需求**：
  - 整体 Task 范围：`.trellis/tasks/12-15-986-design-iron-laws/prd.md`（`accepted_scope`，`sha256:3375ed34fc6e575922a20fb2d9df4887c52e352fe7d54dfdb0f6a278301683ef`）；
  - 本批需求：[prd.md](prd.md)（覆盖 `D1-R01`–`D1-R04`、`S01`–`S04`、`AC01`–`AC03`）；
  - 本批设计与唯一来源设计处置：[design.md](design.md)（第 3 节唯一维护 `issues/986` §2、§3 全部规范性设计承诺处置）；
  - 独立候选架构评估结论：`guru-maintain-architecture-baseline:delivery_task_impact_sync(stage=planning, planning_purpose=candidate_assessment)` 输出 `baseline_current`（`impact_kind = "architecture_impact"`, `change_path = "target_native"`, `adr.required = false`）；
  - 任务隔离架构贡献：`docs/architecture/contributions/986-design-iron-laws.md`。
- **实施前必读规格与关联条件**：
  - `.trellis/spec/workflow/companion-scripts.md#reading-required-contracts-in-full`（完整读取契约规则）；
  - `.trellis/spec/workflow/clear-technical-writing.md`（`GTW-001`–`GTW-012` 保义与清晰写作约束）；
  - `.trellis/spec/workflow/quality-guidelines.md#test-and-validation-value` 与 `#validation-scope-ownership`（行为驱动验证与普通任务定向验证边界）；
  - `.trellis/spec/workflow/subtraction-first-compatibility.md`（减法优先与兼容边界，保持与新增正负向规范职责正交）；
  - `.trellis/guru-team/skills/packages/guru-upgrade-tools/SKILL.md`（活跃工作树保留 Task/session 同步受管工具与平台投影的完整合同）。
- **本批起点**：工作树 `/Users/wumengye/Documents/GoProjects/guru-trellis-worktrees/issue-986-design-iron-laws`，分支 `feat/986-design-iron-laws`，开发基线 `B = b87c24257461109d611225a2159049a0890bf759`，无前序 Delivery。

## 2. 有依赖顺序的步骤与文件责任

| 步骤 ID | 前置依赖 | 责任模块 / Owner | 实际目标文件 | 具体改动行为与完成观察 |
| --- | --- | --- | --- | --- |
| `STEP-01` | Phase 1 激活完成，写前边界校验 `ok` | Preset 受管规范模块 | `trellis/presets/guru-team/spec/workflow/clean-design-and-anti-defensive-policy.md`、`trellis/presets/guru-team/spec/workflow/quality-guidelines-historical.md`、`trellis/presets/guru-team/spec/workflow/quality-guidelines.md`、`trellis/presets/guru-team/spec/workflow/clear-technical-writing.md`、`trellis/presets/guru-team/scripts/python/apply_guru_team_trellis_preset.py` | (1) 编写单屏高密度跨技术栈受管规范 `clean-design-and-anti-defensive-policy.md`（6 项正向要求 + 9 类负向信号 + 业务核心目标例外与真实安全保留边界）；(2) 将 `quality-guidelines.md` 中 `#389`、Publication Review、Task Finalization、Closeout、`#250/#577/#636` 历史退役验证章节迁至 `quality-guidelines-historical.md`，保留活跃验证章节、唯一的内存 `compile(` 语法检查块与 `#test-and-validation-value` 明确小节精读边界；(3) 在 `MANAGED_SPEC_PATHS[0]` 之后注册两个新顶层受管规范；(4) 将 `clear-technical-writing.md` 单语保义瘦身为中文主正文 + ASD-STE100 Issue 9 英文专有来源与采用边界，100% 保留 `GTW-001`–`GTW-012`。 |
| `STEP-02` | `STEP-01` | 热区 A（Issue 创建/澄清/就绪审核） | `trellis/skills/guru-team/packages/guru-clarify-requirements/{SKILL.md,references/issue-content.md,references/contract.md,references/historical-migrations.md}`、`trellis/skills/guru-team/packages/guru-create-issue/SKILL.md`、`trellis/skills/guru-team/packages/guru-review-change-request/{SKILL.md,references/contract.md,references/historical-migrations.md}` | 在 `issue-content.md`（§1–§4）与三个 `SKILL.md` 首部植入跨栈正负向锚点；完成三个 `SKILL.md`“语义置顶、单段 `## Qualification Applicability` 合一、CLI 管道置后、尾部调用前语义自检”重排，将常规必读中的历史迁移叙述移至按需参考文件，保留全部跨包 `issue-content.md`/`issue-review-comment.md`/`planning-body.md` 链接与契约必留短语。 |
| `STEP-03` | `STEP-01` | 热区 B、C、D（规划/模板、架构/审批、Task-free 及跨包引用） | `trellis/skills/guru-team/packages/guru-maintain-architecture-baseline/{SKILL.md,references/contract.md,references/adopted-mechanism-review.md,references/historical-migrations.md}`、`trellis/skills/guru-team/packages/guru-author-task-plan/{SKILL.md,references/planning-body.md,references/authoring.md,references/historical-migrations.md,templates/delivery-design.md}`、`trellis/skills/guru-team/packages/guru-approve-task-plan/{SKILL.md,references/contract.md,references/historical-migrations.md}`、`trellis/skills/guru-team/packages/guru-execute-task-free-change/{SKILL.md,references/contract.md}`、`trellis/skills/guru-team/packages/guru-review-change/references/review-method.md`、`trellis/presets/guru-team/spec/workflow/review-sufficiency.md` | (1) 提取 `adopted-mechanism-review.md` 独立短文件并更新 `contract.md`、`authoring.md`、`review-method.md` 跨包链接；(2) 在 `guru-maintain-architecture-baseline/references/contract.md` 明确“通用原则与绝对边界永远置顶，历史与具名例外置底或独立索引”；(3) 改造 `delivery-design.md` §4、§6、§7 消除防御诱导，在 `planning-body.md` 与 `authoring.md` 植入正负向锚点与按节精读指引；(4) 完成 `guru-author-task-plan`、`guru-maintain-architecture-baseline`、`guru-approve-task-plan`、`guru-execute-task-free-change` 四个 `SKILL.md` 的首尾黄金区重排、Qualifier 合一、历史墓碑剥离与尾部语义自检。 |
| `STEP-04` | `STEP-02`, `STEP-03` | 受控契约与分发测试同步模块 | `trellis/skills/guru-team/tests/test_434_workflow_prose.py`、`trellis/presets/guru-team/scripts/python/test_review_sufficiency_distribution.py` | (1) 同步 `test_434_workflow_prose.py` 对活跃 `quality-guidelines.md` 与剥离后的 `quality-guidelines-historical.md` 的章节定位断言；(2) 在预设分发测试中增加对 `clean-design-and-anti-defensive-policy.md` 与 `quality-guidelines-historical.md` 安装、reapply 字节一致性及无 sidecar 的行为验证。 |
| `STEP-05` | `STEP-04` | 受管工具同步与工程验证模块 | 当前工作树 `.trellis/**`、`.agents/skills/**`、`.claude/skills/**`、`.cursor/skills/**`（通过 `guru-upgrade-tools` 受管更新） | 按 `guru-upgrade-tools` 完整源合同将当前工作树 canonical 改动同步至 dogfood 及 4 个默认平台投影（保留活跃 Task/session），执行第 3 节全部验证命令直至零漂移、零失败、零 sidecar。 |
| `STEP-06` | `STEP-05` | 知识库维护模块（RDT + Architecture `final_integration`） | `docs/requirements-design-test-contributions/986-design-iron-laws/{requirements.md,design.md,test.md,traceability.md}`、`docs/{requirements,design,test}/current/{issue-content.md,behavior-validation-method.md,qualifier-applicability.md}`、`docs/architecture/01-current/system.md`、`docs/architecture/03-domains/ownership.md`、`docs/architecture/04-integrations/distribution.md`、`docs/architecture/06-governance/change-contract.md` | 在本地提交前显式调用 `guru-maintain-requirements-design-test-ssot` 与 `guru-maintain-architecture-baseline:delivery_promotion(stage=final_integration)` 写入并逐份读回 RDT 与 Architecture 当前单元（状态 `integrated_pending_review`），复核 `git diff --check` 与漂移门禁后进入 Phase 3 `TaskCommit`。 |

本切片无临时限制，亦无遗留给后继 Delivery 的未完成代码或文档步骤。

## 3. 验证入口、输入与预期观察

按依赖顺序执行以下定向验证（规划阶段不预填通过）：

1. **`VAL-01`（Python 内存语法检查，对应 `D1-R04` / `AC03`）**：
   - 命令：执行 `quality-guidelines.md` 定义的无字节码内存 `compile(...)` 检查脚本；
   - 预期观察：退出码 `0`，无 `SyntaxError`，工作树不产生 `.pyc` 或 `__pycache__`。
2. **`VAL-02`（活跃工作树受管同步与 Dogfood 漂移/Sidecar 门禁，对应 `D1-R01`, `D1-R04` / `AC01`, `AC03`）**：
   - 命令：通过 `guru-upgrade-tools` 同步当前工作树后，执行 `bash trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh` 及 `find . -name '*.new' -o -name '*.bak'`；
   - 预期观察：`check-dogfood-overlay-drift.sh` 退出码 `0`；`.trellis/spec/workflow/{clean-design-and-anti-defensive-policy.md,quality-guidelines.md,quality-guidelines-historical.md,clear-technical-writing.md}` 及 4 个平台发现根下的 Skill 投影与 canonical 字节完全一致；`.new` / `.bak` 数量为 `0`；`read-continuation-context.sh --root .` 确认当前活跃 Task 与 Delivery D1 状态完好。
3. **`VAL-03`（受管规范与跨包链接分发测试，对应 `D1-R01`–`D1-R04` / `AC01`–`AC03`）**：
   - 命令：
     `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s trellis/presets/guru-team/scripts/python -p 'test_*distribution*.py'`
     及运行 `test_clear_technical_writing.py`、`test_preset_transaction_installer.py`、`test_tools_only_installer.py`、`test_bytecode_hygiene.py`、`test_verify_trellis_upgrade_contract.py`；
   - 预期观察：全部测试 `OK`（退出码 `0`），证明所有跨包 Markdown 链接（含 `issue-content.md`、`issue-review-comment.md`、`planning-body.md`、`adopted-mechanism-review.md`、`companion-scripts.md#reading-required-contracts-in-full`）在 runtime 与全部平台发现根均可解析，二次 reapply 幂等且保护用户本地文件。
4. **`VAL-04`（7 个目标 Skill 包、全局工作流散文与 Shared Runtime 契约测试，对应 `D1-R02`–`D1-R04` / `AC01`–`AC03`）**：
   - 命令：
     - 逐包运行 `guru-create-issue`、`guru-clarify-requirements`、`guru-review-change-request`、`guru-author-task-plan`、`guru-approve-task-plan`、`guru-maintain-architecture-baseline`、`guru-execute-task-free-change`（及引用方 `guru-review-change`）的 `tests/` 套件；
     - 运行 `trellis/skills/guru-team/tests/test_434_workflow_prose.py`、`test_semantic_retrieval_contract.py`、`test_skill_packages.py`、`test_delivery_contract_graph.py` 及 `trellis/skills/guru-team/runtime/tests/`；
   - 预期观察：全部契约与运行时测试 `OK`（退出码 `0`），Public Skill I/O、schema、typed exits 与路由图 100% 兼容。
5. **`VAL-05`（注意力布局、条款保义与行数瘦身核查 + `git diff --check`，对应 `D1-R01`–`D1-R03` / `AC01`, `AC02`）**：
   - 命令：对比基线 `main@b87c24257` 与当前工作树的各目标必读文件行数、`GTW-001`–`GTW-012` 覆盖、6 正 + 9 负覆盖，并运行 `git diff --check`；
   - 预期观察：`clear-technical-writing.md`、`quality-guidelines.md` 及目标 Skill 常规必读总行数显著下降，全部正向/负向规则与 `GTW-001`–`GTW-012` 条款零遗漏，`git diff --check` 无输出且退出码 `0`。
- **未验证边界**：不运行仅由专门累计兼容/升级或 Release Gate Issue 承担的完整多平台外部 Throwaway 安装矩阵与远端 GitHub Release 流程；在 PR 说明与最终报告中如实声明。

## 4. 停止条件与适用回退点

- **实时边界与前置停点**：每次编辑前执行 `check-task-checkout-boundary.sh --json --task .trellis/tasks/12-15-986-design-iron-laws`，若返回非 `ok` 立即 fail-closed 停止；
- **范围或架构边界演进停点**：实施中若发现超出已批准计划的公共接口、Schema、路由边或新架构边界变更，立即在编辑前停止并按 `.trellis/workflow.md` §2.1 回到对应 Qualification / `implementation_discovery` Architecture / Clarify owner，不得自行扩张；
- **证据充分停止条件**：当 `VAL-01`–`VAL-05` 全部通过且无新差额时立即停止工程测试，不追加无证据缺口的重复红绿回退循环；若某项测试失败，先按日志定位是新增链接/短语遗漏还是受控旧断言需同步，不盲目重跑；
- **本地回退边界**：提交前全部改动位于独立工作树 `feat/986-design-iron-laws`，无外部数据库或线上服务迁移副作用；若单步受管同步产生冲突 sidecar，可通过 Git 工作树状态与 `guru-upgrade-tools` 原机制恢复干净 canonical 源后重跑，不影响主工作区 `/Users/wumengye/Documents/GoProjects/guru-trellis`。

## 5. Delivery Policy（唯一）

- **策略选择**：`full`
- **本批覆盖范围与完成条件**：本切片 D1 一次性完整覆盖 Task `986-design-iron-laws` 已接受范围的全部需求（`R01`–`R04` / `D1-R01`–`D1-R04`）与全部可观察验收标准（`AC01`、`AC02`、`AC03`），无延期至后继切片的剩余功能或文档责任。本切片在完成实现、定向工程验证、RDT 与 Architecture `final_integration` 知识整合、本地 `TaskCommit`、固定 `B..H` 独立完整 `Branch Review`、PR 发布并合入 `main` 后达成 `delivered`；随后由 `guru-review-task-completion` 独立核验整项 Task Completion 条件。

## 6. Docs SSOT Plan（唯一）

- **策略选择**：`delta_first`
- **命中的 Canonical 知识单元、原 Writer、直接 Consumer 与晋升时点**：
  1. **RDT SSOT（`guru-trellis-rdt` / `active`）**：
     - 原 Writer：`guru-maintain-requirements-design-test-ssot`；
     - 隔离贡献与追踪目录：`docs/requirements-design-test-contributions/986-design-iron-laws/`（`requirements.md`、`design.md`、`test.md`、`traceability.md`）；
     - 拟更新当前单元（不改共享根 `README.md`）：
       - `docs/{requirements,design,test}/current/issue-content.md`（同步 `issue-content.md` 与三入口植入跨栈正负向铁律及注意力瘦身差额）；
       - `docs/{requirements,design,test}/current/behavior-validation-method.md`（同步跨栈正负向验证边界、`quality-guidelines.md` 历史剥离与 `#test-and-validation-value` 按节精读边界）；
       - `docs/{requirements,design,test}/current/qualifier-applicability.md`（同步各目标 `SKILL.md` 三处 Qualifier 触发样板合并为单节且保持触发与显式对象语义不变的表达差额）；
     - 直接 Consumer：后续读取本仓 RDT 当前权威的 Planning、Implementation、Independent Review 与 Completion owners；
     - 晋升时点：实现与工程验证完成后、本地 `TaskCommit` 前，通过 `guru-maintain-requirements-design-test-ssot` 整合写入并逐份 readback，随 `TaskCommit` 进入提交后一次独立完整 `Branch Review`。
  2. **Architecture Baseline SSOT（`guru-trellis-architecture` / `active`）**：
     - 原 Writer：`guru-maintain-architecture-baseline`；
     - 任务隔离贡献：`docs/architecture/contributions/986-design-iron-laws.md`（`adr.required = false`）；
     - 拟更新当前单元（不改共享根 `docs/architecture/README.md`）：`docs/architecture/01-current/system.md`、`docs/architecture/03-domains/ownership.md`、`docs/architecture/04-integrations/distribution.md`、`docs/architecture/06-governance/change-contract.md`；
     - 直接 Consumer：后续 Architecture 评估、独立 `Branch Review`（审核 before/after 以建立 `reviewed_promoted`）及 Publication/Finish 架构资格检查；
     - 晋升时点：实现与工程验证完成后、本地 `TaskCommit` 前，调用 `guru-maintain-architecture-baseline:delivery_promotion(stage=final_integration)` 写入并逐份 readback（`integrated_pending_review`），随 `TaskCommit` 纳入固定 `B..H` 由独立 `Branch Review` 审核通过后成为 `reviewed_promoted`。
