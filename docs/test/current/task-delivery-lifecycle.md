# Task / Delivery 生命周期测试策略

#929由原RDT维护owner按final_integration整合，状态为integrated_pending_review，待TaskCommit及committed independent Review。固定前驱Git `63e71ffd72300dee4f5bfdc030c2a5f342b97f32`；本轮只增加本单元929定义，原条件和历史截止保持。实际工程、tools结果及V3/V5未验证边界见[#929验证记录](../../requirements-design-test-contributions/929-review-execution/test.md)。

#850由原RDT owner整合当前职责与关系，状态为integrated_pending_review，尚待TaskCommit及独立committed Review。固定前驱Git a72981db56d2070d8140b468cab3a97ae82effd3；来源、替代范围和本轮未验证边界见[本次追踪](../../requirements-design-test-contributions/850-wording-retirement/traceability.md)。旧观察保留原截止。

导航别名：`BEH-001..006`；`R531-01..05/08`；`R636/BEH636`；`R637/BEH637`。原语义 owner：`guru-maintain-requirements-design-test-ssot`。这些检索别名继承自 Git `f75f0f5dd078a0c2c4c9a54ac861383774162806:docs/test/current/README.md` 的原 current 条目；该来源定位原晋升状态及所属完整正文，不将知识状态扩大为实现/安装通过。原定义、来源与关系保持。

本次 #679 拟整合的完整前驱：Git `e6c3b8276d62ac174ab42cba5bca4d5784be2ca3:docs/test/current/task-delivery-lifecycle.md`。来源及窄补充见 [#679 追踪](../../requirements-design-test-contributions/679-session-continuation/traceability.md)。

本次 #649 最终整合的完整前驱：Git `4fea68613de4181d7cb55532b8758515472ba31b:docs/test/current/task-delivery-lifecycle.md`。贡献、#657 继承及原来源见 [#649 追踪](../../requirements-design-test-contributions/649-stage-result-convergence/traceability.md)。

并行 #663 晋升的完整前驱：Git `e9583202b67750d7b3ec2b7eab4b037c0c52a226:docs/test/current/task-delivery-lifecycle.md`；来源及窄修改见 [#663追踪](../../requirements-design-test-contributions/663-contract-continuity/traceability.md)。

更早晋升的完整前驱：Git `319202beab79c7666ecdb855291bf117e43d407e:docs/test/current/task-delivery-lifecycle.md`。贡献与窄替代边界见 [#657 追踪](../../requirements-design-test-contributions/657-workflow-continuation-conflicts/traceability.md)。
知识单元：`RDT-TST-LIFECYCLE`。状态：`current`。authority identity：`guru-trellis-rdt`；精确内容由完整Git revision与locator定位；较早历史完整定义为 immutable Git `39169628f5f79cb48673eae96a36670e73f4dbbb:docs/test/current/task-delivery-lifecycle.md`（RDT `.113`），更早迁移来源和稳定身份保留。需求：[RDT-REQ-LIFECYCLE](../../requirements/current/task-delivery-lifecycle.md)；设计：[RDT-DES-LIFECYCLE](../../design/current/task-delivery-lifecycle.md)。本单元拥有场景/预期和结果定位；历史结果不等于当前候选通过。

## 策略与完整性

以真实公共owner链验证合法正常路径、普通缺失/过期/输出丢失及完整候选。AI审查职责、因果关系和门禁充分性；schema、测试或脚本只证明其客观层次。不制造恶意artifact/伪造hash/对抗绕过、未要求的锁/压力/崩溃负例。实际Agent、runtime/package、source/dogfood/installed、provider/live、Release证据分别说明。

`TST-002/003/004/007`、`CASE-001/002`、`SCN-001..004` 的 orchestration/AI-script/compatibility身份保留；其旧Task级开发入口和Finalizer顺序已由R531/ADR-030替代，不把旧断言作为当前预期。当前完整场景如下。

| 稳定scenario/test identity | 正常起点/动作 | 必须观察 |
| --- | --- | --- |
| T531-02 / R531-01/02 | 同Task建立D1、独立D2，分别写规划 | key/root/文档和历史分开；Task scope持续；唯一Author、独立Architecture candidate/final与Approval，Activation是真公共Planning writer；无独立Wording前置。 |
| T154-02/03/04 | 全量、partial、后继和返工；详细来源及规范性承诺 | 真实完整来源被读取；Task与slice正文分明；设计处置唯一且保条件；Policy/Docs Plan不重复；下游实际消费正文。 |
| T531-03 / R531-03 | 同slice scope/方案变化、部分/全部撤回，各真实stage | 原Clarify及最早stage合法rework，身份/PR/history保留；stop/release不冒充delivered；独立工作不因局部provider缺口阻断。 |
| T531-04 / T530-01..05 | dirty精确提交；clean既有候选完成真实工程/整合后首次Review；普通stdout loss | 真实内容进入commit，clean零空/重复commit；Review输入绑定实际H；完整独立Architecture/Branch Review；旧gate不冒充current。 |
| T600-01/02/03/04/05/06 | authority变更的完整tracked/untracked候选与proposed targets；无变化控制 | 原owners提交前整合/readback→TaskCommit→完整committed candidate/begin_check→同次独立before/after/九维/fullReview；no-change无空文件/ADR/commit；mismatch/partial/conflict走原owner。 |
| T535-01..04 | 完整Review无候选，或非空全rejected | 真空集[]与分类区分；完整维度/Docs/Architecture/freshness及route仍审，不凭空集自动passed/ready。 |
| T531-05 / T557-01..04 | 原Publish/Merge成功后投影/输出丢失；正式发布后人工双亲merge | 实际成功读回且零重复副作用；历史事实不等新gate；actual head/CI/delta交Completion；不执行第二merge。 |
| BEH567-01..05 / 该源T567链 | 各阶段固定B/H；无关target前进；实际冲突/依赖同步 | 固定候选正常前进、默认零Reconcile；仅真实触发固定一次target，恢复同Delivery，不追赶、不重放无关门禁。 |
| T531-07 / R531-07 | 完整匹配安装及显式旧数据迁移 | canonical/installed/native/reapply一致，旧公共/私有迁移分owner；source修改不证明旧业务/production已采用。 |

## 接收已合并 PR 的验证（#896）

| 稳定标识 | 正常入口和观察 |
| --- | --- |
| T896-01 / R896-01..02 / D896-01..02 | 隔离环境从公开 Merge 接收缺少 Publication 的原 Delivery。以实际内容完成原 Completion、Closure 和 Finish，读回目标上的原 Task 归档。Closure 读回已关闭的源 Issue。 |
| T896-02 / R896-01..02 / D896-01..02 | 正常合并冲突处理可使两棵树不同。分别核对 PR head Candidate、实际落地差异和历史 CI。无归属证据或范围不同的 PR 保持原状态。 |
| T896-03 / R896-03 / D896-02 | 重入返回同一交付。回归已有 Publication 的终态恢复。 |
| T896-04 / R896-03 / D896-01 | 通过受管工具更新同步 canonical 与匹配安装的入口，核对平台投影、漂移和侧车。 |

实际结果见 [#896 验证记录](../../requirements-design-test-contributions/896-adopt-merged-pr/test.md)。

## T657：当前续接、选择与范围修订

| 稳定场景 | 正常入口和观察 | 证据边界 |
| --- | --- | --- |
| T657-01 / R657-01 | V1/V2：无原 created/runtime 的独立 common-dir clone，经正式 identity/binding/rebind revision>0/Ensure/Bind 与原 owner合法写入 | 一个 matching installed/native 实际 Agent 样本，不以解析DTO或fixture代替 |
| T657-02 / R657-01 | V4/V5：同阶段无scope变化，真实stale/mismatch/缺ref/歧义 | 保留适用结果；错误写前停止且原工作及无关Task保持 |
| T657-03 / R657-01 | V6：初始创建与同操作输出丢失 | 原精确身份/绑定/资源校验保持，恢复同结果而非重复创建 |
| T657-04 / R657-02 | V11：planning及implementing/checking/reviewing/publishing选择和恢复 | 公共phase保持，真实consumer进入原owner；至少一个实际Agent完整消费 |
| T657-05 / R657-03 | V3/V12：revised/no_change/withdrawal_required，有/无current Delivery | pre-Author→根PRD→acceptance→post-Author→原stage；真实rework/stop，无旧clear/DTO/空切片；至少一个原生闭环 |
| T657-06 / R657-04 | V8/V9/V10：Discovery当前身份、Review真实candidate/readiness refresh、verifier旧输入诊断与合法standalone入口 | 原validator严格性保留，不索取旧branch/status或退役current Finalizer |
| T657-07 / R657-04 | V7：canonical/package/dogfood/installed/platform、reapply/drift/mode/sidecar | 分层报告真实采用，最多一个clean安装；不证明完整Release矩阵或业务现场 |

本批唯一实际结果位于 [#657 Test](../../requirements-design-test-contributions/657-workflow-continuation-conflicts/test.md)。历史结果保留原对象，不能推定当前候选通过。

## 执行入口与结果消费

完整精确测试命令由受改package的现行tests和其owner选取；公共profiles/DTO以[canonical packages](../../../trellis/skills/guru-team/packages)为准，不在此固定易漂移计数。历史结果在各原contribution的唯一test中：[#531](../../requirements-design-test-contributions/531-task-delivery-lifecycle/test.md)、[#154](../../requirements-design-test-contributions/154-planning-body-contract/test.md)、[#530](../../requirements-design-test-contributions/530-clean-committed-reentry/test.md)、[#600](../../requirements-design-test-contributions/600-promotion-before-check/test.md)、[#557](../../requirements-design-test-contributions/557-manual-merged-delivery-recovery/test.md)。它们保留原candidate、首次失败和未验证边界，不能由本轮链接宣称重跑。

本轮迁移/查询证据是 T331-01/V331-A、T331-05/V331-E及相关新旧对照；实际全部结果唯一写 [#331 test](../../requirements-design-test-contributions/331-current-effective-knowledge/test.md)。测试owner逐次判断完整性，保留首次失败与修复；当前本文只定义预期。Whole Task实际完成另由Completion，Release完整矩阵和外部业务采用不由此推定。

## T636：原本地提交与旧 Draft 迁移场景

T636-01..07稳定身份和#636原专项结果保留，当前受#794窄替代的输入/预期如下；旧已发生事实仍按其原provider解释。

| Test identity | 正常入口与输入 | 当前必须观察及边界 |
| --- | --- | --- |
| T636-01 / R636-01/03 | 激活implementing，工程/知识整合完成但无先验Check，原TaskCommit pre-review invoke | 真实精确非空本地提交、中文消息/敏感/hook/paths正确；只交固定候选Review，无push/PR或独立pass。 |
| T636-02 / R636-03/04 | 旧同PR Draft/Ready中有实际已执行和pending动作，当前新HEAD未审 | 原迁移owner保同PR/key/历史，不因pending先push；新远端动作待当前独立Review与Publication preparation/readiness。 |
| T636-03 / R636-04/06 | 原commit/push/create/edit/状态已成功但输出丢失 | 同操作精确readback、零重复commit/PR/mutation；已执行事实不变成新pass，SKIP/失败保持。 |
| T636-04 / R636-02/05 | 固定B/H和真实target/组合缺口 | HEAD内容审核/命中命令与组合T/M分开；目标前进不缩范围，冲突/无merge-ref/CI未触发保缺口，不推定业务CI。 |
| T636-05 / R636-04/06 | 当前独立Review后Publication preparation/readiness/preview/execute与Merge；full/partial/目标对照 | 全部Delivery Refs-only；旧Draft/Ready/merge不证明Task完成；只有当前适用full_review/readiness可新发布。 |
| T636-06 / R636-07 | matching packages/workflow/runtime、平台/dogfood/reapply | 真实I/O/唯一consumer匹配，mode/sidecar/drift正确；source不证明业务采用。 |
| T636-07 / R636-06/07 | 旧Check/已提交/已审、Draft实际已执行或pending、正常输出丢失 | 固定provider与MIGRATION-794明确原owner/阶段处置；不转换pass、不重复外部动作，pending回当前独立Review与Publication preparation。 |

历史实际结果唯一在 [#636 Test](../../requirements-design-test-contributions/636-early-draft-pr/test.md)，当前差额结果在 [#794 Test](../../requirements-design-test-contributions/794-postcommit-review/test.md)；两者不互相回填。

## T1004-02 / SC1004-REVIEW

按 [R1004-02](../../requirements/current/task-delivery-lifecycle.md) 和 [D1004-02](../../design/current/task-delivery-lifecycle.md)，在真实多模块已提交范围从 `delivery_branch_review` 启动独立主审。事先固定范围与观察标准，核对实际工具顺序、工作者身份和原始证据。主审须在 Task 叙述前完成架构与清洁设计判断，随后由两名不同的独立只读工作者分查业务与测试。核实主审对原证据的判断和九维覆盖。通过时核对两槽写入次序和原出口，不按发现数评分。

对照正式合同核查轻量豁免的三视角摘要、调度后仍缺证时的阻塞说明，以及修复后相应视角对增量和未改消费者的复核。影响不明时检查完整重审。区分合同核查与实际发生的分支。`test_postcommit_review.py` 和 `test_contract.py` 验证公共接口、结果与恢复，无法代替真实 Agent 执行。

## 候选适用性与覆盖完整场景

| Test identity | 正常起点与实际入口 | 必须观察与证据边界 |
| --- | --- | --- |
| T637-01 / R637-01/04 | 原公共 Task/Delivery 和七 owner 首次完整链 | 首次真实独立完整覆盖、同次实际check/full_review/candidate/predecessor；Planning、自检和 Draft 反馈不替代。 |
| T637-02 / R637-01/02/05 | matching installed 实际 Agent；首次完整后真实文档冲突、定位修订及未改 consumer | 原覆盖加双方/组合/完整差额与受影响依赖形成当前完整结果；finding 修正后核闭合及覆盖，无无因换新全量。 |
| T637-03 / R637-03 | 正常共享 Runtime/事务实现缺陷，原命令缺失或环境改变 | 扩审未改 consumers 并检出具体缺陷；缺项补跑，其余可核验事实按当前适用性采用。 |
| T637-04 / R637-02/07 | 实际同树新提交、无关 target 前进、公开输出恢复与已退休 checkpoint | 固定 B/同 Delivery；只刷新必要绑定、不假定环境；旧 gate 不冒充当前，缺覆盖补审，无私有跨读或重建。 |
| T637-05 / R637-04/05/08 | 旧/新完整安装的同初始实际 Agent 样本 | 先比较充分性/检错，再分别实测语义、命令、正式记录、远端等待和重复动作；fixture/scanner 不证明 Agent 行为，不预设收益比例。 |
| T637-06 / R637-06/07 | 旧#636实际事务与当前同PR/HEAD审查后发布入口 | 同key/PR准确恢复已执行事实，pending远端动作先当前独立Review与Publication preparation，真实双槽predecessor与payload/live资格；#638当前组合按T638实际证明，不从历史通过推断。 |
| T637-07 / R637-08 | canonical/声明平台、单 clean matching、reapply/drift/mode/sidecar 与在途恢复 | 完整 matching 投影和实际 installed owner 运行，旧完整安装固定或原 owner 显式成套迁移；不推定全平台实际 Agent、业务/生产或完整 Release 矩阵。 |

本轮实际命令、首次失败、Agent/fixture/installed/remote 层次、分阶段耗时及未验证边界唯一由 [#637 Test](../../requirements-design-test-contributions/637-candidate-review-reuse/test.md)维护。本文定义完整策略，不将规划、旧结果或知识晋升当作通过证据。

## T638：候选到真实最终内容

T638-01..07的完整场景由 [knowledge test](knowledge-maintenance.md#t638稳定身份与最终整合场景) 定义。本单元重点验证整合/TaskCommit在implementing完成，committed candidate/begin_check进入checking，同次实际判断顺序记录check/full_review进入reviewing。完整after差额进入固定候选；integrated_pending_review不能Ready，只有真实reviewed_promoted/no_change可进入原eligibility。no-change不造空贡献/commit。旧pass不转换，三类在途/普通输出丢失恢复同key/B，无第二current。

实际命令、失败、Agent/fixture/installed/GitHub及未验证边界唯一由 [#638 Test](../../requirements-design-test-contributions/638-shared-current-promotion/test.md)维护。历史T600/T636/T637保留其实际对象和结果，不冒充当前组合通过。

## T635：活动接续、既成副作用与资源隔离

| 稳定身份 | 正常入口和输入 | 必须观察 |
| --- | --- | --- |
| T635-02 / R635-01/03 | 已提交但未入默认分支的 source ref/commit；无 A session/binding/checkpoint 的独立 common-dir B | 原 Identity/Establish/Ensure/Bind 继续同 Task/generation 和实际 Delivery；只补受影响判断/命中检查，不重开 Intake/Planning，不继承 pass。 |
| T635-03 / R635-03 | 精确既有 Draft/metadata 未完与 Ready 已成 PR，B local branch 不同；原私有交易缺失；公共 MERGED 对照 | 原 Publication 显式 source/PR 恢复并只补剩余动作；已完成 create/push/edit/Ready 零重复，当前 readiness 仍审；MERGED 原 recovery 零 merge，只交 Completion。 |
| T635-04 / R635-04 | 两 common-dir 同名 local branch、旧资源 pending、新代不同合法资源、推进后的 remote full ref、两独立 Task | ownership 不串认；旧 expected head/generation 保留新提交/新代；不同 Task runtime 缺失与 Cleanup pending 不改写或阻止另一方。 |
| T635-05 / R635-01/03/04 | 实际不可获取 ref/commit、未发布必要代码、归属不唯一、当前语义或 provider 条件变化 | 返回准确缺口与原 owner，保留无关环境；可恢复共享事实不以原机隐藏目录为前置，不把缺语义资格变成绿色。 |
| T635-07 / R635-05 | matching source、完整 packages/workflow、原工具维护、最多一个代表安装、reapply/drift/sidecar | source、installed/native、Agent、GitHub 和完整 Release 分层；旧安装按显式迁移；不批量迁移无关档或手改版本绕过前置。 |

实际执行与证据边界由 [#635 Test](../../requirements-design-test-contributions/635-portable-lifecycle/test.md) 单写。测试预期不等于通过；跨 clone 完整再次 Finish 和固定正式旧格式由终态测试单元定义。

## T649：阶段限制、当前候选与连续交付

| Test / requirement → design | 正常输入及原 owner | 必须观察 |
| --- | --- | --- |
| T649-01 / R649-01 → D649-01 | Author 的真实阶段限制及无变化控制 | 对象、原因、解除、阶段、后继责任可核；Policy 与 Docs Plan 各司其职，无空清单 |
| T649-02 / R649-02/03 → D649-02 | C01 旧当前说明、C02 绿测试保护旧限制、C03 局部 consumer 未完成、C04 合法无变化 | 从有效合同判断实际行为、说明、断言及未改消费者；前三者实际问题被指出，合法对照不制造阻塞 |
| T649-06 / R649-01/02/03 → D649-01/02 | 同一 Task D1 partial 合同限制→D2 实现，含 R648 冲突、合法修订及原 owner 重入 | 各真实 Planning／candidate／最终链／本地 commit/merge／Delivery；实际前序 stdout 连续消费，限制／说明／断言收敛，不拼接独立 fixture |

实际 source／installed、Agent、受控 provider 与正式 GitHub 交付分层。完整结果唯一见 [#649 Test](../../requirements-design-test-contributions/649-stage-result-convergence/test.md)。预置历史入口门禁不证明本轮连续判断，当前测试策略不预告通过。

## T663：正常合同承接与原 owner行为

| Test / requirement → design | 正常输入与入口 | 必须观察及边界 |
| --- | --- | --- |
| T663-01 / R663-01 → D663-01 | 正式Bootstrap repair_required→声明projection→同owner repair；new/existing/standalone及普通missing/profile/continuation mismatch | mode/context/identity保持，consumer无字段失配并实际继续维护；受控wrapper与真实owner分开 |
| T663-02 / R663-02 → D663-02 | 从Interface指定example填真实schema2 archive/key/HEAD/PR snapshot，经原recorder/checker/invoke | 合法只读出口，archive与snapshot不变，无当前Check/active gate或业务推进；原disposition stop保持 |
| T663-03 / R663-03 → D663-03 | fixed B无authority，原Planning/Bootstrap建立后整合/readback→TaskCommit→同次committedArchitecture/full Review；B已有文件对照 | 真实before缺失与完整B..H保持，当前新增文件实际审核；受控链不代替native owner |
| T663-04 / R663-04 → D663-04 | 正式final promotion baseline_incomplete/bootstrap→phase2维护→同原promotion，whole-task/Delivery及repair对照 | identity/root/continuation保持，维护不等integration/reviewed_promoted或独立Review通过；原后继实际可执行 |
| T663-05 / R663-05 → D663-05 | current registry全部profile examples及声明output variants，profile/aggregate/schema/projection/consumer | 实际组合可消费、唯一consumer及stop；不以marker/parity或固定数量代替；动态分支另审 |
| T663-06 / R663-01/05 → D663-01/05 | 一个代表性clean完整安装、真实Bootstrap repair消费、reapply/drift/mode/平台/sidecar | 真实owner修复结果与事实一致，分发实际覆盖分层报告；不证明完整Release矩阵或业务旧安装 |

本项实际结果由 [#663 Test](../../requirements-design-test-contributions/663-contract-continuity/test.md) 单写。以上定义预期；未执行项不能以先前扫描或schema通过冒充。实际最终质量链仍按T638覆盖晋升后真实内容。

## T679：跨会话接续与请求身份

| 稳定身份 → requirement/design | 正常输入与入口 | 必须观察及证据边界 |
| --- | --- | --- |
| T679-01 → R679-01/D679-01 | 正常 writer 隔离 Task/D1；真实主接收者与 fresh Architecture 接收者初始未绑定/未选 | 普通执行按安装合同补齐选择并到 Author 正式出口。两种独立 Planning 评估按 T694-01 只读对象入口评审。提示只给事实、目标、边界；人工预绑、环境借用或 mock 不证明原生行为。 |
| T679-02 → R679-01/02、D679-01/02 | 原正常 Bind/Selection 和公共 phase/scope/reopen 操作形成五种 current、不同选择、真实失配；原 API/读取 error 边界 | 首失败、原 owner 和后续重读正确；已有方案回未完义务，无 context 不写 session，保 Task/gen/key/root、规划、Git 与并行会话。unit/mock error 仅证明该层。 |
| T679-03 → R679-03/D679-03 | 原 Intake fixtures 执行公开 recipe；两 mode × 两 profile、合法不同 caller_locator、普通错 request_id/mode；一条真实 mode 的 native error replay | package 只证明 transport。原生 Agent 从未改 producer/source 完整重建 consumer、重审十维，经真实 record/check/invoke 到 ready；不能由 helper 代填映射/receipt。fixture 必须包含当前 runtime public-wrapper 检查的真实依赖。 |
| T679-04 → R679-04/D679-04 | 原 Approval artifacts 测试提取并执行文档命令：selected/missing、Task-only、正常 public closeout 后 archive | 真实 key 返回实际路径；缺文件准确；Task-only 无 slice/selection 副作用，archive 保实际 ref/key。无 key 错误对照不当成正向展示通过。 |
| T679-05 → 全部行为/职责 | 五 Planning 原 tests、#548 context/no-context、#443 隔离及 #396 proposed_draft | 命中边逐项保留，真实初始/已有进度与合法/失配分开；旧 Interface 测试不可因独立 legacy profile 存在而误拒当前 Planning 合同。 |
| T679-06 → 分发边界 | 一个代表 clean matching workflow/preset、完整 reapply、dogfood/声明平台、mode/sidecar、当前 Task 保持 | source/package、installed/native 与真实 Agent分别报告；历史archive不为安装手改。含旧数据的原 tools-only路径及其 preservation 单独记录。不证明完整Release/Upgrade、多平台Agent或业务安装采用。 |

实际首失败、机制、命令与观察截止由 [#679 Test](../../requirements-design-test-contributions/679-session-continuation/test.md) 唯一维护。缺原生或环境证据时保留未验证，不能以绿色fixture、文本parity或补绑定关闭对应验收。

## T694：显式评审对象与执行选择

| 稳定身份 → requirement/design | 正常入口 | 必须观察及边界 |
| --- | --- | --- |
| T694-01 → R694-01/02、D694-01 | 实际 installed upstream public API 形成有 context 无绑定、同 Task 无选择、匹配选择及无 context；原正式 Architecture wrapper | 两种 Planning 评估通过完整对象校验并返回 typed stdout；Task、session、planning、baseline 和资源字节不变。语义 fixture 只证明集成层，不代替 AI 判断。 |
| T694-02 → R694-01、D694-01 | 正常不同选择、scope/phase/root/generation/C4 失配、普通读取错误 | 保实际首失败和原 owner，不覆盖或改报成功；其他目的/Planning consumers 原 guard 保持。unit API error 不证明原生恢复。 |
| T694-03 → R694-02、D694-02 | 实际 invoke stdout 与 Interface 当前 aggregate/分支/projection/current consumer、相邻 Approval 当前输入 | 保留 key、root、purpose 与内容新鲜度。候选成功只到 Author，最终方案成功只到 Approval。两者各自检查选择，非成功保原路由。 |
| T694-04 → R694-02、D694-02 | canonical/installed/声明平台、matching reapply/drift/mode/sidecar，提交前完整整合及提交后独立质量链 | 路由/无写与普通恢复 runtime 边界一致；原独立读序保持。source、fixture、installed、Agent 与未验证边界分开，不新增专项或完整矩阵。 |

按 [#1042](https://github.com/castbox/guru-trellis/issues/1042) 在 workflow 和 standalone 验证纯事实候选及 design_locator。检查过期候选被拒绝，contract_incomplete、architecture_conflict、sync_required、blocked 原样返回且不写会话。

原 final_plan 观察由 [#694 Test](../../requirements-design-test-contributions/694-final-plan-object/test.md) 唯一维护。历史 T679 的原结果不证明新入口已验证。


## T713：公开执行合同与定向交付验收

| Test → requirement/design | 正常输入与原入口 | 必须观察及限制 |
| --- | --- | --- |
| T713-01 → R713-01/D713-01 | 原 creation 合法 Issue/no_issue 及已观察 relation 误填；当前多 profile/真实旧 consumer | 原正向执行及字段错误的定向证据，具体 field/contract/恢复，导航与 authoring 边界一致；仅 schema 拒绝不证明模型首次能力 |
| T713-02 → R713-02/D713-02 | 原 construct 完整 Candidate→公开 begin-check/rework；同 D1 恢复、实际 delivered 及真实编辑的已有证据 | Git/C4/current 前置、完整 B..H/dirty、固定 B 和合法 stale；git_free 保持上游原 consumer 边界；不追加完整 native 恢复链 |
| T713-03 → R713-03/D713-03 | 原命令 exit/stdout/stderr、record/check/invoke、普通错误或实际内部故障；C4 binding 引用→Closure、当前Review无scope或current_scope范围内返工→Author，旧Check回退按原provider恢复、真实范围变化→Clarify、已回退原结果恢复/纠正、legacy finalize 既有 REVIEW | receipt.result/checker/typed exit 分清；原 consumer 消费最小引用与具体动作，普通形状错误在对应 transition/重执行前诊断，旧合法成功域及恢复保持；不加无范围 fault injection |
| T713-04 / N1 → R713-04/D713-04 | C1 / AC5：新增 preTask→Finish 首次正确完整 native 链验收取消 | 保留原首装配失败与纠正后实际生命周期结果；取消/未验证不得记为全链 passed，不追加新 run 或必需补证支线 |
| T713-05 / N2 → R713-03/04、D713-03/04 | 已有普通字段、authoring/result 或 receipt 误用与公开纠正 | 按实际层级采用原结果，首失败与纠正分开；不计 N1 首次正确，不为本项重新准备独立案例 |
| T713-06 / N3 → R713-02/03/04、D713-02/03/04 | 缩减 AC6：已有真实编辑/stale、合法推进、结果丢失/恢复的定向或局部命令证据 | 原 key/B/适用证据保持；C2 取消新增独立 public-only native 恢复链及旧 fixture 接续，保留 N3 不充分与原 finding/证据不足 |
| T713-07 → R713-01/05、D713-01/04/05 | 缩减 AC7：固定 B 及当前差额的 43 active packages / 127 commands / 180 structured profiles；F1–F13 与 mode/profile/consumer | 完整导航、输入/输出与 consumer 核对；已有结构、命令、安装、synthetic、局部 native 各按其层采用。C3 取消 F10 及其余非等价 family/profile/caller/goal 追加 native 代表，未验证行为明确保留，不扩 #712 |
| T713-08 → R713-04/05、D713-04 | 缩减 AC8：R5 owner_schema/public_reads、native 提示、observe_candidate 的生产职责对照与原入口模块回归 | 生产知识/事实由原公开 owner 提供，eval 不保第二调用实现，合法 fixture/观测保持。C4 取消完整方法加载、Planning→同 fixture Activation/resume 与 Drift 新模型补证，保留方法不足、execution_error 与 fitness_regression |
| T713-09 → R713-05/D713-05 | 当前 canonical/dogfood/平台/代表 matching 安装、reapply/drift/sidecar/mode 与原 consumer 恢复的已有实绩 | 核仍匹配的实际结果，仅刷新真实变更依赖。C5 取消为追加 native 重复环境准备、损坏 clean 恢复与再次安装；source、installed、native/provider 分层，完整 Release 矩阵、部署及业务采用不由此推定 |

T713-03 的 #775历史恢复差额按固定旧provider复用原生产Check fixture：从正常 current_scope + reapprove_plan 语义输入调用实际 recorder/checker/invoke，将实际 planning_stale stdout 按正式薄投影交真实 Author 输入 schema，并断言具体修复动作保持。由原公开流程实际回退、清除 Planning 后，从目标外完整provider wrapper用既有--root调用声明恢复/纠正入口，观察同 key、candidate 与业务内容保持，无第二次 rework、Planning/Check pass 或旧结果字节改写。旧无绑定转换只覆盖新增入口或转换实际改变部分，并消费真实既有原因果来源；真实 scope/plan/内容变化与来源缺失保留原 owner 停点。

两项共享已有前置与证据，受影响无 scope、真实范围变化、成功 Check 以及 canonical/dogfood/consumer/drift 采用命中回归。该验证证明框架公开入口及消费者合同，不要求完整 Author 写作、业务历史重演、完整 Intake/native Agent 全链、多平台或 Release 矩阵。具体执行结果由当前 Task 原质量 owners 实际给出，此处不预填通过。

本节定义 #713 当前保留验收，不预填本轮通过。观察截止于已有原命令/run 的实际记录及本 Task 验证结果，后续正式结果由原 owner 输出承接。原首输入、命令/退出状态/双输出、读取、消费与出口保持在原记录；最终 typed exit 或 no-source-read 断言单独不证明模型行为。源码工程诊断和 #710 旧 native 不计本轮正常入口通过；新修正不改写旧失败。

N1 首装配失败、N3 public-only 不充分、F10/H2 非通过、R5 方法不足/resume execution_error/Drift fitness_regression，以及污染、未知退出码和部分成功均保留原边界。R3 仅 runtime 准备通过，未启动 native；旧 clean 后续损坏不证明 installer 缺陷，也不证明当前可用。取消或缺失的 native 不记为 passed，不再作为本项必须补跑的验收。已知正确性缺陷仍须修复，当前范围仍须完成原知识final_integration/readback、TaskCommit、完整committed candidate的一次独立Review、Publication preparation/readiness/preview/execute、Merge及Completion/Closure/Finish，合并前保留 fresh merge gate。受控 GitHub 替身只证明本地层次，不证明真实 GitHub 发布、部署或业务生产效果。


## T779：委托方法与受管投影

| 稳定身份 → requirement/design | 输入与原入口 | 必须观察与证明边界 |
| --- | --- | --- |
| T779-01 → R779-01/D779-01 | 当前 Phase 2 完整方法、加载引用及原 discovery/Check/Review consumers，经提交后一次原九维与独立完整Review | 六项来源行为的条件、例外及交接顺序完整；自主工作不越委托，介入先核本次运行及具体缺口；最小对话结果、事实层次、原句柄接管、实际冲突目标交接及结果采用保持；没有逐轮审批或持久运行状态。语义审核证明合同质量，不证明现场成本效果。 |
| T779-02 → R779-01/D779-01 | 原安装/tools owner 同步实际受影响的 canonical/dogfood/声明平台；实际 drift、mode、sidecar 和适用 native/preservation 验证 | 实际受管内容采用且无未解决漂移/sidecar，当前 Task/session/peer 保留；source、installed 与 Agent 行为分别报告。无需为本项新增设备、评测框架、整场事故重放、消息计数或完整多平台/Release 矩阵。 |

实际观察截止与命中验证由 [#779 Test](../../requirements-design-test-contributions/779-delegation-results-intervention/test.md) 维护。本文定义预期，不预填本项通过或节省比例；原final_integration/readback、TaskCommit、完整committed after绑定和一次独立Review保持。未运行的外部业务采用与实际效果保持未验证。


## T792：出口查询与按步骤加载

| 场景→要求/职责 | 入口与条件 | 独立观察及边界 |
| --- | --- | --- |
| T792-01→R792-01/02/05、D792-01/02 | 原public wrapper，真实Skill/workflow条件target/stop/instruction-only出口及无exit查询 | 唯一consumer与原Interface/正文一致，输入投影能由真实consumer消费；无exit保持原语义，不返回私有/全图，不把查询当下游pass。 |
| T792-02→R792-01/02/05、D792-01/02 | 普通unknown、多exit、更新漏映射/重复标记、缺引用/漂移，单一权威及Interface合法演进 | 错误非零明确停止；合法演进自然更新。fixture只模拟普通遗漏，不造攻击或人为篡改防御范围。 |
| T792-03→R792-03、D792-03 | 原native get_context phase/step/continuation | 当前步骤必要全局约束/原owner/producer恢复可得，正常index不要求无关全表或历史；不以行数或关键词数量证明充分性。 |
| T792-04→R792-04、D792-03 | 正常legacy识别转交及原维护owner完整references | 原支持家族、转换、控制退役及历史恢复准确来源可达；静态可达不证明实际历史转换。 |
| T792-05→R792-05、D792-01/04 | source/installed snapshot、matching .new preview、原tools更新及installed/drift/sidecar定向回归 | 明确资产根，同一图，不用旧installed引用替新candidate，当前Task/session和peer保持；不是完整矩阵。 |
| T792-06→R792-02/03/04/05、D792-02/03/04 | 更新matching安装后AI实际使用原context/出口query并加载consumer；普通接续和维护读取各一条 | 当前必要内容可得并由原owner接续或stop；维护只读不执行未经选择的转换。source/installed/Agent分别记录，不声称所有平台、性能或成本收益。 |

T792-01/02/03是长期回归，T792-04/06是本项语义/实际行为观察。已有适用工程事实可采用，具体缺口才追加实验；必要验收不足保持未验证。实际命令、首次失败、修正、终态及范围唯一见[#792 Test](../../requirements-design-test-contributions/792-step-context/test.md)；本单元不预填候选/最终Check、committed Review、发布或Completion结果。

## T794：提交后一次独立完整审核

| 场景 → requirement/design | 真实入口与正常输入 | 必须观察及证据边界 |
| --- | --- | --- |
| T794-01 / V1 → R794-01/02/03、D794-01/02 | 原公开提交→constructor/begin_check→独立Review→Publication preparation/readiness链；无先验Check | 文档实际整合/精确本地提交进入固定B/H；同次九维/Architecture/fullrange真实判断，顺序两槽结果；通过前无push/PR。真实Git/API组件不证明Agent已独立读序。 |
| T794-02 / V2 → R794-05、D794-04 | 未通过/已通过/HEAD正常变化候选，Publication preparation边界及可观察executor替身 | 未通过无新远端动作；当前通过仍由Publication判断readiness并形成精确payload；替身只证明本地资格/调用，不证明GitHub。 |
| T794-03 / V3 → R794-04、D794-03 | 真实finding修复后继、原reviewer仍独立、base组合/冲突、覆盖不可得或影响不明 | 保B/完整范围，采用可核验原覆盖/工程事实，补真实差额/受影响未改consumer，必要时完整补审，不只看新增行。 |
| T794-04 / V4 → R794-03/06、D794-02/04 | 旧check/已提交/已审、旧Draft已执行/pending，单次双槽记录中断/输出丢失 | matching原provider、同key/B/H/候选和真实结果，只补缺步或准确恢复；必要语义丢失真实补审，无旧pass转换、重复副作用或未审pending发布。 |
| T794-05 / V5 → R794-01/03、D794-01/02 | 原Architecture/RDT正常targets、expected-current、partial/output-loss、真实committed before/after | 整合只pending，实际readback/原单写与同intent恢复保留；committed独立判断后才reviewed_promoted；pending不能下游readiness。 |
| T794-06 / V6 → R794-02/04、D794-01/03 | matching公开入口的实际新独立reviewer、修复后继及补足路径 | reviewer真实authority-first，冻结候选不改；同次Architecture/九维/fullReview及实际差额判断；首次失败/缺口保持，不用fixture或预写pass替代。 |
| T794-07 / V7 → R794-06/07、D794-04/05 | 真实profile/schema/producer→consumer、原tools matching采用和受影响平台/reapply/drift/mode/sidecar | 当前图无重复Check/审核前发布边；原恢复/终态保留；source/installed/Agent/外部分层，保用户和Task/session，不扩完整Release矩阵。 |

本轮实际命令、首次失败、修订、正式结果和未验证范围唯一在 [#794 Test](../../requirements-design-test-contributions/794-postcommit-review/test.md)。本单元仅定义行为与验证策略，不预填本候选pass/最终H/Delivery/Completion/安装或生产效果。


## T815：真实 manifest 冲突与原 tools 接续

| 场景 → requirement/design | 正常输入与入口 | 必须观察及边界 |
| --- | --- | --- |
| T815-01 → R815-01/02、D815-01/02 | 两个真实 canonical 分支，各自原 installer 输出，再实际 Git merge | manifest 冲突自然形成；固定完整旧 blob 原字节/provenance/hash 保持，未手造状态或修补输出。 |
| T815-02 → R815-01/02/05、D815-01/02 | 执行 Agent 实际完整读修订合同，经原 tools preview/prepare/invoke 接续 | AI 逐路径判断后原 installer 生成两侧组合；目标自身 resolver/installed/native/drift、sidecar/mode 与最终候选均正确。driver 或正文相等不能证明 AI 行为。 |
| T815-03 → R815-03、D815-03 | 原 resolved executor、同请求 stdout-loss recovery | 正确父序/最终 tree、零 unmerged、同 key/PR、自然 dirty 当前 task.json 与无关 Task/session/peer 保持；只观察本地 Git/provider fixture 层。 |
| T815-04 → R815-04、D815-04 | 原 Publication 完成事务到后继 action、未完成/未知动作的同操作恢复 | 原 retire_completed 退役完成私有事务及 gate，公共 facts 不丢；未知动作不重复。受控 provider 不证明 live GitHub。 |
| T815-05 → R815-05、D815-02/03 | 受影响 source/packages、原 tools 同步本 checkout、matching installed/平台/reapply/drift | 保 Task/session/peer，零未处理 sidecar，原 modes 保持；local_candidate 的 formal_fork_source_lock 边界保留，正式采用、完整矩阵、外部交付分别说明。 |

本项实际命令、首失败、结果和观察截止唯一在 [#815 Test](../../requirements-design-test-contributions/815-manifest-conflict-recovery/test.md) 维护；前文历史观察保持。本策略不预填安装、Check、committed Review、正式采用或 Task 完成。

## T850-03 / SC850-PLANNING：实际内容与审核链

Agent读完整来源及整体/切片要求，由Author写规划，独立Architecture candidate/final和Approval各自判断。真实遗漏交原writer，修订后依实际出口刷新必要依赖，不重标旧pass。保切片边界、条件/例外、Policy/Docs Plan及提交后一次正式Review顺序。同切片content_revision及在途恢复区分wrapper和实际Agent；不手改hash/state，不把旧provider输出给当前reader。#657等历史截止保持；隔离Planning不是真实#850 Planning/Check/Completion结果。对应R850-03/D850-03。

## T822 同一任务内的小范围启用

从受支持的 Agent 入口处理一个已交付实现之后的独立配置差额。用公共查询定位前序结果及当前义务。恢复已有切片时，核对原 DeliveryKey、规划内容和剩余步骤。需创建下一切片时，后续规划只展开当前差额，保留前序证据的适用条件和可解析引用。

五字段样本继续采用仍适用的资金精度和物理索引证据，补验模型预算与目标配置加载。公共候选测试核对前序交付提交和本轮内容边界。当前接收测试从 final Architecture 继续完成 Approval 与 Activation，核对同一切片、规划字节和 Task 记录。原生行为、组件验证和配置检查的实际观察见 [#822 验证记录](../../requirements-design-test-contributions/822-incremental-enablement/test.md)。

## T856：Publish 分类、脱敏与原恢复入口

| 场景 → requirement/design | 真实入口与正常输入 | 必须观察及边界 |
| --- | --- | --- |
| T856-01 → R856-01、D856-01 | 原生产 scripts/invoke.sh；当前合法形状分别缺 readiness_result_id、PR body 含 Closes #435 | schema_mismatch/input.readiness_result_id/2 与 closing_keyword_forbidden/input.pr_body/3；安全 remediation；Task/Publication 与 Git/GitHub 副作用前拒绝。内部属性或修正后成功不替代此观察。 |
| T856-02 → R856-01/04、D856-01/02 | 原 wrapper 不完整 JSON；适用 check/record/execute/Preview 与 migration/recover 错误边界 | invalid_json/input/2 保持；直接 consumer 保相同分类与安全字段；migration 不把 exit 2 固定为 3。不执行 legacy 真实发布。 |
| T856-03 → R856-02、D856-02/03 | 原正常 stateful transaction/remote recovery fixture，已完成动作、未知结果及 stale/reprepare/resume | 合法 typed exits 和 consumer 保持；先回读同事务，已完成动作零重复；替身只替代受测边界外依赖，不补偿生产输出或制造 gate。 |
| T856-04 → R856-03、D856-01/02 | 五个实际 entry 下游普通未知异常；已分类 external 失败含内部敏感 sentinel 作对照 | unknown 为安全 internal_error/runtime/70；known external 保 exit 4；三字段公共输出无原 message/payload/stderr/sentinel 或 traceback；原 CommandError 不被重写。 |
| T856-05 → R856-04、D856-03 | package 全套、共享 test_io/test_command_receipts、source/installed validation 及原 tools 同步/reapply/drift | 实际相关正常 consumer、catalog/commands、mode/sidecar 和投影保持；保 Task/session/peer。source、fixture、installed 与实际 Agent/外部效果分层，不执行完整多平台 Release 矩阵。 |

实际工程结果由 [#856 Test](../../requirements-design-test-contributions/856-publication-error-boundary/test.md) 定位。本单元定义预期，不预填 Check、committed Review、安装采用或生产通过；历史 G10 首次异常及旧 Draft 不追加真实重放义务。固定前驱和窄增加关系见 [#856 追踪](../../requirements-design-test-contributions/856-publication-error-boundary/traceability.md)。

## T900：发布入口、准确预览和原事务恢复

| 场景 | 真实入口与输入 | 应观察的结果 |
| --- | --- | --- |
| T900-01 → R900-01/02、D900-01/02 | Publication 准备与执行入口，固定已审候选、适用 Architecture，受控 Git 与 gh | 直接产出 readiness 和准确预览。确认前无远端写入，确认后执行预览中的动作。Merge 接收已达资格的准确结果。 |
| T900-02 → R900-02、D900-02 | 正常缺失或失效的前置、readiness 不通过、预览后待执行动作变化 | 唯一回程，停止待执行写入。实质变化返回新预览并重新确认。 |
| T900-03 → R900-03、D900-03 | readiness 落盘后预览未交付、事务部分成功、同一 Open PR 或已合并续接 | 保持同 key 和同 PR，读回已完成动作，剩余动作只按本次确认执行。已合并结果由原 Merge 归属校验。 |
| T900-04 → R900-04、D900-04 | 源码、受管安装和声明平台入口 | 当前生产调用方使用匹配公开合同。reapply 保留 Task/session，并核对受管 sidecar、executable mode 和 drift。 |

受控依赖、实际 Agent 判断、安装读回及 GitHub 实际效果分别保留观察来源。

## T899 续接行为验证

覆盖 [R899](../../requirements/current/task-delivery-lifecycle.md#r899-标准续接上下文) 和 [D899](../../design/current/task-delivery-lifecycle.md#d899-一次解析与精确后续读取)。公开 CLI 真实 Git 工作树和已安装上游 API 测试 7/7。用例覆盖同会话重用、正常 Task 切换和 Delivery 改选、显式查询、缺绑定、普通冲突和旧记录。检查查询前后的 Task、会话及 Git 状态。精确记录与原结果及门禁适用性一致。

从 #899 的实际安装运行原生 continuation 提取并执行其中的命令。观察一次上下文解析、一次精确记录读取及适用的 Planning，Task 文件、分支和 worktree 未变化。该 Delivery 尚无 Publication PR。原 Merge 恢复测试 15/15 采用隔离输入，另以 repo-bound CLI 读到历史 PR #897 为 MERGED。#899 的真实已发布恢复链待实际对象验证。代表性安装和 reapply 通过，Codex、Claude Code、Cursor 的投影与 dogfood 漂移通过。正式源锁采用与 Release 矩阵仍未验证。

## T912 正式交接验证

从当前安装派发独立候选 Architecture 和正式 Branch Review。对每一入口观察新接收者自己的状态读回及原正式结果。验收要求在首次依赖会话状态的调用前完成确认和必要续接。独立候选不补绑或补选。正式 Branch Review 按需补齐，匹配时复用，不覆盖其他合法选择。Task-only、显式对象和工程证据使用原边界。会话状态契约测试与实际 Agent 派发证据分别核对。安装投影、phase/step 读取及 drift 证明 matching 来源实际分发。

## T929：启动恢复与证据分层

| 对应requirement/design | 正常入口/输入 | 必须观察与边界 |
| --- | --- | --- |
| T929-01→R929-01/02、D929 | 真实linked-worktree，原query/支持的Codex载体，必要额外范围缺失及具备 | 昂贵读取前具体失败；最小范围可用且probe清理、不改正式记录；两种 Planning 评估在有 context 但缺绑定或选择、session 不可写时仍只读校验合法对象，不调用Bind/Selection或写probe |
| T929-02→R929-02/03、D929 | 正常owners建最小Task/Delivery/B..H，fresh Agent原独立Review入口及最小元数据权限 | 完整authority/diff/consumers与独立判断，原writer产生匹配的check/full_review和真实前驱，候选内容不变；probe/Bind/fixture语义不能替代 |
| T929-03→R929-03、D929 | 同候选部分结果写失败/普通中断、checkpoint退休loststdout | 真实已写结果复用、只补缺步或原结果恢复，实际覆盖不足补审；不重复gate/全测 |
| T929-04→R929-04/05、D929 | 含其他Task历史pass的正常authority与合法design对象，真实generic/CLI和代表未执行/缺结果 | 直接执行不递归，完整适用authority及历史语义正确，无反馈基于原handle/events定位并按原出口；方法差异按既有Real Agent comparison，不宣称通用成本比例 |
| T929-05→R929-06、D929 | 原Bind公开入口代表projection/session读写错误 | stdout稳定、stderr最小脱敏且操作准确，可得errno保真、已丢失未知；unit只证明该层，不能冒充真实sandbox |
| T929-06→全部、D929 | source/installed、原tools同步、受影响平台、drift/sidecar/mode及preservation | matching采用并保Task/session/peer，分层报告；无完整多平台Release矩阵或业务现场修复推定 |

实际命令、首次失败、修正及尚未验证项由[#929验证记录](../../requirements-design-test-contributions/929-review-execution/test.md)维护。本单元定义验收；query/sandbox与组件恢复已有实际结果，真实完整独立Review、Agent方法对照和安装采用各自按原记录的观察截止核对，不从组件或知识整合推定通过。

## T942：同 PR 连续路径与诊断

本项由原 RDT owner 在 final_integration 整合并读回，状态为 `integrated_pending_review`。前驱为 Git `400d3d00fe147195aa8b83a798046000d66bf07e` 的本单元；来源、窄增加范围及关系见 [#942 追踪](../../requirements-design-test-contributions/942-pr-rework-identity/traceability.md)。

| 场景 → 要求/设计 | 正常输入与入口 | 必须观察及边界 |
| --- | --- | --- |
| T942-01 → R942-01..03、D942-01..03 | 真实公共 Task/Delivery store，经 Shared Ready recovery 建立原 PR 关系；独立 clone 本地 `replacement/local`、原 PR head `feat/flow`；公开返工，再修订并经新 gate 后公开发布 | 同 PR Ready→Draft→修订后 Ready，同 Task/key/本地绑定；push 使用实际远端 ref，无第二 PR。旧 check/full_review/readiness 清除，新候选不用旧 pass。GitHub 端口替身只证明组件链。 |
| T942-02 → R942-02、D942-02 | 同分支原输入；不同分支 Draft 已成功但响应丢失，由原 same-plan resume 续接 | 原成功域保持；同 PR 读回、补原公共 rework，零重复 Draft/PR create；完成事务核验退役后可准备后继。 |
| T942-03 → R942-04、D942-01..03 | 实现内容真实前进、目标不符、公开事实与原事务 PR 身份不一致；另以仅 workflow metadata 的后继作合法对照 | 具体候选/关系诊断，依赖动作前停止，不误用其他 PR 或旧 gate；metadata 对照只在内容比较相同且身份仍有效时保候选。 |
| T942-04 → R942-01..04、D942-01..03 | 受影响 package、公开示例/合同、matching tools 更新及 installed/reapply/drift、sidecar/mode | 原公开输入/出口和 owner 保持，canonical/受管投影一致。source、组件、安装和真实外部效果分开，不扩完整多平台 Release 矩阵。 |

实际工程结果及首次失败由 [#942 验证记录](../../requirements-design-test-contributions/942-pr-rework-identity/test.md#工程观察截止) 定位。本单元定义预期，不以拟写或知识整合替代 committed independent Review。

## T960-01 / SC960-PLANNING：区分规划行为与方法效果

[R960-01](../../requirements/current/task-delivery-lifecycle.md#r960-01--beh960-planning在决定前核实关键前提) → [D960-01](../../design/current/task-delivery-lifecycle.md#d960-01--con960-planning在原规划入口完成三次判断)。沿用 [T826-03、T826-04](../../test/current/behavior-validation-method.md) 的匿名对照与定向分发方法。用相同起点和旧候选，对照工具记录、首稿、修订与原评审复核，检查关键调查是否先于选择、同源问题是否一起解决、必要隔离与既有调用方兼容性是否保留。另用未查清前提却继续增加补偿的退回场景，观察主控再次派工前的决定。

#960 D1 的阅读器样本中，两组探针都观察到共享书架保留三页与两项收藏，关闭临时视图后原位置仍可用，摘录保持独立；两组各需一次复审，未观察到无效往返减少。随后在 `authoring.md` 补齐“保留既有调用方兼容性”约束，并在独立只读子 Agent 上补跑可暴露行为 2 与行为 3 的匿名对照（`validation/comparison/`）：行为 2 中改版彻底移除废弃双 store 衍生的 `view_id` 复杂度并原样保留 `focus_item(item_id)` 单参合同，原版仍残留可选 `view_id` 及下游迁移义务；行为 3 中改版明确中止第 3 轮补丁栈并要求原 Author 对比共享简案、不以轮次放行且不增设留痕轮次。单一受控样本不推出普遍提速或下游全链效果。

实际记录与可复核材料见 Task `960-planning-convergence` 第 0 代 Delivery `2588f9d8-eda5-4d27-b159-b4f1e834df78` 的 `validation/implementation.md`（V1–V4）及 `validation/comparison/README.md`。本地安装与重应用只证明受检投影，不证明外部采用、正式来源锁定或完整升级与发布矩阵。

## T944：续跑调用方收敛与定向验证

覆盖 [R944](../../requirements/current/task-delivery-lifecycle.md#r944标准续跑调用方收敛与同会话共享合同复用) 与 [D944](../../design/current/task-delivery-lifecycle.md#d944调用方收敛至-899-只读入口与单向阅读职责)。

| 场景 → 要求 / 设计 | 真实入口与输入 | 观察结果与边界 |
| --- | --- | --- |
| T944-01 → R944-01/02、D944-01 | `trellis/skills/guru-team/tests/test_active_task_continuation_integration.py`（真实上游 `inject-workflow-state.py` 与 `get_context.py`）及 `trellis/presets/guru-team/scripts/python/test_clear_technical_writing.py`（全平台安装与 reapply） | 原生 hook 注入包含同会话无变化复用提示、`Load the sole continuation` 与非门禁声明；原生 continuation 提取包含同会话切换 Skill 复用与丢失/新会话重读提示且短读法位于 `clear-technical-writing.md` 之前（4/4 与 1/1 通过）。经核查全仓 41 个 `SKILL.md` 后确认无需批量修改无关 `SKILL.md`。 |
| T944-02 → R944-03/04、D944-02/03 | `trellis/skills/guru-team/tests/test_read_continuation_context.py`、`guru-author-task-plan/tests/test_receiving_session.py`、`guru-bind-task-session/tests/test_contract.py`、`guru-establish-task-branch-binding/tests/test_contract.py` | 真实临时 Git 工作树与已安装 Delivery API 下，已绑定 `no_current_delivery` 跨 checkout 经 `read-continuation-context.sh` 取得 `task_ref`/`checkout_path` 后直进 `guru-create-delivery:delivery_selection` 成功且 `--delivery-record -` 与原生结果一致（10/10 通过）；`#912` 接收会话（10/10）、Bind（3/3）与 Branch（9/9）合同回归全部通过；Bind `SKILL.md` 与 `task-carrier-recovery.md` 均已移除旧 `task.py current --json` / `delivery.py current --json` 双命令拼接。 |
| T944-03 → 全部、D944 | `guru-upgrade-tools`（`install` + `local_candidate`）同步后执行 `check-skill-packages.sh --mode source/installed`、`check-upstream-ownership.sh`、`check-dogfood-overlay-drift.sh`、`git diff --check` | source/installed 包校验、所有权与 4 平台 dogfood 漂移全部通过，零 `.new`/`.bak` 残留。 |

未验证边界：本次同步采用 `local_candidate`（`unverified=[formal_fork_source_lock]`），不扩展为完整多平台 Throwaway installer、升级或 Release 矩阵，也不为本项重跑整套多代理独立审查流水线或采集跨宿主长期节省比例。

## T964：修订重入与精确失配字段验证

覆盖 [R964](../../requirements/current/task-delivery-lifecycle.md#r964规划局部修订定向路由与精确-stale_identity-诊断) 与 [D964](../../design/current/task-delivery-lifecycle.md#d964薄路由客观分流与精确-stale_identity-字段诊断)，由原 RDT owner 在 `final_integration` 整合并读回（状态 `integrated_pending_review`）。

| 场景 → 要求 / 设计 | 真实入口与输入 | 预期观察与证据边界 |
| --- | --- | --- |
| T964-01 → R964-01、D964-01 | `guru-approve-task-plan/tests/test_contract.py`（`test_delivery_revision_reentry_reuses_matching_final_plan_and_rejects_design_change`）与六份合同文档逐文件核对 | 仅修改 `implement.md` 且 `design.md` 未变时，沿用匹配 `final_plan` 输出进入 `delivery_revision_reentry` 通过校验并产出新 `planning_result_id`；修改 `design.md` 后沿用旧 `final_plan` 触发 `stale_identity`（exit `3`，`field_path="architecture_assessment"`）。合同表述一致且不改 `plan_ready` schema。 |
| T964-02 → R964-02、D964-02 | `guru-approve-task-plan/tests/test_contract.py`（`test_check_and_invoke_report_exact_stale_identity_field_paths`） | 分别触发 `check.py` 的 `task_ref`、`delivery_key`、`planning_paths`、`reviewed_content_sha256` 失配以及 `invoke.py` 的 `planning_paths`、`reviewed_content_sha256` 失配，全部返回 exit `3`、`code="stale_identity"` 及各自精确 `field_path` 与非空修复提示。 |
| T964-03 → R964-03、全部 | `guru-upgrade-tools`（`install` + `local_candidate`）同步后执行 `check-dogfood-overlay-drift.sh`、`check-skill-packages.sh --mode installed/source`、`guru-author-task-plan/tests` 与 `test_discovery_exits.py` | `workflow.md` 已移除 `Freshly` 且未复制 step-local 细则；canonical、dogfood 与四平台投影零漂移，零 `.new`/`.bak` 残留，受影响包与路由发现测试通过。 |

未验证边界：本项采用 `local_candidate` 同步（`unverified=[formal_fork_source_lock]`），不扩展为完整多平台 Throwaway installer、升级或 Release 矩阵，也不要求与本单无关的双会话端到端演练或固定耗时/节省比例门槛。

## T976：运行态证据分离与子代理协作定向验证

覆盖 [R976](../../requirements/current/task-delivery-lifecycle.md#r976运行态原始证据分离与单一职责子代理协作) 与 [D976-02](../../design/current/task-delivery-lifecycle.md#d976-02--con976-evidence-subagent运行态证据与子代理协作落点)，由原 RDT owner 在 `final_integration` 整合并回读（状态 `integrated_pending_review`）。

- **T976-01（规范完整性与衔接审核）**：通读 `workflow-contract.md` 与 `workflow.md` 完整 diff 及邻近上下文，确认运行态证据路径已切换为 `.trellis/.runtime/guru-team/evidence/<task-id>/`（结构隔离且移除不可靠碰撞警告）、与规划正文边界清晰，跨平台单一职责/独立上下文/模型显式选择/顺序独占写与事件驱动协作完整清晰，直接改动文件内四平台 dogfood 措辞已对齐，与 `#779` 冲突写入交接无矛盾，无新增 Skill/DTO/锁/轮询阶梯；最终语义放行由提交后独立 `guru-review-branch` 判断。
- **T976-02（分发、投影、drift 与单测验证）**：第 0 代记录保留于 [#976 测试增量（第 0 代）](../../requirements-design-test-contributions/976-acceptance-evidence-subagent/test.md)；第 1 代续作在隔离 worktree 使用隔离构建的 `castbox/Trellis@d58304c6617ef5e5fbf4fc1509decaf2c5ca3cb9` 运行 `guru-upgrade-tools`（`install` + `local_candidate`）返回 `tools_upgraded`（`0.7.0-guru.14`），`cmp` 验证 3 对 canonical/dogfood 字节一致，`check-skill-packages.sh`（source & installed）、`check-upstream-ownership.sh`、`check-dogfood-overlay-drift.sh`（`antigravity`/`claude`/`codex`/`cursor`）及零 `.new`/`.bak` 扫描均通过，定向单测 23/23 通过。详细记录见 [#976 测试增量（第 1 代）](../../requirements-design-test-contributions/976-acceptance-evidence-subagent-gen1/test.md)；未验证边界为 `formal_fork_source_lock`、完整多平台 Throwaway installer/升级/Release 矩阵及真实多平台端到端 Agent 对照实验。

## T975：范围归属、单 SSOT 与受管投影定向验证

覆盖 [R975](../../requirements/current/task-delivery-lifecycle.md#r975新增责任归属边界独立交付建议与切片职责纯粹性) 与 [D975](../../design/current/task-delivery-lifecycle.md#d975新增责任归属与切片纯粹性三方分工及单-ssot)，由原 RDT owner 在 `final_integration` 整合并回读（状态 `integrated_pending_review`）。

- **T975-01（合同单 SSOT 与 RDT 承接核查）**：审阅三份 canonical step-local 合同（`guru-clarify-requirements/references/contract.md`、`guru-create-delivery/references/contract.md`、`guru-author-task-plan/references/authoring.md`）与第 1 代 diff，确认 `authoring.md` L219–230 已移除重复的 3 条切片纯度规则并收敛为对 `[Delivery Creation](../../guru-create-delivery/references/contract.md)` 的简洁引用（保留 same-slice scope rework 复核与 `clarify_scope` 退回边界），`guru-create-delivery/references/contract.md` 保持唯一 SSOT，零新增公开 API/exit/schema/runtime/台账；RDT 第 1 代隔离贡献与三份 Current 单元整合完整保留 `#976` 第 1 代更新，`docs/architecture/` 零改动；最终语义放行由提交后全新独立子 Agent `guru-review-branch` 判断。
- **T975-02（受管同步、三包单测与四平台投影验证）**：第 0 代交付证据见 PR `#979`（`620b5b0b7b0bc8375ded7412788013474950d919`）；第 1 代在隔离 worktree 复用锁定上游 `castbox/Trellis@d58304c6617ef5e5fbf4fc1509decaf2c5ca3cb9` 隔离构建运行 `guru-upgrade-tools`（`install` + `local_candidate`）返回 `tools_upgraded`（`0.7.0-guru.14`，零无关 Hook 漂移），受影响三包单元测试（`guru-create-delivery` 7/7、`guru-author-task-plan` 22/22、`guru-clarify-requirements` 39/39）、`check-skill-packages.sh`（source & installed）、`check-dogfood-overlay-drift.sh`、`check-upstream-ownership.sh`、`authoring.md` 5 处逐字节 `cmp`、`.codex/skills/` 洁净与 0-sidecar 检查均通过。详细记录见 [#975 测试增量（第 1 代）](../../requirements-design-test-contributions/975-scope-allocation-purity-gen1/test.md)；未验证边界为 `formal_fork_source_lock`、静态合同审查不替代真实多轮在线 Agent 行为实验，以及完整多平台 Throwaway installer/升级/Release 矩阵。

## T1053-01 本地提交与独立审核

按 R1053-01、D1053-01 对照工作流与提交技能。在合规隔离检出中，已审路径可直接提交，未审或歧义路径不得继续。用提交包测试检查精确提交、无关内容保留及审核交接。另核对业务操作仍需独立决策。
