# 强化需求与规划链路跨技术栈正负向设计铁律，并按 LLM 注意力机制重构瘦身相关 Skill 与规范整体需求

## 1. 来源与术语

| 来源标识 | 可解析 locator | 章节 / 条款 | 来源角色 | 本 Task 用途 |
| --- | --- | --- | --- | --- |
| SRC-01 | `https://github.com/castbox/guru-trellis/issues/986` | 背景与问题、目标与范围、行为要求 §1、约束与验收 | 要求（Direct Source） | 定义整体目标、非目标、6 项跨栈正向要求、9 类跨栈负向信号、适用边界与整体验收责任 |
| SRC-02 | `https://github.com/castbox/guru-trellis/issues/986` | 行为要求 §2 四个高注意力热区的确定性植入、§3 面向注意力机制的结构重构与瘦身 | 约定设计（Normative Source Design） | 约束四个注意力热区的落点、目标 7 个 Skill 与 2 个高频共享规范的重构瘦身边界（具体处置落点由所选 Delivery `design.md` 第 3 节唯一维护） |
| SRC-03 | `https://github.com/castbox/guru-trellis/issues/986#issuecomment-7723301971` | 审核评论全文 | 证据 | 记录基线 `main@b87c24257` 下的完整需求与独立交付就绪度审核结论 |
| SRC-04 | `AGENTS.md` | §2 核心边界、§2.1 诚实协作假设、§3 Skill-first 模块化、§6 验证范围、§7 抗漂移门禁 | 要求 | 约束 canonical 源头修改、零 Public API 静默破坏、受管同步与最小可靠验证范围 |
| SRC-05 | `docs/architecture/00-foundation/design-constitution.md` | 五项设计原则与最小必要复杂度适用范围 | 要求 | 本仓设计宪法权威（`guru-trellis-design-constitution-v1`） |

**术语说明：**

- **跨技术栈通用正负向铁律**：剥离特定语言、框架与单一业务仓私有细节后，适用于后端、前端 Web/App、CLI/SDK 与 Agent 工作流的正向设计准则与负向过度/防御设计反模式词表。
- **注意力热区（Primacy / Recency Hotspots）**：Transformer 自注意力权重最高的文档首部（Primacy 区）、正式调用前尾部自检（Recency 区）以及贴近生成光标的共享正文规范和规划模板章节。
- **历史迁移墓碑（Historical Tombstones）**：`SKILL.md`、`references/contract.md` 与 `quality-guidelines.md` 中仅供历史溯源或旧版本对照的 `Retired #...`、`pinned-old`、`MIGRATION-*` 退役叙述段落。

## 2. 背景与问题

按固定开发基线 `main@b87c24257461109d611225a2159049a0890bf759` 核查：

1. **源头与落笔热区缺少高浓度跨栈正负向锚点**
   - 本仓 `docs/architecture/00-foundation/design-constitution.md` 仅作用于本仓，而通过 preset 分发到各业务仓库的需求/规划链路（`guru-create-issue`、`guru-clarify-requirements`、`guru-review-change-request`、`guru-author-task-plan`、`guru-maintain-architecture-baseline`、`guru-approve-task-plan`、`guru-execute-task-free-change`）在贴近生成与评审光标的位置缺少高信噪比的正向准则与具象反模式词表。
   - `trellis/skills/guru-team/packages/guru-clarify-requirements/references/issue-content.md`（第 19–20、37–50 行）仅有抽象的“不因防御性推断扩张控制机制”，且允许 Issue 写入“设计方案”；一旦过度防御或职责耦合的设计混入 Issue 正文，进入 Phase 1 后会被当作规范性来源承诺向下游传递。
   - `trellis/skills/guru-team/packages/guru-author-task-plan/templates/delivery-design.md`（第 18–32 行）第 6、7 节要求填写状态、失败流程与重试/恢复点，缺少局部反防御锚点平衡，容易在落笔时激活 LLM 预训练中的防御性工程惯性。
   - `trellis/skills/guru-team/packages/guru-approve-task-plan/SKILL.md`（第 94–95 行）虽有一句局部拒绝说明，但位置滞后于全套规划成稿之后，且缺少角色行为解耦、自造幂等/回执、账本、调用预算、非底层安全框架自造加解密/签名/密钥轮换、功能启停开关与测试断言配置键值等关键覆盖。
2. **规则包补丁式膨胀导致注意力错位（Lost-in-the-Middle）**
   - 单次进入 Phase 1 规划前需加载数千行规则（如 `guru-clarify-requirements` 包约 1,587 行、`guru-maintain-architecture-baseline` 包约 1,255 行、`trellis/presets/guru-team/spec/workflow/quality-guidelines.md` 2,064 行、`trellis/presets/guru-team/spec/workflow/clear-technical-writing.md` 212 行全篇中英逐段双写）。
   - 各目标 `SKILL.md` 首尾高注意力区被加载声明、分三处重复粘贴的 `normal / solution / root` Qualifier 触发套话、CLI 信封拼装及历史迁移墓碑占满，核心语义判据被挤压到长文档中段或跨跳大文件中。

## 3. 目标与非目标

**整体目标与承担范围：**

- 在 `trellis/presets/guru-team/spec/workflow/` 建立单屏高密度的跨技术栈通用架构审美与反防御设计受管规范（同步 `.trellis/spec/workflow/` 安装投影），完整定义 6 项正向要求、9 类负向信号与业务目标例外边界。
- 在 Issue 生成/审核、Phase 1 规划落笔与模板、Phase 1 架构评估与审批、Task-free 直接修改 4 个关键注意力热区的首尾黄金区植入约 300 字以内的近距强锚点，并消除规划模板对防御性机制的反向诱导。
- 对 7 个目标 Skill（`guru-create-issue`、`guru-clarify-requirements`、`guru-review-change-request`、`guru-author-task-plan`、`guru-approve-task-plan`、`guru-maintain-architecture-baseline`、`guru-execute-task-free-change`）的 Markdown 控制面以及高频共享规范 `quality-guidelines.md`、`clear-technical-writing.md` 执行面向注意力机制的重构与瘦身。
- 通过受管机制同步 canonical、dogfood 与 4 个默认平台（`antigravity`、`claude`、`codex`、`cursor`）投影并完成完整工程与漂移校验，承担整项 Task Completion 责任。

**明确非目标（排除项）：**

- 不改变任何 Public Skill API：Skill ID、`interface.json`、JSON Schema、typed exits、companion script CLI 参数及全局路由拓扑保持零破坏性变更。
- 不新增机械关键词扫描门禁、评分器、编译缓存脚本、动态切片工具（如 `#721`）或新审批阶段；语义充分性仍由既有 AI owner 判断。
- 不将特定语言/框架或单一业务仓专属规则（如 Go-Guru ORM、`BizLocalClient`/Wire、Protobuf 枚举生成细节、`abtest-guru` 平台绑定或特定业务仓历史具名限定）写入公共扩展。
- 不追溯改写历史任务归档，不删除现有兼容性测试夹具依赖的旧版本验证资产（仅将历史退役说明迁出运行时常规必读正文）。

## 4. 真实调用方、场景与流程

- **S01（Issue 创建、澄清与就绪审核）**：
  - 调用方：执行 `guru-create-issue`、`guru-clarify-requirements` 或 `guru-review-change-request` 的运行时 AI Agent。
  - 前置条件：收到新建/修订/审核 Issue 或澄清需求请求，加载对应 `SKILL.md` 与 `issue-content.md`。
  - 触发动作：整理或审查 Issue 正文、候选设计方案与验收条件。
  - 处理行为：在 `SKILL.md` 首部与 `issue-content.md` 直接读取跨栈正负向铁律与统一受管规范，保留清晰职责边界与最小有效验收，当轮直接剔除无业务目标依据的防御性机制或配置开关/配置断言。
  - 可观察结果：产出的 Issue 草稿或审核结论职责解耦清晰，无无依据防御性设计混入成为来源承诺。
- **S02（Phase 1 规划落笔、架构评估与规划审批）**：
  - 调用方：执行 `guru-author-task-plan`、独立 `guru-maintain-architecture-baseline`（`candidate_assessment` / `final_plan`）与 `guru-approve-task-plan` 的 AI Agent。
  - 前置条件：Task 与选定 Delivery 进入 Phase 1，加载对应精简后的 `SKILL.md`、`planning-body.md`、模板及必要引用章节。
  - 触发动作：形成设计候选、编写 `prd.md / design.md / implement.md` 并执行独立架构评估与规划审批。
  - 处理行为：跨 Skill 引用仅按明确小节或独立短文件精读，无需加载数千行历史退役墓碑与双语重复文本；落笔 `delivery-design.md` 时受首尾近距锚点与反诱导提示约束，默认采用最短直接完成路径；独立架构与审批门禁按 6 正 + 9 负标尺拦截任何无依据过度设计，架构基线维护保持通用原则置顶、具名限定置底或独立索引。
  - 可观察结果：Phase 1 必读上下文显著瘦身，规划正文聚焦真实业务职责与直接主路径，无自造锁、幂等、账本、预算、非底层安全框架加解密/签名/KeyRing、配置开关或配置值断言。
- **S03（Task-free 有界直接变更）**：
  - 调用方：执行 `guru-execute-task-free-change` 的 AI Agent。
  - 前置条件：`guru-select-workflow-mode` 选定 `task_free` 路径。
  - 触发动作：执行写前适用性判断、有界代码编辑与写后风险复核。
  - 处理行为：按 `SKILL.md` 首尾正负向设计铁律自检改动与定向测试。
  - 可观察结果：跳过 Phase 1 的局部变更同样遵循职责解耦、减法优先与零防御性脑补。
- **S04（受管分发、平台投影同步与包级校验）**：
  - 调用方：仓库维护者、preset 安装/工具更新脚本及包校验测试。
  - 前置条件：`trellis/` canonical 源文件完成修订。
  - 触发动作：同步 dogfood 与 4 个默认平台投影，运行 drift、sidecar 与 package/runtime 测试。
  - 处理行为：确定性脚本核验 schema、命令接口、引用完整性、投影字节一致性与无残留 sidecar。
  - 可观察结果：所有受管投影一致、零漂移、既有 Public Skill API 与测试全部绿灯。

## 5. 行为要求

- **R01（跨技术栈通用正负向基线规范，关联 S01–S03、SRC-01）**：
  - 在 `trellis/presets/guru-team/spec/workflow/` 新增单屏高密度受管规范（并同步 `.trellis/spec/workflow/`），不含任何特定技术栈私有绑定。
  - **适用总边界**：除非当前经用户显式确认的业务需求本身将某项机制（如核心账务系统的账本、明确要求的外部幂等契约、或底层安全框架本身的密码学能力）作为核心交付目标，否则在创建/修订/审核 Issue、Phase 1 规划/架构评估/审批及 Task-free 执行中出现任一负向信号，均判定为无依据防御性或过度设计，须在当轮直接剔除或退回修订，不得转为确认问题、后续任务或放行条件；真实认证鉴权、服务端权限/归属过滤、敏感凭据脱敏与标准密码哈希等必要安全职责正常保留。
  - **完整包含 6 项正向要求**：(1) 职责归属单一与角色行为充分解耦（入口/领域/工具分层清晰，业务身份、持久化字面值与展示文案严格分离）；(2) 最短直接完成路径（单一原子边界直达结果，查询保持纯读，I/O 集合批量化）；(3) 真实业务分支与边界覆盖全面（主路径、业务拒绝分支、空值/边界值与结构化错误返回完整，不臆造对抗或灾难剧本）；(4) 减法优先、单向收敛、无 hack 式旁路代码（退役与无 consumer 资产直接删除，不用特殊补丁、错误文本匹配或隐式 fallback 掩盖耦合）；(5) 环境、调用方版本与一次性维护解耦（业务逻辑不按部署环境名或客户端版本号分叉，数据迁移/回填/索引准备走链外独立入口）；(6) 行为驱动验证与完整闭环交付（测试只验证消费者可观察行为与输出，默认按完整业务闭环整体交付，证据诚实分层）。
  - **完整包含 9 类负向信号**：(1) 功能启停开关（`enabled/paused/activation/standby/ready/feature_flag` 及其改名载体）与业务代码审批环境配置/局部前置扩为全局门禁；(2) 测试、CI 或门禁断言任何配置 key/value 本身，或固化私有锁/内部版本/非契约顺序与篡改语义“碰绿”；(3) 并发控制与防变重读（锁、`lease`、`heartbeat`、`epoch/fence`、`CAS`、`singleflight`、单实例正确性假设、`leader election`、队列串行化、屏障、`exactly-once` 仲裁，以及防读取到保存/展示间原数据变化的重读比对、读时版本校验、主动刷新或快照冻结）；(4) 自造幂等键、操作记录、回执表、请求去重/结果重放、动态列表冻结、纯读查询夹带写副作用、缓存命中替代权限/资格/业务真值；(5) 非核心账务自建流水账本（`ledger`）/审计台账/长期迁移清册，或公共接口版本外自造 `state_version/revision/generation/ETag/watermark/schema_version` 等内部业务版本；(6) 生产 token/配额/调用/限流/重试预算与用量降级（传输协议固有 timeout/cancel 及不确定性 LLM API 既有有界重试除外，但不得扩为预算系统）；(7) 基础设施失败多级 fallback/降级缓存/补偿队列/超时盲重放、保留已退役回退路由/永久双读双写/在线驻留迁移兼容逻辑、单一调用点预留 `extensions/metadata` 或无第二调用方抽象；(8) 非底层安全框架型普通业务自造对称/非对称加解密（AES/RSA）、HMAC 签名、JWT 封装、`KeyRing` 密钥轮换、环境密钥依赖、参数 TTL 过期控制、二次请求签名、`timestamp + nonce` 防重放、自定义 ID 加密混淆或内部防篡改哈希/digest 链（涵盖分页 `cursor/page_token` 及一切非机密业务参数、状态、回调上下文、普通已鉴权接口与本地非敏感缓存）；(9) 读取部署环境名或客户端版本号分叉业务逻辑、循环内逐实体 I/O（N+1）、错误字符串匹配业务分支、吞错返回伪成功或“成功数据+业务错误”、HTTP Header 塞业务字段、业务开发越界改通用 CI/CD。
- **R02（四个高注意力热区确定性植入与模板反诱导，关联 S01–S03、SRC-02）**：
  - 将约 300 字以内的浓缩高密度正负向指令块（并指向 R01 受管规范）植入四个热区：(1) `guru-clarify-requirements/references/issue-content.md`（§2、§3、§4）及 `guru-create-issue`、`guru-clarify-requirements`、`guru-review-change-request` 的 `SKILL.md` 首部语义门禁判据；(2) `guru-author-task-plan/references/planning-body.md` 顶部与自检清单、`references/authoring.md` 候选形成规则及 `templates/delivery-design.md`（§4 强化职责单一与角色解耦，§6、§7 改为默认写最短直接线性主路径并严禁无明确业务目标增设防御/恢复协议）；(3) `guru-maintain-architecture-baseline/SKILL.md` 与 `guru-approve-task-plan/SKILL.md` 首部核心判据，并在架构基线维护规范中明确“通用原则与绝对边界永远置顶，具名限定/过渡条款置底或独立索引”；(4) `guru-execute-task-free-change/SKILL.md` 的写前适用性与写后风险自检。
- **R03（面向注意力机制的结构重构与有效瘦身，关联 S01–S03、SRC-02）**：
  - **首尾黄金区重排（Semantic-First, Plumbing-Last）**：7 个目标 `SKILL.md` 首部优先放置职责边界、正负向设计铁律与核心通过/拦截语义判据；尾部在正式调用前收敛精炼语义自检；CLI wrapper 调用语法、stdin/receipt 传递与同范围构造报错恢复下沉至 `references/` 或统一置后。
  - **剥离运行时常规必读正文中的历史迁移墓碑**：将 7 个目标 Skill 的 `SKILL.md`、`references/contract.md` 及 `quality-guidelines.md` 中仅供历史溯源的 `Retired #...`、`pinned-old`、`MIGRATION-*` 退役段落迁出常规运行时必读正文（移入独立历史/迁移参考或仅留按需索引），保持确定性脚本对旧输入的 fail-closed 拦截能力。
  - **合并重复样板与高频共享规范降噪**：将各目标 `SKILL.md` 中分三处粘贴的 `normal / solution / root` Qualifier 触发套话收拢为单段紧凑规则（保持按需读取各自 `applicability.md` 语义不变）；将跨 Skill 高频引用的 `Adopted-mechanism review` 与 `Test And Validation Value` 拆为独立短文件或明确按锚点小节精读边界；将 `clear-technical-writing.md` 由全篇中英逐段双写瘦身为“中文主正文 + 必要的 ASD-STE100 英文专有来源术语与采用边界”，100% 保留 `GTW-001` 至 `GTW-012` 全部规则含义、编号、义务强度与例外条件。
- **R04（Canonical 源头同步与公共合同零破坏，关联 S04、SRC-01、SRC-04）**：
  - 全部修改从 `trellis/` canonical 源发起，保留既有 Public Skill ID、`interface.json`、JSON Schema、typed exits、companion scripts 与路由拓扑不变，同步 dogfood 与 4 个默认平台投影并通过校验。

## 6. 约束与依赖

- **接口与兼容约束**：零 Public Skill I/O 破坏性变更；`discover-skill-contract`、各 Skill `invoke.sh` / recorder / checker CLI 与 schema 验证行为保持兼容。
- **受管同步约束**：不得手改 dogfood 副本绕过安装同步与 `check-dogfood-overlay-drift.sh`；不得留下未处理的 `.new` / `.bak` sidecar。
- **语言与写作约束**：遵守 `.trellis/spec/workflow/clear-technical-writing.md`（`GTW-001`–`GTW-012`）；压缩篇幅不得丢失原有完整条件、否定、例外、顺序与兼容边界（`GTW-001`）。
- **外部依赖**：无跨仓或上游 `castbox/Trellis` 依赖，本仓独立闭环交付。

## 7. 可观察验收与验证方式

- **AC01（正负向铁律与热区落位，对应 R01、R02 / S01–S03）**：
  - 验证入口与输入：读取 `trellis/presets/guru-team/spec/workflow/` 及 `.trellis/spec/workflow/` 下的新增通用规范、7 个目标 `SKILL.md`、`issue-content.md`、`planning-body.md`、`authoring.md`、架构维护合同及 `templates/delivery-design.md`。
  - 预期可观察结果：通用规范完整覆盖 6 项正向要求、9 类负向信号与适用边界且无特定技术栈私有绑定；4 个热区首尾注意力位均完成近距强锚点植入，`delivery-design.md` 已消除防御诱导提示，架构维护合同明确通用原则置顶、具名限定置底或独立索引。
- **AC02（注意力布局重构与瘦身实效，对应 R03 / S01–S03）**：
  - 验证入口与输入：检查 7 个目标 `SKILL.md` 与 `references/`、`quality-guidelines.md`、`clear-technical-writing.md`，对比重构前后行数、段落布局与规则条款完整性。
  - 预期可观察结果：7 个目标 `SKILL.md` 均实现“语义置顶、管道下沉、三处 Qualifier 套话合一”；常规必读正文中的历史退役墓碑已剥离；`clear-technical-writing.md` 完成保义单语化瘦身且 `GTW-001`–`GTW-012` 无任何规则或例外缺失；跨 Skill 共用章节具备明确短文件/小节精读边界，进入 Phase 1 规划前的必读规则总行数较基线显著缩减。
- **AC03（公共合同兼容与全平台投影无漂移，对应 R04 / S04）**：
  - 验证入口与输入：执行受管同步入口、`trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh`、包级/运行时单元与集成测试及 `git diff --check`。
  - 预期可观察结果：所有受影响 Skill package/runtime 校验与测试全部通过；canonical、dogfood 与 `antigravity`、`claude`、`codex`、`cursor` 4 个平台投影完全一致，无漂移、无残留 `.new` / `.bak` sidecar、无格式错误。

## 8. 实际未决项

无必要未决问题。
