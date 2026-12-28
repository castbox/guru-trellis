# D1 编排设计

## 1. 设计目标、需求承接与内容基线

首次完整交付 AC01–03。Sync 选定 dev，固定 B 与规划 H0 均为 f52e54e75f1e20b60f1b83ef8832f69b4ed112d3，内容按 B..实际提交审核，PR 指向 dev。候选评估确认 guru-trellis-architecture 下存在职责影响，走 target_native。适用 guru-trellis-design-constitution-v1 与 docs/architecture/06-governance/change-contract.md 九项关注点。

## 2. 当前系统、边界与目标差额

DAG 与 Sequence 现以全量预读获得同一编排规则，局部确认按宿主割裂。将动作与结果条件放在分界标题前，按宿主和实际事件加载其余章节，删除被替代的逐步指令。单仓严格串行与图调度保持独立。

## 3. 来源设计处置（唯一）

[来源 #1057](https://github.com/castbox/guru-trellis/issues/1057) 实施方案各项按原约定承接，无需上游改约。

|条款与承诺|处置及落点|理由与影响|
|---|---|---|
|1 三层职责|retain，共享 Core Execution Spine|协调者判断，工具执行，原始证据供复核|
|2.1 只读准入|retain，Preflight|核对归属与各仓基线，隔离局部失败|
|2.2 第一段|retain，双包入口及派发|同一子会话自主规划至 Ready，保留更早终点|
|2.3 交叉盲审|retain，Fresh Merge Gate 前|分叉点隔离兄弟差额，三视角和连续性共同约束放行|
|2.4 第二段|retain，原生命周期链|合并按预期 head，未完成切片回到第一段，清理限专属资源|
|2.5 终态|retain，七项独立核证|跨源证明后释放依赖|
|3 四段提示|retain，Minimal Child Prompt|限定单节点、动作、权限与停点，避免重复弹窗|
|4.1 入口|retain，两个 SKILL.md 首尾|入口指派盲审，末尾检查证据|
|4.2 有界读取与保真清单|retain，共享、dag-contract、chain-contract|按标题截取主干和单宿主，保留恢复、模型、槽位、早停与发布规则|
|4.3 权威单元|retain，领域、ADR 和三份 RDT|原位按主题整合，保留稳定身份与来源|
|5 串行双宿主|retain，sequence interface 及入口|复用共享适配器，保持七出口及投影|

## 4. 模块、职责与设计取舍

仅改 Markdown、串行描述及消费断言。共享规则单写可避免两包渐变分歧。独立审核有三次读取成本，但单人自审无法满足隔离。复用同 provider 审核，不另建状态、计时服务或脚本。仅当宿主或责任变化时重评。

## 5. 接口与数据

显式图或链输入经原 1.9 conversation 接口，按 Conditional Reference Appendix、Conditional DAG Capabilities 或 Conditional Chain Rules 停读，追加当前 Host Adapter。保留各七出口和消费者。协调者在目标仓求 merge-base，以绝对根、base 和 head 从提供方调用 committed_range capture.sh，再由三名空历史只读代理检查架构、需求和测试。invoke.sh 校验同一快照，reviewed 还需充分覆盖与零待处理项。无新增持久数据。

## 6. 执行顺序、正常分支与结构化错误返回

S1 图容量、顺序、绑定和模型由原合同核验，缺前提按影响面阻塞。S2 专属工作树内从建 Task 到检查、提交、独立 Review、发布与 CI。待机后核对 PR、真实轨迹和门禁，失败回同节点原 PR，变更后重算范围。S3 同仓逐个放行，远端结果未知先恢复。同仓兄弟合并通知本身不触发同步。实际冲突、集成失败、平台更新要求、真实依赖或明确同步条件由原 owner 按目标仓规则整合复验。Closure 后 Finish，转外部保留工作区清理，核证后放行。未授权、真实产品选择及直接真人例外停在原边界。

## 7. 真实兼容、事务衔接与切片集成

原会话持有节点直到安全结清。保留 pending 身份、单次过载续接、旧单槽、旧 timer 迁移、Squash/Rebase 可达性与 Release 证明。切片未尽保留同 Task。更新两入口与安装副本一起退出逐步确认。无接口或数据迁移。

## 8. 验证设计

V1 对 AC01 用两包合成输入独立推演完整、受限和恢复路径。V2 对 AC02 从真实入口按标题截取，检查选中节、稳定 ID 与受影响消费者。V3 对 AC03 检查包发现、重装、漂移、归属与冲突副本。仅证明本仓合同和分发。

## 9. Canonical 引用、本轮差额与实际未决项

docs/{requirements,design,test}/current/issue-orchestration.md 更新协调职责、决策与场景。docs/architecture/contributions/1057-orchestration.md 提出原领域及 ADR 的完整替代正文，原 owner 提交前整合。无未决项。
