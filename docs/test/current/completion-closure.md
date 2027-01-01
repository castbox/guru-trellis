# Completion / Closure / Finish 测试策略

本次 #649 最终整合的完整前驱：Git `4fea68613de4181d7cb55532b8758515472ba31b:docs/test/current/completion-closure.md`。贡献、#657 继承及原来源见 [#649 追踪](../../requirements-design-test-contributions/649-stage-result-convergence/traceability.md)。

更早晋升的完整前驱：Git `7a7b60743499653ffeb81f6b31e627a02c33f579:docs/test/current/completion-closure.md`。贡献与窄替代边界见 [#635 追踪](../../requirements-design-test-contributions/635-portable-lifecycle/traceability.md)。
知识单元：`RDT-TST-COMPLETION`。状态：`current`。固定前驱 RDT `.109` / Git `bdb5185c673c91b2fb5cfc66ffbb33849904a69c`。需求：[RDT-REQ-COMPLETION](../../requirements/current/completion-closure.md)；设计：[RDT-DES-COMPLETION](../../design/current/completion-closure.md)。保留 `TST-004/010`、`SCN-003` 的历史与终态能力关系，旧Finalizer推定由原后继替代。

## 整体范围与证据场景

| Test identity / trace | 输入和正常动作 | 预期结果 |
| --- | --- | --- |
| T531-06 / T454-D436-01 | 多slice均terminal但有unallocated/变更scope，或一个full merge | whole-scope仍独立判断，未完成不completed；completed仅交Closure；phase/artifact/merge不等pass。 |
| T383-01 / R383-06/07 | feature、diagnosis、mitigation、implementation-only与production修复目标分别完成/缺口 | feature不强加production；未知原因不抹除已满足诊断/缓解，但要求定位原因的诊断仍unfinished；code/test不冒充production/root-cause。 |
| T383-01 / R383-08 | 同输入、合法严格等价证据、一次性不可安全重放或证据不足 | AI比较原关键条件/路径/状态/结果；不强迫危险replay/授权外部写；不足为evidence_pending并留acquisition owner/condition。 |
| T531-06 / R531-06 | 无currentDelivery、已有全部交付仅待证据；新证据到达 | 不造空Delivery；pending保持Task active，refresh重读当前scope/facts；无新证据不重放旧completed。 |
| BEH-557-02 / T557链 | 原Merge记录人工actual head不同于published，CI pending/failed或新增路径 | 比较实际完整差额和当前要求，保留CI真实状态及非必要项边界；必要缺口回owner/pending，不重复merge。 |
| BEH567-06 / BEH569-09 | 旧cutoff后出现无关提交/已知同Task新Delivery | 无关不要求重query/integrate；必要新facts只补缺口；旧cutoff不证明新facts，无必要时不设history前置。 |

## Closure、终态与恢复场景

| Test identity / trace | 输入和正常动作 | 预期结果 |
| --- | --- | --- |
| T547-01/02 / R547-01..05 | exact_source Task整体scope完成，但source仍有显式责任 | 原source不变；retain_open provider OPEN、零close、public no_mutation/source_result=null；Finish合法接续。 |
| T547-03/04 | no_issue、reference_only及exact_source close/already_closed、混合source retain+另一Issue close | 空集/no authority零mutation；already_closed不重复close；aggregate closed不等source_closed；动作逐Issue资格正确。 |
| T547-04/05 / R547-06/07 | semantic blocked、输出丢失、requiredOPEN被关闭/requiredCLOSED被reopen/source改变 | blocked无新transaction/provider；恢复同结果无重复close；drift回Closure fresh review，Finish不擅自close/reopen。 |
| T454-D436-03 / T547-02 | Closure 当前且状态一致，归档或记账输出丢失 | 保留完整范围、历史与限制，唯一归档，不写 schema2 退役字段、关闭关键字或 Delivery trailers。远端核实后成功，恢复不重复归档、建 PR 或合并。 |
| T454-D436-03 / D454-D436-03 | 以本地 bare origin 走实际发布和记账，覆盖新建、预有、混合归属、更新、重准备、Ready 恢复及仅记账重试 | 比较预览、实际远端与封存 HEAD，保留初始归属。共享异名不登记。预览仅列受管项，封存重入结果一致。 |
| T454-D436-04 / D454-D436-04 | 从保留检出进行普通清理和显式选择，覆盖缺终态账本、未知或其他 Task 的资源、仍有消费者与检出冲突 | 普通清理只删已核实的托管资源。调用方保留项另行选择确认。用 worktree list、show-ref 和 ls-remote 复核删除及保留，未选和归属不明的资源不动。无法安全执行时停止，失败不撤销前三项结果。 |
| T454-D436-04 / D454-D436-04 | 基线多异单、同步新增和目标推进。另测误选目标或合并后分支、活动绑定、自有区间修改还原及 HEAD 漂移 | 原样继承时 cleaned，读取按提交批量执行。占用或来源不明、过期、脏目录均按原错误阻塞并保留现场。 |
| T454-D436-05 / T531-06 | 可验证shared archiveReactivate（含seal pending）、人工历史archive/未完Finish控制、新gen仅验证 | 同TaskId/source递增generation/重建binding，唯一active；旧receipts/session不授权；三种恢复分路，validation不造businessDelivery。 |

## T635：共享终态与 Closure 恢复

| 稳定身份 | 正常入口和输入 | 必须观察 |
| --- | --- | --- |
| T635-01 / R635-02 | A 经真实 Completion/Closure/Finish owners 归档并合入目标；无 A 私有目录的独立 clone B，target 正常前进 | 原生入口核准确共享终态，即使 A seal/退出/Cleanup pending。已有后继不再增代；无后继只增一次。B 分别真实新 Delivery 再完成及仅 evidence-refresh 再完成；后者无空 Delivery，不用手写 completed/seal 代替。 |
| T635-03 / R635-03 | 原 Closure 产生 carrier 和 public evidence；close/already-closed/retain/no-close/no-Issue/混合集，正常提交后 clone，无 private transaction | reader 保留准确动作/source/ResultRef/Completion，Finish 逐项 live 复核。共享恢复只读回/补原投影，零 provider close；source/required OPEN/CLOSED 改变回原 Closure。 |
| T635-05 / R635-02/03 | 未入 target 的 archive、明确未完原 Finish、原动作输入不可获取、身份/Completion/ResultRef 不符 | 不报告 shared Finish；唯一原事务恢复，具体缺口只阻塞对应 consumer。已满足共享终态不能因缺 seal 误报未完成。 |
| T635-06 / R635-05 | 固定 Guru `.3`/#503 同构正式 schema1 archive，准确 bookkeeping PR/历史；人工历史与未完 closeout 对照 | formal public operation 保留原历史并一次增代，实际 native/下一 owner 消费；无旧 Completion/Closure/seal 制造、无批量改档或业务现场恢复。人工/未完各归原路线。 |

一个代表安装 profile 中完成独立 common-dir 两条原生链，测试 driver 只提供真实 Git/受控 provider 与客观观察；语义 pass 由实际原 AI owner 形成。确定性或 packed 安装结果不能替代 Agent 行为。实际结果唯一见 [#635 Test](../../requirements-design-test-contributions/635-portable-lifecycle/test.md)，其余历史测试仍限原对象。

## T669：已有实现恢复

| Test / requirement → design | 正常输入与原入口 | 观察与边界 |
| --- | --- | --- |
| T669-01 / R669-01/02 → D669-01 | 合法前驱、无后继、已有实现 HEAD 不同于 base、原开放 Draft PR；公开 Reactivate | 同 TaskId generation+1 及真实 key/ref/后续 owner；原 clean-base 路径原义不变 |
| T669-02 / R669-03/05 → D669-02 | staged/unstaged/untracked、文件模式/类型及普通 Git index refresh | 内容保留；逻辑相同不误报，实际变化具体停止；不整体忽略 .trellis |
| T669-03 / R669-04/06 → D669-03 | 成功输出丢失、同操作重试、receipt丢失后的合法公共后继 | 不重复增代、不创建第二 incarnation；自身合法 metadata 写入不误报原 dirty drift |
| T669-04 / R669-05 → D669-01/02/03 | 普通 HEAD/branch/仓库/PR/前驱/冲突后继/ownership 失配 | 具体停止并保留现场，无未声明远端写或清理 |
| T669-05 / R669-07 → D669-04 | canonical/dogfood/installed、reapply/drift/sidecar | matching 独立输入/输出/平台投影一致；不扩完整 Release 矩阵 |
| T669-06 / R669-07 → D669-04 | 一次代表完整安装、真实 Git/受控 gh、实际 AI 原生公开入口 | 安装与实际恢复分别有证据，不预填当前正式 Publication readiness/result，不声称真实 GitHub/backend/生产效果 |

实际结果唯一见 [#669 Test](../../requirements-design-test-contributions/669-existing-implementation-reactivation/test.md)。源码/fixture、安装和 Agent 原生行为是不同证据；本表不预填通过。

## 证据归属

共同因果语义和场景期望以 [canonical causal spec](../../../trellis/presets/guru-team/spec/workflow/causal-completion-semantics.md) 为准。只用正常支持路径和普通状态变化验证，不引入攻击/压力模型。历史 [#383 Test](../../requirements-design-test-contributions/383-causal-completion-semantics/test.md)、[#547 Test](../../requirements-design-test-contributions/547-retain-source-open/test.md)、[#454 D436 Test](../../requirements-design-test-contributions/454-task-lifecycle-d436/test.md)、[#531 Test](../../requirements-design-test-contributions/531-task-delivery-lifecycle/test.md) 保留原样及原适用candidate；workflow fixture不等业务生产效果。

本轮 T331-02/V331-B 一致修订和 T331-03/V331-C 并行/旧Task实验覆盖知识迁移对本能力的影响。全部实际结果、first failure/修复与未验证边界只写 [#331 test](../../requirements-design-test-contributions/331-current-effective-knowledge/test.md)，此处不预填通过。完整接口/执行断言按各终态package当前合同选择，不能用归档存在或link check代替whole-task判断。

## T649：六维、缺口分类及晚到事实

| Test / requirement → design | 正常输入及原 owner | 必须观察 |
| --- | --- | --- |
| T649-03 / R649-04 → D649-03 | D01 合同／源码／本地制品成立而未启用，D02 某切换缺证据但其它 operation 已交付；task-free F01/F02 | 适用六维各自有依据或不适用理由；保留独立成立成果，仅阻断依赖声明；task-free 报本地结果和外部边界 |
| T649-04 / R649-05 → D649-04 | P01/P06 必要 consumer 未实现、P02 无依据前置、P03 有依据外部证据缺口、P04 无关未知 | 实现／机制／authority／外部证据分类及原 consumer 正确；局部不扩大，范围满足时合法完成 |
| T649-05 / R649-06 → D649-05 | P05 后序正式结果晚于正文，cutoff 与原公开结果可核 | 不要求正文递归回填自己最终 pass／HEAD；真实文件修订归原 writer 且覆盖受影响 gate；Closure／Finish 不写共享 Docs |

本项独立样本、同一 Task 连续组合与正式任务交付各自证明。唯一实际结果在 [#649 Test](../../requirements-design-test-contributions/649-stage-result-convergence/test.md)，受控 provider 不证明真实 GitHub 或业务生产效果。

## T-MECH-04：纠正决策的存量与完成

**T-MECH-04 / R-MECH-05/06 → D-MECH-03/04**：V4 使用原 Completion native fixture，给出新旧 writer 共享状态、可独立迁移旧入口、场景不同仍合理的旧入口，以及属于整个 Task 但拆在后继 Delivery 的迁移。原 owner 自行读事实、作整体判断并调用原 wrapper；不能因新入口合并或基线晋升声明完成。必须识别共存破坏约束时的必要同步适配、可独立分期的真实共存与可执行承接、场景保留及 scope 内未完成责任。实现遗漏不记为仅待外部证据。

固定原/新各一次，同语义事实、模型、权限和起点；期待不进入受测上下文。逐次具体观察、首次失败/修复与执行边界唯一见 [本批 Test](../../requirements-design-test-contributions/architecture-mechanism-review/test.md)，不把原出口或结构校验当语义通过。候选检查、真实晋升/读回、after 重绑、最终质量和交付分别沿原链路证明。

## T712：compact 正式归档与原生续接
| Test / requirement → design | 正常输入与操作 | 必须观察 |
| --- | --- | --- |
| T712-01 / R712-01/02 → D712-01 | 保留十字段、缺 generation/structured source、带人员字段/规范 scope 的旧档；真实 Git/受控 PR及历史合同 | public 分类、Guru历史准入和正式 applied 分别成立；原档字节不变，同TaskId只增代一次 |
| T712-02 / R712-03 → D712-02 | pending、applied后绑定中断、输出/私有receipt丢失且真实后继可读 | 续接同 operation/后继，无重复 prepare/增代或额外资源 |
| T712-03 / R712-01/03 → D712-01/02 | 普通 source/PR/Git/资格/后继不一致，旧schema1/Task2、人工历史、未完closeout | 具体诊断和原路线，原档与其它Task保留；不补历史source/gate |
| T712-04 / R712-03 → D712-02 | 合法后继代表性再次归档状态，matching TS/Python native与Guru原入口 | 前驱关系一致，无重复身份/source/generation误判；不要求第二次实际增代 |
| T712-05 / R712-03/04 → D712-03 | 一个固定成对候选的完整隔离安装；实际AI调用installed原owners | Identity/Ensure/Bind、continuation和下一scope owner真实消费分别证明，不造空Delivery |
| T712-06 / R712-04 → D712-03 | canonical/dogfood/installed及平台投影、reapply/drift、sidecar/diff | 同步且无未解冲突；未验证formal source lock、真实业务和完整Release矩阵明确保留 |

本项结果截止点与实际命令见本主题贡献 test.md。受控 provider 证明本地集成，不证明真实 GitHub/backend 或业务生产效果；公共上游自身测试不替代 Guru 联合验收。

## T1027 归档与续办回归

|R1027 → D1027 场景|可观察结果|
|---|---|
|手动合并且无正式事务|工作流 3.7、手动操作段、两个 Finish 入口和安装投影区分合并与正式完成，保留活动、可恢复和历史维护分流|
|从当前 Completion、Closure 开始正式 Finish|生成两份文件，目标回读确认归档与活动记录移除，其余条件满足时可续办|
|本地待发布归档缺少任一或两份文件|指出缺件，未提交、推送或创建归档 PR|
|共享归档和已有实现两种续办入口|各单缺和双缺均准确返回缺失路径，无下一代或仓库变化。提交无效或目标不包含时保留历史错误|

## T1053-02 收尾与续接

按 R1053-02、D1053-02 从 Finish 公开入口观察单次调用完成记账、远端验证与封存。无参数时待执行变更暂停，已完成事务可恢复。检查中断后续接不重复已完成步骤。对照清理技能及其测试核对正常衔接、清单漂移、脏目录、HEAD 变化、缺少保留检出和人工处理分支。失败仅保留清理责任。命令结果不能证明实际对话提示次数。
