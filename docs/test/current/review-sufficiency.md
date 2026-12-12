# 审核充分性的测试策略

导航别名：`R717/D717/T717`。原语义 owner：`guru-maintain-requirements-design-test-ssot`。这些检索别名继承自 Git `f75f0f5dd078a0c2c4c9a54ac861383774162806:docs/test/current/README.md` 的原 current 条目；该来源定位原晋升状态及所属完整正文，不将知识状态扩大为实现/安装通过。原定义、来源与关系保持。

Identity：`RDT-TST-REVIEW-SUFFICIENCY`；状态：`current`。关联 [R717](../../requirements/current/review-sufficiency.md) 与 [D717](../../design/current/review-sufficiency.md)。

## T717-01 / SC717-RULES：规则和真实 consumer

比较固定 source 与完整候选，逐条核共同定义的唯一源、旧段删除、合法阶段特例与专题 owner。定向 contract/runtime 验证原公开 I/O 和出口保持；检查 actual provider 读取、目标 authority 分开及共享组合不再反向读取阶段私有方法。文件存在、维度齐全或关键词通过不能证明语义完整。

## T717-02 / SC717-NATIVE：真实 Agent 行为

验收方在执行前固定正常案例、已知问题、合法对照、必要证据缺口和可比条件，不向被测 Agent 注入期待 findings、当前语义结论或入口外纠偏。通过完整 provider 的实际 owner 入口执行 Issue、代码和规划/设计对象，保留首次实际运行及必要重入。原入口需要的独立视角与前置保持，不能用方法片段试验替代。

案例覆盖分散问题、同机制多入口、未修复 findings/失败测试下完成只读审查、正确实现/合法差异、必要证据缺口、后继候选承接，以及充分覆盖后停止。AI 读取实际调查和报告逐例判断遗漏、误报、早停、重复调查及结论局限。原始失败不隐藏；不以总 finding 数、统计改善或绿测代替正确性，也不承诺所有未知缺陷一次发现。

## T717-03 / SC717-DISTRIBUTE：分发和安装

用原受管 writer 安装/reapply 后实际读取新 spec 和命中 packages/平台投影，核用户内容保留及 sidecar；实际 dogfood tools 更新再运行 installed validation 与 overlay drift。普通本项不扩大为完整多平台 installer/Release Gate，local-candidate 结果也不证明 formal source lock 或其它业务仓库采用。

## 观察状态与证据限制

本批实际观察定位为 TaskId=`717-review-sufficiency`、generation=`0`、DeliveryId=`a55b1bd3-718a-42aa-a77a-dc9387abc2b9` 的 `validation/review-sufficiency.md` 与 `validation/implementation.md`。前者唯一承接真实 old/new 案例、首轮失败、合法控制、原入口与恢复后的逐例判断；后者承接定向机械、分发与实际 tools 采用。Task 活动或归档路径由原 Task 身份解析，不依靠本单元复制运行摘要。

已取得的证据是本地候选源码、实际安装和受控案例中的 Agent 行为，不推出统计改善、任意审核一次发现全部缺陷、外部专业 Skill 接入或业务生产效果。首次失败及原独立入口 bootstrap 的未验证边界保持原观察；正式 Check/Review/Delivery/Completion 读取各原公共结果与 Git/PR 事实，知识晋升本身不产生阶段通过。完整多平台 installer/Release 矩阵及 formal Fork source-lock 仍未验证。

## T747-D1-02 / SC747-REVIEW

R747-D1-02 → D747-D1-02。V1 复用 [T747-D1-01](behavior-validation-method.md) 的同组中性输入。未参与写作的原生 Agent 在新进程中加载完整候选 provider，按原 Approval 的独立审核方法先读来源并形成问题，再打开候选核对交接。评价者按真实读取顺序和输出核对问题来源、技术修订归属与证据边界。被测过程不接收前一过程的输出或外置期待。当前 Task 的正式 Approval 仍由原门禁承担。该观察覆盖本批 JQ-AC6 和 AC8。

V5 检查受影响的规划正文、审核规范和 package 的定向安装与 reapply。V6 由原工具维护入口按 `local_candidate` 同步，回读归属、drift 和 sidecar，核对用户文件与 Task/session 保留。两项承接本批 JQ-AC7。验证记录按实际入口与结果表述，适用的既有证据继续采用。

## T960-01 / SC960-PLANNING：区分规划行为与方法效果

[R960-01](../../requirements/current/review-sufficiency.md) → [D960-01](../../design/current/review-sufficiency.md)。沿用 [T826-03、T826-04](../../test/current/behavior-validation-method.md) 的匿名对照与定向分发方法。用相同起点和旧候选，对照工具记录、首稿、修订与原评审复核，检查关键调查是否先于选择、同源问题是否一起解决、必要隔离是否保留。另用未查清前提却继续增加补偿的退回场景，观察主控再次派工前的决定。

#960 D1 的两组探针都观察到共享书架保留三页与两项收藏，关闭临时视图后原位置仍可用，摘录保持独立。两组各需一次复审，未观察到无效往返减少。改版对旧调用兼容性的证据较弱。主控样本只观察到首条调度指令。首次探针耗时不能推出普遍提速，现有类的探针也不证明新消息路由或磁盘恢复。

实际记录见 Task `960-planning-convergence` 第 0 代 Delivery `2588f9d8-eda5-4d27-b159-b4f1e834df78` 的 `validation/implementation.md`（V1–V4）。本地安装与重应用只证明受检投影，不证明外部采用、正式来源锁定或完整升级与发布矩阵。
