# 跨 Issue 协调责任与主动解阻

Identity：RDT-REQ-ISSUE-ORCHESTRATION；别名：R731、DAG、Sequence、整体完成、主动解阻。原语义 owner：guru-maintain-requirements-design-test-ssot。适用来源：https://github.com/castbox/guru-trellis/issues/731；定义晋升来源为 docs/requirements-design-test-contributions/731-coordinator-completion。目标位置：docs/requirements/current/issue-orchestration.md。Version：issue-orchestration-native-observation；Status：current。原 RDT owner 曾在 #731/#761 的 Delivery final_integration 晋升此前定义；本轮原生监督修订由 task-free 请求承接。知识状态不证明软件安装、运行或整体任务完成。

关系：RDT-DES-ISSUE-ORCHESTRATION（docs/design/current/issue-orchestration.md）；RDT-TST-ISSUE-ORCHESTRATION（docs/test/current/issue-orchestration.md）。完整运行合同为 canonical trellis/presets/guru-team/spec/workflow/issue-orchestration.md，调度分别归两 package 的 DAG/chain contract。

## R731-01 / BEH731-GOAL：整体终点

显式调用两编排 Skill 时，协调 Agent 对全部选定 Issue 的用户约定终点持续负责。持续掌握目标、依赖和剩余义务，保留较早终点及既有范围。发送指令、观察一轮、子会话结束、单 Delivery 合并均不等于整体完成。实现与正式 gate 保留原 owner；协调者的核证不代填 Check、Review 或 Completion。

## R731-02 / BEH731-UNBLOCK：主动解阻

子会话 blocked、失败、等待、无建议或在终点前停下时，协调者判断具体缺口和影响范围。存在有依据的范围内方向时，实际调研仓库/外部事实、与原 Agent 商讨、协调资源、质疑不足的阻塞/推荐/完成声明，或按适用合同组织独立审核。选择下一步交原 owner，并追踪实际结果后再判断。没有现成推荐不是无路证明，询问或机械转发一次不是解阻完成。

方式按真实缺口选择，顺利工作轻量观察，不每轮固定询问、质问、审批或审核。不无依据同配置重试、无限实验、穷举理论方案或反复审计。

## R731-03 / BEH731-RECOVERY：失败与合法后续

区分步骤失败、Check blocked、节点等待与整体终局阻塞。未知副作用先通过原操作恢复，不重复执行。已知旧事务失败且无法恢复时保留首失败和同 Issue/Task/Delivery，核修正输入、路径、前置或范围内实现后是否存在原公开入口的合法后续操作。不能删建身份、改证据、替必需 producer 或擅自修范围外框架。明确停止条件继续有效。

## R731-04 / BEH731-WAIT：可维护等待

外部等待必须有具体责任方、对象和复查条件。复查实际外部条件和原等待有效性，不能只比较子会话文字。操作结束、超时、无人承接或复查条件失效时重新判断和安排处置。静默协作仅控制通知，去重不得永久保留失效等待。无变化的真实等待保持轻量。

## R731-05 / BEH731-BLOCK：真实阻塞与安全收口

先核当前入口、原 owner 支持的修正/等价路径，以及修复是否在既有范围内。完成有依据的解阻判断且无仍可推进的范围内工作后，才能报告整体终局阻塞。说明目标缺口、已核路径和不能继续原因、责任方最小条件或真实选择、恢复条件及受影响节点，无需穷举或新增证明文件。保持原安全停妥和原生回读；真无路不能只维持等待而不处理，条件补齐后恢复同 run。

DAG 只暂停真正依赖障碍的工作，按原 failure policy 继续合法独立节点；Sequence 当前项完整完成后才推进下一项。不得跳节点、削弱依赖或降低验收。

## R731-06 / BEH731-EVIDENCE：证据与分发

通过两技能正常公开入口运行隔离、诚实的真实 Agent。输入只给目标、事实和边界；可控工具只供事实/子会话状态及实际所选动作结果，不预填正确解法、下一路由或通过结论，不代发指令。观察多轮发现、调查/商讨/审核、执行处置、接收结果和再判断。成功场景到约定终点，真阻塞到准确最小条件及安全收口，等待观察复查和条件变化承接。

实施前刷新采用历史的入口、provider、版本、终点、原约束及首失当处置；提供可移植去敏说明，不能只给本机聊天链接。确证缺陷保留首失当/修复后对照；不复现或历史缺项时诚实说明。源码/package、实际受管投影和真实 Agent 行为分别报告；关键词、parity或案例存在不替行为，无法运行记未验证。

保留显式调用、Codex-only/instruction-only、原调度/身份/资源/各仓单集成 owner/gate/确认/public exits。按原安装 owner 同步并核定向回归、reapply/drift、mode/sidecar，报告实际平台与mode边界。普通本项不承担完整Release/Upgrade矩阵，不接管原业务会话、操作生产或发布版本，不新增脚本调度器、授权记录、持久协调台账或固定审批链。

## R761-01 / BEH761-IDENTITY：跨仓图与单仓兼容

DAG 的每个节点以 canonical repository 与 Issue 组成身份，依赖、排它资源及完成覆盖引用使用相同身份。不同仓同号为不同节点。发起仓、Skill provider 与业务仓可不同，不能由当前目录推定节点归属。显式跨仓集合与动议正式绑定集合进入同一规范图。原单仓 repository/project_path/base_branch 及整数节点是该图的简写，保留原可调用性，不另建调度路径。

## R761-02 / BEH761-MEMBERS：动议职责

选择动议时读取当前正式成员绑定与各 Issue 的职责及验收。信息链接不自动入图，仓名不决定职责或依赖。产品需求初始就绪与产品总控最终验收是不同条件；工程依赖已就绪需求，不因此依赖最终验收节点。最终总控可依赖工程完整完成；真实来源冲突回原 authority，不人为制造或消除环。

## R761-03 / BEH761-BINDING：各仓执行与完成核证

每仓独立解析 Codex 已保存项目、正确 primary repository、remote、可用 checkout 与适用 base；每节点创建及恢复使用所属仓绑定。各仓执行自己的 workflow 和操作边界。观察、pending、child、host、Task/Delivery、PR、merge ancestry、来源 Issue 和整体完成证明均保持同一仓库与 base，禁止按裸编号串仓。全局并行槽位、每仓单 integration owner、资源排它与 failure policy 保持；硬前驱完整完成后才释放边。Sequence 仍是原单仓严格串行入口。

## R761-04 / BEH761-ENVIRONMENT：建立、信任与恢复

环境缺口先调查当轮受支持的原生工具或 UI 与权限。live/auto 中有支持入口且权限足够时，按原动作边界建立并回读项目、primary repo、remote/base 与执行前置；dry-run 只读，不创建环境或会话。无入口或权限时给出具体 repo、缺失条件、用户建立 checkout/项目的操作及复查条件。应用要求项目或 prompt/hooks 信任时由用户审阅完成；环境创建不代表信任完成，不能改私有 app/trust 状态或代点信任。仅在真实运行前置需要时配置 setup，复用已有设置，不要求每仓新增脚本/hooks。

缺口仅暂停受影响节点与后继，独立工作按原 failure policy 继续。条件补齐后重新核项目/primary/remote/base/trust，恢复同 run 与原 child；尚未 admission 的节点首次启动，已有 child 不重复创建。全局工具/authority 障碍按真实影响收口，沿 R731 的解阻、等待和终点方法执行。

## 本次变更来源与适用边界

新增来源：https://github.com/castbox/guru-trellis/issues/761。适用前驱为 `8c158381b5bdb61fd961cbb89e23c2d1f659c9aa` 中同一路径的 issue-orchestration-1；R731/D731/T731 稳定身份及有效条件保留；原单仓 integration 责任按所属仓承接，新增跨仓不要求无关仓互等，新增 R761/D761/T761。以上为 #731/#761 的历史整合来源；本轮 task-free 修订仅更新原生监督承接，不声明再次执行了该 Delivery 的 final_integration。软件验证与 Task 完成仍以实际阶段结果和 Git/PR 事实为准。

各仓 integration owner 负责本仓选定 base 的原 merge 事务与未知结果恢复；同仓不同时发送第二个未知合并，紧邻必要 shared-base closeout 保持。不同仓没有硬前驱或实际共享资源约束时，A 合并结果待定不能阻止 B 按自身 fresh gate 与原 owner 推进；global 执行槽位仍统一。仓库身份不是绕过真实共享资源约束的理由。

## 当前聊天原生监督

协调者在当前聊天内使用原生子聊天快照与有界事件等待。Sequence 在事件返回或超时后执行完整观察轮次。DAG 仍覆盖所有已启动未完成的节点，但只处理影响决策的新事实和到期的外部条件。不为具体 Issue 的里程碑、失败或完成创建、重启或更新 automation。当前聊天停止时不承诺后台观察；恢复后保留未观察区间并立即核对事实。

保留所有原有依赖、槽位、原 owner gate、当前对话行动边界及整体完成证明。常规进展通过继续工具执行保持静默，不用进度 final 或 heartbeat XML 结束监督。旧run已有timer只通过支持入口停止并验证；新run无需制造timer停止证据。

原生监督迁移来源：2026-11-15 的 task-free 修订。该修订在原 Markdown owner 内替换 timer 前置，未变更 #847/#848 的实现范围，也不声明这两项已交付。

## DAG 按交付物推进

正式接口合同可消费时，协调者推进 App 和 Web 的正常入口合同 Mock。目标环境的相关业务操作可调用时，协调者推进受影响的真实联调。两者都不能替代联合验收、原流程审核或整 Issue 完成证明，也不解除已有整 Issue 硬依赖。

协调者从开工起并行落实已接受验收所需的环境、发布责任、正常入口、账号和样本。局部缺口只影响依赖它的工作。独立交付使用各自的写入边界，不混用登记工作树中的候选改动。

DAG 默认允许 5 个执行槽位，显式设置须至少为 2。用户显式设置为 1 时，协调者在派发前暂停。若用户希望在同一仓库按顺序完整交付各 Issue，则建议使用 `guru-orchestrate-issue-sequence`。跨仓图或需要并行的工作继续使用 DAG，等待用户选择有效的并行度。

用户手动调低并行度时，协调者按实际依赖检查可能同时占槽等待的消费者，以及解除等待所需的后端槽位。如果上限不足，协调者暂停受影响的新派发，并告知用户受影响的 Issue、请求的上限和所需的最低并行度。恢复已有运行时，协调者沿用此前有效的上限计算已占用的槽位。协调者恢复待回读的创建操作，继续观察已有子会话，并遵守用户当前的执行边界。

## R883-01 / BEH883-LOCAL-DISPOSITION：局部授权处置

来源：[Issue #883](https://github.com/castbox/guru-trellis/issues/883)，2026-11-19T07:01:56Z。选定 DAG 节点的原 owner 提出具体动作时，协调者应用现有委托与目标规则。已覆盖动作及时安排并回读。确需用户确认的动作只暂停自身及依赖；仍有合法独立工作或有效有界等待时，协调者发出不结束轮次的请求，再继续观察并承接实际结果。

当前节点的限定失效 Git 注册清理和已收敛的 Issue 正文修订可按各自条件直接安排原 owner；其他动作继续遵守原权限和用户本人确认边界。实际中断后仍恢复同一节点和原操作。资格、顺序及所有例外条件以 [共享编排方法](../../../trellis/presets/guru-team/spec/workflow/issue-orchestration.md#dag-action-authorization-and-handoff) 为唯一运行定义。设计与验收见 D883-01、T883-01..04。

## R917-01 / BEH917-MERGE-NOTICE：合并通知按实际条件处理

来源为 [Issue #917](https://github.com/castbox/guru-trellis/issues/917) 及其[有效讨论](https://github.com/castbox/guru-trellis/issues/917#issuecomment-7100737709)。协调者在派发时保留用户原样给出的同步条件和已核对的事实。执行会话在收到通知或接回任务时，由原阶段负责人核对适用事实。仅有合并通知、目标 SHA 变化或路径重叠时，保留固定候选和仍适用的审核证据，继续原步骤。

实际合并冲突、必需检查发现具体集成失败、原 Merge 负责人确认服务端要求更新、明确需要纳入依赖或需求，以及用户明确要求同步，继续按 [#567 触发条件](../../requirements-design-test-contributions/567-fixed-development-baseline/requirements.md)进入原 Reconcile。原负责人指出依据并选定一次目标提交。关注合并或「必要时同步」按用户原条件执行。

D917-01 承接上述职责，T917-01 至 T917-03 分别验证实际协调派发、执行会话继续审核及真实冲突调用。冲突场景验收到调用原入口。

## R932-01 / BEH932-TASK-CREATION：DAG Task 创建交接

[#932](https://github.com/castbox/guru-trellis/issues/932) 承接 R883-01。当前委托覆盖节点的本地 Task 创建时，child 完成原 Create Task 预检并向协调者交接准确预览。协调者核准当前前置和目标仓库规则后，向该节点原 owner 下达具体指令，并核对实际 Issue、Task、分支和 worktree。两个独立节点各自完成判断和回读。真实选择、目标或写入范围改变、scope 或 authority 变化、直接人工规则和既有远端副作用均保留原停点。

## R965-01 / BEH965-DUAL-HOST：Codex 与 Antigravity 双宿主 DAG 编排及启动放行

来源：[Issue #965](https://github.com/castbox/guru-trellis/issues/965)。`guru-orchestrate-issue-dag` 与共享编排 SSOT 同时支持 Codex 与 Antigravity 双宿主：Codex 完整保留现有 `target.type=project`、`environment.type=worktree`、`wait_threads` 及结构化 `child_model`/`child_thinking` 合同；Antigravity 通过原生 `ConversationService/CreateConversation` 为每个 Issue 创建侧边栏可见的独立顶层会话并要求子会话在专属 `git worktree` 与独立分支工作，禁止用会话内 `invoke_subagent` 替代独立会话（除非用户显式要求）。Antigravity 通过 `CreateConversation.model` 直传精确模型 ID 或档位别名，对无独立每会话字段的宿主执行模式词（如 `turbo`）不阻塞创建并保留仓库强制人工门禁。默认 `continue_independent` 下，初始未完成外部硬前置仅挂起受影响节点及其下游完成依赖，其余独立就绪节点直接启动；显式 live/auto 编排直接放行本地启动动作，未授权后续远端/外部副作用仅在触及自身动作边界时挂起并并行请求确认。保留 `skill-interface-1.9`、既有 7 个 typed exits 与 `guru-orchestrate-issue-sequence` 兼容性。设计与验证见 D965-01、T965。
