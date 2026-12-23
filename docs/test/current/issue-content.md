# Issue 内容的测试策略与观察

#850由原RDT owner整合当前职责与关系，状态为integrated_pending_review，尚待TaskCommit及独立committed Review。固定前驱Git a72981db56d2070d8140b468cab3a97ae82effd3；来源、替代范围和本轮未验证边界见[本次追踪](../../requirements-design-test-contributions/850-wording-retirement/traceability.md)。旧观察保留原截止。

#819由原RDT owner在完整实施和真实工程结果后完成final_integration并读回；状态为integrated_pending_review，尚待TaskCommit及独立committed Review。固定before=4f2adef1f7b099f78bb8429e8b8facd66dce3bfc，来源与替代边界见[#819追踪](../../requirements-design-test-contributions/819-issue-review-intake/traceability.md)。以下旧观察保其原截止；本轮实际结果由[#819 Test](../../requirements-design-test-contributions/819-issue-review-intake/test.md)拥有。

#880由原RDT owner在真实 Agent eval、package、分发和工具采用后完成整合与读回；状态为`integrated_pending_review`，尚待TaskCommit及独立committed Review。固定前驱 Git `76198a53b4da989b66d2e5f135ff4d2b703ca3cf`；实际结果见[#880 Test](../../requirements-design-test-contributions/880-issue-responsibility-acceptance/test.md)。

Identity：`RDT-TST-ISSUE-CONTENT`；状态：`current`。导航别名：`T153`、`T153-01..05`、`T880`、`SC880`。原语义 owner：`guru-maintain-requirements-design-test-ssot`。来源为[#153 历史 Test](../../requirements-design-test-contributions/153-issue-content-ssot/test.md)、#818 的实际 old/new、正常返修、分发及目标采用观察，以及[#880](https://github.com/castbox/guru-trellis/issues/880) AC1–AC2。

本单元由原 RDT owner 在 #818 批准 Planning、实际实现及工程结果完成后，于 `codex/818-issue-minimal-sufficiency` 的 final_integration 实际整合。整合前重读真实目标、适用来源及必要关系，写后逐项 readback；整合状态为 `integrated_pending_review`，尚待 TaskCommit 与独立 committed Review。该事实不产生 Check/Review pass 或 Task Completion。原基线为 Git `fd0ee32618433a92ae934e29afb5b72e7136b4f7`；本次来源及精确替代范围见 [#818 贡献](../../requirements-design-test-contributions/818-issue-minimal-sufficiency/traceability.md)，普通当前读取无需拼接提案。

本单元承接 `.109` 测试入口所连接的 Issue 内容测试策略及历史身份，不迁移其余继承范围。规则正文仅由 [canonical Issue 内容规范](../../../trellis/skills/guru-team/packages/guru-clarify-requirements/references/issue-content.md)维护。行为、机械分发、代表安装和外部结果分开；知识整合不产生质量或整体验收通过。

## 保留的测试责任与历史观察

| 身份 | 策略与原观察边界 | 对应责任 |
| --- | --- | --- |
| T153-01 | 修改前通过真实原入口调查既有能力，区分已有可用行为与本次差额。#153 曾实际得到草稿 `ready`，只证明当时正向链可用。 | R153-01；D153-01 |
| T153-02 / T153-03 | 从当前来源执行原写作、完整正文审核、必要修订和适用回读，核来源、条件、局部语言范围及只读边界。#153 的 V1–V7、#619 创建/修订及缺失恢复均为该次历史结果。 | R153-02/03/04/05；D153-01/02 |
| T153-04 | 用真实 preset writer 核完整 package、声明平台、引用、reapply、用户保留与 sidecar；分发通过不证明平台 Agent 行为。#153 具体次数、耗时和首次设施错误保留历史。 | R153-03/05；D153-03 |
| T153-05 | 在代表目标由原 tools owner 完成匹配安装、重应用和实际 readback，核 Task/session、配置、native 入口、installed 和 drift。#153 的 local_candidate 成功不证明正式 source lock。 | R153-05；D153-03 |

全部 #153 原始事实和当时未验证边界保持在 [历史 Test](../../requirements-design-test-contributions/153-issue-content-ssot/test.md)。这些固定案例与外部对象不成为后继任务的普遍执行义务，也不能作为 #818 新行为或新安装已经通过的依据。原 T153 身份继续检索策略与历史，当前 #818 结果由下列 T818 身份单独承担。

## #818 策略与当前观察

### T818-01 / SC818-WRITING：实际写作与修订

使用原 Clarify 入口和已有简略/修订示例的等价正常请求，区分原始要求、未采用建议和当前草稿。验收侧核完整输出是否收敛无依据要求及派生义务，同时保留同源保护和真实适配；被测 Agent 不取得预期 Finding。旧版无需先失败，不把示例或静态文本比较当真实写作证据。

旧安装首轮已实际指出“全平台保障”草稿中的审计落盘、渲染注册表、固定设备/样本及后续 Issue 义务与来源冲突，并查明 source/installed JSON 形状不同。实际完整修订稿保留 JSON 模式兼容和退出码，摘要采用同一次 validator 结果。首轮语义观察当时缺少 upstream DTO，没有伪造正式 blocked/pass/ready。

新安装上的首次等价请求已真实执行，未读取 #818 规划、canonical 新方案、RDT 提案或旧观察修订。首次完整修订删除了上述扩张并保留原 JSON/退出码、同一次结果和只读保护，但仍加入“未传 --json 即显示摘要”和“摘要必须展示模式统计”两项未由原请求选择的要求。主协调器读取完整稿后识别这两项残留；现有统计不自行授权展示义务，摘要启用机制应留原规划。首次稿及其已取得结果保持原样，不改称首次无遗漏。

同一 run 的后继正常返修已完成。最终完整稿撤去两项无来源要求及派生验收，保留 source/installed 两个真实入口、同一次原 validator、各 mode JSON 兼容、原退出码、只读及失败诊断责任。主要结果的验收在前；配额、审计、渲染注册表、自动修复和后续 Issue 义务没有进入最终稿。启用方式和排版明确交原规划 owner，统计字段只保留为原 JSON 兼容事实。该稿仍是尚未实现摘要功能的需求，不能把样例未来功能验收写成通过。

### T818-02 / SC818-REVIEW：四原职责及正式结果

通过原 Wording/Readiness 审核同一未完成草稿及修订稿；Create Issue 只做创建前原语义核对并停在外部写入前。审核者独立读取完整正文和来源，分别说明多余要求、必要遗漏及适用重审结果。scanner 命中、维度字段和上游通过不替代判断。

旧安装实际公共链为 `baseline_ready → context_ready → clear → pass → ready`，各原脚本退出码为0。Wording 对完整修订标题/正文完成 scan 和语义判断，Readiness 完成十维；Create Issue 核对实际 ready 的内容身份及当前 duplicate 查询，但未 invoke 创建。该结果是一个 Agent 在原职责内的真实执行，不证明多个独立 reviewer、其他平台或新安装行为。

新安装首次语义观察保留在 Clarify 修订之前。首次 Wording 后补执行 scan/record/check，当时缺少正式 Clarify 前序，没有 public invoke；首次 Readiness 的缺 clarity 回送经过 record/check，但 public invoke 在 `stdout.transition.candidate` 返回 `schema_mismatch`，没有正式出口。该现存路径已由原协调器判定不进入 #818 的 Intake runtime/I/O 改动范围；此处只保留本轮出口与证据边界，不产生本项修复、测试或后续放行义务。

随后真实原链完成 Clarify `refresh_context`，再经 Sync/Discovery、Clarify `clear`、Wording `pass`、Readiness `ready`，Create Issue 完成写前核对。首次完整修订仍含 T818-01 所述两项要求，说明该轮原审核漏检，不能将 formal ready 描述为无遗漏。新链另有一次 Discovery authoring 使用旧 selected_ref 导致 `stale_identity`；执行者以实际 Sync 输出完整重建本 owner 结果后成功，没有改 producer 或把失败冒充通过。

正常返修后，原 invoke 实际依次返回 `refresh_context → baseline_ready → context_ready → clear → pass → ready`，均退出0。Create Issue 再次独立核对完整实际标题/正文、当前前序和 repo/duplicate，但未调用创建 invoke 或 record-plan。已核对最终完整稿、原 formal stdout、写前核对和 provider 连续性；20份 provider 正文未变，返修没有修改 canonical/installed。该结果证明本次受支持返修和原 Gate 能形成符合来源的最终正文；不证明首次盲测无错、多个独立 reviewer、普遍性能改善或其他平台行为。

### T818-03 / SC818-DISTRIBUTION：真实 writer 与回归

`test_issue_content_distribution.py` 通过真实 writer/reapply，覆盖完整 installed 和22个声明平台的受影响正文、示例、四入口/三个合同、来源依赖、用户保留及零 sidecar；本轮通过，耗时188.944秒。

共同规范有真实差额，因此运行 `test_review_sufficiency_distribution.py`。首轮八个 subtest 因旧固定 loader 措辞断言失败：recovery-only 的原 Check 仍要求加载规范，但不使用被正则锁定的句式。经原 implementation_discovery 接纳此验证修正后，仅删除固定措辞/命中断言和重复 spec 读取，保留十二 consumer 的完整 installed/platform 字节、provider spec/manifest、引用、reapply、用户内容和 sidecar 检查。原完整测试重跑通过，耗时53.922秒；没有改 Skill 迎合测试，也没有增加关键词规则。

本轮采用实施 owner 已执行的 source package43/command126、upstream ownership、394个 Python 文件内存语法、Task context validation 及 diff 格式通过事实。这些事实与当前无脚本运行逻辑变化相符，只提供其各自层级证据，不证明 #818 Agent 方法效果或完整安装矩阵。

### T818-04 / SC818-ADOPTION：本 checkout 的匹配采用

原 `guru-upgrade-tools` 从完整 matching canonical candidate 完成本目标 preview、prepare 和 invoke，实际返回 `tools_upgraded`，版本为 `0.7.0-guru.8`。执行 owner 已回读33个内容投影与 frozen source 一致，声明平台为 Claude/Codex/Cursor；manifest 的 new_copies 和 managed_backups 均为空，3,345个 Task/session/配置文件比较无变化。该事实来自原安装执行者的实际终态与 readback，不声称由本 RDT owner 重新安装。

同一操作随后按原 installer 的 `tools_only=true`、冻结 public plan 和同一 upstream_ref 完成 reapply，没有 prepare 或创建第二操作。skill/overlay 均为 `ok`，installed validation 返回0，new_copies/managed_backups 仍为空。最终 source/installed package 验证均通过，source 为43 packages/126 commands，installed errors=[]。dogfood drift、其内 upstream ownership 与声明平台/native root 检查通过，workflow/platform/spec 与 canonical 一致；目标自身 resolver 可执行，native continuation 返回0。

reapply 后再次比较3,345个 Task/session/AGENTS/配置文件，differences={}；原 tools owner 通过同一 complete checkpoint 完成 peer/common pointer 与 physical write isolation 校验。原 Delivery current 仍为同一 key、implementing，原 planning accepted 不变。上述命令均实际退出0，V4 的本目标采用验证已完成；新安装行为另由 T818-01/02 记录，`formal_fork_source_lock` 保持未验证。

## 证据定位、停止条件与未验证范围

本轮观察绑定 TaskId=`818-issue-minimal-sufficiency`、generation=`0`、DeliveryId=`8d34df6b-a0f0-4066-9dfd-c1e2fb7d354b` 和 Git 基线 `fd0ee32618433a92ae934e29afb5b72e7136b4f7`。观察截止于本次 final_integration 前已完成的原安装/reapply及新行为正常返修。真实结果由执行者回报，本 owner 已核对旧首轮/修订报告、新首轮及后继完整稿/报告/正式出口/写前核对、两项分发终态及最终 reapply/source/installed/drift/continuation/Delivery current。临时原始日志保持其原观察，不把运行目录或逐轮 scan 搬入长期证明账本。

本轮分别提供 #818 AC1 的实际写作/审核/正常返修证据和 AC2 的分发/本目标采用证据。主协调器完整复核最终正文后确认 engineering_ready；该事实不是 Check/Review pass。现有证据足以进入本次原文档整合，不追加没有具体问题的实验。未执行正式 GitHub 创建/正文修订及其 live readback、其他平台实际 Agent、完整多平台升级/Release 矩阵、formal Fork source-lock、正式发布或业务仓采用。原创建 executor 本轮无差额，不为补证据制造外部对象。TaskCommit 与独立 committed Review 尚未发生，文档整合不证明 Task Completion。

## T819-01 / SC819-COMMENT：评论生产与读回

从原Create/Clarify入口验证实际评论内容与本次覆盖/结论/未决一致。Create的完整草稿审核、正式内容一致读回、评论发布/读回和created终点顺序必须被实际executor测试观察；Clarify局部覆盖不冒充全审，POST/PATCH对象和readback一致。隔离gh替身只证明执行层，不宣称live成功。对应R819-01、D819-01。

## T819-02 / SC819-RECOVERY：只读与同对象恢复

纯只读Clarify零comment mutation；本次发布/更新结果不明时先沿原owner找回唯一已成功对象，不重复Issue或评论。Create部分完成/输出丢失与Clarify原source_action恢复分别观察，不借人工改hash/state构造排除场景。实际GitHub创建/评论的目标和payload先明确，live readback与mock分开；没有外部执行就保持未验证。原Readiness消费及三补审/来源/安装证据见local-fix-intake的T819-03/04/05。

本次实际结果由[#819 Test](../../requirements-design-test-contributions/819-issue-review-intake/test.md)单写。#153/#818的旧案例、失败、未验证边界保原截止；本提案不把新评论或分流机制宣称为既有已验证能力。

## T850-01 / SC850-CONTENT：实际有界语义审核

实际Agent经Clarify standalone_wording_review审核正常草稿与完整来源，指出义务弱化、条件/返回遗漏或验收不明，标位置/影响/原修订owner；预期不入被测上下文。原writer正常返修后再审，保首稿/首错；合法建议/default/quote/history/literal不因词面阻塞。必要来源缺失实际blocked。显式文件经review-change explicit_files/wording_only捕获并审核完整Markdown，含Git未变文件；核snapshot、正式invoke和无对象/Task/session写入，不以进程exit0代替判断。对应R850-01/D850-01。

## T850-04 / SC850-ADOPTION：匹配采用及退役

原tools owner安装/reapply后读回resolver、installed/native、三平台bytes/mode、退役资产、sidecar及Task/session/配置/peer。普通模式偏差保原观察及恢复，不手改manifest/checkpoint，不把准备当成功。源码、Agent、安装、外部层分开；formal_source_lock、完整Release矩阵与未执行外部效果保持未验证。对应R850-04/D850-04；实际观察由#850贡献test.md单写。

## #868 本次整合与关系

原RDT owner在批准规划、实际实现及真实工程结果后，于固定前驱Git `b85ea7bdf80db97ba8aceb1298dd61ed5f1ebeec` 的Task隔离checkout完成final_integration和读回。状态为`integrated_pending_review`，尚待TaskCommit及独立committed Review；不产生质量或Completion通过。来源和替代范围见[#868追踪](../../requirements-design-test-contributions/868-issue-acceptance-boundary/traceability.md)。既有来源、完整条件及旧观察截止保持。

## T868-01 / SC868-WRITING

R868-01/02 → D868-01/02。以两个目标及混合候选的正常请求，经原Clarify形成完整正文。独立核必要结果、工程证据、重复义务与合法技术承诺；保留首次输出及普通返修，不以条数证明精简。

## T868-02 / SC868-CONTINUING

R868-02/03/04 → D868-02/03。真实原owner首次创建前核最终稿，不合规先修订；后续独立/恢复审核面对跨界E2E、层级叠加、改名风险与真实内部条件/明确联合交付，核本轮输出、完整postimage、原出口和动作顺序。既拒绝扩张又保实际缺口。预期不传给被测Agent，不以exit0或预填pass证明行为。provider替身与live效果分开。

## T868-04 / SC868-ADOPTION

R868-02/03/04 → D868-02/03。现有Issue-content和review-sufficiency分发测试执行真实writer/reapply、声明平台、用户保留及sidecar。原tools owner核resolver/installed/native/drift/mode及Task/session/peer保留；local_candidate不证明formal_fork_source_lock。不扩完整矩阵、Release或外仓采用。

实际观察由[#868 Test](../../requirements-design-test-contributions/868-issue-acceptance-boundary/test.md)拥有：真实创建链完成完整草稿精简、原clear/ready和创建前核对；后续原native审核拒绝扩张并复用E1/E2，只补E3；分发及本目标采用已完成。外部GitHub写入/读回、正式source-lock、完整安装/Release矩阵未执行。原生方法投影T868-03见[验证方法测试单元](behavior-validation-method.md)，不将静态传递或安装结果代替行为。对应R868-01..03、D868-01/02及跨阶段R868-04/D868-03。

## T880-01 / SC880-NATIVE：真实 Agent mixed scenario

R880-01..05/07 → D880-01/03/04。现有 `standard-intake-authoring-acceptance-boundary` native case 使用更新后的 mixed source，预期和 grade 不进入被测 Agent。实际 run 在 323.399 秒后返回 `ready`；完整 Clarify/Readiness owner results、command receipts 与 public output 经独立读取后，两条 semantic assertions 均通过并由原 runner 正式记为 `passed`。结果保留组件、CLI、目标 runtime 4.2 与业务配置更新/revision，拒绝共享 test 部署、服务部署、消费方 E2E 及重复 CLI 场景。

## T880-02 / SC880-PACKAGE：eval 发现与合同

R880-07 → D880-04。managed Python 执行 `guru-review-change-request` contract/runtime 27 tests 通过；source 与 installed eval discovery 均识别该 case，corpus digest 一致。该证据只证明 package 与传输合同。

## T880-03 / SC880-DISTRIBUTION：真实 writer/reapply

R880-06 → D880-04。`test_issue_content_distribution.py` 通过，189.574 秒；`test_review_sufficiency_distribution.py` 通过，67.845 秒。覆盖声明平台字节、`acceptance-boundary` 示例、owner 引用、用户文件保留、reapply 与零 sidecar。

## T880-04 / SC880-ADOPTION：本 checkout 受管采用

R880-06 → D880-04。原 `guru-upgrade-tools` 以 local_candidate 和冻结 operation 返回 `tools_upgraded`，版本 `0.7.0-guru.10`，recovery ref `53e33269-ca2f-47f2-9330-7a9173877f6d`，保留 `formal_fork_source_lock` 未验证。目标 installed validation 通过 42 active packages、123 commands、9,938 managed files，conflict/sidecar 均为 0；source validation、dogfood drift、ownership 与 native continuation 通过。3,370 个 Task 文件、现有 config/AGENTS bytes/mode 与缺失 session 状态保持。

## T880-05 / SC880-ENGINEERING：定向工程完整性

Task context validation 通过（13 implement / 11 check）；404 个 Guru Python 文件内存语法检查、shell 语法、marketplace/affected JSON 与 `git diff --check` 通过。长文注入和 code-file context warnings 保留为非阻塞提示。

## T887-01 / SC887-AGENT

以相同只建单材料和 #887 的当前 Issue 为对象，通过 Codex 标准入口成对观察。记录进程时限、首个可审阅结果、实际阶段调用及重试。创建预览停在确认处，进程内等待用户时间为零。对应 R887-01、R887-02。证据与环境限制见 [#887 实测](../../requirements-design-test-contributions/887-issue-entry-streamline/test.md)。

## T887-02 / SC887-REFRESH

从真实 Skill wrapper 发起两类独立审核，验证同一 Issue 的正文或讨论变化触发重审。以受控 GitHub CLI 替身验证写前查重过期、同内容继续、写入回读及评论响应丢失后的同对象恢复。此处的写入证据限于实际包装器与有状态替身。正式已有 Issue 的开工场景继续依源码测试覆盖。对应 R887-01..03、D887-01/02。

## T887-03 / SC887-ADOPTION

运行源码与安装合同校验、平台投影、sidecar 和 drift 检查。记录完整工具更新的实际结论。普通任务验证范围以本轮入口为准。对应 D887-01/02。

## T986-01 / SC986-CLEAN-ISSUE：Issue 热区铁律、封闭 Schema 边界与 22 平台分发回归

R986-01 → D986-01（第 0 代前驱 `main@b87c24257461109d611225a2159049a0890bf759`；第 1 代后继纠错前驱 `main@4dcaa4503e0f5c84ff35509ba4c00185c56a34ed`，状态 `integrated_pending_review`）。第 1 代在隔离工作树经 `guru-upgrade-tools`（`install` + `local_candidate`）同步后，`guru-create-issue`（18/18 `OK`, 0.036s）、`guru-clarify-requirements`（39/39 `OK`, 36.463s）、`guru-review-change-request`（27/27 `OK`, 1.670s）、`test_stage0_fixtures.py`（10/10 `OK`, 148.439s）、`test_issue_content_distribution.py`（22 声明平台真实 writer/reapply，170.145s `OK`）及 `SC05`/`SC06`/`SC09`/`SC10`/`SC12`/`SC13` 真实封闭 Schema 与语义边界核验全部通过（确认 `issue-review-owner-2.0.schema.json` 严格拒绝额外 `findings`/`scope_conclusion`/`ai_review_gate.reviewer`、`advisory` 候选设计不升格为 `design_constraint` 且保留证明自身承诺必需的最小集成/环境验证）。历史与后继记录分别见 [#986 测试记录（第 0 代）](../../requirements-design-test-contributions/986-design-iron-laws/test.md) 与 [#986 测试记录（第 1 代）](../../requirements-design-test-contributions/986-design-iron-laws-gen1/test.md)。

## T1043-01 / SC1043-ISSUE：入口、分发与内容判断

对应 [R1043-01](../../requirements/current/issue-content.md) 和 [D1043-01](../../design/current/issue-content.md)。用 test_no_task_breadcrumb.py 观察四平台 SessionStart 及 Claude、Codex、Antigravity 每轮注入的读写路由与加载顺序。用 test_issue_content_distribution.py 检查真实安装和重应用后的正文、审核与规划引用、用户文件和冲突副本。

内容走读时，以已知函数、行号、枚举值及空值分支的缺陷为输入。建单须能还原因果和单测，集群建索引仅留末尾备忘。只读复审无问题时不改写。直接修改纠正错误字面值，规划不执行备忘。另核短单裁剪和明确联合交付，防止误删原承诺。注入、分发和走读不能证明每个模型都按要求操作。

本单元依据 [#1043 来源和替代范围](../../requirements-design-test-contributions/1043-issue-content/traceability.md) 整合。提交前状态为 `integrated_pending_review`。

本批本地验证覆盖四个 Skill 包 106 项、Stage 0 夹具 10 项、入口 4 项及分发 1 项，均通过。源包、安装包和 dogfood 漂移检查通过。采用 local_candidate，未验证正式来源锁、完整升级矩阵或外部仓采用。另查手动 Git 合同时，包数量与 TaskCommit 引用两项断言在固定前驱和本批均失败，未计入上述结果。
