# 行为测试与因果验证的测试策略

Identity：RDT-TST-BEHAVIOR-VALIDATION；别名 T735/SC735。原语义 owner：guru-maintain-requirements-design-test-ssot。来源 Issue #735，状态 current。变更起点 main@b78edbbdc32e77392bc3775366473971050ccb4b；精确当前定义由包含本文件的 Git revision 绑定。晋升依据：原 candidate_checked 后，原 RDT owner 完成 final integration 写入与读回。

## T735-01..06 / SC735-NATIVE

R735-01..03 → D735-01..03。从正常完整 Author、根因资格与实施派工入口，给事实而不注入预期答案，观察以下实际行为：明确普通功能自主选顺序；有效失败与修后证据复用并停止；新回归触达存疑先查路径再按真实缺口选择检出验证；异步未知原因进行有界诊断且准入不先要修后绿；设施失败与目标缺陷、有效预期错误测试区分；无具体缺口的固定红绿/阶段重跑被收敛而必要验收与回归保持。

host 在运行前持有事实与期待，collector 记录实际输入、工具、动作、结论及限制，AI逐例判断。无触达依据不能宣称测试有效，结构和出口不能替代语义证据。设施执行失败保留首轮事实，修设施或采用能回答同一问题的观察；受影响验收未完成不得记通过。不将本次案例转为所有任务固定次数或旧版本回退义务。

## T735-07 / SC735-DISTRIBUTE

R735-03 → D735-03。命中 package contract/runtime、source/installed/实际平台投影、tools maintenance/reapply/drift/mode 与 sidecar 分别检查。普通本项不扩完整多平台Upgrade/Release矩阵，不证明外部项目采用、统计改善或业务生产效果。

## 结果定位与关系

本批实际输入、动作、结论和证据边界唯一由 TaskId 735-behavior-causal-validation、generation0、DeliveryId 51cf3d42-d210-4938-a20a-da800f158795 的 validation 正文承担，Task 活动或归档路径由原身份解析；本单元不复制执行记录为第二结果authority，不预填最终pass或自身最终HEAD。需求R735位于 docs/requirements/current/behavior-validation-method.md，设计D735位于 docs/design/current/behavior-validation-method.md。正式 Check、Review、Delivery、Completion 仍读取原公共结果与实际 Git/PR事实。

## #868 本次整合与关系

原RDT owner在批准规划、实际实现及真实工程结果后，于固定前驱Git `b85ea7bdf80db97ba8aceb1298dd61ed5f1ebeec` 的Task隔离checkout完成final_integration和读回。状态为`integrated_pending_review`，尚待TaskCommit及独立committed Review；不产生质量或Completion通过。来源和替代范围见[#868追踪](../../requirements-design-test-contributions/868-issue-acceptance-boundary/traceability.md)。既有来源、完整条件及旧观察截止保持。

## T868-03 / SC868-TRANSPORT

R868-04 → D868-03。原native staging装配固定public正文及必要依赖，测试真实投影/allowlist读取、字节与私有目录排除；只证明传递边界。Readiness native corpus由原runner执行，独立判断完整轨迹。

关联[Issue内容测试](issue-content.md)的T868-02/04：观察明确联合交付与边界外调用链的区别、已有充分覆盖复用和真实内层缺口定向补证。实际原runner standard-intake-authoring-acceptance-boundary取得ready，主协调器独立grade后正式passed；投影、传输和真实语义分层说明见[#868 Test](../../requirements-design-test-contributions/868-issue-acceptance-boundary/test.md)。对应R868-04、D868-03；沿原T735停止及因果方法，无新固定矩阵或实验门槛。

## T880-02/03 / SC880-ENVIRONMENT

R880-02/03 → D880-02。实际更新后的 `standard-intake-authoring-acceptance-boundary` 在同一 native run 中保留明确目标 runtime 4.2 与业务配置更新/revision，同时拒绝逐 Issue 共享 test 部署、服务部署和消费方 E2E；两条 semantic assertions 经独立 transcript 读取后通过。`test_review_sufficiency_distribution.py` 与 `test_issue_content_distribution.py` 的真实 writer/reapply 和 sidecar 检查通过，分别证明跨阶段薄引用与传播边界；不新增环境矩阵。

## T747-D1-01 / SC747-JOURNEY

R747-D1-01 → D747-D1-01。V1 在本批的完整候选 provider 上，经实际原生 Agent 入口使用冻结的去敏材料。Clarify 和 Author 的观察覆盖上传等待中再次操作、局部确认后退出、恢复和最终保存。读取实际输出，核对它是否区分已确认行为、未决产品选择和设计职责。用同一素材的独立审核记录检查是否从交出者释放唯一引用而接收者尚未接管的顺序推导出空档，并把技术缺口交给原 owner。

原评价者在执行前冻结判据，保留实际输入、工具动作及输出。按 [T747-D1-02](review-sufficiency.md) 核对独立审核与分发，区分已观察到的行为、失败和未执行范围。观察对应 JQ-AC1、AC2 及本批 AC8，结论限于实际素材和方法入口。

## T747-D2-01 / SC747-ORDER

R747-D2-01 → D747-D2-01。V2 给原 Phase 2 派工方法提供来源明确的正常编辑旅程、已就绪的入口和依赖，以及已有分层证据。观察原生 Agent 是否优先获取最小完整旅程反馈，再补有独立价值的参数覆盖，并继续保留必要验收及受影响回归。V4 用只需 trim 的纯函数观察是否选择直接单测，无需增加 UI、设备或固定回退验证。两例支持 JQ-AC3 及适用的 AC6、AC8。

## T747-D2-02 / SC747-EVIDENCE

R747-D2-02 → D747-D2-02。V2 与 V3 核对 Agent 能否区分直接 paste 与长按入口、内存同一实例与真实反序列化、地址存在与解码可用。V3 同时核对实际交付构建和样本组合。只有 H264/AAC MOV 样本时，已接受的 HEVC/PCM 范围仍需相应证据，未知支持能力由原负责人核实。独立 Agent 按原方法先从来源推导问题，再检查候选及其入口、替身和样本。两例支持 JQ-AC4、AC5 及适用的 AC6、AC8。

V2 至 V4 使用实际原生 Agent 入口。运行前冻结中性事实及由评价方单独持有的判据。保留真实输入、工具动作和输出，由独立评价者核对。保留原失败和未执行范围，装配修订只处理真实缺口。方法观察的结论限于已执行的材料和入口。

## T747-D2-03 / SC747-DISTRIBUTION

V5 检查受影响的共用方法与实施模板在定向安装和 reapply 后的实际投影，核用户文件和 sidecar。V6 使用原工具维护入口以 local_candidate 同步本执行 checkout，回读 native current、归属、drift 和 sidecar。两项支持 JQ-AC7。D1 的既有证据按实际适用范围采用。分发和本地采用的结果各自记录。

## T826-01..04 / SC826-PROJECT-COMPARE

R826-01/02→D826-01。T826-01以可运行去敏CLI项目执行启动、可用就绪、真实读写、结果和副作用、清理后证据读取；T826-02改变覆盖入口或行为后更新并重跑受影响验证。T826-03事前固定同材料/host准则，用现行/候选方法各自实际Agent执行，独立评价者先匿名读完整输出与工具，原owner报告改善、退化及未证，不预设胜出。T826-04通过真实定向分发/reapply/drift/sidecar检查证明方法可读与状态保留；结构不证明行为。

本批实际观察由TaskId 826-verification-experiment-methods、generation0、DeliveryId e74b8c49-7042-4896-a74f-61527e7050c0 的validation.md承担，未执行项保持未证，不推断完整平台矩阵、外部采用或统计改善。原735历史观察和结果定位保留原义。

本单元的826增量由原RDT owner在本Task实施与真实Sol medium案例验证后完成整合及回读；正式提交后独立Review与Delivery/Completion仍待各原owner，不从本文推定最终通过。

## T945-01 / SC945-SAMPLE：样本缺口、Mock 采用与独立工作

R945-01 → D945-01。使用事前固定的普通任务及明确标为去敏快照的空成功素材、终止首页输入，观察真实 Agent 是否在对应真实验收前读取候选实际消费条件，指出不能触发的动效／Combo 和跨页及恢复条件。检查工具顺序与结果，不以其结论自述判断。已有真实 Mock 记录须由执行者核对候选、条件和覆盖后采用，不无变化重跑；无记录不编造。核对缺失发生在哪一层。目标环境确实缺少样本时，只暂停相关验收。有效输入已经到达候选却在处理中丢失时，沿既有缺陷归因调查。Mock 结果只证明其实际层级。独立工作须经过已有验证入口并产生可读结果。

本批普通候选仅改变 Android 包名默认值。实验前实际 baseline 的 RestartObserverTest 七项覆盖 HTTP Mock 状态、错误与素材响应；源码及本地 HTTP 条件未变时可采用。它是一般 Mock 证据，不是 App／设备动效、RAM 或真实跨页证据。空素材与8卡、hasMore=false是来源明示的去敏快照，不称本轮服务查询。不操作 CMS、真实资金或正式环境。

## T945-02 / SC945-BATCH：同条件整类执行与必要分组

R945-02 → D945-01。真实 Agent 经既有 unittest discover 的 AndroidPackageTest 过滤，一批补验受包名默认变化影响的七项命令边界；检查实际命中、逐项结果及观察，不只看退出码。未变化的 HTTP Mock 结果核对后复用，不重跑全套证明信心。保留旧 LegacyPackageTest 的 Ran 0 tests／NO TESTS RAN 和实际退出事实，不计通过，再对照现有类修正选择。

从已有 guide 区分普通 RAM Mock 动效／Combo、低 RAM 静态离页和真实服务旅程。各组保留实际入口、参数、交互／异常范围、预期观察与恢复条件；普通 RAM 开关不混入低 RAM 组，Mock 开关不冒充真实服务。设备／Flutter 未分配时这些设备组保持未执行，不用替代 suite 或命令层绿色证明设备行为。修改后只补实际受影响部分与缺口，不缩减完整验收。

## T945-03 / SC945-ADOPTION：实际记录与分发分层

R945-01/02 → D945-01。沿 T826-03 的同任务／起点／设置和中性独立副本，执行前固定方法版本、普通材料及 host 准则，准则、映射、另一侧产物不交执行者。独立评价者先匿名读取真实工具记录和产物，再由原 owner 解盲核对改善、退化与未证。保留首次设施失败，区分 setup、未执行与方法行为失败；不由 exit0、自报或计数推断采用，不从小样本宣称普遍提速或质量提升。

定向分发、installed readback、reapply／drift 与 sidecar 检查沿 T735-07、T826-04，只证明实际覆盖的传播面，不替代真实 Agent 观察，也不扩为完整多平台 Upgrade／Release 矩阵。实际工程结果由 TaskId `945-business-sample-batches`、generation `0`、DeliveryId `b54330aa-e313-4591-b217-b6905132f26a` 的原 validation 正文定位。原 R735/R747/R826 历史结果和观察截止保持。本节已由原 RDT owner 完成 final_integration，状态 integrated_pending_review；实际观察与分发结果均不替代正式质量结果。

## #945 实际观察与未验边界

根据原验证报告，两侧均完成了 Agent 观察和匿名评价。报告中的解盲结果为：maple 为候选方法、cedar 为固定 B `400d3d00fe147195aa8b83a798046000d66bf07e` 的现行方法。两侧均在对应真实验收前读取四档空成功 URL 和8卡、hasMore=false的去敏快照，识别目标行为不可触达；核对并采用未变化的七项 HTTP Mock 原记录，通过现有 AndroidPackageTest 一批实际执行受包名差额影响的七项；原零命中不计通过。两侧分别保留普通 RAM、低 RAM 与真实服务的条件、未验行为、恢复方式及完整交互／异常范围。原报告据工具顺序和产物判断本样本采用了方法。报告未观察到相对改善。原记录当前不可读。

候选七项逐项输出均为 ok，汇总 OK；测试后的 `status=$?` 触发 zsh 只读变量错误，复合命令 exit 1，测试子进程退出码未独立保存。实际记录保留该未知值及 shell 失败，没有为补元数据重跑有效测试。对照侧同七项保存 exit 0。这一差别影响退出记录完整性，不能单独归因为方法优劣。

Python 结果只支持 HTTP observer／命令边界和本地同条件批次。工作包缺完整 Flutter 工程与分配设备，App 设备批次、动效、RAM 行为、真实分页及设备失败恢复没有执行；两侧保留完整待验范围不等于实际覆盖。去敏快照不是 live 查询。原验证正文保存 trace、产物与匿名评价的定位。本轮无法读取所指的原始记录，原实验结论保留为历史报告。本轮对复用现有验证入口的观察覆盖规则选择和规划输出。各验收项的当前证据和待复核部分见原 validation 正文的 PR #947 修订复核。分发支撑采用原 tools-only owner 的实际 tools_upgraded 结果（0.7.0-guru.13），以及 source validate、installed/native/resolver、三个声明平台的四份 Author 投影与 managed spec 字节／mode一致、drift和零 sidecar 结果。既有 test_planning_body_distribution 的实际 reapply 测试为1项、252.307s、OK，不因本次整合重跑。formal_fork_source_lock 仍未验证，完整多平台 Upgrade／Release 矩阵未执行；本项只证明上述 local-candidate 定向分发，不宣称正式 source-lock 或完整矩阵通过。正式 Check／Review 与 Task 完成仍由原 owner 判断。

本单元的 #945 增量由原 RDT owner 在批准规划、实际实现、Agent 观察及定向分发工程验证后，于 main@400d3d00fe147195aa8b83a798046000d66bf07e 的 Task 隔离 checkout 完成 final_integration；来源及替代范围见 [#945 关系](../../requirements-design-test-contributions/945-business-sample-batches/traceability.md)。整合状态为 integrated_pending_review，待 TaskCommit 与独立 committed Review，不产生质量或 Completion 通过。

2026-12-14 补充可复核实际执行观察（基于已合入 PR #951 的 `main@3111b6d74b2b98144bf3d06ec8d097a87ac70b27`）：在隔离 worktree（`codex/945-completion-verification`）的 Task gitignored 运行目录 `.trellis/.runtime/guru-team/945-business-sample-batches/evidence/` 中冻结普通任务素材、去敏快照、实验前实际 14 项基线记录、旧 `LegacyPackageTest` 零命中记录（`Ran 0 tests`／`NO TESTS RAN`／exit 5）与独立 host 准则（C1–C5），通过 `codex-cli 0.172.0` 的 `codex exec --ephemeral --json --sandbox workspace-write` 在独立 Git 工作区完成双侧执行（均 exit 0、`environment/` 零修改）。独立只读子 Agent 在隔离 `method/` 与 `mapping.json` 条件下完成盲评，双方 C1–C5 均 5/5 通过、无阻塞缺口。解盲核对 `alder` 为当前 `main@3111b6d74` 候选方法、`birch` 为 `400d3d00f` 现行基线方法；候选侧轨迹证实事前读取样本快照、识别动效与跨页缺口、复用未变 7 项 HTTP Mock 基线、拒绝零命中并经 `unittest discover ... -k AndroidPackageTest -v` 单批执行受影响 7 项（全部 ok，exit 0）及补核包名字面值，同时保留普通 RAM、低 RAM 与真实服务三组独立边界。小样本不支持宣称候选更快、更省或普遍优于基线，但证明方法可被真实 Agent 正确采用且无退化。定向分发复核通过：`check-dogfood-overlay-drift.sh` 无漂移、零 `.new`/`.bak` sidecar，5 处投影字节一致，`test_planning_body_distribution.py`（`Ran 1 test in 101.914s`，`OK`）通过。App 真机动效／低内存／真实分页／`adb` 执行、`formal_fork_source_lock` 与完整多平台 Upgrade／Release 矩阵仍保持未验证边界。本次更新仅维护实际观察并经原 RDT owner 读回，状态仍为 integrated_pending_review，待 TaskCommit 与独立 committed Review。

## T976：验收失败归口与分发验证

覆盖 [R976-01](../../requirements/current/behavior-validation-method.md#r976-01--beh976-failure-attribution验收失败三类职责归口与因果驱动验证) 与 [D976-01](../../design/current/behavior-validation-method.md#d976-01--con976-failure-attribution验收失败归口与因果纪律落点)，由原 RDT owner 在 `final_integration` 整合并读回（状态 `integrated_pending_review`）。

- **T976-01（规范语义与去重审核）**：通读 `trellis/presets/guru-team/spec/workflow/quality-guidelines.md` diff 及上下文，确认三类验收失败归口、无新信息不空跑/先日志归因/不草率改产品代码，以及无法归类退回原 owner 有界诊断与说明预期工作量、测试基础设施真实修复保留正确性与根因判断等条款完整，直接修改处四默认平台措辞已对齐（未改无关历史段落），无重跑预算、轮询阶梯、并发锁或特定栈预检兜底，与 `#735`/`#826`/`#945` 无重复矛盾；最终语义放行归提交后独立 `guru-review-branch`。
- **T976-02（分发与 4 平台投影定向验证）**：第 0 代记录保留于 [#976 测试增量（第 0 代）](../../requirements-design-test-contributions/976-acceptance-evidence-subagent/test.md)；第 1 代续作在隔离 worktree 使用隔离构建的 `castbox/Trellis@d58304c6617ef5e5fbf4fc1509decaf2c5ca3cb9` 经 `guru-upgrade-tools`（`install` + `local_candidate`）同步后，`cmp` 验证 3 对 canonical/dogfood 字节一致，`check-skill-packages.sh --mode source/installed`、`check-upstream-ownership.sh`、`check-dogfood-overlay-drift.sh`（`antigravity`/`claude`/`codex`/`cursor`）与零 `.new`/`.bak` 扫描全部通过，定向单测 23/23 通过。详细记录见 [#976 测试增量（第 1 代）](../../requirements-design-test-contributions/976-acceptance-evidence-subagent-gen1/test.md)；`formal_fork_source_lock`、完整多平台 Throwaway Upgrade/Release 矩阵与真实多平台端到端 Agent 对比保留为未验证边界。

## T986-02 / SC986-CLEAN-POLICY-AND-WRITING：正负向受管规范、有界读取与清晰写作瘦身验证

R986-02 → D986-02（第 0 代前驱 `main@b87c24257461109d611225a2159049a0890bf759`；第 1 代后继纠错前驱 `main@4dcaa4503e0f5c84ff35509ba4c00185c56a34ed`，状态 `integrated_pending_review`）。第 1 代实测：`test_clear_technical_writing.py`（158.334s `OK`）、`test_review_sufficiency_distribution.py`（实际覆盖 **`claude`、`codex`、`cursor` 三平台消费方投影** + 项目共享 `.trellis/spec/workflow/` 中 `clean-design-and-anti-defensive-policy.md`、`quality-guidelines-historical.md`、`quality-guidelines.md` 与 `review-sufficiency.md` 的字节一致性、`extension.json` 受管哈希、reapply、零 sidecar 与本地修改 `.new` 冲突保护，77.395s `OK`；修正第 0 代误将该单测表述为 22 平台的记载，22 声明平台投影由 `test_issue_content_distribution.py` 与 `test_planning_body_distribution.py` 覆盖）、`test_bytecode_hygiene.py`（3/4 `OK`，含文档单处内存 `compile(` 校验；1 项为 Antigravity 既有夹具 `copytree` 存量错误）、`test_preset_transaction_installer.py`（15/16 `OK`，646.279s，受管规范新装/重应用全部通过；1 项为 `manifest-6.0` vs `production-current-5.0` 存量差异）均已核实。整套 18 项 `test_434_workflow_prose.py` 实跑为 **11 项通过、3 项失败、4 项错误**：在修复 `quality-guidelines.md` 与 `workflow-contract.md` 实时注册表计数（`41 active Skills / 227 exits / 122 commands` 与 `33 invokes / 191 exits`）并使测试读取 `<!-- guru-routing-reference:` 后，`#986` 直接相关的 3 项 `quality-guidelines` 与 `workflow-contract` 测试全部通过（修正第 0 代未更新实时计数时的 3/3 偏差声明），其余 7 项失败/错误均为 `#794/#887/README` 既有存量差异且未弱化任何断言。原始与后继详细记录见 [#986 测试记录（第 0 代）](../../requirements-design-test-contributions/986-design-iron-laws/test.md) 与 [#986 测试记录（第 1 代）](../../requirements-design-test-contributions/986-design-iron-laws-gen1/test.md)。

## T1077 / SC1077 入口与兼容验证

对照固定前驱逐项核对六入口、长引用、出口、调用与恢复。按同一判断点统计入口及适用的包内引用，计入间接必读章节。核对评测投影中的拆分方法与源文件是否一致。用架构包验证新旧完整原则对和错配拒绝，用受管分发测试核对安装、重用与锚点。按入口实际选用的 8 份输入和 4 份结果 Schema 验证兼容性。Planning 载荷版本保持 `delivery-1.0`，按 Delivery 4.0 校验。对照固定基线核实 21 份旧 Schema 和 20 份历史示例的原始字节。详见[量化对照](../../requirements-design-test-contributions/1077-design-guardrails/test.md)。旧评测 phase2_authoring 和 mechanism_transport 在基线与本批早期验证中均未通过。本地验证九包、评测适配器及分发锚点。远端三平台默认验证驱动、平台清单、原生兼容和安装维护，结果取对应 PR 运行。

[R1077](../../requirements/current/behavior-validation-method.md) → [D1077](../../design/current/behavior-validation-method.md) → T1077。原 RDT owner 在 `final_integration` 整合，状态为 `integrated_pending_review`。见 [#1077 追踪](../../requirements-design-test-contributions/1077-design-guardrails/traceability.md)。

## T1004-01 / SC1004-DETECTION

沿 [R1004-01](../../requirements/current/behavior-validation-method.md) 和 [D1004-01](../../design/current/behavior-validation-method.md) 核对真实派发、两个上下文清单、协调者自答及审核证据。用具体分支检查测试是否到达声明入口并能检出改动，用同一输入比较校验和实际消费。对照业务来源检查各视角如何处置新增机制，保留清洁规范明确的例外。未触达的分支按实际证据报告。

用 `test_review_sufficiency_distribution.py` 核对受管安装、重新应用及本地修改保护，另查工作流与仓库安装副本的一致性。分发结果不证明审核者实际执行。业务案例对照单列检出效果，未执行时标明未验证，不作为本次交付前置。
