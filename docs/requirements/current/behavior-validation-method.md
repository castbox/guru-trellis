# 行为测试与因果验证方法能力

Identity：RDT-REQ-BEHAVIOR-VALIDATION；别名：R735/BEH735。原语义 owner：guru-maintain-requirements-design-test-ssot。来源：https://github.com/castbox/guru-trellis/issues/735 行为要求1–4和验收1–7。状态：current。变更起点 main@b78edbbdc32e77392bc3775366473971050ccb4b；精确当前定义由包含本文件的 Git revision 绑定。晋升依据：原 candidate Check 的 candidate_checked 与原 RDT owner final integration 实际整合和读回；最终 Check、Review 和交付仍由原 owner 判断。

## R735-01 / BEH735-CONTRACT

Author、实现者和审核者从当前需求、设计或已确认缺陷取得正确预期，在原验证章节连接条件、动作、结果与独立断言。唯一通用方法正文为 [Test And Validation Value](../../../trellis/presets/guru-team/spec/workflow/quality-guidelines.md#test-and-validation-value)，本单元不另立测试标准。方法适用于合同要求的API、Biz、工具、运行与资源行为，依据实际风险、证据缺口、环境和成本选择足够观察层级与执行顺序。红绿过程不是交付条件。

## R735-02 / BEH735-CAUSAL

原根因资格在进入实现前判断当前因果依据、候选机制和验证计划，完成 owner 再判断修后证据。反事实依据可来自适用既有观察、因果分析或有界对照。已有日志本身不证明新回归有效；实际触达仍有疑问时先查入口、分支和观察，仍影响有效性才补旧实现对照或等效检出验证。保留必要因果依据，不禁止合法对照。

## R735-03 / BEH735-STOP

追加当前已选验证集以外的诊断或反事实实验，须回答现有证据不能回答且影响修复选择或验收的具体问题，说明要观察什么及其决策作用；必要验收和受影响回归保持原合同。有效既有证据可采用，充分后结束该项，不因阶段/执行者更换重做。长期回归与临时诊断目的分开，重复覆盖须有独立检出价值。设施反复失败时重评复现方式；未触达产品路径的编译、依赖、fixture/装配失败或预期异常未出现不能冒充目标产品缺陷RED，正常预期错误测试可有效通过。未解决验收保持缺口，不弱化业务断言。

## 归属与关系

不新增 Skill、阶段、公共I/O、证据账本或审批。原 Author、root qualification、实施协调、Check、Branch Review 保持自己的判断与出口；脚本仅执行和校验事实。设计 D735/CON735 位于 docs/design/current/behavior-validation-method.md；测试 T735/SC735 位于 docs/test/current/behavior-validation-method.md。现有工程事实适用性和审核充分性沿各自唯一源；本项不改生产完成语义或 #734预算范围。

## #868 本次整合与关系

原RDT owner在批准规划、实际实现及真实工程结果后，于固定前驱Git `b85ea7bdf80db97ba8aceb1298dd61ed5f1ebeec` 的Task隔离checkout完成final_integration和读回。状态为`integrated_pending_review`，尚待TaskCommit及独立committed Review；不产生质量或Completion通过。来源和替代范围见[#868追踪](../../requirements-design-test-contributions/868-issue-acceptance-boundary/traceability.md)。既有来源、完整条件及旧观察截止保持。

## R868-04 / BEH868-EVIDENCE：共用最小充分证据

各原owner在accepted responsibility内选择最外沿有效观察，不沿调用链追到消费方接入、E2E、生产采用或联合验收。仅在有效需求包含联合交付，或自身承诺须经集成证明时保留最小相应验证，指出承诺与现有证据缺口。外沿充分证据已覆盖时不逐层复制单元/集成/E2E/联合验收；内部明确条件缺口只补定向证据。替身只隔离边界外依赖，不制造被测组件结果。对象/版本、条件、路径和结论仍适用的证据复用，阶段、reviewer或信心变化不要求重跑。原owner独立判断当前充分性。唯一跨阶段方法为quality-guidelines Test And Validation Value，共同review-sufficiency薄引用，不新建表/账本/阶段。对应D868-03、T868-02/03。

对应[设计D868-03](../../design/current/behavior-validation-method.md)、[测试T868-03及关联T868-02/04](../../test/current/behavior-validation-method.md)；Issue-specific R868-01..03由[Issue内容单元](issue-content.md)拥有。

## R880-02/03 / BEH880-ENVIRONMENT：环境、部署与业务发布边界

服务版本部署、共享 test 环境部署、目标环境执行和业务发布配置操作是不同责任。普通工作不默认逐变更部署共享 test 环境；只有有效需求明确承诺，或只有该环境才能建立所需合同时，才要求目标或共享环境证据，并保留准确环境与未验证边界。业务操作名称包含 publish、config 或 sync 不自动产生服务部署义务。反之，最小验证不能删除明确目标环境承诺，部署成功也不能替代部署未实际覆盖的组件合同。

## R747-D1-01 / BEH747-JOURNEY

在涉及正常连续操作的需求中，Clarify 从当前来源、真实入口和实际调用方推导起点、阶段、允许动作及等待期间的正常再次操作。按任务实际分支，写清成功、失败、放弃和恢复后的可见结果。无交互任务使用真实调用方。既有行为只提供调查事实。原需求入口处理未决产品选择，新增场景沿原资格规则进入接受范围。

Author 在所属 PRD 和设计正文区分实际存在的局部确认、后台任务完成、可靠保留与最终提交。对受影响的状态或资源交接，写清须跨阶段保持的业务条件、动作顺序、实际 writer 和 reader，以及失败后的归属。原 Architecture 与 Approval 在各自职责内判断条件能否成立。技术缺口交回技术 owner。这一方法不要求额外状态、通用锁或异常 crash 协议。

来源为 #747 JQ-R1、R2 和本批适用的 R6。由 [设计 D747-D1-01](../../design/current/behavior-validation-method.md) 和 [测试 T747-D1-01](../../test/current/behavior-validation-method.md) 承接。

## R747-D2-01 / BEH747-JOURNEY-VALIDATION

当连续操作属于本次交付承诺，且入口可运行、所需依赖已就绪时，Author 在现有实施验证计划中优先安排交付范围内的一条最小完整正常旅程。实施负责人先取得该旅程的反馈，再补有独立价值的参数覆盖。如果一个函数、API 或 CLI 入口足以观察交付结果，就采用该层级。高风险下层行为可以先定向验证。测试和实现的先后按实际风险、成本和条件决定。设备或全链验证仅在交付承诺需要时采用。依赖缺失时，推进独立工作并说明哪些结论仍待验证。旅程通过后继续完成必要验收和受影响回归。

## R747-D2-02 / BEH747-EVIDENCE-BOUNDARY

原审核负责人核对证据实际经过的入口、动作和可观察结果。直接调用仅证明它实际执行的层级。替身保留当前结论依赖的真实适配器语义，包括适用的对象身份、异步完成、恢复、地址更新、缓存或解码就绪。按实际接受范围和目标交付组件选择样本。容器名、开发机能力或单一样本不能证明整个支持范围。未知能力由原负责人核实。

原独立审核负责人先按既有读取顺序从其适用来源推导问题，再核对候选和实施说明。沿用正常场景资格与证据复用规则。把验证顺序写入所属实施计划。结果只记实际覆盖、受影响需补验、失败和未执行的必要范围。保留历史观察。

来源为 #747 JQ-R3、R4 和本批适用的 R5、R6。对应 [D747-D2-01 和 D747-D2-02](../../design/current/behavior-validation-method.md) 及 [T747-D2-01 至 T747-D2-03](../../test/current/behavior-validation-method.md)。

## R826-01 / BEH826-PROJECT

来源 #826 R1/R2。原实施者从真实启动方式、入口和已有设施复用或补项目本地验证方法，说明启动、可用就绪、真实操作、可观察结果、证据及清理。只清理本轮实例和临时数据，清理后证据可读。实际跑通一条正常旅程，声明直接方法、替身及真实入口的证据层级。无UI使用真实CLI/API/库调用方；行为或入口变化后定位、更新和重跑受影响验证，不建立重复功能账本。

## R826-02 / BEH826-COMPARE

来源 #826 R3/R4/R5。原owner比较方法时事前固定问题、同任务材料和评价标准；执行Agent不接收标准、答案、优劣标签或另一侧结果。独立评价先读匿名实际输出和工具记录，原owner综合判读改善、退化和未证边界。复用既有原生入口和采集，保留最小可复核事实及首次失败，不持久化授权或敏感信息。区分环境/未执行/行为失败；充分后停止，小样本不推断普遍改善。两项方法沿原职责与分发，无新门禁。关系：D826-01/CON826-METHOD、T826-01..04。

本单元的826增量由原RDT owner在本Task实施与真实Sol medium案例验证后完成整合及回读；正式提交后独立Review与Delivery/Completion仍待各原owner，不从本文推定最终通过。

## R945-01 / BEH945-SAMPLE：验收前核对可触发的业务样本

来源为 [Issue #945](https://github.com/castbox/guru-trellis/issues/945) 的目标与行为、验收第1项；本项已由原 RDT owner 完成 final_integration，状态为 integrated_pending_review。Author 与 Implement 复用项目已有启动指南、harness、fixture、采集脚本和真实调用入口。Author 规划依赖真实环境的验收时，在现有验证章节明确需要的配置、样本、认证与预期观察。复用现有验证入口的任务也适用。Implement 在依赖真实环境的对应验收前，检查候选实际消费的条件能否触发所需行为；接口健康、进程启动或首页有内容不能单独证明可验。已知媒体地址不能单独证明相关组件和构建可用。

缺少成功素材而不能触发动效／Combo、首页已终止而不能触达跨页等样本缺口，只阻塞依赖它的验收。Implement 在原验证结果中保留具体缺口、未验行为与恢复条件，先判断目标环境是否确实缺少输入。输入已到达候选但在处理时丢失或被误用，沿既有缺陷归因处理。Mock 结果保留原证据层级。不得以重复构建、点击、滚动或重跑仍适用的 Mock 代替进展。核对已有 Mock 证据的候选、环境／设备、构建参数和覆盖后直接采用有效结果，保留原证据层级；没有适用结果时保持未证。Implement 通过实际验证入口继续独立工作，而非只列未来命令。缺失条件具备或改变后补验受影响行为；外部配置、数据和资金操作保留原权限边界。

对应 D945-01/CON945-SAMPLE-BATCH、T945-01/SC945-SAMPLE 与 T945-03/SC945-ADOPTION。继承 R747-D2 的旅程顺序与证据边界、R826 的项目方法，不取代 R735 的因果和停止要求，不扩展 #734 设备／预算职责。

## R945-02 / BEH945-BATCH：同条件场景批量执行

来源为 #945 的目标与行为、验收第2、3项；状态 integrated_pending_review。Implement 对同候选、设备条件和构建参数下的相关场景，通过项目已有 suite 或受支持过滤一次执行。必要条件不同则分别安排，例如 Mock／真实服务、普通／低内存；保留各自交互、异常和完整验收。原 owner 核对实际选中 case、操作与结果是否对应当前候选及预定批次。过滤零命中不得记通过；保留该记录，对照现有 suite 修正选择，并按实际运行结果判断。修改后只补受影响部分和真实证据缺口，保留仍适用结果。

实际 Agent 的普通任务输入、工具记录和产物证明采用；方法文件存在、自述或命令成功不能替代。比较方法时继承 R826-02 的事前材料、host 准则隔离及匿名独立评价，不新增评价平台或生命周期阶段。对应 D945-01、T945-02/SC945-BATCH、T945-03。不得从本地 observer／命令替身推断 App 动效、设备内存或真实分页通过。

本单元的 #945 增量由原 RDT owner 在批准规划、实际实现、Agent 观察及定向分发工程验证后，于 main@400d3d00fe147195aa8b83a798046000d66bf07e 的 Task 隔离 checkout 完成 final_integration；来源及替代范围见 [#945 关系](../../requirements-design-test-contributions/945-business-sample-batches/traceability.md)。整合状态为 integrated_pending_review，待 TaskCommit 与独立 committed Review，不产生质量或 Completion 通过。

## R976-01 / BEH976-FAILURE-ATTRIBUTION：验收失败三类职责归口与因果驱动验证

来源为 [Issue #976](https://github.com/castbox/guru-trellis/issues/976)、[复审收敛评论](https://github.com/castbox/guru-trellis/issues/976#issuecomment-7700747912)（第 0 代起点 `origin/main@cec9945db1194a4453a6c8d672c972aced066658`）及第 1 代续作（适用起点 `origin/main@b87c24257461109d611225a2159049a0890bf759`，Delivery `57cbb058-8693-4f66-8d39-5466803de79d`）；由原 RDT owner 完成 `final_integration` 并回读，状态为 `integrated_pending_review`。

- 明确三类验收失败的职责归口：必需验收失败表示当前 Delivery 未完成，退回原修复 owner 修复并在新构建上回归验证；可独立延期项经原 `guru-clarify-requirements` 归入后继 Delivery 或后续 Issue，保留整体责任；环境或前置条件缺失记为“未验证”并说明缺失条件，依赖该条件的验收不得通过。
- 坚持因果驱动，避免无新信息空跑：当构建、输入与环境均未变化且没有新的诊断假设或观察目标时，不重复运行同一次失败用例；先基于已有日志与观察定位归因，不因单次环境或超时现象草率向产品代码注入诊断改动。不引入重跑次数预算、轮询时间阶梯、并发排他锁或具体技术栈预检兜底。
- 补齐两项常规归因与基础设施修复规则：在检查既有日志与观察后仍无法归类的验收失败，按潜在产品缺陷退回原修复 owner 做有界诊断并说明预期工作量；对测试基础设施机制本身的真实修复保留适用的正确性与根因判断，不因文件路径豁免。

对应 [D976-01](../../design/current/behavior-validation-method.md#d976-01--con976-failure-attribution验收失败归口与因果纪律落点) 与 [T976-01/T976-02](../../test/current/behavior-validation-method.md#t976验收失败归口与分发验证)；追踪与窄增加边界见 [#976 关系（第 0 代）](../../requirements-design-test-contributions/976-acceptance-evidence-subagent/traceability.md) 与 [#976 关系（第 1 代）](../../requirements-design-test-contributions/976-acceptance-evidence-subagent-gen1/traceability.md)。

## R986-02 / BEH986-CLEAN-POLICY-AND-WRITING：跨技术栈正负向工程规范单写、有界读取与清晰写作瘦身

来源为 [Issue #986](https://github.com/castbox/guru-trellis/issues/986)（第 0 代前驱 `main@b87c24257461109d611225a2159049a0890bf759`；第 1 代后继纠错前驱 `main@4dcaa4503e0f5c84ff35509ba4c00185c56a34ed`，Delivery D2 `3db9a302-730f-43e3-b363-56817cd67b8b`），由原 RDT owner 于 `final_integration` 整合并回读（状态 `integrated_pending_review`）。

以下保留 #986 当时的观察。现行第十类约束见下文 R1077。

- 受管工作流规范 `clean-design-and-anti-defensive-policy.md` 单写跨技术栈六项正向设计要求、9 类负向信号与四层适用边界（无依据防御当轮剔除；用户显式确认的核心业务交付目标按真实必要性设计且不泛化为技术理由豁免；真实认证、服务端权限/归属过滤、敏感信息脱敏与标准密码哈希保留；传输协议固有 `timeout/cancel` 与既有有界 LLM 调用重试按原合同保留），不耦合特定语言或技术栈。
- `quality-guidelines.md#test-and-validation-value` 及全部跨包消费方统一明确有界读取边界（一律读至 `## Validation Scope Ownership` **前停止**，不将 Guru 仓库内部编排与矩阵检查规则混入普通业务规划），仅将已退役 `#454/#389` 历史夹具迁入独立 `quality-guidelines-historical.md`（完整保留 `#250`、`#577` 与 `#636/#794` 现行验证规则及实时注册表计数）；`clear-technical-writing.md` 压缩为中文主正文加必要的已核对 ASD-STE100 Issue 9 英文专有来源术语与采用边界，100% 保留 `GTW-001`–`GTW-012` 全部语义、义务强度、开放式脱敏占位示例及副作用/权限原 owner 边界。对应 [D986-02](../../design/current/behavior-validation-method.md)、[T986-02](../../test/current/behavior-validation-method.md)、[#986 追踪（第 0 代）](../../requirements-design-test-contributions/986-design-iron-laws/traceability.md) 与 [#986 追踪（第 1 代）](../../requirements-design-test-contributions/986-design-iron-laws-gen1/traceability.md)。

## R1077 / BEH1077 按独立演进边界交付

Agent 按领域、消费者与契约确定可独立演进的场景，选择实现和验证。保留不可分的交付闭环。专业工具执行操作，完成结论取决于独立、可复现的结果。清退前用只读工具核实存量与消费者。未知时保留缺口。在 R986-02 的九类限制与四层适用边界上增加第十类，禁止为减少文件、接口或 Issue 数而合并独立职责。

R1077 → [D1077](../../design/current/behavior-validation-method.md) → [T1077](../../test/current/behavior-validation-method.md)。原 RDT owner 在 `final_integration` 整合，状态为 `integrated_pending_review`。见 [#1077 追踪](../../requirements-design-test-contributions/1077-design-guardrails/traceability.md)。

## R1004-01 / BEH1004-DETECTION

实现、工程自检和正式审核直接应用清洁设计规范。对每个核心改动，核查实际入口的测试反证。对同一输入，核对校验与消费的一致性。三个视角各自追溯新增机制的业务依据。各项判断沿用 [D1004-01](../../design/current/behavior-validation-method.md) 定位的唯一来源。提交前，实现协调者在会话中回答这三项问题，逐一说明保护分支、抽象和开关的依据。保留 R735 的证据选择原则，不增加强制变异测试、正式 Check 或台账。

来源为 [#1004 R2、R4](https://github.com/castbox/guru-trellis/issues/1004)。验证见 [T1004-01](../../test/current/behavior-validation-method.md)。
