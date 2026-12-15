# 交付切片 D1：强化需求与规划链路跨技术栈正负向设计铁律及注意力布局重构需求

## 1. 整体来源与术语

- **公共 `accepted_scope` 与整体 Task PRD**：`.trellis/tasks/12-15-986-design-iron-laws/prd.md`（`sha256:3375ed34fc6e575922a20fb2d9df4887c52e352fe7d54dfdb0f6a278301683ef`）。
- **当前 Delivery 身份与范围引用**：`task_id = "986-design-iron-laws"`，`lifecycle_generation = 0`，`delivery_id = "ef1540a9-9912-4fb6-85b7-65e0e8f978d0"`，`planning_root = "deliveries/ef1540a9-9912-4fb6-85b7-65e0e8f978d0"`，`scope_ref` 锚点 `["AC01", "AC02", "AC03"]`（覆盖整体需求 `R01`–`R04` 及场景 `S01`–`S04`）。

| 来源标识 | 可解析 locator | 章节 / 条款 | 来源角色 | 本批用途 |
| --- | --- | --- | --- | --- |
| SRC-01 | `https://github.com/castbox/guru-trellis/issues/986` | 背景与问题、目标与范围、行为要求 §1、约束与验收 | 要求（Direct Source） | 定义本批全量交付的跨技术栈 6 正 + 9 负设计铁律、适用边界及验收标准 |
| SRC-02 | `https://github.com/castbox/guru-trellis/issues/986` | 行为要求 §2 四个高注意力热区的确定性植入、§3 面向注意力机制的结构重构与瘦身 | 约定设计（Normative Source Design） | 约定四个热区植入落点、7 个目标 Skill 与 2 个高频共享规范的重构瘦身边界（唯一处置矩阵见本批 `design.md` 第 3 节） |
| SRC-03 | `https://github.com/castbox/guru-trellis/issues/986#issuecomment-7723301971` | 审核评论全文 | 证据 | 记录固定基线 `main@b87c24257461109d611225a2159049a0890bf759` 下的需求与就绪度审核事实 |
| SRC-04 | `.trellis/tasks/12-15-986-design-iron-laws/prd.md` | §1–§8 全文 | 要求（Accepted Whole-Task Scope） | 整体范围、术语、场景 `S01`–`S04`、行为要求 `R01`–`R04` 与验收 `AC01`–`AC03` 的权威定义 |
| SRC-05 | `AGENTS.md` | §2 核心边界、§2.1 诚实协作假设、§3 Skill-first 模块化、§6 验证范围、§7 抗漂移门禁 | 要求 | 约束 Markdown 与脚本分层、零 Public API 静默破坏、受管同步与定向验证边界 |
| SRC-06 | `docs/architecture/00-foundation/design-constitution.md` | 五项设计原则与最小必要复杂度适用范围 | 要求 | 本仓设计宪法权威（`guru-trellis-design-constitution-v1`） |

**本批术语说明：**

- **跨技术栈通用正负向设计铁律规范**：位于 `trellis/presets/guru-team/spec/workflow/` 并经 preset 安装到 `.trellis/spec/workflow/` 的单屏高密度受管规范，提炼适用于后端、前端 Web/App、CLI/SDK 与 Agent 工作流的 6 项正向要求、9 类负向信号与业务目标例外边界。
- **首尾注意力黄金区（Primacy / Recency Zones）**：每个目标 `SKILL.md` 首部（核心职责与正负向通过/拦截语义判据）与正式调用前尾部（简洁语义自检清单），以及紧贴生成光标的 `issue-content.md`、`planning-body.md` 与 `templates/delivery-design.md`。
- **历史迁移墓碑与管道细节（Historical Tombstones & CLI Plumbing）**：仅供旧版本溯源的 `Retired #...`、`pinned-old`、`MIGRATION-*` 退役叙述段落，以及 CLI wrapper 参数、stdin/receipt 拼装和构造报错恢复说明。

## 2. 整体与本批目标、非目标

- **问题背景与整体目标**：基线 `main@b87c24257461109d611225a2159049a0890bf759` 下，分发到各业务仓的需求与 Phase 1 规划链路在贴近生成和评审光标的位置缺少高信噪比的跨栈正负向设计锚点，`delivery-design.md` 第 6、7 节易反向诱导防御性机制，同时 7 个核心 `SKILL.md` 及高频共享规范因补丁式累加（三处重复 Qualifier 套话、大段历史迁移墓碑、中英逐段双写、跨大文件引用）产生“中间迷失”注意力衰减。整体目标是补齐跨栈正负向受管规范与四处注意力热区植入，并对 7 个目标 Skill 与 2 个高频共享规范完成注意力对齐的结构重构、去重瘦身与全平台受管同步。
- **本批（D1）独立交付目标**：本切片采用全量一次闭环交付策略（`full`），在单个 PR 内完整交付整体 Task 的全部要求 `R01`–`R04` 与验收 `AC01`–`AC03`：
  1. 新增跨技术栈通用架构审美与反防御设计受管规范（`R01`）；
  2. 在 Issue 创建/澄清/就绪审核、Phase 1 规划与设计模板、Phase 1 架构评估与规划审批、Task-free 直接变更 4 个高注意力热区完成近距强锚点植入与模板反诱导改造（`R02`）；
  3. 对 7 个目标 Skill 的 `SKILL.md` / `references/`、`quality-guidelines.md` 与 `clear-technical-writing.md` 完成“语义置顶、管道下沉、三处 Qualifier 合一、剥离常规必读历史墓碑、共享章节边界收敛与单语保义瘦身”（`R03`）；
  4. 通过本仓工具同步机制更新 dogfood 与 4 个默认平台投影，同步受影响仓库 RDT / Architecture 知识单元并通过完整包级与漂移验证（`R04`）。
- **本批与整体非目标（排除项）**：
  - 不修改任何 Public Skill ID、`interface.json`、JSON Schema、typed exits、companion script CLI 参数或全局路由拓扑；
  - 不新增机械关键词扫描脚本、评分器、编译缓存、动态切片运行时或新审批阶段；
  - 不引入 Go-Guru、Kratos、Protobuf、MongoDB、`abtest-guru` 等特定语言/框架或单一业务仓私有绑定；
  - 不追溯改写历史任务归档，不破坏既有兼容性测试夹具对旧版本资产的确定性校验；
  - 不执行仅归属专门升级或 Release Gate Issue 的完整多平台外部 Throwaway 安装矩阵。

## 3. 本批起点、前序结果、依赖与剩余责任

- **前序交付事实**：本切片为 Task `986-design-iron-laws`（`lifecycle_generation = 0`）的首个交付切片 D1，尚无前序 Delivery。
- **当前基线与起点**：开发基线固定为 `main@b87c24257461109d611225a2159049a0890bf759`，工作树位于 `/Users/wumengye/Documents/GoProjects/guru-trellis-worktrees/issue-986-design-iron-laws`（分支 `feat/986-design-iron-laws`）。整体需求已由 `guru-clarify-requirements:task_scope_requirements_acceptance` 发布为公共 `accepted_scope`。
- **本批输入与依赖**：依赖本仓既有 `trellis/presets/guru-team/`、`trellis/skills/guru-team/packages/`、`guru-upgrade-tools` 受管工具更新链路、`check-dogfood-overlay-drift.sh` 及 Python `unittest` 测试套件；无跨仓或上游 CLI 变更依赖。
- **剩余责任与整体 Completion 关系**：D1 覆盖 `accepted_scope` 的全部 `R01`–`R04` 与 `AC01`–`AC03`，不留后继功能切片责任。D1 经独立完整 Branch Review、PR 发布并合入 `main` 后，即可直接进入 `guru-review-task-completion` 验证整项 Task 完成并推进 Issue `#986` 关闭与归档。

## 4. 本批调用方、场景与流程

- **S01（Issue 创建、需求澄清与就绪审核热区拦截）**：
  - 调用方：执行 `guru-create-issue`、`guru-clarify-requirements` 或 `guru-review-change-request` 的 AI Agent。
  - 前置条件：收到创建、修订或审核 Issue / 需求请求，按入口读取对应 `SKILL.md`、`issue-content.md` 及跨栈正负向受管规范。
  - 触发动作：起草 Issue 正文、收敛需求范围或执行开工就绪十维审核。
  - 处理行为：在 `SKILL.md` 首部与 `issue-content.md` 第 2–4 节直接应用 6 项正向要求与 9 类负向信号；对非当前业务核心目标的自造锁、幂等、回执、账本、预算、非底层安全框架加解密/签名/密钥轮换、功能开关、配置键值断言及多级 fallback 当轮直接剔除或退回原 owner 修订，不作为来源设计承诺或确认问题放行。
  - 可观察结果：产出的 Issue 正文或审核结论职责单一、边界清晰，无无依据防御性复杂度向下游传递。
- **S02（Phase 1 规划落笔、独立架构评估与规划审批）**：
  - 调用方：执行 `guru-author-task-plan`、`guru-maintain-architecture-baseline`（`candidate_assessment` / `final_plan`）与 `guru-approve-task-plan` 的 AI Agent。
  - 前置条件：选定 Delivery 进入 Phase 1，加载重构瘦身后的 `SKILL.md`、`planning-body.md`、模板及按需精读引用。
  - 触发动作：收敛候选方案、编写 `prd.md / design.md / implement.md`，并执行独立架构评估与八维规划审批。
  - 处理行为：跨 Skill 引用仅读取独立短文件或明确锚点小节（不背负历史退役墓碑与全篇中英重复段落）；`delivery-design.md` 第 4 节引导单一职责与角色解耦，第 6、7 节引导最短直接线性路径并禁止无业务依据增设防御/恢复协议；独立架构与审批门禁在首部语义判据与尾部自检双重把关下拦截过度设计，架构基线维护保持通用原则置顶、具名限定置底或独立索引。
  - 可观察结果：Phase 1 必读规则上下文显著缩减，规划产物逻辑直接清晰，无防御性工程惯性产物。
- **S03（Task-free 有界直接变更自检）**：
  - 调用方：执行 `guru-execute-task-free-change` 的 AI Agent。
  - 前置条件：`guru-select-workflow-mode` 选定 `task_free` 路径。
  - 触发动作：执行写前适用性检查、局部编辑与写后风险演进复核。
  - 处理行为：按 `SKILL.md` 首部正负向铁律与尾部调用前自检核验改动和定向测试，拒绝顺手引入防御分支、配置开关、伪安全签名或配置键值断言。
  - 可观察结果：无 Task 的快速改动同样维持职责清晰、减法优先与零防御膨胀。
- **S04（Canonical 分发、工具同步与兼容性验证）**：
  - 调用方：`guru-upgrade-tools` / preset 安装器、`check-dogfood-overlay-drift.sh` 及仓库自动化测试套件。
  - 前置条件：`trellis/` canonical 源与仓库文档完成更新。
  - 触发动作：在保留当前活跃 Task/session 状态下同步本工作树受管副本，并执行漂移、分发、接口与运行时测试。
  - 处理行为：将新增受管规范与修订后的 Skill 包完整投影至 `.trellis/` 及 `.agents/`、`.claude/`、`.codex/`、`.cursor/`，校验链接可达、schema/CLI 兼容且无 `.new` / `.bak` 残留。
  - 可观察结果：所有平台投影字节一致、零漂移、既有测试与新增分发断言全部通过。

## 5. 完整行为、条件与约束

1. **D1-R01（关联整体 R01 / S01–S03）：建立跨技术栈通用正负向设计铁律受管规范**
   - 在 `trellis/presets/guru-team/spec/workflow/` 新增单屏高密度（约 60–80 行）受管规范文件，并通过受管同步安装到 `.trellis/spec/workflow/`；全文不出现特定技术栈或单一业务仓私有组件名。
   - **适用条件与例外否定边界**：除非经用户显式确认的当前业务需求本身将该机制作为核心业务交付物（例如核心账务系统的账本、明确要求的外部幂等接口契约、或底层安全框架本身的密码学原语），否则在 Issue 创建/修订/审核、Phase 1 规划/架构评估/审批、Task-free 直接变更任一环节出现 9 类负向信号之一，均须在当轮直接剔除或退回修订，禁止转为待用户确认问题、后续 follow-up 或放行条件。真实身份认证、服务端权限/归属过滤、敏感凭据脱敏与标准密码哈希存储等必要安全边界必须保留，不得误删。
   - **6 项正向要求完整覆盖**：
     1. 职责归属单一与角色行为充分解耦：入口/视图层只负责参数校验、交互编排与展示映射；领域层独占业务规则与原子边界；工具层只承载无业务语义且多处复用的纯技术能力；业务身份、持久化字面值与界面展示文案严格分离。
     2. 最短直接完成路径：设计优雅、逻辑清晰；单一原子边界直达结果，不拆无谓异步协调或中间状态层；查询操作保持纯读（Pure Read），数据与远程 I/O 采用集合级批量读写。
     3. 真实业务分支与边界覆盖全面：完整覆盖受支持场景的主路径、业务拒绝分支、空值/边界值与清晰结构化错误返回，不臆造对抗攻击或极端基础设施灾难剧本。
     4. 减法优先、单向收敛、无 hack 式旁路代码：优先复用或原位兼容演进既有契约；退役链路与无直接 consumer 的字段/接口/分支直接干净删除，不用新状态、特殊补丁、错误文本字符串匹配或隐式 fallback 掩盖旧耦合。
     5. 环境、调用方版本与一次性维护解耦：业务逻辑只消费显式契约输入，不按部署环境名或客户端版本号分叉；数据迁移/回填、索引准备等一次性操作走链外独立入口，不混入启动流程、在线请求或常驻任务。
     6. 行为驱动验证与完整闭环交付：测试只验证消费者的可观察业务行为与输出；默认按完整业务闭环整体交付，不按内部代码层次碎片化拆单；静态检查、本地测试与目标环境证据诚实分层报告。
   - **9 类负向信号完整覆盖**：
     1. 功能启停开关与配置审批门禁：对已确认交付功能增加 `enabled/paused/activation/standby/ready/feature_flag` 及其改名载体；业务代码用预设常量/范围或配置项数量审批环境配置；将局部功能前置扩张为全局启动或发布门禁。
     2. 配置键值断言与实现绑定测试：单测、集成测试、CI 或交付门禁对任何配置 key/value 本身做 `assert` 或期望校验；将某把锁、内部版本或非契约调用顺序固化为测试断言；凑 mock 或篡改已确认业务语义“碰绿”。
     3. 并发控制、执行仲裁与防变重读（TOCTOU 焦虑）：锁、`lease`、`heartbeat`、`epoch/fence`、`CAS`、`singleflight`、单实例/`single-writer` 正确性假设、`leader election`、队列串行化、屏障、`exactly-once` 仲裁；为防读取到保存/展示间原数据变化而引入重读比对、读时版本校验、主动刷新或快照冻结。
     4. 自造幂等、操作回执与读路径写副作用：自增 `idempotency_key`、操作记录（`operation/attempt record`）、回执表（`receipt`）、请求去重/结果重放存储；对搜索/推荐等天然动态列表要求幂等或冻结批次；纯读查询（GET/Query）夹带懒初始化、状态推进或回执写入；用缓存命中替代权限、资格或业务真值。
     5. 自造流水账本与内部业务版本：非核心账务需求自建流水账本（`ledger`）、持久审计台账、长期迁移清册；公共接口版本外自造 `state_version/revision/generation/ETag/watermark/schema_version` 等内部业务版本字段。
     6. 生产预算、配额与限流降级：token 预算、配额账本（`quota/credit/reservation`）、调用预算（`usage/call budget`）、限流器（`rate limiter`）、重试预算（`retry budget`）、成本估算裁剪或用量降级（外部协议固有传输 timeout/cancel 及对不确定性 LLM API 的既有有界调用重试除外，但不得扩写为预算系统）。
     7. 基础设施失败兜底、幽灵兼容与投机预留：多级 fallback、本地降级缓存、兜底补偿队列、超时盲重放副作用；保留已退役回退路由、永久双读双写、在线驻留迁移兼容逻辑；单一调用点预留 `extensions/metadata` 万能容器、空 plugin/hook 或无第二调用方的抽象层。
     8. 伪安全防篡改、非底层安全框架自造加解密/签名与密钥轮换：绝大部分非底层安全框架型普通业务（不仅限于分页 `cursor/page_token`，涵盖一切非机密业务参数、筛选/路由状态、回调上下文、普通已鉴权业务接口与本地非敏感缓存）自造对称/非对称加解密（AES/RSA）、HMAC 签名、JWT 封装、`KeyRing` 多版本密钥轮换、环境密钥依赖、参数 TTL 过期控制、二次请求签名、`timestamp + nonce` 防重放、自定义 ID 加密混淆或内部防篡改哈希/digest 链（普通不透明参数只需 Base64URL JSON 等无密钥编码，访问安全由服务端真实身份与可见性查询条件保证）。
     9. Hack 式旁路、循环 I/O 与职责越界：读取部署环境名（`dev/test/prod`）或客户端版本号分叉业务逻辑；循环/回调/递归内逐实体查库或远程请求（N+1）；用错误字符串文本匹配决定业务分支、吞错返回伪成功或“成功数据+业务错误”；HTTP Header 塞业务字段；业务开发越界修改通用 CI/CD。

2. **D1-R02（关联整体 R02 / S01–S03）：四个高注意力热区植入与规划模板反诱导**
   - 遵循本批 `design.md` 第 3 节唯一来源设计处置，在以下四个热区植入约 300 字以内的高密度正负向锚点并指向 D1-R01 受管规范：
     - **热区 A（Issue 源头）**：`guru-clarify-requirements/references/issue-content.md`（第 2、3、4 节）及 `guru-create-issue/SKILL.md`、`guru-clarify-requirements/SKILL.md`、`guru-review-change-request/SKILL.md` 首部语义门禁判据。
     - **热区 B（Phase 1 规划与设计模板）**：`guru-author-task-plan/references/planning-body.md` 顶部与写作自检、`guru-author-task-plan/references/authoring.md` 候选形成规则及 `guru-author-task-plan/templates/delivery-design.md`（第 4 节强化单一职责、角色行为解耦与身份/存储/展示分离；第 6、7 节改为默认写最短直接线性主路径与直接结构化错误返回，明确禁止无业务目标依据增设中间状态、锁、幂等、回执、账本、预算、非底层安全框架加解密/签名/密钥轮换、配置开关或多级恢复协议）。
     - **热区 C（Phase 1 架构评估与规划审批）**：`guru-maintain-architecture-baseline/SKILL.md` 与 `guru-approve-task-plan/SKILL.md` 首部核心语义判据；并在 `guru-maintain-architecture-baseline/references/contract.md` 明确“架构基线文档的通用原则与绝对边界永远置顶，历史演进与具名例外限定置底或独立索引”。
     - **热区 D（Task-free 有界直接变更）**：`guru-execute-task-free-change/SKILL.md` 的写前适用性判断与写后风险演进自检。

3. **D1-R03（关联整体 R03 / S01–S03）：面向注意力机制的 7 个 Skill 与共享规范重构瘦身**
   - **首尾黄金区重排（Semantic-First, Plumbing-Last）**：7 个目标 `SKILL.md`（`guru-create-issue`、`guru-clarify-requirements`、`guru-review-change-request`、`guru-author-task-plan`、`guru-approve-task-plan`、`guru-maintain-architecture-baseline`、`guru-execute-task-free-change`）保留必要的阅读引导与跨包引用链接（满足既有分发测试断言），紧随其后在首部放置核心职责、正负向设计铁律与通过/拦截语义判据；CLI wrapper 调用参数、stdin/receipt 载体规则与构造报错恢复统一置后或下沉至 `references/`；文档尾部在正式调用前保留精炼的语义自检清单。
   - **剥离常规必读正文中的历史迁移墓碑**：将 7 个目标 Skill 的 `SKILL.md`、`references/contract.md` 以及 `trellis/presets/guru-team/spec/workflow/quality-guidelines.md` 中仅供历史溯源的 `Retired #...`、`pinned-old`、`MIGRATION-*` 退役叙述段落迁出运行时常规必读正文（移入独立历史参考文件或收敛为单行按需链接），不改变确定性 runtime 对旧输入的拒绝校验及测试夹具。
   - **合并重复样板与收敛跨文件引用边界**：
     - 将目标 `SKILL.md` 中重复出现的 `Qualification Applicability` + 尾部 `Qualification target identity` 等三处 `normal / solution / root` 套话合并为单段紧凑规则，完整保留先读三份短 `applicability.md`、按需显式加载、不造空输入/结果的全部语义与既有 `#qualification-applicability` 锚点兼容。
     - 将跨 Skill 高频引用的 `Adopted-mechanism review`（位于 `guru-maintain-architecture-baseline`）与 `Test And Validation Value`（位于 `quality-guidelines.md`）建立独立短参考或明确小节精读边界，并在 `quality-guidelines.md` 剥离历史退役质量章节，避免调用方整篇加载上千行无关历史内容。
     - 将 `trellis/presets/guru-team/spec/workflow/clear-technical-writing.md` 由全篇中英逐段双写重构瘦身为“中文主正文 + 必要的 ASD-STE100 英文专有来源名称、FAQ 定位标题与采用边界”，100% 保留 `GTW-001`–`GTW-012` 的规则编号、义务强度、完整条件、否定、例外与加载职责。

4. **D1-R04（关联整体 R04 / S04）：Canonical 源头同步与公共合同兼容**
   - 全部改动从 `trellis/` canonical 源发起，保持所有 Skill `interface.json`、JSON Schema、typed exits、companion scripts CLI 及已有分发校验兼容。
   - 在活跃 Task 工作树中通过 `guru-upgrade-tools` 受管机制同步 dogfood（`.trellis/`）与 `antigravity`、`claude`、`codex`、`cursor` 4 个默认平台投影，保证 `check-dogfood-overlay-drift.sh` 零漂移且无 `.new` / `.bak` 残留。

## 6. 本批验收、验证方式与未决项

- **AC01（正负向铁律完整性与四热区落位，对应 D1-R01、D1-R02 / S01–S03）**：
  - 入口与输入：检查 `trellis/presets/guru-team/spec/workflow/` 及 `.trellis/spec/workflow/` 下的新增跨栈正负向规范，以及 7 个目标 `SKILL.md`、`issue-content.md`、`planning-body.md`、`authoring.md`、`guru-maintain-architecture-baseline/references/contract.md`、`templates/delivery-design.md`。
  - 预期观察：新增规范单屏高密度、无特定技术栈私有绑定，完整包含 6 项正向要求、9 类负向信号（含非底层安全框架自造加解密/签名/密钥轮换泛化规则、禁功能启停开关与禁测试断言配置键值）及业务目标例外边界；四个热区首尾均植入近距强锚点，`delivery-design.md` 第 4、6、7 节完成解耦强化与反防御诱导改造，架构维护合同明确通用原则置顶与具名限定置底/独立索引。
- **AC02（注意力结构重构与瘦身实效，对应 D1-R03 / S01–S03）**：
  - 入口与输入：对比基线 `main@b87c24257` 与修改后 7 个目标 `SKILL.md`、`references/contract.md`、`quality-guidelines.md`、`clear-technical-writing.md` 的行数、章节顺序与条款覆盖。
  - 预期观察：7 个目标 `SKILL.md` 全部完成“语义置顶、管道置后/下沉、Qualifier 套话合一与尾部调用前语义自检”；常规必读正文中的历史退役墓碑已迁出；`clear-technical-writing.md` 去除中英逐段重复且 `GTW-001`–`GTW-012` 语义与例外零丢失；跨 Skill 共用章节具备明确精读边界，总行数显著下降。
- **AC03（受管投影一致性与全量相关测试通过，对应 D1-R04 / S04）**：
  - 入口与输入：运行 `guru-upgrade-tools` 受管同步、`bash trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh`、`test_clear_technical_writing.py`、`test_issue_content_distribution.py`、`test_planning_body_distribution.py`、`test_review_sufficiency_distribution.py`、7 个目标 Skill 包的 `tests/`、`trellis/skills/guru-team/runtime/tests/` 及 `git diff --check`。
  - 预期观察：所有测试退出码为 `0`，canonical、dogfood 与 4 个默认平台投影字节完全一致，活跃 Task/session 状态完好保留，无漂移、无 `.new` / `.bak` sidecar、无空白格式问题。以上结果直接支撑整项 Task Completion 验收。
- **本批实际未决项**：无必要未决项。

## 7. Canonical 引用与本轮差额

| 体系与单元 locator | 命中章节 / Identity | 本批用途与本轮实际差额 |
| --- | --- | --- |
| `docs/architecture/README.md`、`docs/architecture/00-foundation/baseline.md` | `guru-trellis-architecture`（`active`） | 架构基线根入口与基础分层约束；本轮不改共享导航入口或基础分层身份 |
| `docs/architecture/00-foundation/design-constitution.md` | `guru-trellis-design-constitution-v1`（五原则与最小必要复杂度） | 本仓五原则权威；本轮将跨技术栈正负向设计铁律下沉为 preset 可分发的通用 workflow spec 与 7 个公共 Skill 注意力热区规则，与五原则完全一致且不修改本仓宪法定义 |
| `docs/architecture/06-governance/change-contract.md` | `guru-trellis-architecture-change-contract-v1` | 架构变更评估、隔离贡献与 `final_integration` / 提交后独立完整 Review 合同；本轮严格按该合同执行双阶段 Planning 评估与后续晋升判断 |
| `docs/architecture/03-domains/issue-review-intake.md`、`qualifier-applicability.md`、`review-sufficiency.md`、`docs/architecture/04-integrations/distribution.md` | `ARCH-DOM-ISSUE-REVIEW-INTAKE`、`ARCH-DOM-QUALIFIER-APPLICABILITY`、`ARCH-REVIEW-SUFFICIENCY`、`ARCH-INT-001/006` | 约束 Issue 创建/澄清/就绪责任、三 Qualifier 按需短条件读取、共同审核规则及 preset 多平台受管分发字节一致性；本轮保持全部公共边界、触发语义与分发机制不变，如独立 Architecture 评估判定存在架构知识差额则按原 owner 维护对应单元 |
| `docs/requirements/current/issue-content.md`、`docs/design/current/issue-content.md`、`docs/test/current/issue-content.md` | `RDT-REQ-ISSUE-CONTENT` 及配对 Design/Test | 定义 `issue-content.md` 与 `guru-create-issue` / `guru-clarify-requirements` / `guru-review-change-request` 的内容审核责任；本轮在唯一 Issue 内容规范与三入口补充跨栈正负向铁律锚点及结构瘦身，需在提交前经 RDT owner 同步该组单元的本轮差额 |
| `docs/requirements/current/behavior-validation-method.md`、`docs/design/current/behavior-validation-method.md`、`docs/test/current/behavior-validation-method.md` | 行为验证方法与 `Test And Validation Value` 对应 R/D/T 单元 | 定义 `quality-guidelines.md#test-and-validation-value`、`planning-body.md` 与 `review-sufficiency.md` 的验证价值与最小有效验收规则；本轮同步跨栈正负向铁律（禁测试断言配置键值、行为驱动验证）与共享规范瘦身边界，需经 RDT owner 同步对应差额 |
| `docs/requirements/current/qualifier-applicability.md`、`docs/design/current/qualifier-applicability.md`、`docs/test/current/qualifier-applicability.md` | `REQ-793` / `DES-793` / `TST-793` | 定义三 Qualifier 短 `applicability.md` 按需触发合同；本轮仅合并各目标 `SKILL.md` 内重复样板表述，保留全部触发条件、锚点与显式对象输入版本不变 |
