# Issue 内容的设计责任

#850由原RDT owner整合当前职责与关系，状态为integrated_pending_review，尚待TaskCommit及独立committed Review。固定前驱Git a72981db56d2070d8140b468cab3a97ae82effd3；来源、替代范围和本轮未验证边界见[本次追踪](../../requirements-design-test-contributions/850-wording-retirement/traceability.md)。旧观察保留原截止。

#819由原RDT owner在完整实施和真实工程结果后完成final_integration并读回；状态为integrated_pending_review，尚待TaskCommit及独立committed Review。固定before=4f2adef1f7b099f78bb8429e8b8facd66dce3bfc，来源与替代边界见[#819追踪](../../requirements-design-test-contributions/819-issue-review-intake/traceability.md)。以下旧观察保其原截止；本轮实际结果由[#819 Test](../../requirements-design-test-contributions/819-issue-review-intake/test.md)拥有。

#880由原RDT owner在真实工程结果后完成整合与读回；状态为`integrated_pending_review`，尚待TaskCommit及独立committed Review。固定前驱 Git `76198a53b4da989b66d2e5f135ff4d2b703ca3cf`；来源与实际结果见[#880追踪](../../requirements-design-test-contributions/880-issue-responsibility-acceptance/traceability.md)。

Identity：`RDT-DES-ISSUE-CONTENT`；状态：`current`。导航别名：`D153`、`CON153`、`D153-01..03`、`CON153-01..03`、`D880`、`CON880`。原语义 owner：`guru-maintain-requirements-design-test-ssot`。来源为[#153 原设计](../../requirements-design-test-contributions/153-issue-content-ssot/design.md)、#818 D1 的原正文收敛和 Docs Plan及[#880](https://github.com/castbox/guru-trellis/issues/880) R1–R7。

本单元由原 RDT owner 在 #818 批准 Planning、实际实现及工程结果完成后，于 `codex/818-issue-minimal-sufficiency` 的 final_integration 实际整合。整合前重读真实目标、适用来源及必要关系，写后逐项 readback；整合状态为 `integrated_pending_review`，尚待 TaskCommit 与独立 committed Review。该事实不产生 Check/Review pass 或 Task Completion。原基线为 Git `fd0ee32618433a92ae934e29afb5b72e7136b4f7`；本次来源及精确替代范围见 [#818 贡献](../../requirements-design-test-contributions/818-issue-minimal-sufficiency/traceability.md)，普通当前读取无需拼接提案。

## 来源、适用性与替代范围

适用基线为 Git `fd0ee32618433a92ae934e29afb5b72e7136b4f7`。需求关系为 `docs/requirements/current/issue-content.md` 的 R153/BEH153 与 R818/BEH818。本单元只承接 `.109` 设计入口所连接的 D153-01..03 / CON153-01..03 Issue 内容设计，不迁移 `.109` 对前驱的其他继承，不改历史 ADR、贡献或原验证结果。新要求的设计差额由下列 D818 身份承接。

原 Architecture 独立 final_plan 为 `baseline_current / no_architecture_impact / no_change`，公开 authority 为 `docs/architecture/README.md / guru-trellis-architecture / active`。#818当次设计沿既有owner、Markdown控制面与受管分发，没有新的运行依赖、数据状态或public I/O，当次未制造Architecture contribution或ADR。#850的真实合同与Architecture差额由其原owners另行承接，不继承这项历史no-impact结论。

## D153-01 / CON153-01：唯一内容方法

[canonical Issue 内容正文](../../../trellis/skills/guru-team/packages/guru-clarify-requirements/references/issue-content.md)由原 Clarify package 单写。它复用 Author `planning-body.md` 第2节的来源合同及安装的 `clear-technical-writing.md` 语言合同；三个去敏过程示例只演示方法。内容规范负责写作、整理、裁剪及完整性方法，RDT 定位能力责任与关系，不复制规则或示例为第二定义。

来源和规范不可读时沿原 owner 恢复；不能凭摘要补出正文或通过。方法来源与外仓参考不成为新的运行时读取依赖。对应 R153-01/02/03、R818-01..04；由 T153-01/02/03 和 T818-01/02 观察。

## D153-02 / CON153-02：原入口执行及写入边界

Clarify、Readiness、Create Issue 的当前 SKILL 与适用合同完整加载同一内容正文，并在各自原门禁内使用。方法只通过必要薄引用承接，完整定义仍在 D153-01 的正文。独立 Wording 包、scanner、词表分类和专属回执退出；原内容 owner 亲自判断完整当前标题/正文与必要来源，不以词命中代替判断。Readiness 保留原十维，Create Issue 核对已审内容而不变成第二 writer。

草稿更新、已有正文修订、真实创建和只读请求各沿原动作、确认、live reread、刷新及重审路径。内容缺口不自行授权写入。原#153/#818当次没有新Skill、审核节点、typed exit、schema或最小DTO差额；#850当前后继合同由D850及MIGRATION-850承接，不把历史结论扩成当前无差额。对应 R153-02/04/05、R818-01..04；由 T153-02/03 和 T818-01/02 观察。

## D153-03 / CON153-03：受管分发及现有目标采用

既有递归 package/preset writer 分发完整正文、必要示例、当前入口及适用合同；受影响 managed spec 沿原机制安装。定向 fixture 实际执行 writer/reapply，核声明平台字节、引用、用户保留和 sidecar。正式 Task checkout 使用完整 matching source 的原 `guru-upgrade-tools`，按其 preview、审查、prepare、invoke 和 readback 更新，保留 Task/session 与用户内容。原管理机制处理冲突，禁止手抄受管副本。

源码、实际目标安装及 Agent 行为分别证明本层结果。`local_candidate` 不能建立 `formal_fork_source_lock`、其他业务仓采用或完整升级/Release 矩阵。对应 R153-03/05、R818-04；由 T153-04/05 和 T818-03/04 观察。

## D818-01 / CON818-01：原完整段落内修改方法

#818 在唯一正文原第2节修改整理与必要性判断，在第3节承接完整规则及验收，在第4节承接独立阅读与反查，在第5节定位当时四个原职责；历史含义保持，当前职责由R850/D850承接独立Wording退役。采用直接修改及薄引用，使一个 consumer 仍只需读取一份完整方法。原来源保留、局部完整性和必要保护继续有效；不以叠加摘要、平行准入流程或语义脚本承接方法。

该选择服务 R818-01..04，复用 T818-01/02 的原入口观察。后续若真实改变 owner、状态、I/O 或依赖，须回最早受影响的原 owner，本单元不预留另一机制。

## D818-02 / CON818-02：共同审核规范只定位专题

[共同审核充分性规范](../../../trellis/presets/guru-team/spec/workflow/review-sufficiency.md)在原覆盖形成职责中定位同 provider 的 Issue 内容正文。它保留 [D717](../../design/current/review-sufficiency.md) 的方法归属、目标 authority 分开及原阶段边界，不复制 Issue 方法，也不将 #818 扩成所有审核阶段改造。对应 R818-03/04；T818-02/03 分别观察行为与分发。

## D818-03 / CON818-03：分发测试的证据边界

`test_review_sufficiency_distribution.py` 保留十二个 consumer 的完整安装及平台字节比较、provider spec/manifest、引用、reapply、用户保留和 sidecar。固定 `read` 措辞正则及依赖它的重复规范读取退出；合法 recovery-only consumer 的措辞差异不能被该测试误判为未分发。语义加载仍由实际 Agent 观察，不能改 SKILL 迎合测试。对应 R153-05、R818-04，由 T818-03 记录首轮失败及修正重跑。

## R/D/T 整合与历史

完整测试策略及观察位于 `docs/test/current/issue-content.md`；[#818 traceability](../../requirements-design-test-contributions/818-issue-minimal-sufficiency/traceability.md)定位原身份、提案和实际目标。只有原 RDT owner 在真实工程验证后重读实际 target、整合并逐项 readback，才返回整合事实；其后仍待 TaskCommit 和同一次独立 committed Review。当前知识状态不替代 Delivery、Completion、Closure 或发布判断。

## D819-01 / CON819-COMMENT：共享正文与原动作恢复

Clarify package的references/issue-review-comment.md单写评论内容规则，Create/Clarify引用同一正文；不复制完整Issue方法或制造机器资格格式。AI判断实际覆盖/结论及精确payload，runtime不能自行生成审核pass。

Create2.0接已审review_comment_body，原executor执行创建→正式title/body读回→POST评论→GET评论读回→created。原单次attempt只定位本次已成功Issue/comment，未知结果先找回唯一对象，确认未执行才补剩余动作；标记不供Readiness作覆盖判据，历史清楚评论不需该标记。

Clarify复用原repo-bound source_actions的POST/PATCH及live readback，更新只限明确comment_id；只读只返回结论，未知结果沿原动作查同Issue/comment，不另建长期writer。实际覆盖不完整时评论如实陈述，真实写入范围和原交互合同保持。新typed路线及来源/恢复consumer由local-fix-intake的D819-02/03/04拥有；对应R819-01与T819-01/02。

## D850-01 / CON850-CONTENT：源身份及有界入口

单一纯函数runtime/content_identity.py::title_body_identity计算源标题/正文组合身份，供Clarify、Readiness及Create对应组合项复用。源身份与Clarify semantic identity分开；原owner读取真实对象，recorder/checker只校验客观绑定，不保存完整快照或把token当语义authority。

Clarify standalone_wording_review消费完整当前Issue/draft与必要来源，reviewed/blocked止于用户答复。review-change explicit_files/wording_only捕获选定完整bytes/mode，AI审核后以同snapshot验证连续性，未变文件也进入捕获。两入口不建Task/绑定、不改正文或报告；修订归原writer。对应R850-01/T850-01。

## D850-04 / CON850-ADOPTION：匹配分发与历史退出

MIGRATION-850单写前代path/id保留、后继版本及当前consumer映射，旧schema存在不激活双读。原tools owner以完整matching source执行preview/prepare/invoke/readback/reapply，不手抄managed副本或改manifest隐藏差额。原managed removal退役包/命令/wrappers；resolver、installed/native、平台bytes/mode、sidecar与Task/session/peer分别读回。不增加状态模型、collector或授权持久化；安装不等于业务完成或Review pass。对应R850-04/T850-04。

## #868 本次整合与关系

原RDT owner在批准规划、实际实现及真实工程结果后，于固定前驱Git `b85ea7bdf80db97ba8aceb1298dd61ed5f1ebeec` 的Task隔离checkout完成final_integration和读回。状态为`integrated_pending_review`，尚待TaskCommit及独立committed Review；不产生质量或Completion通过。来源和替代范围见[#868追踪](../../requirements-design-test-contributions/868-issue-acceptance-boundary/traceability.md)。既有来源、完整条件及旧观察截止保持。

## D868-01 / CON868-CONTENT：唯一Issue方法

承接R868-01/02。在原Clarify-owned issue-content正文直接修改整理、结果/证据分类、责任边界和完整修订方法，原教学增加去敏复合例。保留Author来源与clear-writing加载；不新增平行SSOT、映射字段或裁剪执行器。维护成本为原正文与必要引用，无长期状态。来源角色或支持边界变化时原owner重审。对应T868-01/02。

## D868-02 / CON868-OWNERS：原门禁执行

承接R868-02/03。Clarify SKILL/contract、Readiness SKILL/contract/issue-intake和Create Issue SKILL只定位同一方法与原执行点。Readiness保十维/原出口；Create首次provider写前亲自核完整稿，不合规refresh_review，不成第二writer。复用正确workflow与声明平台创建路由。managed副本由原tools owner匹配同步，Task/session及用户修改保留。对应T868-01/02/04。

共用D868-03/CON868-VALIDATION由[原验证方法设计单元](behavior-validation-method.md)拥有。对应[R868-01..03](../../requirements/current/issue-content.md)、[T868-01/02/04](../../test/current/issue-content.md)。

## D880-01 / CON880-ISSUE-CONTENT：唯一内容正文

承接 R880-01..07。在 Clarify-owned `issue-content.md` 原“验收切面与必要结果”段直接增加责任层组合、环境／部署／业务发布分离及场景集合独立风险规则。原结果／证据分类、边界内最外沿观察、原文完整审核与薄 owner 引用保持。`acceptance-boundary` 教学例增加目标环境正例、业务配置发布非服务部署和重复场景负例，不新增平行 SSOT、映射字段或裁剪执行器。

## D880-02 / CON880-VALIDATION：跨阶段最小边界

承接 R880-02/03/06。在 `quality-guidelines.md#test-and-validation-value` 原责任边界段补充服务版本部署、共享 test 部署、目标环境执行和业务发布配置的区别。有效需求或环境唯一性决定目标环境证据；最小验证不能删除明确承诺，部署通过不能替代未覆盖合同。Issue 专属场景集合规则仍由 D880-01 拥有，本节不复制。

## D880-03 / CON880-OWNERS：原门禁与单一消费者

承接 R880-05。Clarify、Readiness 和 Create Issue 继续沿现有薄引用和完整正文检查使用同一规则。Readiness 保留原十维与回程；Create Issue 保留首次 provider 写前核对和 `refresh_review`。不新增 Skill、profile、typed exit、schema、DTO、审批或独立 reviewer。

## D880-04 / CON880-EVIDENCE：现有 eval 与受管分发

承接 R880-06/07。扩展现有 `issue-acceptance-boundary-source.json` 和原 native eval case，使同一去敏 mixed scenario 包含组件、CLI、明确目标 runtime、业务配置发布及无依据环境／部署／重复场景建议。`test_issue_content_distribution.py` 将 `acceptance-boundary` 教学例纳入真实 writer/reapply 检查。受管 dogfood 与声明平台投影由原 `guru-upgrade-tools`／installer 同步，不手工覆盖。对应 T880-01..05。

## D887-01 / CON887-ISSUE-ONLY

创建直接入口由原 Create Issue 承担。其预备命令从准确的草稿、评论和当前查重时间生成 issue_creation_direct。原执行器消费该结果并负责创建、回读和恢复。写前过期或草稿失配返回 direct_review_refresh，原 Create 根据原因重审或刷新。写入结果未知时使用原尝试恢复。原 issue_creation 和 refresh_review 继续服务完整链消费者。对应 R887-01、R887-03、T887-02。详细入口和兼容见 [MIGRATION-887](../../../trellis/presets/guru-team/MIGRATION-887.md)。

## D887-02 / CON887-INDEPENDENT-REVIEW

Clarify 和 Readiness 各自决定审核和补查。共用的客观检查使用实际 Issue 快照核对当前正文和讨论，完成后以 issue_reviewed 交用户回复节点。复审依据留在当前对话。用户要求开工、编辑或评论时，继续使用相应正式流程。对应 R887-02、R887-03、T887-01、T887-02。本节窄替代 D868-02、D880-03 的入口条件。完整共用内容规则继续适用。

## D986-01 / CON986-CLEAN-ISSUE：Issue 内容规范重组与三入口首尾注意力锚定

承接 [R986-01](../../requirements/current/issue-content.md)（第 0 代前驱 `main@b87c24257461109d611225a2159049a0890bf759`；第 1 代后继纠错前驱 `main@4dcaa4503e0f5c84ff35509ba4c00185c56a34ed`），由原 RDT owner 于 `final_integration` 整合并回读（状态 `integrated_pending_review`）。

当前按 [D1077](behavior-validation-method.md) 在入口首部明确各自生成动作、共享约束与可验证信号。创建与澄清按适用场景加载完整方法。以下行数与布局是 #986 当时的观察。

- `issue-content.md`（100 → 65 行）在 §1 加载 `clean-design-and-anti-defensive-policy.md`、§2 按四层边界将无依据防御性/伪安全机制与核心业务交付目标分离并当轮剔除（保留简短完整原正文不强制形式改写）、§3 区分已确认 `design_constraint` 与未定案 `advisory` 候选/建议方案并保留证明本 Issue 自身已承诺行为必需的最小集成或目标/共享环境验证（跨包有界读取至 `## Validation Scope Ownership` 前停止，禁止可变配置键值断言与多义务硬塞单条验收）、§4 保持基本行为独立可理解与写前拦截。
- `guru-create-issue/SKILL.md`（142 → 120 行）、`guru-clarify-requirements/SKILL.md`（354 → 164 行）与 `guru-review-change-request/SKILL.md`（187 → 135 行）采用“首部浓缩正负向近距锚点 + 中部 profile/机械接口 + 尾部按 profile/出口限定的 `## Pre-Invoke Semantic Self-Check`”布局（其中 `guru-review-change-request` 严格区分 `issue-review-owner-2.0.schema.json`、`standalone_issue_readiness` 与完整链三 profile 字段边界），剥离历史 `MIGRATION` 墓碑至按需 `references/historical-migrations.md`，完整保留相对链接、`semantic-retrieval.md` 归属边界、多单协调拓扑、确认超时补查重与全部公共 I/O。对应 [T986-01](../../test/current/issue-content.md)、[#986 追踪（第 0 代）](../../requirements-design-test-contributions/986-design-iron-laws/traceability.md) 与 [#986 追踪（第 1 代）](../../requirements-design-test-contributions/986-design-iron-laws-gen1/traceability.md)。

## D1043-01 / CON1043-ISSUE：共用内容规则与入口

承接 [R1043-01](../../requirements/current/issue-content.md)。[工作流](../../../trellis/workflows/guru-team/workflow.md) 的 Gate、Phase Index 和 no_task 在审核、起草或调用写命令前定位同一份 [内容规范](../../../trellis/skills/guru-team/packages/guru-clarify-requirements/references/issue-content.md)。Lane 2 由 Clarify 只读审核，明确就绪审核交 Readiness。Lane 4 的创建交 Create Issue，标题或正文审改交 Clarify。

仅靠描述自动匹配可能漏掉直接审改。显式路由让不同平台共用同一读取顺序，维护成本限于原入口及其投影。共享正文第 2–4 节拥有保真、模板、隔离与复审方法。创建写前和澄清审改时对照来源。Readiness 用 delivery_unit_consistency 检查越界，用 requirement_completeness 检查已定契约遗漏。Author 读取来源时隔离备忘。保留 D880、D887、D986 的原接口、十维和反防御边界。入口或责任归属改变时重核加载顺序及 [T1043-01](../../test/current/issue-content.md)。

本单元依据 [#1043 来源和替代范围](../../requirements-design-test-contributions/1043-issue-content/traceability.md) 整合。提交前状态为 `integrated_pending_review`。
