# 交付切片 D2：Issue #986 / PR #990 交付后审查问题全量纠错与语义保真收敛设计

## 1. 设计目标、需求承接与内容基线

- **需求与验收承接**：本批（D2，`3db9a302-730f-43e3-b363-56817cd67b8b`）在 Task `986-design-iron-laws`（`lifecycle_generation = 1`）完整承接整体 `accepted_scope`（`.trellis/tasks/12-15-986-design-iron-laws/prd.md`，`AC01`–`AC03`）与本批 [prd.md](prd.md) 的 `D2-R01`–`D2-R04`、场景 `SC01`–`SC14` 及验收 `D2-AC01`–`D2-AC04`，一次性完成 PR `#990` 交付后审查 10 项问题与同源保义缺陷的全量修复，不拆后继切片。
- **固定开发基线、Planning H0 与 PR 目标**：
  - 开发基线 `B`：`4dcaa4503e0f5c84ff35509ba4c00185c56a34ed`（来源：`guru-reactivate-task:delivery_reactivate_shared_archive` 核验 `refs/heads/main` 的 `reviewed_base_head` 并创建分支 `feat/986-design-iron-laws-gen1`）；
  - Planning 观察点 `H0`：`4dcaa4503e0f5c84ff35509ba4c00185c56a34ed`（尚未提交代码，仅作规划期观察点）；
  - 内容范围：围绕 `trellis/presets/guru-team/`（共享规范与安装器静态清单拆分模块）、`trellis/skills/guru-team/packages/`（7 个目标 Skill 与跨包引用消费者）、`trellis/skills/guru-team/tests/test_434_workflow_prose.py`、受管 `.trellis/` 及 4 个默认平台投影，以及 `docs/{architecture,requirements,design,test}/` 当前知识单元与第 1 代贡献文件的完整 `B..HEAD` 变更；
  - PR 目标分支：`main`（`castbox/guru-trellis` 默认分支）。
- **阶段适用架构权威与独立 `candidate_assessment` 结论**：
  - 架构基线：`docs/architecture/README.md`（`identity = "guru-trellis-architecture"`, `status = "active"`）；
  - 设计宪法：`docs/architecture/00-foundation/design-constitution.md`（`identity = "guru-trellis-design-constitution-v1"`, `status = "current"`）；
  - 项目变更合同：`docs/architecture/06-governance/change-contract.md`（`identity = "guru-trellis-architecture-change-contract-v1"`, `required_concern_set = "guru-trellis-architecture-change-concerns-v1"`）；
  - 独立 `candidate_assessment` 结论（`freshness_identity = "sha256:4c0f9573ae1187bbe2d399ec176c452e502dd19d5728d9f3c90bb35ee04fe790"`）：`impact_kind = "architecture_impact"`，`change_path = "target_native"`，`adr.required = false`，适用 `ADR-005`、`ADR-009`、`ADR-022`、`ADR-024`、`ADR-CONDITIONAL-QUALIFICATION`、`ADR-EXPLICIT-TASK-QUALIFICATION`、`ADR-REVIEW-SUFFICIENCY`、`ADR-KNOWLEDGE-NAVIGATION-ISOLATION` 与 `ADR-POSTCOMMIT-INDEPENDENT-REVIEW`。

## 2. 当前系统、边界与目标差额

- **前序交付状态**：第 0 代 Delivery D1（`ef1540a9-9912-4fb6-85b7-65e0e8f978d0`）已建立 `clean-design-and-anti-defensive-policy.md`、`quality-guidelines-historical.md`、`adopted-mechanism-review.md`、5 个包内 `historical-migrations.md`、7 个目标 `SKILL.md` 的首尾四段布局及 `clear-technical-writing.md` 中文主正文收敛。
- **当前系统缺口（基线 `main@4dcaa4503`）**：
  1. **尾部终检泛化与闭合 Schema 冲突（`P1-1`、`P1-2`）**：7 个目标 `SKILL.md` 的 `## Pre-Invoke Semantic Self-Check` 未按具体 `profile`、`stage` 与目标 `typed_exit` 分域——`guru-author-task-plan` 要求所有调用提前具备 `design.md` §3、Delivery Policy/Docs Plan 与 context JSONL；`guru-review-change-request` 要求所有调用携带被 `issue-review-owner-2.0.schema.json` 严禁的 `findings`、`scope_conclusion` 与 `ai_review_gate.reviewer`；其余 5 个包亦将正向终态条件或特定 profile 字段施加给 `revision_required`、`needs_context`、schema2 scope、`recover_created_issue_result`、非规划 `freshness_identity` 或写前/中途退出分支。
  2. **四层正负向边界不对称与多热区长清单重复（`P1-3`、`EX-3`）**：`clean-design-and-anti-defensive-policy.md` 明确保留核心业务交付目标例外、真实认证/权限/脱敏/密码哈希、以及协议固有 `timeout/cancel` 与不确定性 LLM API 既有有界调用重试，但多处首部缩写、尾部终检与测试配置键值断言条款遗漏了其中 1–3 项边界，且 7 个 `SKILL.md` 首部与 `issue-content.md` 重复铺陈 1,600–2,045 字符的 `(1)`–`(9)` 清单。
  3. **跨包调用协议偏差与活跃规则误删/误迁（`P2-1`、`P2-2`、`P2-3`、`EX-1`、`EX-2`）**：`guru-author-task-plan/SKILL.md` 误写 Clarify 独占的 `requirements_scope_set`；`guru-maintain-architecture-baseline/SKILL.md` 误让 `implementation_discovery` 调用仅支持 `planning|branch_review` 的 `guru-review-branch/scripts/inspect-review-execution.sh`；`issue-content.md` 混淆候选方案与来源设计承诺并遗漏自身承诺必需的集成/环境验证条件；`quality-guidelines-historical.md` 误收 3 节 `#434` 后活跃包验证合同；部分 `SKILL.md`、`contract.md`、`adopted-mechanism-review.md` 与 `clear-technical-writing.md` 遗漏了多 Issue 来源拓扑、Delivery 2.0 `architecture_assessment` 投影、文档充分性/理由复用、确认等待超窗恢复与副作用权限保留句。
  4. **安装器行数超限、有界读取范围冲突与测试/分发证据偏差（`P2-4`、`P2-5`、`P3-1`、`P3-2`、`EX-4`）**：`apply_guru_team_trellis_preset.py` 增至 3,032 行超出 3,000 行上限；跨包消费者读至 `## Validation Scope Ownership` 结束导致加载 Guru 仓内部规则且与 `R986-02` 冲突；`quality-guidelines.md` 与 `workflow-contract.md` 仍写过期 `38/187/114` 与 `36/180` 计数且 `test_434_workflow_prose.py` 未解析 `references/routing.md` 标记；`docs/test/current/behavior-validation-method.md` 与 `docs/architecture/04-integrations/distribution.md` 对 `test_review_sufficiency_distribution.py` 与 `test_434_workflow_prose.py` 的描述不准确。
- **严格不改边界**：不修改任何 `interface.json`、闭合 JSON Schema、typed exits、companion script CLI 参数、`workflow.md` 路由边、`quality-guidelines.md` 内供 `test_bytecode_hygiene.py` 执行的 3 文件 `compile(` 代码块，以及历史已归档第 0 代产物或第 0 代隔离贡献文件。

## 3. 来源设计处置（唯一）

本节唯一维护规范性来源设计 `SRC-02`（`https://github.com/castbox/guru-trellis/issues/986` 行为要求 §2、§3）在第 1 代后继切片 D2 的核对与纠错落点；[prd.md](prd.md) 与 [implement.md](implement.md) 仅引用本矩阵：

| 来源 locator / 条款 | 原承诺内容 | 处置 | 本切片具体设计落点 | 理由与影响 | 上游处置 |
| --- | --- | --- | --- | --- | --- |
| `issues/986` 行为要求 §1 & §2 总要求 | 单屏受管规范定义 6 正 + 9 负 + 适用边界，四处热区植入 ~300 字近距强锚点 | `retain` | §4.1：保持 `clean-design-and-anti-defensive-policy.md` 唯一完整规则源，将各热区 1,600–2,000 字符重复清单浓缩为 ≤300 词/字高密度锚点并统一对齐四层适用边界 | 消除单次链路重复读取 5–6 遍长清单的注意力稀释，彻底修复首尾及参考间的例外边界不等价 | 无需上游变更 |
| `issues/986` 行为要求 §2 热区 A（Issue 源头） | `issue-content.md`（§2、§3、§4）与 `guru-create-issue`、`guru-clarify-requirements`、`guru-review-change-request` 首尾把关 | `retain` | §4.1 & §4.2：恢复 `issue-content.md` 候选/规范性设计区分、自身承诺必需集成/环境验证与防打包保护；修正三入口 `SKILL.md` 首部四层边界与按 profile/出口分域尾部终检（特别是 `issue-review-owner-2.0` 闭合字段与 `recover_created_issue_result` 原 `reviewed_at` 保留） | 保证已有 Issue Intake、独立只读审核、创建恢复与完整链各自符合闭合 Schema 且不误杀核心业务目标或合法验证 | 无需上游变更 |
| `issues/986` 行为要求 §2 热区 B（Phase 1 规划与模板） | `planning-body.md`、`authoring.md` 与 `templates/delivery-design.md` §4、§6、§7 反诱导与正负向锚定 | `retain` | §4.1 & §4.2：恢复 `guru-author-task-plan/SKILL.md` Delivery 专属 `author_candidate_set` 与按 `scope_requirements_ready` / `requirements_ready` / `plan_ready` / 非成功出口分域终检；在 `planning-body.md` 与 `delivery-design.md` 补齐四层边界（含配置/安装器本身为核心交付物时的例外） | 确保无 Delivery 的整体 PRD、首轮切片需求、完整方案与 `clarify_scope` 回退均零阻碍运行 | 无需上游变更 |
| `issues/986` 行为要求 §2 热区 C（架构评估与规划审批） | `guru-maintain-architecture-baseline` 与 `guru-approve-task-plan` 首部判据，以及架构权威文档“通用原则置顶、历史与具名限定置底” | `retain` | §4.1、§4.2 & §4.5：恢复 Architecture `implementation_discovery` 直接 prelude 检查、按阶段 `freshness_identity` 边界与 `adopted-mechanism-review.md` 文档充分性/理由复用；修正 Approval `revision_required` 非清零前置与 `contract.md` 2.0 `architecture_assessment` 投影；将 `docs/architecture/` 当前单元的 `#986` 通用规则前置融入主题职责区、批次演进置底 | 消除非法 `--purpose` 调用与 Approval 修订死锁，并使本仓架构文档自身践行置顶铁律 | 无需上游变更 |
| `issues/986` 行为要求 §2 热区 D（Task-free 直接变更） | `guru-execute-task-free-change/SKILL.md` 写前适用性与写后风险自检锚定 | `retain` | §4.1 & §4.2：统一写前与写后四层适用边界，恢复调用方与 selector DTO 隔离声明，并按 `completed` / 写前退出 / 中途 `stop_after_detection=true` 分域限定尾部终检 | 确保写前 `location_required` 等零编辑出口与正常 `completed` 出口各自语义自洽 | 无需上游变更 |
| `issues/986` 行为要求 §3.1–§3.3（首尾重排、历史剥离、Qualifier 合一、共用章节精读与写作单语瘦身） | 7 个 `SKILL.md` 首尾重排与 Qualifier 合一、剥离历史退役墓碑、共用章节小节精读、`clear-technical-writing.md` 保义瘦身 | `retain` | §4.2–§4.4：将误迁入 `quality-guidelines-historical.md` 的 `#250/#577/#636` 活跃章节迁回 `quality-guidelines.md`；统一 `Test And Validation Value` 跨包有界读取止于 `## Validation Scope Ownership` 前；补齐 `clear-technical-writing.md` `GTW-008`“例如”与 §5 副作用权限原 owner 保留句；拆出 `preset_managed_inventory.py` 使触及安装器 `< 3000` 行 | 在进一步压降各热区重复文本的同时实现 100% 语义保真与源码可维护性合规 | 无需上游变更 |

## 4. 模块、职责与设计取舍

各模块保持**入口/领域规范/确定性工具职责解耦，唯一受管规范单写完整清单，热区只放高密度保义锚点，无 hack 旁路**：

### 4.1 四层正负向适用边界统一与 ≤300 字高密度热区锚点模块（`P1-3`、`EX-3`）

- **唯一完整规则源**：`trellis/presets/guru-team/spec/workflow/clean-design-and-anti-defensive-policy.md`（保持 31 行单屏高密度结构；在第 1 节《适用总边界与业务目标例外》显式汇总全部四层边界：①未经业务目标要求的 9 类负向信号当轮直接剔除或退回修订，不转确认问题或 follow-up；②用户显式确认且本身属于核心业务交付目标的机制按真实必要性设计，严禁泛化为“有技术理由即可引入”；③真实身份认证、服务端权限与数据归属过滤、敏感数据脱敏及标准密码哈希完整保留；④外部传输协议固有 `timeout/cancel` 及不确定性 LLM API 既有有界调用重试按原合同保留，不扩为预算系统）。
- **热区锚点浓缩与首尾逻辑等价**：
  - 7 个目标 `SKILL.md` 首部不再逐条展开 22–27 行英文 `(1)`–`(9)` 细目副本，而是采用 **约 120–160 词（中文热区 ≤280 字）的高密度语义锚点**：点明 6 项正向核心（单一职责与入口/领域/工具及身份/持久化字面值/展示文案分离、最短直接路径 Pure Read/批量 I/O、真实分支与结构化错误覆盖、减法优先无 hack、环境/版本与链外迁移解耦、边界内可观察行为验收）与 9 类负向信号簇（功能开关/配置审批门禁、配置键值/私有锁序测试断言、并发锁/租约/CAS/TOCTOU 重读、自造幂等/回执/读夹写/缓存当权威、非账务账本/内部业务版本、token/配额/调用/限流/重试预算、多级 fallback/永久双读写/投机钩子、非底层安全框架自造加解密/签名/`KeyRing`/参数 TTL/防重放/防篡改摘要链、环境或版本分叉/N+1/错误文本匹配），并**完整带上上述四层适用边界**指向 `.trellis/spec/workflow/clean-design-and-anti-defensive-policy.md`。
  - `issue-content.md` §2.4、`planning-body.md` §3/§5、`authoring.md`、`templates/delivery-design.md` §6/§7/§8、`guru-approve-task-plan/references/contract.md` 与 `adopted-mechanism-review.md` §2.2 同步对齐同一四层边界（其中配置 key/value 测试断言禁令明确限定为“非配置/安装器本身作为显式核心交付目标时严禁断言可变配置键值”）。

### 4.2 7 个目标 Skill 按 profile/出口分域自检与活跃契约恢复模块（`P1-1`、`P1-2`、`P2-1`、`P2-2`、`P2-3`、`EX-2`）

1. **`guru-author-task-plan`**：
   - `SKILL.md` `## Qualification Applicability` 删除 `requirements_scope_set for whole scope`，明确仅在 Delivery profiles 候选触发时调用 `author_candidate_set`（input 2.0，接收会话检查后传 `target.delivery_key`）；`task_scope_requirements` 遇到真实范围选择经 `clarify_scope` 交回原 `guru-clarify-requirements`。
   - `SKILL.md` `## Pre-Invoke Semantic Self-Check` 按目标出口分域：`scope_requirements_ready` 仅核验整体根 `prd.md`；`requirements_ready` 仅核验所选 Delivery `prd.md`、适用上下文与 `candidate`；`plan_ready` 核验 `design.md` §3 唯一矩阵、`implement.md` 唯一 Delivery Policy / Docs SSOT Plan 与官方 `task.py add-context` JSONL；`clarify_scope` / `blocked` 核验具体 `scope_question_refs` 或 `missing_refs`；所有已编写正文均遵守四层正负向边界且不持久化授权信息。
2. **`guru-review-change-request`**：
   - `SKILL.md` 首部补齐真实认证/权限过滤/脱敏/密码哈希与协议 `timeout/cancel`/LLM 有界重试保留边界。
   - `SKILL.md` `## Pre-Invoke Semantic Self-Check` 按三类 profile 分域：(a) `existing_issue_intake` / `issue_review_return` 核验 `issue-review-owner-2.0.schema.json` 闭合字段（十维 `dimensions`、`result_summary`、`source_refs`、`source_selection`、`ai_review_gate{status,summary}`，以及补充出口必填 `gap` 与 `supplement_requirements` 专属 `review_focus`，严禁附加 `findings`、`scope_conclusion` 或 `reviewer`）；(b) `standalone_issue_readiness` 经只读直接审核包装器核验当前 Issue 快照并返回 `issue_reviewed`；(c) 保留完整链 profiles（`current_issue`、`proposed_draft`、`standalone_request`）核验十维、`findings`（含 `[]`）、`scope_conclusion` 与 `ai_review_gate{status,reviewer,summary}`。
3. **`guru-clarify-requirements` 及 `references/issue-content.md`**：
   - `SKILL.md` 恢复“仅查询 Issue 状态的请求属信息查询而非本审核”以及多 Issue 来源拓扑边界（Coordination Issue 单独变化不自动改变本任务；外部修订 Direct Source 经既有范围变更路由判断；Related Work 仅在明确必需依赖/证据/完成用途内生效，信息性与范围外 Follow-up 不增加义务；仓库位置与链接方向从不决定来源或拓扑）。
   - `SKILL.md` 尾部自检区分：正向就绪/范围接受出口核验边界内可观察验收与四层正负向铁律；schema2 scope profiles 核验 `source_selection` / `revision_refs` / `scope_action`（或 `authority`）且不含 `target_disposition`；独立只读 `standalone_issue_requirements` / `standalone_wording_review` 走对应只读输出；`needs_context` / `refresh_context` / `retarget_context` / `blocked` 在目标事实充分时保留独立 `target_disposition` 且仅记录真实已发生的问答轮次。
   - `references/issue-content.md` 恢复：① §2 简短而完整的原正文可保留不为形式重写；② §3 同一规则保持一个完整定义、不靠摘要掩盖分散，区分缺陷/工程变更/用户故事写法；《设计方案》区分已确认方案（含必要切换/回滚边界，下游作规范性来源设计约束）与未定案候选/建议（保持候选角色不被升格为强制承诺，但两者写入 Issue 前均须按四层边界剔除无依据防御机制）；《验收切面与必要结果》恢复“仅当有效需求明确包含联合交付或指定目标环境证明，**或本 Issue 自身已承诺行为必须经该集成或该目标/共享环境才能证明**时，保留对应最小验证及未验证边界说明”，并恢复“不把多条义务塞进一条冒充精简”与“替换实现启发式不推翻规范性技术来源”；③ §4 基本行为须能从正文独立理解（不依赖会话补充）且完成原始目标所需的真实适配不因精简省略。
4. **`guru-approve-task-plan` 及 `references/contract.md`**：
   - `SKILL.md` 恢复跨仓 Direct Source 读取与 Coordination / Related Work / Follow-up 非来源/非拓扑/非 Closure 权威边界、Specialist 标准不要求无关整套文档且其通过不替代本规划审批、以及 Qualifier 候选在取得 `classified` 结果前不赋予严重度或修订动作。
   - `SKILL.md` 尾部自检区分 `approved`（8 维全过、`design.md` §3 与 Policy/Docs Plan 完整、符合四层正负向边界、紧邻 `final_plan` `baseline_current` 新鲜匹配）与 `revision_required` / `clarify_scope` / `blocked`（不改写规划文件，在原文件仍含缺陷或未决范围时携带具体 `revision_actions`、`scope_proposals` 或 `blocking_reasons` 返回）。
   - `references/contract.md` 修正第 37 行过时的 `Public input schema delivery-1.0` 表述，并在 `## Source-Design Matrix & Delivery 2.0 Input Boundary` 完整恢复 Delivery 2.0 输入中 `architecture_assessment` 的 6 类投影字段语义（`planning_purpose`、`freshness_identity`、`baseline_identity`、`constitution_identity`/`constitution_status`、`impact_kind`、`promotion_state`）及 `check` 与 `invoke` 独立报告 `stale_identity` 字段的职责边界。
5. **`guru-maintain-architecture-baseline` 及 `references/adopted-mechanism-review.md`**：
   - `SKILL.md` 明确首次独立评估中仅 `planning`（`--purpose planning --planning-purpose candidate_assessment|final_plan`）与 `branch_review`（`--purpose branch_review --base-ref <B> --head-ref <H>`）在大量读取前调用 `guru-review-branch/scripts/inspect-review-execution.sh`，而 `implementation_discovery` 直接核查其实际原生 prelude 与对象定位器。
   - `SKILL.md` 尾部自检按阶段与出口分域：独立评估阶段核验权威优先隔离、更简直接路径主动证伪与四层正负向边界；仅 `stage=planning` 要求 `freshness_identity` 精确匹配 `candidate` JSON 或 `design.md` 字节哈希（非规划阶段绑定对应调用方令牌）；仅实际写/晋升基线或领域权威正文时核验“通用原则置顶、历史与具名限定置底”；只读归档入口仅返回 `baseline_current` 或 `blocked` 且零写入。
   - `references/adopted-mechanism-review.md` 补齐四层正负向例外边界，并恢复被遗漏的文档充分性与跨阶段复用原则（充分文档可建立能力/职责/适用性而无需重复源码考古；仅在实际行为、性能、完整受影响消费者或冲突文档存在实质缺口时按需读实现；找到机制如何工作的解释不等于证明其必要性；约束未变时简洁复用仍适用的既有理由与工程事实，不因阶段或版本推进机械重跑全部命令或推理）。
6. **`guru-create-issue`**：
   - `SKILL.md` 恢复：(a) 等待对话确认可能超出 60s 新鲜度窗口，写前遇到包装器刷新提示时沿所选入口的 `direct_review_refresh` / `refresh_review` 处理；(b) 若前次尝试可能已发生远端写入，必须沿共享恢复路径（`action=recover_created_issue_result`，保留原 payload 与原 `reviewed_at`）恢复，缺失/歧义 Issue、歧义评论或原 payload 失配立即停止恢复；(c) 创建后紧接开工时在新鲜 Sync/Readiness 中复用仍适用的调查证据。
   - `SKILL.md` 尾部自检区分写前 `prepare` / 首次创建 `invoke`（最终正文符合四层边界、`reviewed_at` ≤60s 查重新鲜）与 `action=recover_created_issue_result`（原样保留首次尝试的 `reviewed_at` 与 payload，不重刷时间戳）及刷新/阻塞出口。
7. **`guru-execute-task-free-change`**：
   - `SKILL.md` 恢复调用方与 selector DTO 职责隔离声明（调用方编写请求摘要、有界目标路径、continuation 身份及自动/显式选择标记；selector DTO 仅贡献既有 `exit_id`，绝不携带工作树事实）。
   - `SKILL.md` 尾部自检区分：`completed` 核验合格 linked non-base worktree 上的有界编辑、四层正负向边界、可观察行为测试与诚实未验证边界；`reselect_mode` / `explicit_choice_required` 核验检测即停（`stop_after_detection=true`）与剩余写入未执行；`location_required` / `resume_active_task` / `scope_change` / `blocked` 核验写前零业务编辑。

### 4.3 共享工作流规范纠错：有界读取统一、活跃验证章节恢复、实时计数与写作保义（`P2-5`、`P3-1`、`EX-1`、`EX-2`）

- **`quality-guidelines.md` 与 `quality-guidelines-historical.md`**：
  1. 将 `quality-guidelines-historical.md` 第 84–97 行误迁的 3 节现行活跃验证合同（`## #250 targeted Intake validation`、`## Manual archive resume (#577)`、`## Draft Migration Validation (#636 / #794)`）以其 PR `#990` 前完整语义恢复至 `quality-guidelines.md`（紧接 `## Root-Cause Validation Scope` 之后、`## Historical Retired Validation Gates` 之前），并从 `quality-guidelines-historical.md` 删除该 3 节。
  2. 将 `quality-guidelines.md` 第 167–172 行的 `Section-bounded read rule` 及全部 8 处跨包消费者（`review-sufficiency.md`、`issue-content.md`、`planning-body.md`、`authoring.md`、`templates/delivery-design.md`、`guru-approve-task-plan/SKILL.md`、`guru-approve-task-plan/references/contract.md`、`guru-review-change/references/review-method.md`）统一修正为：**普通业务需求、规划与评审仅读取 `## Test And Validation Value` 小节（至 `## Validation Scope Ownership` 之前停止）**；仅当在 Guru 扩展仓内判断验证范围归属时才按需读取 `#validation-scope-ownership`。
  3. 将 `quality-guidelines.md`（第 828–829、1404–1405 行）与 `workflow-contract.md`（第 247–249 行）的实时包图计数同步至当前注册表与路由表真值：**`41` active Skills/packages、`227` external/package exits、`122` commands**，业务工作流路由表 **`33` invokes、`191` exits**（并据实更新 standalone-only / 指令型包说明：`guru-verify-extension-installation`、`guru-upgrade-installation`、`guru-maintain-legacy-task`、`guru-upgrade-tools`、`guru-orchestrate-issue-dag`、`guru-orchestrate-issue-sequence` 等不在 `references/routing.md` 强制业务图内调用的活跃包；保留 `32/142/102` 与 `22/98` 为 pinned-old 历史快照）。
  4. 在 `trellis/skills/guru-team/tests/test_434_workflow_prose.py` 的 `setUpClass` 中：当 `workflow.md` 包含 `<!-- guru-routing-reference: {"path":"references/routing.md"} -->` 且自身 invoke/exit 标记置于该受管路由参考文件时，从 `WORKFLOW` 及其声明的 `references/routing.md` 统计 `invoke_count` 与 `workflow_exit_count`，使静态检查读取真实路由标记权威位置，不弱化任何断言，也不越界修改与 `#986` 无关的其余 6 项 `README.md` / `#887` 测试方法。
- **`clear-technical-writing.md`**：
  - `GTW-008`（第 42 行）将 `脱敏摘录显式标明 [已替换 / REDACTED] 或 [已省略 / OMITTED]` 修正为开放举例表述：`脱敏摘录显式标明省略或替换（例如 [已替换 / REDACTED] 或 [已省略 / OMITTED]）`；
  - 第 5 节（第 58 行）补回 `已有 Git/GitHub 副作用确认与业务权限规则继续由原 owner 执行`，明确读取恢复“不新增审批”绝不豁免真实副作用确认。

### 4.4 Preset 安装器静态受管清单职责拆分模块（`P2-4`）

- **模块边界**：
  - 新增同目录纯标准库声明模块 `trellis/presets/guru-team/scripts/python/preset_managed_inventory.py`（约 260 行），单一职责承载预设受管文件映射、共享 Schema 白名单、历史废弃脚本哈希基线与受管文档区块模板：`LEGACY_OVERLAY_ENTRY_PATHS`、`LEGACY_OVERLAY_PREFIXES`、`GURU_OVERLAY_REMOVAL_SIDECAR`、`SKILL_INTEGRATION_TEST_PATHS`、`CURRENT_SKILL_SHARED_SCHEMAS`、`CODEX_DISPATCH_HEADER`、`MANAGED_CONFIG`、`MANAGED_SPEC_PATHS`、`MANAGED_SOURCE_PATHS`、`LEGACY_MANAGED_ASSET_HASHES`、`LEGACY_MANAGED_ASSET_REMOVAL_SIDECAR`、`ENGLISH_LANGUAGE_RULES`、`CHINESE_LANGUAGE_RULE`、`RUNTIME_GITIGNORE_MARKER`、`RUNTIME_GITIGNORE_RULE`、`AGENTS_AI_FIRST_START_MARKER`、`AGENTS_AI_FIRST_END_MARKER`、`AGENTS_AI_FIRST_BLOCK`。
  - 在 `trellis/presets/guru-team/scripts/python/apply_guru_team_trellis_preset.py` 中：
    1. **原位保留 `MANAGED_ASSET_PATHS = [Path("..."), ...]` 顶层字面量列表赋值**，100% 满足 `validate_upstream_ownership.py` 的 `ast.parse` 字面量提取契约；
    2. 通过基于 `SCRIPT_MODULE_DIR / "preset_managed_inventory.py"` 的 `importlib.util.spec_from_file_location` 同源加载辅助函数加载上述常量并在模块顶层原名绑定重导出——既保证 `import apply_guru_team_trellis_preset as preset` 的全部属性访问与 `mock.patch.dict(preset.LEGACY_MANAGED_ASSET_HASHES, ...)` 引用同一可变字典实例，又确保 `guru-upgrade-installation` / `guru-upgrade-tools` 在同一进程跨多个 `source` checkout 动态加载 `installer(source)` 时始终绑定各自 checkout 同目录的 `preset_managed_inventory.py`，绝不发生 `sys.modules` 跨源串读；
    3. 拆分后 `apply_guru_team_trellis_preset.py` 降至约 **2,790 行**（`< 3,000` 行），`preset_managed_inventory.py` 约 **260 行**，无机械压行、无删必要注释、无空壳 wrapper。

### 4.5 RDT 与 Architecture 当前知识单元校准模块（`P2-5`、`P3-2`、`EX-4`）

- **RDT 当前单元**（保留 `docs/requirements-design-test-contributions/986-design-iron-laws/` 第 0 代历史记录原样不改，新增第 1 代贡献 `docs/requirements-design-test-contributions/986-design-iron-laws-gen1/` 并通过原 RDT owner 窄更新 `docs/{requirements,design,test}/current/{issue-content,behavior-validation-method,qualifier-applicability}.md`）：
  - 在 `docs/test/current/behavior-validation-method.md` 保留第 0 代截止说明的同时，如实更正 `test_review_sufficiency_distribution.py` 实际覆盖为 `claude`/`codex`/`cursor` 三平台投影加项目共享 `.trellis/spec/workflow/` 四份受管规范字节、`extension.json` `managed_asset_hashes`、reapply、零 sidecar 与本地编辑 `.new` 冲突保护（22 声明平台覆盖位于 `test_issue_content_distribution.py` 与 `test_planning_body_distribution.py`），并如实记录 `test_434_workflow_prose.py` 整套 18 项的真实通过/失败计数与逐项归因；
  - 在 `docs/design/current/issue-content.md` 修正尾部章节标题为 `Pre-Invoke Semantic Self-Check` 并补充按 profile/出口分域设计；
  - 在 `docs/{design,test}/current/qualifier-applicability.md` 补充 `author_candidate_set` 边界、`preset_managed_inventory.py` 拆分及区分“被改文件静态总行数 vs 分阶段实际必读行数/字节数 vs 新增必读文件”的双口径真实度量表。
- **Architecture 当前单元**（保留 `docs/architecture/contributions/986-design-iron-laws.md` 第 0 代快照原样不改，新增 `docs/architecture/contributions/986-design-iron-laws-gen1.md` 并在提交前经 `delivery_promotion(stage=final_integration)` 窄更新 `docs/architecture/{01-current/system.md,03-domains/ownership.md,04-integrations/distribution.md,06-governance/change-contract.md}`）：
  - 修正跨栈正负向四层边界、`author_candidate_set`、`implementation_discovery` prelude、`preset_managed_inventory.py` 清单拆分、有界读取终点、实时 `41` active Skills 及分发测试平台覆盖范围；同时将通用职责原则置于各单元对应当前主题规则段前部、将 `#986` 第 0/1 代批次整合说明置底，践行自身置顶纪律。

## 5. 接口与数据

- **Public Skill I/O、闭合 Schema 与路由接口零变更**：全部 41 个 active Skill 的 `interface.json`、`commands.json`、`schemas/*.json`、`external_exits`、CLI 参数及 `trellis/workflows/guru-team/{workflow.md,references/routing.md}` 路由边保持 100% 不变。
- **Preset Python 内部模块接口**：
  - 新增 `trellis/presets/guru-team/scripts/python/preset_managed_inventory.py`（仅依赖标准库 `pathlib.Path`）；
  - `apply_guru_team_trellis_preset.py` 对外命令行参数、JSON 输出结构、顶层 `MANAGED_ASSET_PATHS` AST 字面量及全部既有模块顶层常量名保持 100% 向后兼容。

## 6. 执行顺序、正常分支与结构化错误返回

单一原子边界内的最短直接线性执行路径（无新增运行时状态机、锁、回执表或兜底缓存）：

1. **拆分预设安装器静态清单（`P2-4`）**：编写 `preset_managed_inventory.py`，更新 `apply_guru_team_trellis_preset.py` 同目录加载与重导出，核验两文件均 `< 3000` 行且 `validate_upstream_ownership.py` 与安装器单测通过。
2. **修复共享工作流规范与受控静态测试（`P1-3`、`P2-5`、`P3-1`、`EX-1`、`EX-2`）**：更新 `clean-design-and-anti-defensive-policy.md`、`quality-guidelines.md`、`quality-guidelines-historical.md`、`workflow-contract.md`、`review-sufficiency.md`、`clear-technical-writing.md` 与 `test_434_workflow_prose.py`。
3. **修复 7 个目标 Skill 包及跨包引用（`P1-1`、`P1-2`、`P1-3`、`P2-1`、`P2-2`、`P2-3`、`P3-1`、`EX-2`、`EX-3`）**：更新 7 个 `SKILL.md`、`issue-content.md`、`authoring.md`、`planning-body.md`、`templates/delivery-design.md`、`guru-approve-task-plan/references/contract.md`、`adopted-mechanism-review.md` 与 `guru-review-change/references/review-method.md`。
4. **受管工具同步**：在隔离临时目录构建锁定 `castbox/Trellis@d58304c6617ef5e5fbf4fc1509decaf2c5ca3cb9`（绝不触碰外部 `/Users/wumengye/Documents/GoProjects/Trellis`），通过 `guru-upgrade-tools`（`install` + `local_candidate`）同步本第 1 代工作树的 `.trellis/` dogfood 与 `antigravity`/`claude`/`codex`/`cursor` 四平台投影，完成后清理临时构建目录。
5. **全套定向验证与 13 项真实语义场景核验**：运行包/运行时/安装器/分发/归属/漂移/sidecar/语法/`git diff --check` 及 `SC01`–`SC13` 场景验证。
6. **提交前知识整合与提交后独立复审**：经 `guru-maintain-requirements-design-test-ssot` 与 `guru-maintain-architecture-baseline:delivery_promotion(stage=final_integration)` 写入并读回 RDT 与 Architecture 当前单元，执行 `TaskCommit`，再交由未参与实现的独立子 Agent 审核完整 `B..H` diff、受影响未修改消费者与 13 个场景。

**正常错误分支**：若任何包校验、闭合 Schema 校验、跨投影相对链接、`validate_upstream_ownership.py` AST 提取或 `check-dogfood-overlay-drift.sh` 返回非零错误，直接在 canonical 源头定位修复并重新通过 `guru-upgrade-tools` 同步验证，绝不手改受管副本或弱化测试断言。

## 7. 真实兼容、事务衔接与切片集成

- **单一直接路径完成（`target_native`）**：本批无新增持久化数据模型或公共 API 版本切换，无需双读解析器、迁移脚本或兼容开关。
- **跨包锚点与动态加载兼容**：保留全部既有 Markdown 标题锚点（`#qualification-applicability`、`#adopted-mechanism-review`、`#test-and-validation-value`、`#validation-scope-ownership`、`#2-从来源到正文`）；`apply_guru_team_trellis_preset.py` 对 `preset_managed_inventory.py` 采用同目录按路径加载，兼容 `guru-upgrade-installation` 与 `guru-upgrade-tools` 的跨源动态导入测试；保留第 0 代已交付 D1 记录、RDT 第 0 代贡献目录与 Architecture 第 0 代贡献文件不覆盖。

## 8. 验证设计

精读 `.trellis/spec/workflow/quality-guidelines.md#test-and-validation-value`（至 `## Validation Scope Ownership` 前）并结合本仓 `#validation-scope-ownership`，以可观察行为与真实调用路径验证全部修复（严禁对无关可变配置键值做硬编码断言，亦不用固定文案匹配冒充语义正确性）：

| 验证 ID | 对应要求 / 场景 / AC | 测试层级 | 入口与输入 | 预期可观察结果与独立断言 | 证据限制说明 |
| --- | --- | --- | --- | --- | --- |
| `V-D2-01` | `D2-R01`, `D2-R03` / `SC01`–`SC08`, `SC11` / `D2-AC01`, `D2-AC02` | 包契约与公开 wrapper 行为验证 | 运行 7 个目标 Skill 包 `tests/`（含 `guru-author-task-plan` 9 profiles/5 exits、`guru-approve-task-plan` `approved`/`revision_required`、`guru-review-change-request` `existing_issue_intake`/`issue_review_return`/`standalone_issue_readiness`/full-chain、`guru-clarify-requirements`、`guru-create-issue`、`guru-maintain-architecture-baseline`、`guru-execute-task-free-change`）及 3 个 `guru-qualify-*` 关联契约检查 | 全部包级运行时与契约测试通过；`existing_issue_intake` 闭合 Schema、`task_scope_requirements`/`requirements_ready`/`plan_ready` 阶段边界、`revision_required` 退回、`clarify_scope` 路由与 `implementation_discovery` 执行入口均客观吻合 | 确定性测试证明公开 wrapper/Schema/路由契约一致；Agent 指令语义无冲突由 `V-D2-04` 独立语义复审共同证明 |
| `V-D2-02` | `D2-R04` / `SC14` / `D2-AC01`, `D2-AC03` | 安装器拆分、行数阈值与受管分发测试 | 检查 `wc -l`（`apply_guru_team_trellis_preset.py` 与 `preset_managed_inventory.py` 均 `<= 3000`）；执行 `guru-upgrade-tools`、`check-upstream-ownership.sh`、`check-dogfood-overlay-drift.sh`、`test_apply_guru_team_trellis_preset.py`、`test_preset_transaction_installer.py`、`test_tools_only_installer.py`、`retired_script_reapply_tests.py`、`guru-upgrade-installation/tests/`、`test_clear_technical_writing.py`、`test_review_sufficiency_distribution.py`、`test_issue_content_distribution.py`、`test_planning_body_distribution.py`、`test_bytecode_hygiene.py`、Python 内存语法检查、`bash -n` 及 `git diff --check` | 全部退出码 `0`；canonical、`.trellis/` dogfood 与 4 个默认平台投影字节 100% 一致，零 `.new`/`.bak` sidecar，`MANAGED_ASSET_PATHS` AST 提取与跨源动态导入零回归 | 覆盖本仓普通任务定向分发与工具同步；完整多平台外部 Throwaway 升级/Release 矩阵保持未执行边界 |
| `V-D2-03` | `D2-R03`, `D2-R04` / `SC14` / `D2-AC03` | `test_434_workflow_prose.py` 整套复跑与逐项归因 | 整套运行 `trellis/skills/guru-team/tests/test_434_workflow_prose.py`（全部 18 个测试方法），不挑跑、不跳过 | `#986` 直接相关的 `quality-guidelines` 3 项（含 `test_quality_guide_selects_current_graph_and_pins_old_counts`）与 `workflow-contract` 2 项全部通过（12/18 通过）；其余 6 项无关历史失败给出精确源码行号与提交归因 | 诚实区分 `#986` 修复通过项与无关存量历史漂移 |
| `V-D2-04` | `D2-R01`–`D2-R04` / `SC01`–`SC13` / `D2-AC02`, `D2-AC04` | 未参与实现的独立 AI 语义复审与正式 `Branch Review` | 提交后启动全新独立子 Agent（零实现历史），按权威优先顺序审查完整 `B..H` diff、受影响未修改消费者及 `SC01`–`SC13` 全部 13 个真实语义场景，并执行 `guru-review-branch:delivery_branch_review` | 独立审核确认首尾等价、四层例外边界准确（无依据九类机制剔除、核心业务交付物保留、候选设计不误升承诺、必需最小集成/环境验证保留）、无语义丢失且零 P0–P3 Finding，正式返回 `passed` | 提供真实独立 AI 语义审核证据 |

## 9. Canonical 引用、本轮差额与实际未决项

- **Architecture 权威与第 1 代任务隔离贡献**：
  - 命中单元：`docs/architecture/01-current/system.md`、`docs/architecture/03-domains/ownership.md`、`docs/architecture/04-integrations/distribution.md`、`docs/architecture/06-governance/change-contract.md`。
  - 任务隔离贡献文件：`docs/architecture/contributions/986-design-iron-laws-gen1.md`（`Identity: architecture-contribution-986-design-iron-laws-gen1`，归属 `lifecycle_generation = 1` 与 Delivery `3db9a302-730f-43e3-b363-56817cd67b8b`，`status = "proposed"`，`adr.required = false`，不修改共享根 `docs/architecture/README.md` 且保留第 0 代 `986-design-iron-laws.md` 历史快照）。在实现与定向工程验证完成后于提交前经 `delivery_promotion(stage=final_integration)` 整合并读回（`integrated_pending_review`），随 `TaskCommit` 进入固定 `B..H` 一次独立 `Branch Review` 判定 `reviewed_promoted`。
- **RDT 权威与本轮差额**：
  - 命中单元：`docs/{requirements,design,test}/current/{issue-content,behavior-validation-method,qualifier-applicability}.md`（新增第 1 代隔离贡献目录 `docs/requirements-design-test-contributions/986-design-iron-laws-gen1/`，保留第 0 代贡献目录原样），于提交前经 `guru-maintain-requirements-design-test-ssot` 整合读回。
- **实际未决项**：无必要未决项。
