# D1 跨栈规范与调用入口设计

## 1. 设计目标、需求承接与内容基线

承接[本批需求](prd.md) C1–C3 及整体 AC01–AC04。D1 无前序，显式开发基线 B 取 main 的 59148972329ad1cb6016cc3ac91dba0dcca9284e。规划 H0 与 B 相同，提交后以 B..H 审查全部内容。PR 目标为 main。独立 candidate_assessment 判定 architecture_impact，采用 legacy_boundary_convergence。按 docs/architecture/README.md 的 guru-trellis-architecture、宪法 v1 和 change-contract v1 评估新方案。

## 2. 当前系统、边界与目标差额

六入口共 1154 行，部分重复跨栈清单。澄清与规划方法混合多种 profile。公开输入与语义结果将第四原则锁定为旧名。改为由一份规范定义设计约束，由入口给出当前动作和必读定位，由 Schema 保留成对输入。AI 负责理解、规划与决策。工具验证事实，不判定设计优劣。

## 3. 来源设计处置（唯一）

[直接来源](https://github.com/castbox/guru-trellis/issues/1077) 的约定均从原方案承接，无上游变更。

| 条款与承诺 | 处置 | 落点、理由与影响 |
| --- | --- | --- |
| 1 生成动作与证据分工 | retain | §4、8 按演进轴、领域、真实存量产生核验对象，消除仅靠口头判断的空白 |
| 1 批量纯读、双向约束与四层例外 | retain | §4、6 单写规范，保持原业务边界，覆盖独立场景被硬塞的风险 |
| 2 宪法升版与历史只读 | retain | §5、7 和 ADR-1077-CANDIDATE 保持旧来源可解释 |
| 2 示例、夹具与公开结构 | retain | §5 完整替换示例原则对，保留原字段、五项约束与兼容性 |
| 3 首屏与按需加载 | retain | §4 分节索引，减少常驻正文和重复维护 |
| 3 出口、调用、确认、时效、恢复与引用 | retain | §6、8 在原包内保留全部路径，验证真实链接和投影 |
| 4 分发校验、包测试与 CI | retain | §8 校验可消费结果，避免以文本快照替代质量判断 |

## 4. 模块、职责与设计取舍

- trellis/presets/guru-team/spec/workflow/clean-design-and-anti-defensive-policy.md 顶部按生成动作、约束边界、可验证信号建立对应关系。第 2 节第 2 条改为「无多余协调层与批量纯读」。保留原六项与 1–9，新增第 10 类。独立演进轴有自己的路由、上层入口及契约。复用限无上层语义的共用原子能力。同一职责内保留原子直达、纯读与集合 I/O。
- 在 trellis/skills/guru-team/packages 下，Clarify 列域与消费者，Create Issue 裁定可独立验收的契约和依赖，Author 形成分层候选和验证，Architecture 对照依赖和宪法，Approval 核对来源至验证，Branch Review 用固定差异和消费者复核。每个入口前置本职三元组，共同加载唯一规则。按条件索引 Clarify contract、Author authoring、Branch Review 原方法。现有章节供精确定位，必要时在包内 references 拆分并更新所有路径。保留正常流程必读次序。同步 issue-content、planning-body、delivery-design、机制评估、Readiness、task-free 和 issue-orchestration 直接引用，避免在下游恢复旧准入。
- 比较过只加摘要和单独维护六份列表。前者仍要求加载无关方法，后者让例外和约束随入口漂移。按条件读取增加定位成本，用锚点验证消除断链。

## 5. 接口与数据

架构输入与结果的五项原则结构不变。第四项按完整对象校验，新对为 non-speculative-low-coupling / 无投机机制与低耦合。旧对仅用于适用旧宪法。保留原必填、闭合、无序且每项一次。更新 public-input 系列、关联 authoring、eval、夹具及引用同一投影的 schema。公开 2.0、Planning、非 Planning 和 owner result 均校验实际组合。既有错误通道拒绝交叉错配。无新字段、脚本分支或数据迁移。

## 6. 执行顺序、正常分支与结构化错误返回

按原 profile 确认来源，先按 Domain 与正交契约识别独立闭环，再选择上层场景和底层共用边界。旧数据或消费者未查明时，只读查询先于清退，保留缺口及真实兼容。禁用旧端点堆跨代分支、混义字段和无依据补丁列。保持真实鉴权、权限、脱敏、密码哈希及协议固有取消、超时和既有有界 LLM 重试。核心业务例外仍须明确且必要。原语义判断后才执行 recorder、checker 与 invoke。路由、确认和恢复仍由原 owner 负责，缺材料、过期或失配回原出口。

## 7. 真实兼容、事务衔接与切片集成（按需）

直接替换常量会让使用 v1 的项目和在途 Task 无法校验。Architecture owner 在原结构接纳旧对，不增加转换或双写。旧项目按原权威读取，当前示例和本仓新请求使用 v2。所有相关消费者结束或重选、旧公开支持期明确结束后，由原 owner 在版本迁移中核实剩余使用再删除旧对。固定历史仍按原 Git 解释。

## 8. 验证设计

V1 对 AC01、03 检查职责实例、例外、执行与恢复顺序，用基线及候选文件量化常驻行数与重复段落。V2 对 AC02 以旧输入、新示例、交叉组合和缺项校验实际 Schema 与包入口。V3 对 AC03 检查安装、重用、投影、锚点和路径，再核对原生调用合同。V4 对 AC04 跑驱动与本次 PR 的原生作业。只在有未证实的独立条件时补测，不把行数当行为质量或生产效果。

## 9. Canonical 引用、本轮差额与实际未决项

沿 docs/{requirements,design,test}/current 中 issue-content、behavior-validation-method 与受影响的 qualifier-applicability 等实际关系更新规范消费与证据边界。依据 ARCH-FND-004/006、ARCH-CUR-012/050、ADR-005，隔离贡献 docs/architecture/contributions/1077-design-guardrails.md 及其中的 ADR 候选覆盖宪法与现行引用。由原 owner 在工程验证后晋升并读回。无未决选择。
