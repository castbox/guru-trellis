# 行为测试与因果验证方法的职责设计

Identity：RDT-DES-BEHAVIOR-VALIDATION；别名：D735/CON735。原语义 owner：guru-maintain-requirements-design-test-ssot。来源：Issue #735；状态 current。变更起点 main@b78edbbdc32e77392bc3775366473971050ccb4b；精确当前定义由包含本文件的 Git revision 绑定。晋升依据：原 candidate_checked 后，原 RDT owner 完成 final integration 写入与读回；不预填最终质量或交付结论。

## D735-01 / CON735-METHOD

承接R735-01/03。quality-guidelines Test And Validation Value 单写通用验证方法，Author planning-body 和 design/implement 原验证章节加载并应用；Phase2 派工、Check/Branch 原职责引用同一正文，避免复制第二套标准。确定性 runner 只运输事实和采集输入/工具/输出，AI 判断行为与证据边界。

## D735-02 / CON735-ADMISSION

承接R735-02。guru-qualify-root-cause 在原修复候选条款区分证据充分性与实验形式，并保留普通功能、诊断、缓解、修复、保护的原分类。没有新状态/字段；原阶段 owner 依据实际结果判断完成。共用 causal-completion-semantics 的证据维度不复制到本单元。

## D735-03 / CON735-ADOPTION

承接R735-03。沿现有 package/spec/preset 和 tools maintenance 分发完整 canonical/dogfood/installed 与实际声明平台。工具维护保留 Task/session；不手工覆盖受管副本。真实语义观察与结构、分发和正式交付证据分别报告。单一方法增量的维护成本为原正文/引用和定向评估，不引入固定重跑、时间限额、理由文件或兼容双读。来源行为、证据需要或原owner变更时重新判断影响。

## 关系

需求：docs/requirements/current/behavior-validation-method.md R735-01..03；测试：docs/test/current/behavior-validation-method.md T735-01..07。Architecture 当前 no impact 使用原独立结果，不制造贡献/ADR。quality/root/Author canonical 精确合同保持唯一来源。

## #868 本次整合与关系

原RDT owner在批准规划、实际实现及真实工程结果后，于固定前驱Git `b85ea7bdf80db97ba8aceb1298dd61ed5f1ebeec` 的Task隔离checkout完成final_integration和读回。状态为`integrated_pending_review`，尚待TaskCommit及独立committed Review；不产生质量或Completion通过。来源和替代范围见[#868追踪](../../requirements-design-test-contributions/868-issue-acceptance-boundary/traceability.md)。既有来源、完整条件及旧观察截止保持。

## D868-03 / CON868-VALIDATION：共用验证及实际观察

承接R868-04。quality-guidelines Test And Validation Value单写跨阶段边界、停止外推、去重、复用与每轮必要性；review-sufficiency在原覆盖职责中实际加载，不复制规则。现有native eval确定性公开方法投影补齐Skill必读正文及传递依赖，隔离预期和私有runtime；不扩flow状态机/命令/生产schema，不替代AI判断。维护事实case及transport测试；关键创建/修订由匹配原Skill真实会话另行观察。对应T868-02/03/04。

对应[R868-04](../../requirements/current/behavior-validation-method.md)、[T868-03及关联观察](../../test/current/behavior-validation-method.md)；Issue原入口D868-01/02见[Issue内容设计](issue-content.md)。

## D880-02 / CON880-ENVIRONMENT：跨阶段边界落点

承接 R880-02/03。`quality-guidelines.md#test-and-validation-value` 在原责任边界段区分服务版本部署、共享 test 部署、目标环境执行和业务发布配置，不复制 Issue 专属场景集合定义。`issue-content.md` 继续拥有 Issue 结果、证据、责任层和场景集合；review-sufficiency 只按原职责加载跨阶段方法，不新增环境 Gate、证明表或部署 owner。

## D747-D1-01 / CON747-JOURNEY

承接 R747-D1-01。Clarify 的 `references/contract.md` 在 Discover the actual choices 承接连续动作与可见结果。Author 的 `references/planning-body.md` 第 3 节承接阶段语义和资源交接。PRD 定义适用阶段与可见行为。Design 定义实际 writer、reader、交接前后保持的条件、动作顺序与失败归属。设计以候选的真实交接步骤为核对对象。原 Architecture 和 Approval 在既有职责内检查交接条件，按原修订路线处理缺口。

沿原 Markdown 和受管分发入口送达。去敏示例说明怎样从中性事实推导，期待结果由观察方单独持有。变更在原正文落地，保留简单任务按需裁剪。独立审核的读取方法见 [D747-D1-02](review-sufficiency.md)。测试见 [T747-D1-01](../../test/current/behavior-validation-method.md)。

## D747-D2-01 / CON747-JOURNEY-VALIDATION

承接 R747-D2-01。共用 quality-guidelines 的 Test And Validation Value 中，Behavior, evidence and experiment selection 是验证顺序的唯一方法正文。Author 实施模板引用此节。原 Phase 2 派工读取同一方法，实施负责人在已有 implement 正文安排可执行的验证顺序。计划写清当前承诺、可运行入口、依赖和要观察的结果。定向下层检查、依赖未就绪、单一入口足以观察和必要验收回归等条件沿共用方法判断。

## D747-D2-02 / CON747-EVIDENCE-BOUNDARY

承接 R747-D2-02。共用方法要求原审核者观察实际进入的路径和产生的结果，并把结论限制在实际触达范围。比较替身差异时，只追踪当前验收依赖的语义。样本覆盖按已接受范围和目标构建的实际能力判断。共用审核规范的独立推导、读取顺序和证据复用仍按原职责执行。Architecture 的职责连接见对应域。去敏示例扩展手势、异步、媒体样本和简单 API 裁剪，真实观察使用分开的中性材料。分发沿既有 managed-spec 和 Author package。

对应 [R747-D2-01 和 R747-D2-02](../../requirements/current/behavior-validation-method.md) 及 [T747-D2-01 至 T747-D2-03](../../test/current/behavior-validation-method.md)。

## D826-01 / CON826-METHOD

承接R826-01/02。唯一生产正文仍为quality-guidelines Test And Validation Value下项目验证与维护、真实Agent对照方法；Author/实施/Review按原职责消费，同源引用不复制标准。项目本地说明服从已有约定，真实执行和维护证明可用。实验host持标准和映射，执行者只读自然任务与对应方法，匿名评价先于揭示映射；工具只运输事实，原owner判断。复用原生入口/采集及受管分发，不新增Skill、runtime、DTO、总控或评分器。规则变化只重验实际受影响范围。关系：R826-01/02，T826-01..04。

本单元的826增量由原RDT owner在本Task实施与真实Sol medium案例验证后完成整合及回读；正式提交后独立Review与Delivery/Completion仍待各原owner，不从本文推定最终通过。

## D945-01 / CON945-SAMPLE-BATCH：原验证方法内承接样本与批次

承接 R945-01/02。样本触达和批次规则由 `trellis/presets/guru-team/spec/workflow/quality-guidelines.md#acceptance-samples-and-scenario-batches` 统一定义。规划或执行适用的验收时，即使复用已有验证入口，也应用样本核对、局部停止与恢复、有效 Mock 采用、独立工作和同条件批次规则。Author 的 `references/planning-body.md` 第 3 节指向该小节。建立或维护验证入口继续遵循原项目验证方法。原 Phase 2 已读取同一方法，沿现有 Implement 与 Review 职责执行；没有新 Skill、阶段、公共 API、schema 或运行状态。

采用现有方法而不建 registry／审批表，是因为决定需结合实际业务输入、候选与证据层级，由原语义 owner 判断；suite／collector 只执行和采集事实。普通任务的缺失条件仅停止其相关验收，未变化的有效证据继续可用，独立范围实际执行。必要条件差异由项目已有参数和入口表达，不用新增统一批次配置。过滤后核对实际命中，零命中修正选择，保持完整交互与失败范围。

分发沿原 managed-spec、Author package 和 tools-only maintenance，保持 Task/session，使用匹配 provider 及原冲突／sidecar 机制；不手改受管副本。维护成本是单一方法正文、原引用与命中验证，没有第二生命周期或长期账本。实际行为／入口、必要设备条件、业务样本语义或证据边界变化时，原 owner 重判受影响范围，更新必要方法并定向补证。原 Architecture 的 Planning no-impact 结论不证明实施或正式 Review；本项不改变其 authority、owner 或持久化职责，不制造空贡献／ADR。

本定义已由原 RDT owner 完成 final_integration，状态 integrated_pending_review。保留 D735、D747、D826 的全部既有定义与观察；实际观察由本 Task 原 validation 负责，本文不预填通过。对应需求 R945-01/02，测试 T945-01..03。

本单元的 #945 增量由原 RDT owner 在批准规划、实际实现、Agent 观察及定向分发工程验证后，于 main@400d3d00fe147195aa8b83a798046000d66bf07e 的 Task 隔离 checkout 完成 final_integration；来源及替代范围见 [#945 关系](../../requirements-design-test-contributions/945-business-sample-batches/traceability.md)。整合状态为 integrated_pending_review，待 TaskCommit 与独立 committed Review，不产生质量或 Completion 通过。

## D976-01 / CON976-FAILURE-ATTRIBUTION：验收失败归口与因果纪律落点

承接 [R976-01](../../requirements/current/behavior-validation-method.md#r976-01--beh976-failure-attribution验收失败三类职责归口与因果驱动验证)（第 0 代起点 `origin/main@cec9945db1194a4453a6c8d672c972aced066658`，第 1 代续作起点 `origin/main@b87c24257461109d611225a2159049a0890bf759`），由原 RDT owner 完成 `final_integration` 并回读（状态 `integrated_pending_review`，待提交后独立 `guru-review-branch` 审核）。

三类验收失败职责归口、无新信息不重复空跑/先日志归因/不草率向产品代码注入诊断改动，以及无法归类时按潜在产品缺陷退回原 owner 做有界诊断并说明预期工作量、对测试基础设施机制本身的真实修复保留适用正确性与根因判断（不按文件路径豁免）等条款直接单写于 `trellis/presets/guru-team/spec/workflow/quality-guidelines.md#failure-attribution-and-infrastructure-limits`，复用既有 `Test And Validation Value` 与 `#945` 样本前检/批次规则，不另建文件、重跑预算、轮询阶梯、并发锁或具体技术栈预检兜底；同步对齐该文件直接涉及的 2 处四默认平台 dogfood 措辞。受管 dogfood 副本与 4 默认平台投影通过 `guru-upgrade-tools`（`install` + `local_candidate`）同步；独立 Architecture `candidate_assessment` 与 `final_plan` 均判定 `no_architecture_impact`，不改 Architecture Baseline。对应 [T976](../../test/current/behavior-validation-method.md#t976验收失败归口与分发验证)、[#976 关系（第 0 代）](../../requirements-design-test-contributions/976-acceptance-evidence-subagent/traceability.md) 与 [#976 关系（第 1 代）](../../requirements-design-test-contributions/976-acceptance-evidence-subagent-gen1/traceability.md)。

## D986-02 / CON986-CLEAN-POLICY-AND-WRITING：受管正负向规范分发、安装器清单拆分、历史夹具剥离与写作规范单语收敛

承接 [R986-02](../../requirements/current/behavior-validation-method.md)（第 0 代前驱 `main@b87c24257461109d611225a2159049a0890bf759`；第 1 代后继纠错前驱 `main@4dcaa4503e0f5c84ff35509ba4c00185c56a34ed`），由原 RDT owner 于 `final_integration` 整合并回读（状态 `integrated_pending_review`）。

- 新增 `trellis/presets/guru-team/spec/workflow/clean-design-and-anti-defensive-policy.md`（#986 当时单写四层适用边界、六项正向要求与 9 类负向信号）与 `quality-guidelines-historical.md`（82 行，仅保留已退役 `#454/#389` 历史夹具）；将纯声明式受管资产清单提取至 `trellis/presets/guru-team/scripts/python/preset_managed_inventory.py`（295 行），使 `apply_guru_team_trellis_preset.py` 由 3,032 行收敛至 2,777 行（满足 `<= 3000` 行上限，保留 `MANAGED_SPEC_PATHS[0] = clear-technical-writing.md` 与主文件 `MANAGED_ASSET_PATHS` AST 字面量）；`review-sufficiency.md` 在共同加载点引用该规范与有界 `Test And Validation Value` 小节。
- `quality-guidelines.md`（1,787 行）与全部跨包引用统一声明 `## Test And Validation Value` 有界读取在 `## Validation Scope Ownership` **前停止**，恢复 `#250`/`#577`/`#636 & #794` 三节现行验证规则，将 `quality-guidelines.md` 与 `workflow-contract.md` 对齐为实时注册表 `41 active Skills / 227 exits / 122 commands`（工作流路由 `33 invokes / 191 exits`），保留单处三文件内存 `compile(` 代码块与 Codex 执行根术语；`clear-technical-writing.md`（212 → 67 行）收敛为紧凑中文主正文 + ASD-STE100 Issue 9 来源表 + `GTW-001`–`GTW-012` 规则表（含 `GTW-008` `例如` 开放式脱敏示例与第 5 节副作用/权限原 owner 规则）。架构关联见 `docs/architecture/contributions/986-design-iron-laws.md` 与 `docs/architecture/contributions/986-design-iron-laws-gen1.md`，测试见 [T986-02](../../test/current/behavior-validation-method.md)。

## D1077 / CON1077 先定位，再读适用方法

沿用 D986-02 的唯一受管规范，显式列出四层适用边界并增加第十类职责耦合限制。九个 Skill 入口均在首部给出生成动作、约束边界和可验证信号。六个核心入口负责澄清、建单、编写计划、审批计划、架构维护和分支审核。三个关联入口负责就绪审核（`guru-review-change-request`）、Task-free 执行（`guru-execute-task-free-change`）和独立变更审查（`guru-review-change`）。独立变更审查须先完整读取跨栈规范与审查充分性规范。澄清、编写计划、架构和分支审核从入口直接定位按职责拆出的独立文件。判断前读取通用前置及当前场景，执行前补齐相应调用、确认、时效、恢复和出口规则。架构输入与结果保持五项结构，第四项按适用版本接受完整新对或旧对。见[架构决定](../../architecture/adr/independent-evolution.md)。

[R1077](../../requirements/current/behavior-validation-method.md) → D1077 → [T1077](../../test/current/behavior-validation-method.md)。原 RDT owner 在 `final_integration` 整合，状态为 `integrated_pending_review`。见 [#1077 追踪](../../requirements-design-test-contributions/1077-design-guardrails/traceability.md)。

## D1004-01 / CON1004-DETECTION

[工作流](../../../trellis/workflows/guru-team/workflow.md) 2.1 将下列来源和用途带入所选 Delivery 的 `implement.jsonl`、`check.jsonl` 及对应派发。2.2 由实现协调者据此自答。正式审核入口和合同直接要求先完整读取[清洁设计规范](../../../trellis/presets/guru-team/spec/workflow/clean-design-and-anti-defensive-policy.md)。

- 实现者、检查者和正式审核的测试视角逐项应用 [Test And Validation Value 第 5 条](../../../trellis/presets/guru-team/spec/workflow/quality-guidelines.md#test-and-validation-value)。
- 业务视角与实现、自检共用 [Validation and consumption](../../../trellis/skills/guru-team/packages/guru-review-change/references/review-method.md#validation-and-consumption)。
- 实现、自检和三个审核视角按[采用机制审核第 2 节](../../../trellis/skills/guru-team/packages/guru-maintain-architecture-baseline/references/adopted-mechanism-review.md)与清洁设计规范处理新增机制。

承接 [R1004-01](../../requirements/current/behavior-validation-method.md)，验证见 [T1004-01](../../test/current/behavior-validation-method.md)。已有安装由 `guru-upgrade-tools` 成套同步，保留原有本地修改和冲突处理。
