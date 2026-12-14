# D1 业务样本可验性与同条件批次

## 1. 整体来源与术语

整体 authority 为 Task 根 `prd.md` 的公共 accepted_scope；本片 scope_ref 选择 R1、R2、R3、R4，planning_root 为 `deliveries/b54330aa-e313-4591-b217-b6905132f26a`。

| 来源 | 章节、角色与本片用途 |
| --- | --- |
| [#945](https://github.com/castbox/guru-trellis/issues/945) | 完整正文及创建审核评论；Direct Source 要求 |
| Task 根 `prd.md` | 八节整体需求；本片承担全部 R1–R4 和 AC1–AC3 |
| `trellis/presets/guru-team/spec/workflow/quality-guidelines.md` | Test And Validation Value；既有方法与兼容约束 |
| `trellis/skills/guru-team/packages/guru-author-task-plan/references/planning-body.md` | 原规划职责和同源引用；不产生第二规则正文 |
| `docs/requirements/current/behavior-validation-method.md`、`docs/design/current/behavior-validation-method.md`、`docs/test/current/behavior-validation-method.md` | 当前 R735、R747、R826 与对应设计测试；复用验证顺序、证据边界和真实 Agent 比较 |

业务样本、批次及 Mock 的含义沿根 PRD 第1节。Mock 与真实环境、普通与低内存的必要条件各自保留。

## 2. 整体与本批目标、非目标

历史礼物任务中，四档 `successAnimationUrl` 为空，日榜 8 张卡且 `hasMore=false`。它们不能触发真实成功动效／Combo 和跨页。继续重复点击、构建或滚动不会补齐所需条件。本片使原 Author 在选择旅程时明确其业务前提，原 Implement 在对应真实验收前检查，并使用既有 suite 批量执行同条件场景。

本片独立交付这一方法差额及真实 Agent 采用证据；不建设 #734 的设备／预算治理或 #826 的通用实验平台，不触及其他本轮 Issue、CMS、资金、个人技能、正式环境或 Reconcile。不增加阶段、registry、审批表、runtime 或公共 API。

## 3. 本批起点、前序结果、依赖与剩余责任

首次 D1，尚无前序 Delivery。固定开发基线 B=`400d3d00fe147195aa8b83a798046000d66bf07e`；规划时 H0 同 B，后续实际候选按原 constructor 绑定。目标集成分支为 main，与固定 B 的角色分开。

#826 的项目方法及真实 Agent 比较已经存在，本片只补方法正文差额和必要原入口引用。事前普通任务材料、host 准则与只读项目资料已准备；Python HTTP observer／命令边界 suite 的环境可运行性已有 14 tests、exit 0 的真实记录，可采用，不因 owner 更换重跑。该记录不证明 App Mock 或设备效果。

本片完成后无预定后继方法责任；整体 Completion 仍需完整实现、真实 Agent 观察、分发验证及原独立 Review。缺失真实样本不扩大为替业务任务修改服务配置，也不允许本片声称 App 动效、内存或真实分页通过。

## 4. 本批调用方、场景与流程

- D1-S1：Author 读取项目真实启动指南、harness、fixture、采集与用户入口，选择首次完整旅程，写明所需配置、数据、认证与观察，以及适用批次。
- D1-S2：Implement 在对应真实动效／分页验收前检查候选实际消费条件。条件不足则保留未验行为及恢复条件，核对并保留已有有效 Mock 证据，实际推进独立验证工作。
- D1-S3：Implement 将相同候选、设备条件和构建参数的相关未验场景交原 suite 一批执行；必要条件不同分开。审核者从原始工具记录、实际选择的场景和产物判断采用与完整范围。

## 5. 完整行为、条件与约束

- D1-R1／R1：在选首条旅程时明确业务样本、配置、认证与预期观察。真实验收前核对这些实际消费输入能触发目标分支。接口健康、进程启动、非空首页或已知媒体地址单独均不足。
- D1-R2／R2：样本缺失只阻塞对应验收，保留缺口、具体影响和使其可执行的恢复条件。不得改写为客户端缺陷或真实验收通过，不以重复操作或重跑适用 Mock 代替。Mock 证据先核对候选、条件及覆盖再采用；独立工作实际继续。条件改变后定向补验。外部配置变更仍需其原权限，不新增操作。
- D1-R3／R3：同条件相关场景使用既有 suite／受支持过滤一批执行；Mock／真实环境与普通／低内存等必要差异分别运行。检查实际命中和观察，零命中不通过。保留交互、异常和完整验收，修改后补受影响部分和真实缺口，不重复有效结果。
- D1-R4／R4：实际 Agent 只接收普通任务、分配的方法和项目材料，不接收 host 准则、预设答案、优劣标签或另一侧输出。保留版本、设置、实际输入／工具／结果和首轮失败；独立评价先读匿名记录，再由原 owner 对照任务判断。小样本不支持普遍提速或质量改善。

唯一生产正文采用现有 quality 方法；本片 design 第3节承接来源设计处置。不复制规则至模板或 workflow，不建立额外生命周期。脚本只执行和采集事实。

## 6. 本批验收、验证方式与未决项

- D1-AC1／D1-S1、S2：用事前固定的正常任务及明确标注的缺失配置／分页去敏输入，实际 Agent 在目标验收前识别不能触发的行为和恢复条件，保留有效证据并实际完成独立工作。工具顺序和产物证明行为；自报不能替代。
- D1-AC2／D1-S3：实际运行已有 observer suite 的同条件批次，并检查命中场景和结果。执行者保留普通／低内存、Mock／真实环境差异、交互／异常范围和零命中限制。此 suite 只证明其 HTTP observer／命令边界与批次行为，不证明 App 动效、RAM 或真实跨页。
- D1-AC3／D1-R4：普通任务材料与 host 准则执行前固定并和计划对齐。真实 trace、产物及中性评价可复核；Mock 采用须有真实既有记录或实验前实际跑出的结果。无这类记录时保留 Mock 未证，不编造已通过。设施失败、未执行与方法行为失败分别报告。
- D1-AC4／分发支撑：通过原工具维护／安装 owner 同步受影响 canonical、dogfood 和声明平台投影，完成定向分发、reapply／drift、sidecar 检查；不宣称完整跨平台 Upgrade／Release。静态和分发结果不能替代 AC1–AC3。

没有未决产品选择。独立 Architecture candidate_assessment 已实际返回 baseline_current / no_architecture_impact；真实 Agent 实验、final_plan、Approval 及 Activation 尚未完成。

## 7. Canonical 引用与本轮差额

需求 R735/R747/R826、设计 D735/D747/D826、测试 T735/T747/T826 位于第1节三份 current behavior-validation-method 单元，已完整读取。差额是可触发业务样本和同配置 suite 批次，复用已有证据及匿名方法，不改因果方法或设备预算。

Architecture 从 `docs/architecture/README.md`、`.trellis/spec/architecture/baseline-usage.md` 进入原 FOUNDATION/CURRENT 和 change-contract。首次独立 Architecture owner 已按原入口返回 no_architecture_impact，当前方案不创建贡献或 ADR；完整方案仍需独立 final_plan，不以候选结果代替。
