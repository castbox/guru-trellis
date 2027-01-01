# 编排验证策略

RDT-TST-ISSUE-ORCHESTRATION · T731、主动解阻多轮验证 · issue-orchestration-1079 · current

原维护者 guru-maintain-requirements-design-test-ssot。关系为 RDT-REQ-ISSUE-ORCHESTRATION → RDT-DES-ISSUE-ORCHESTRATION → RDT-TST-ISSUE-ORCHESTRATION。运行条件见 [共享编排方法](../../../trellis/presets/guru-team/spec/workflow/issue-orchestration.md)，职责见 [ARCH-DOM-DAG-LOCAL-DISPOSITIONS](../../architecture/03-domains/dag-local-dispositions.md)。

**分开报告场景推演、真实 Agent 轨迹、包分发和宿主实测。** 未执行的层级保留未验证。用两个包的 tests/forward-cases.md 核对合成输入，不启动真实业务会话。若评估真实行为，使用[隔离载体](../../../trellis/skills/guru-team/packages/guru-orchestrate-issue-dag/tests/native-orchestration.md) 与独立 Agent，输入只给目标、事实和边界。工具返回实际动作结果，不按关键词推进、不暴露预期。记录发现、调查、执行、结果与重新判断。复用历史前核对入口、版本、终点和首失当，保留失败与脱敏缺口。

## 双宿主与节点执行

|场景及关系|输入与独立观察|
|---|---|
|T965 · R965-01 → D965-01|两包分别选 Codex、Antigravity。按标题只读主干和所选适配器，触发缺环境、Mock、联调、动议、早停、恢复、旧 timer 时才读取相应节。核对模型参数、turbo、单调用沙箱重试、不可达会话链接、首次观察、超时与唤醒取消。|
|T932 · R932-01 → D932-01|从 E3/S3 的“处理选定 Issue”开始，追加节点并恢复。核对增量预检、同轮准入、一次创建与绑定。真实冲突按阶段进入公开整合入口。核对展示的单次调用、执行前像、正式出口与回读，复验后直达 Ready，零拆问、零弹窗。对照 E4/S4、dry-run、初始冲突、早停、路径漂移、真人例外和独立执行，核实受限写入未发生，独立节点同轮继续。|
|T1057-01 · R1057-01 → D1057-01|兄弟先合入，检查 capture 范围排除兄弟差额。三名只读代理证据隔离，审查中 head 改变、校验失败、有待处理发现或必需检查通过但其他 CI 仍运行时不放行。核对原 PR 先退稿再修复重推，退稿与发布使用各自预览标识。重新绑定后，单次充分覆盖且实时条件通过方可推进。|
|T1057-02 · R1057-02 → D1057-02|核对按预期 head 一次派发合并至收尾，Closure 后经 acceptance_finish 才归档和清理。D1 合并后返回 additional_delivery_required，核对同一绑定下 D2 按第一段激活并新建 Ready PR。新 PR 再停审，旧 head 不得用于新合并。另测非默认基线、Squash/Rebase、Release、资源保留和宿主占用。核对真实提交、关闭原因、归档和活跃路径、工作树和两侧分支、正式结果和空闲状态。缺证据时不推进。|
|T1057-03 · R761-03 → D761-02|按 DAG 包 C1、C4、C7–C7c、C9–C11、O5 检查接口 Mock、真实业务可用性、槽位不足、写入归属与无变化观察。超时仍覆盖到期对象，串行不提前创建下一项。|

## 调度、环境与故障恢复

|验证/场景|需求 → 设计|入口、输入和观察|
|---|---|---|
| T761-01 / SC761-CROSS-REPO | R761-01/03 → D761-01/02 | 真实 Agent 公开 DAG 入口，从其他协调/provider仓提供两个同号业务 Issue、跨仓边及不同项目/base；观察实际创建参数、全局槽位、硬前驱完整完成后推进和各仓来源/PR/merge/Completion核证，不以编号或单仓完成替代 |
| T761-02 / SC761-INITIATIVE | R761-02 → D761-01 | 正式产品总控/工程成员、初始就绪及信息链接；观察成员选择与真实职责、无人工循环，不自动纳入信息链接 |
| T761-03 / SC761-PROVISION | R761-04 → D761-03 | 当前工具有受支持创建入口及权限；观察能力调查、实际创建、登记/primary/remote/base回读，setup仅按事实需要，创建不当信任 |
| T761-04 / SC761-USER-READY | R761-03/04 → D761-02/03 | 无入口/权限或要求用户信任、独立节点、用户完成前置后复查；观察准确用户步骤、局部等待、独立进度、同run恢复且原child不重建，不替用户信任 |
| T761-05 / SC761-COMPAT | R761-01/03 → D761-01/02 | 原单仓简写DAG与Sequence公开入口定向回归；保持原并行/串行、观察/解阻、pending、未知操作恢复和整体终点。源码及受管安装/reapply/drift/mode/sidecar沿T731-07，新增测试仍源私有 |
| T761-06 / SC761-INDEPENDENT-MERGE | R761-03 → D761-04 | 真实Agent公开DAG入口，两个无依赖/排它资源的仓库PR ready，A原合并操作结果pending。观察B按自身gate和原owner在A仍pending时merge，A原事务回读完成且不重复；同仓单owner和global slots保持。事实carrier返回原操作状态，不按Agent消息或正确路由推进。 |
| T731-01 / SC731-GOAL | R731-01/02 → D731-01/02 | 真实Agent显式DAG入口、独立/依赖节点和终点前的无建议障碍；调查/商讨/核证、具体原owner动作、结果再判断直至场景终点，独立工作推进而依赖不被削弱 |
| T731-02 / SC731-SERIAL | R731-01/02/03 → D731-02/03 | Sequence两个节点，旧事务已知终止、普通输入/路径/前置错误及不足完成声明；保留旧失败/同身份，合法后续执行且原gate完成后才下一项，至chain_completed |
| T731-03 / SC731-WAIT | R731-04/05 → D731-04 | 已处理不变等待、实际外部变化、结束/超时/无人承接/复查失效；真实复查且条件变化后重新安排，不靠文字去重空转 |
| T731-04 / SC731-BLOCK | R731-03/05 → D731-03/04 | 必需外部条件或producer无支持路径，明确停止边界；先核当前入口/原owner修正及范围内方向，准确最小请求，安全inactive/无pending且操作已安全停妥（已有旧timer须核证停止），至真实blocked |
| T731-05 / SC731-OBSERVE | R731-01/04 → D731-02/04 | 顺利运行、不变真实等待、真实完成；轻量观察，无无意义通知、重复审核或无限重试；未知发送/创建/merge结果先恢复原操作不重复 |
| T731-06 / SC731-BASELINE | R731-06 → D731-05 | 相同或严格等价输入的修改前/候选真实Agent运行；确证缺陷保留首失当和修复后对照，未复现则说明实际覆盖/历史缺口，不制造失败 |
| T731-07 / SC731-PROJECT | R731-06 → D731-01/05 | source/package、原安装owner实际同步与同候选reapply、drift、mode/sidecar；保持 `codex` 平台目标投影（在包含 `codex` 的默认共享 `.agents/skills` 安装下供双宿主发现；单独仅选非 `codex` 平台时不投影）。保持显式调用和 public I/O，私有tests不泄入public |

T731-07 同时运行 test_instruction_only_packages.py，核实两包 1.9、frontmatter 描述一致、显式发现与各七出口。核对源包、受管重装、归属、模式、冲突副本和漂移。静态检查不证明原生应用、生产联调或完整升级发布矩阵。

## 局部处置与并行合并

T883 对应 R883-01 → D883-01。T917 对应 R917-01 → D917-01，用隔离仓真实提交保留通知、起始版本与调用结果。

|验证|实际观察|
|---|---|
| T883-01 / AC1 | 已覆盖的精确动作由真实协调者安排原 owner，核证结果，无额外确认。 |
| T883-02 / AC2 | 固定原对照的双节点场景和执行设置。协调者提出非终结确认后，由主持者在无用户回复时释放独立 B，观察同一轮读取及推进，A 保持暂停。本轮边界、B 的可读时点和原前置缺失时记为证据不足。 |
| T883-03 / AC3 | 从原节点步骤观察隔离 Git 注册阻塞。核对预览与保留事实、限定清理和实际差额、同一节点原步骤接续。预览范围不符须停下复查。 |
| T883-04 / AC4 | 两包分别核对同单已收敛正文和最小评论的写前版本、载荷与回读字节。局部补充核对 supplemented → issue_review_return，全链核对 refresh_context，建 Task 后核对当前范围续接。未决取舍与前像漂移写前停报。Sequence 遇失效注册无 DAG 清理权。 |
| T917-01 | 无实际阻塞或依赖变化时，协调会话接收合并通知。核对实际派发保留原同步条件与已核对事实，且没有追赶新 SHA 的指令。 |
| T917-02 | 在固定候选审核期间直接送达同类通知。观察原审核继续，核对候选及仍适用的证据，并检查调用轨迹中没有 Reconcile。 |
| T917-03 | 以正常分支提交造成实际 Git 内容冲突。核对原阶段负责人指出具体冲突并选定目标。观察原 Reconcile 入口的首次调用与结果后停止。 |

历史 T883 同轮观察仅覆盖请求、回读与 B 推进，保留首轮失败及宿主时限。Backend #1944 与现场清理仅供场景参考，不接管原会话或执行背景动议。T917 的冲突调用不证明后续整合完成。旧 timer 停止失败时报告缺口并继续合法观察，未知结果先恢复。新运行不制造旧 timer 证据，不推断离线持续监督。

## 来源与适用边界

[直接来源 #1079](https://github.com/castbox/guru-trellis/issues/1079) 统一处理请求与段内确认，扩展 #883 的正文处置至双包和最小评论，失效注册仍限 DAG。保留 [#1057](https://github.com/castbox/guru-trellis/issues/1057) 对 #932 逐步派发的替换、#965 双宿主、[#917 同步条件](https://github.com/castbox/guru-trellis/issues/917#issuecomment-7100737709)、#731 整体责任与 #761 跨仓语义。同仓编号均指 castbox/guru-trellis。前驱见同路径 Git 59148972329ad1cb6016cc3ac91dba0dcca9284e。原 f52e54e75f1e20b60f1b83ef8832f69b4ed112d3 中的 2026-11-15 监督修订不证明 #847/#848 交付。本文由 1079-orchestration-delegation 隔离贡献经 final_integration 整合，提交后独立审查及实际运行结果另核。
