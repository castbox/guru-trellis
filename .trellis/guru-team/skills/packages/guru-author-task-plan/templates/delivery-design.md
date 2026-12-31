# 〈Delivery 标题〉设计

写作前实际加载 [共享正文合同](../references/planning-body.md)、`.trellis/spec/workflow/clean-design-and-anti-defensive-policy.md`、当前候选的真实 Architecture `candidate_assessment` 及必要 PRD 引用。按以下九节展开本批实际方案；`plan_ready` 前完成适用内容。

## 1. 设计目标、需求承接与内容基线

关联本批需求/场景/AC、Task 整体责任及本批目标。按原 [authoring 固定范围合同](../references/delivery-candidate-operations.md#fixed-delivery-range) 写 development baseline B 及其来源，区分内容范围、Planning H0 和 PR 目标。定位阶段适用 Architecture authority/constitution/change contract 与真实候选结论，不预填最终实现结果。

## 2. 当前系统、边界与目标差额

写现有能力、真实文件/模块、起点与目标状态、本批改动和不改边界。后续 Delivery 写前序已实现能力及本轮差额；全量 D1 写明没有前序。事实与计划分开。

## 3. 来源设计处置（唯一）

有规范性来源设计时，填写唯一矩阵：来源 locator/条款、原承诺、处置 retain/change/reject、具体正文落点、理由、影响、上游处置。逐承诺核对而非宽泛编号。没有规范性来源设计时，说明来源及依据，不保留空表。PRD/implement 引用本节，不复制矩阵。

## 4. 模块、职责与设计取舍

明确每个实际模块/owner 的输入、行为、输出与单一职责边界，定位改动文件。确保**入口/视图层、领域业务层与纯技术工具层角色行为充分解耦，业务身份、持久化存储字面值与界面展示文案严格分离，减法优先且无 hack 式旁路代码**。说明当前最短直接路径选择的理由、替代方案比较与影响，不为未知未来预留扩展容器或抽象层。Architecture contribution 和共享晋升仍沿原 owner 合同。

## 5. 接口与数据

有接口/数据变化时写名称、方向、生产者/消费者、字段/值、约束与失败结果；共享完整规格可明确引用，本批差额仍展开。workflow 可写原 profile/输入→加载→原出口/consumer。无新 API/字段则明确已有接口如何承接，不造对象填表。

## 6. 执行顺序、正常分支与结构化错误返回

默认写**单一原子边界的最短直接线性完成路径**（查询保持纯读 Pure Read，数据与远程 I/O 集合级批量读写），完整覆盖受支持场景的主路径、业务拒绝分支、空值/边界值与清晰结构化错误返回；无真实业务状态机转换时只写直接执行顺序。**除非用户显式确认的当前业务需求本身将其作为核心交付目标（严禁泛化为一般技术理由），严禁增设中间协调状态层、并发锁/租约/CAS/单实例假设/防变重读（TOCTOU）、自造幂等键/回执表、非账务流水账本/内部业务版本号、token/配额/调用/限流/重试预算，或非底层安全框架自造加解密、HMAC/JWT 签名、`KeyRing` 密钥轮换、参数 TTL 与防篡改哈希链；真实身份认证、服务端权限/归属过滤、敏感数据脱敏、标准密码哈希及外部协议固有 `timeout/cancel` 与不确定性 LLM API 既有有界调用重试正常保留。**

## 7. 真实兼容、事务衔接与切片集成（按需）

**仅在存在真实已发布外部消费者兼容、既有跨步骤事务恢复契约或前后 Delivery 切片衔接时**，具体写明适用边界、owner 及退出删除条件；普通无状态或单原子边界业务直接写明“单一直接路径完成，无需额外恢复、迁移或兼容层”（并说明具体事实依据）。**严禁为填表编造多级基础设施 fallback、本地降级缓存、兜底补偿队列、永久双读双写、在线驻留一次性数据迁移逻辑或功能启停开关（`enabled/paused/feature_flag`）。**

## 8. 验证设计

按验证 ID 写对应要求/场景/AC、测试层、入口和输入、预期观察、证据限制；区分实际 Agent 行为、确定性检查、安装和外部链路。仅精读 `quality-guidelines.md#test-and-validation-value`（至 `## Validation Scope Ownership` 前停止），从消费者可观察行为条件、动作和输出派生独立断言，**除配置或安装器本身即显式核心交付目标外，严禁对可变配置 key/value 本身做 `assert` 或固化私有锁/内部顺序**；说明可复用的已有覆盖、实际缺口、执行顺序与证据充分后的停止条件。

## 9. Canonical 引用、本轮差额与实际未决项

定位命中的 repo requirement/behavior、design、test、Architecture authority 及本轮差额；写真实 task-owned contribution/必要 ADR 候选的责任和原晋升路径。必要问题给原 owner/影响/停点，没有则说明；不预创建空 contribution 或直接改共享导航。
