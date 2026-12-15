# 交付切片 D1：强化需求与规划链路跨技术栈正负向设计铁律及注意力布局重构设计

## 1. 设计目标、需求承接与内容基线

- **需求与验收承接**：本批（D1）全量承接 Task `986-design-iron-laws`（`lifecycle_generation = 0`）整体已接受范围（`.trellis/tasks/12-15-986-design-iron-laws/prd.md`）及本批 [prd.md](prd.md) 的 `D1-R01`–`D1-R04`、场景 `S01`–`S04` 与验收 `AC01`–`AC03`，一次性闭环交付，不拆后继功能切片。
- **固定开发基线、Planning H0 与 PR 目标**：
  - 开发基线 `B`：`b87c24257461109d611225a2159049a0890bf759`（来源：`guru-sync-base` 同步确认并创建工作树分支 `feat/986-design-iron-laws` 时的 `main` 提交）；
  - Planning 观察点 `H0`：`b87c24257461109d611225a2159049a0890bf759`（尚未提交实现代码，`H0` 仅为规划期观察值而非最终实现 `HEAD`）；
  - 内容范围：围绕 `trellis/presets/guru-team/`、`trellis/skills/guru-team/packages/`（7 个目标 Skill 与跨包引用方）、受管 dogfood/平台投影、配对测试及 `docs/{architecture,requirements,design,test}/` 当前知识单元的完整 `B..HEAD` 变更；
  - PR 目标分支：`main`（`castbox/guru-trellis` 默认分支）。
- **阶段适用架构权威与独立 `candidate_assessment` 结论**：
  - 架构基线：`docs/architecture/README.md`（`identity = "guru-trellis-architecture"`, `status = "active"`）；
  - 设计宪法：`docs/architecture/00-foundation/design-constitution.md`（`identity = "guru-trellis-design-constitution-v1"`, `status = "current"`）；
  - 项目变更合同：`docs/architecture/06-governance/change-contract.md`（`identity = "guru-trellis-architecture-change-contract-v1"`, `required_concern_set = "guru-trellis-architecture-change-concerns-v1"`）；
  - 独立 `candidate_assessment` 结论（`freshness_identity = "sha256:b78682eab9aa1ea011d86bd24ae4a3f5679ff1f00f349ad9916d7b5987ec14b4"`）：`impact_kind = "architecture_impact"`，`change_path = "target_native"`，不推翻既有 ADR（`adr.required = false`），命中 `ADR-005`、`ADR-009`、`ADR-022`、`ADR-024`、`ADR-CONDITIONAL-QUALIFICATION`、`ADR-EXPLICIT-TASK-QUALIFICATION`、`ADR-REVIEW-SUFFICIENCY`、`ADR-KNOWLEDGE-NAVIGATION-ISOLATION`、`ADR-POSTCOMMIT-INDEPENDENT-REVIEW` 及 `ARCH-FND-002/006`、`ARCH-DOM-008/051/055/056`、`ARCH-INT-039/054`。

## 2. 当前系统、边界与目标差额

- **前序交付状态**：本切片为首个切片 D1，无前序已交付切片。
- **当前系统事实（基线 `main@b87c24257`）**：
  1. `trellis/presets/guru-team/scripts/python/apply_guru_team_trellis_preset.py` 通过 `MANAGED_SPEC_PATHS`（第 154–215 行，首项固定为 `clear-technical-writing.md`）将 `trellis/presets/guru-team/spec/workflow/*.md` 逐份安装到 `.trellis/spec/workflow/*.md`；`check-dogfood-overlay-drift.sh`、`test_preset_transaction_installer.py` 与 `verify_managed_python_update.py` 要求 `spec/workflow/` 下全部顶层 `*.md` 文件均纳入 `MANAGED_SPEC_PATHS` 且字节一致。
  2. 当前 `spec/workflow/` 包含 `subtraction-first-compatibility.md`（负责代码/文档减法优先、兼容例外确认与 3000 行拆分触发）、`review-sufficiency.md`（负责共同审核覆盖与完成语义）、`quality-guidelines.md`（2,064 行，混杂活跃验证规则与 `#389`、Publication Review、Finalization、Closeout、`#250/#577/#636` 等约 400 行历史退役段落）和 `clear-technical-writing.md`（212 行，全篇中英逐段双写），但缺少单屏高密度的跨技术栈正负向工程设计规范。
  3. 需求与规划链路 7 个目标 Skill（`guru-create-issue`、`guru-clarify-requirements`、`guru-review-change-request`、`guru-author-task-plan`、`guru-approve-task-plan`、`guru-maintain-architecture-baseline`、`guru-execute-task-free-change`）的 `SKILL.md` 首尾被加载提示、拆成三处的 `normal / solution / root` Qualifier 触发样板、CLI wrapper/receipt 管道细节及 `MIGRATION-* / pinned-old` 历史段落占据；`delivery-design.md` 第 6、7 节缺少反防御锚点；`Adopted-mechanism review` 内嵌于 964 行的 `guru-maintain-architecture-baseline/references/contract.md` 中。
- **本批目标差额与不改边界**：
  - **新增与修改范围**：新增 `clean-design-and-anti-defensive-policy.md` 与 `quality-guidelines-historical.md` 并注册至 `MANAGED_SPEC_PATHS`（保持 `MANAGED_SPEC_PATHS[0]` 不变）；在 4 个热区植入约 300 字近距强锚点并改造 `delivery-design.md` 第 4、6、7 节；完成 7 个目标 Skill（`SKILL.md`、`references/`）、`Adopted-mechanism review` 独立短文件、`quality-guidelines.md` 与 `clear-technical-writing.md` 的注意力重构与历史墓碑剥离；同步受控契约测试、`docs/architecture/` 与 `docs/{requirements,design,test}/` 当前知识单元及 dogfood/4 平台受管投影。
  - **严格不改边界**：不修改任何 `interface.json`、JSON Schema、typed exits、companion script Python/shell 语义或 CLI 参数、全局 workflow 路由边、上游 `trellis-*` 受保护文件及历史任务归档。

## 3. 来源设计处置（唯一）

本节唯一维护规范性来源设计 `SRC-02`（`https://github.com/castbox/guru-trellis/issues/986` 行为要求 §2、§3）的逐项承诺处置；[prd.md](prd.md) 与 [implement.md](implement.md) 仅引用本矩阵：

| 来源 locator / 条款 | 原承诺内容 | 处置 | 具体设计落点 | 理由与影响 | 上游处置 |
| --- | --- | --- | --- | --- | --- |
| `issues/986` 行为要求 §1 & §2 总要求 | 在 `trellis/presets/guru-team/spec/workflow/` 建立单屏高密度跨技术栈受管规范（约 60–80 行），定义 6 正 + 9 负 + 适用边界，并在四处热区植入 ~300 字近距锚点 | `retain` | 本设计 §4.1（新增 `clean-design-and-anti-defensive-policy.md` 并接入 `MANAGED_SPEC_PATHS`）及 §4.2 热区 A–D | 作为分发至业务仓的跨栈工程规范，不复制本仓 `design-constitution.md` 五原则正文（遵守 `ARCH-FND-006`），不与 `subtraction-first-compatibility.md` / `Test And Validation Value` 冲突双写 | 无需上游变更 |
| `issues/986` 行为要求 §2 热区 A（Issue 源头） | 在 `issue-content.md`（§2、§3、§4）及 `guru-create-issue`、`guru-clarify-requirements`、`guru-review-change-request` 的 `SKILL.md` 首部植入跨栈正负向判据 | `retain` | 本设计 §4.2 热区 A：更新 `issue-content.md` 第 2、3、4 节，并在上述 3 个 `SKILL.md` 首部语义门禁区植入浓缩正负向锚点与受管规范读取指引 | 在需求源头阻断无依据防御性设计混入 Issue 成为来源承诺，保留跨包 `issue-content.md` / `issue-review-comment.md` 链接兼容 | 无需上游变更 |
| `issues/986` 行为要求 §2 热区 B（Phase 1 规划与模板） | 在 `planning-body.md` 顶部与自检、`authoring.md` 候选形成规则植入正负向约束，改造 `templates/delivery-design.md` §4、§6、§7 消除防御诱导 | `retain` | 本设计 §4.2 热区 B：`planning-body.md` §1/§5、`authoring.md` 候选收敛节植入锚点；`delivery-design.md` §4 强化单一职责与身份/存储/展示分离，§6/§7 改为默认最短直接线性路径与结构化错误返回、严禁无业务目标增设锁/幂等/回执/账本/预算/伪安全加解密签名/开关/恢复协议 | 直接在 LLM 落笔设计正文的光标处消除模板对状态机与重试兜底的反向诱导 | 无需上游变更 |
| `issues/986` 行为要求 §2 热区 C（架构评估与规划审批） | 在 `guru-maintain-architecture-baseline/SKILL.md`、`guru-approve-task-plan/SKILL.md` 首部强化 6 正 + 9 负判据；架构维护规范明确“通用原则置顶，具名限定置底或独立索引” | `retain` | 本设计 §4.2 热区 C：两个 `SKILL.md` 首部植入核心拦截判据；`guru-maintain-architecture-baseline/references/contract.md` 权威维护节增补通用原则永远置顶、历史演进与具名例外置底或独立索引规则 | 确保独立架构评估与规划审批首尾高权重区聚焦真实职责解耦与反过度设计，防止未来基线文档被具名补丁稀释首部注意力 | 无需上游变更 |
| `issues/986` 行为要求 §2 热区 D（Task-free 直接变更） | 在 `guru-execute-task-free-change/SKILL.md` 的写前适用性与写后风险自检植入正负向设计铁律 | `retain` | 本设计 §4.2 热区 D：在 `guru-execute-task-free-change/SKILL.md` 首部职责区与尾部调用前自检植入正负向铁律 | 防止跳过 Phase 1 的快速局部改动顺手塞入防御分支、配置开关、伪安全签名或配置断言 | 无需上游变更 |
| `issues/986` 行为要求 §3.1（首尾黄金区重排） | 7 个目标 `SKILL.md` 按“语义置顶、管道下沉、尾部调用前语义自检”重排，CLI 语法与报错恢复下沉至 `references/` 或置后 | `retain` | 本设计 §4.3：7 个 `SKILL.md` 保持必读加载顺序（`companion-scripts.md#reading-required-contracts-in-full` / `clear-technical-writing.md` / 跨包必需链接），紧接首部核心职责与正负向判据，中部精简流程，置后 CLI 管道，尾部放置调用前语义自检 | 契合 Transformer 首因与近因效应，同时保留既有静态契约测试与分发测试依赖的关键短语和脚本路径 | 无需上游变更 |
| `issues/986` 行为要求 §3.2（剥离常规必读历史迁移墓碑） | 将 7 个目标 Skill 的 `SKILL.md`、`references/contract.md` 及 `quality-guidelines.md` 中的 `Retired #...`、`pinned-old`、`MIGRATION-*` 历史段落迁出常规必读正文 | `retain` | 本设计 §4.3 与 §4.4：各包历史迁移叙述移至包内按需参考 `references/historical-migrations.md`（仅留单行按需指引）；`quality-guidelines.md` 的历史退役章节迁入 `spec/workflow/quality-guidelines-historical.md`（纳入 `MANAGED_SPEC_PATHS`）并同步 `test_434_workflow_prose.py` 定位断言 | 大幅减少常规运行时无关历史噪声，同时保留全部确定性 schema fail-closed 拦截与历史资产可追溯性 | 无需上游变更 |
| `issues/986` 行为要求 §3.3（Qualifier 合一、共用章节边界与写作规范单语瘦身） | 三处 Qualifier 触发套话合为单段；`Adopted-mechanism review` 与 `Test And Validation Value` 拆为独立短文件或明确小节边界；`clear-technical-writing.md` 单语保义瘦身 | `retain` | 本设计 §4.3 与 §4.4：(1) 各目标 `SKILL.md` 保留 `## Qualification Applicability` 锚点并将 `normal/solution/root` 触发与目标身份收拢为紧凑单节；(2) `Adopted-mechanism review` 拆为 `guru-maintain-architecture-baseline/references/adopted-mechanism-review.md` 并更新跨包引用；`Test And Validation Value` 保持 `quality-guidelines.md#test-and-validation-value` 锚点并在各调用方明确仅读该节边界；(3) `clear-technical-writing.md` 去双语重复，100% 保留 `GTW-001`–`GTW-012` 与 ASD-STE100 来源采用边界 | 消除跨文件全量加载数千行无关内容的上下文浪费，把 `clear-technical-writing.md` 行数压缩约 45%–50% 且零语义损失 | 无需上游变更 |

## 4. 模块、职责与设计取舍

各模块严格保持**单一职责、角色行为充分解耦、无机械扫描或脚本语义越界**：

### 4.1 跨技术栈通用正负向受管规范与预设分发模块

- **核心文件**：
  - `trellis/presets/guru-team/spec/workflow/clean-design-and-anti-defensive-policy.md`（新增，约 70 行）
  - `trellis/presets/guru-team/spec/workflow/quality-guidelines-historical.md`（新增，承接从 `quality-guidelines.md` 剥离的历史退役验证章节）
  - `trellis/presets/guru-team/scripts/python/apply_guru_team_trellis_preset.py`（更新 `MANAGED_SPEC_PATHS`）
- **职责与边界**：
  - `clean-design-and-anti-defensive-policy.md` 唯一定义分发至目标业务仓的跨技术栈工程设计铁律：**适用总边界与业务目标例外**（仅当用户显式确认的当前业务需求本身将该机制作为核心交付物时例外；真实认证鉴权、服务端权限/归属过滤、敏感凭据脱敏与标准密码哈希正常保留；其余无依据负向信号当轮直接剔除或退回修订，不得转为确认问题、follow-up 或放行条件）、**6 项正向要求**、**9 类负向信号**（含泛化至一切非底层安全框架型普通业务的自造加解密/签名/`KeyRing` 密钥轮换/TTL/防重放/防篡改摘要链禁令、禁功能启停开关、禁测试断言配置 key/value）。
  - 与既有规范解耦：不复制本仓 `docs/architecture/00-foundation/design-constitution.md` 的五原则正文；代码/文档减法兼容对话与 3000 行拆分触发仍归 `subtraction-first-compatibility.md`；测试层级、替身语义与证据复用仍归 `quality-guidelines.md#test-and-validation-value`。
  - `MANAGED_SPEC_PATHS` 保持第 0 项 `clear-technical-writing.md` 位置不变，在其后追加 `clean-design-and-anti-defensive-policy.md` 与 `quality-guidelines-historical.md`，确保 `apply_guru_team_trellis_preset.py`、`guru-upgrade-tools`、`check-dogfood-overlay-drift.sh` 及全部安装器测试零冲突同步至 `.trellis/spec/workflow/`。

### 4.2 四个高注意力热区植入与规划模板反诱导模块

- **热区 A（Issue 创建、澄清与就绪审核）**：
  - `trellis/skills/guru-team/packages/guru-clarify-requirements/references/issue-content.md`：第 1 节补充加载 `.trellis/spec/workflow/clean-design-and-anti-defensive-policy.md`；第 2 节第 3–4 条强化单一职责解耦与 9 类负向信号当轮直接剔除规则；第 3 节《设计方案》子节明确 Issue 记录的设计方案同样受跨栈正负向铁律约束，严禁把未获业务目标授权的锁、幂等、账本、预算、非底层安全框架加解密/签名/密钥轮换、配置开关或配置值断言写入 Issue 固化为来源承诺；第 4 节审核自检增加正负向铁律核验。
  - `guru-create-issue/SKILL.md`、`guru-clarify-requirements/SKILL.md`、`guru-review-change-request/SKILL.md`：首部语义判据区植入 ~250–300 字高密度正负向锚点并指向 `.trellis/spec/workflow/clean-design-and-anti-defensive-policy.md`。
- **热区 B（Phase 1 规划与设计模板）**：
  - `guru-author-task-plan/references/planning-body.md`（§1 与 §5 自检）与 `references/authoring.md`（候选与方案形成节）：植入跨栈正负向铁律锚点，并将 `Adopted-mechanism review` 引用指向独立短文件 `../../guru-maintain-architecture-baseline/references/adopted-mechanism-review.md`，将 `Test And Validation Value` 明确为仅精读 `quality-guidelines.md#test-and-validation-value` 小节范围。
  - `guru-author-task-plan/templates/delivery-design.md`：
    - 第 4 节强化“职责归属单一、入口/领域/工具角色行为充分解耦，业务身份、持久化字面值与展示文案分离，减法优先无 hack 旁路”；
    - 第 6 节改为“默认写最短直接线性完成路径、真实业务拒绝分支、空值/边界值与清晰结构化错误返回；无持久状态机变化时只写直接执行顺序，严禁无业务目标依据增设中间状态层、锁/租约/CAS/防变重读、自造幂等/回执、流水账本/内部版本号、调用预算/限流或伪安全加解密/签名/密钥轮换”；
    - 第 7 节改为“仅在存在真实已发布外部消费者兼容、既有事务恢复契约或分阶段切片衔接时填写具体边界与退出删除条件；普通无状态或单原子边界业务直接写明‘单一直接路径完成，无需额外恢复、迁移或兼容层’，严禁为填表编造多级 fallback、降级缓存、补偿队列、双读双写或功能启停开关”。
- **热区 C（Phase 1 独立架构评估与规划审批）**：
  - `guru-maintain-architecture-baseline/SKILL.md` 与 `guru-approve-task-plan/SKILL.md`：首部核心职责与拦截判据区植入 6 正 + 9 负强锚点，明确无当前业务目标依据的负向机制一律按职责范围退回修订（`mechanism_revision_required` / `revision_required` / `architecture_conflict`），不得放行。
  - `guru-maintain-architecture-baseline/references/contract.md`：在权威维护与晋升规则中明确“架构基线与领域权威文档必须保持通用设计原则与绝对职责边界永远置顶，历史任务演进记录与具名过渡/例外限定一律置底或置于独立历史/索引章节，严禁在文档首部堆叠历史批次补丁稀释通用约束”。
- **热区 D（Task-free 有界直接变更）**：
  - `guru-execute-task-free-change/SKILL.md`：首部写前适用性与尾部写后风险演进自检植入跨栈正负向锚点，确保局部改动与定向测试同样严守职责解耦、行为驱动验证与零防御性脑补。

### 4.3 7 个目标 Skill 注意力对齐重构与瘦身模块

- **涉及包**：`guru-create-issue`、`guru-clarify-requirements`、`guru-review-change-request`、`guru-author-task-plan`、`guru-approve-task-plan`、`guru-maintain-architecture-baseline`、`guru-execute-task-free-change`。
- **统一四段注意力布局**：
  1. **入口必读头（紧凑 1 段）**：保留 `.trellis/spec/workflow/clear-technical-writing.md`（及审核类 Skill 的 `review-sufficiency.md`、`clean-design-and-anti-defensive-policy.md`）加载指引，满足 `test_clear_technical_writing.py` 与 `test_review_sufficiency_distribution.py` 顺序约束；
  2. **首部黄金区（Primacy：核心语义职责 + 跨栈正负向铁律 + 通过/拦截核心判据 + 单段合并版 `## Qualification Applicability`）**：将原先分散在首部、中部 `normal/solution`、尾部 `root` 与 `Qualification target identity` 的三处约 50–70 行重复文本合并为单一 `## Qualification Applicability` 紧凑节（约 16–22 行），保留对三份短 `applicability.md` 与按需 `explicit-taskdelivery-target` / `file-set-identity` 的精确相对链接及 `#qualification-applicability` 锚点；
  3. **中部与下部（Profiles、Typed Exits 与下沉的 CLI/Receipt 管道细节）**：保留当前活跃 profile 路由、typed exits 及现有 `tests/test_contract.py` / `test_semantic_retrieval_contract.py` 校验的关键规范语句（如 `The current executing AI is this Skill's semantic owner`、`owner_not_yet_executed`、精确脚本路径、adjacent upstream Architecture 结果消费等）；将冗长的历史迁移背景（`MIGRATION-292/638/657/819/850`、`pinned-old`、`private 4.0 / scope_ready 1.0` 历史演进长段叙述）从 `SKILL.md` 和 `references/contract.md` 移入按需参考 `references/historical-migrations.md`（在主文件仅保留必要的一句当前 fail-closed 边界与按需链接，且保留 `test_contract.py` 断言的最小当前兼容边界短语）；
  4. **尾部黄金区（Recency：正式调用前语义自检清单）**：在执行 `invoke.sh` 前设置 4–5 条高信噪比自检项（职责单一解耦、9 类负向信号清零、真实证据与配置零硬编码断言、无持久化授权信息、唯一合法 typed exit）。

### 4.4 高频共享规范降噪与跨包精读边界模块

- **独立短文件 `guru-maintain-architecture-baseline/references/adopted-mechanism-review.md`**：
  - 将 `guru-maintain-architecture-baseline/references/contract.md` 中的 `### Adopted-mechanism review` 正文独立提取为 `references/adopted-mechanism-review.md`（保持全部机制必要性、最短直接完成路径、替代方案主动比较、完成总代价与 `guru-qualify-root-cause` 保护举证责任语义，精炼冗余措辞至约 90 行）；
  - `contract.md` 原 `### Adopted-mechanism review` 处保留标题锚点与指向 `[adopted-mechanism-review.md](adopted-mechanism-review.md)` 的两行加载指令（兼容任何仍指向 `contract.md#adopted-mechanism-review` 的链接）；同时将 `guru-author-task-plan/references/authoring.md` 与 `guru-review-change/references/review-method.md` 直接指向 `adopted-mechanism-review.md`，使跨包调用方无需加载 900+ 行的 `contract.md`。
- **`quality-guidelines.md` 历史墓碑剥离与小节精读边界**：
  - 将 `### Retired #389 Task Workspace Fixture (historical only)`、`### Retired Task Publication Review Quality (historical only)`、`## Retired Task Finalization Quality (historical only)`、`## Retired Closeout Original-Entry Validation (historical only)` 及末尾 `#250 / #577 / #636` 历史专属验证段落迁入 `trellis/presets/guru-team/spec/workflow/quality-guidelines-historical.md`，在 `quality-guidelines.md` 末尾保留 `## Historical Retired Validation Gates` 两行按需指引；
  - 完整保留 `quality-guidelines.md` 中的 `## Test And Validation Value`（含 `#test-and-validation-value` 锚点）、`## Validation Scope Ownership`、唯一的 `## Python Syntax Check` 内存 `compile(` 代码块（`test_bytecode_hygiene.py`）、`## Skill Eval Quality Matrix` 的 Codex 执行根说明（`test_verify_trellis_upgrade_contract.py`）及活跃门禁；在 `review-sufficiency.md`、`issue-content.md`、`planning-body.md`、`authoring.md`、`guru-approve-task-plan/SKILL.md` 中明确调用方仅精读 `## Test And Validation Value`（及选范围时的 `## Validation Scope Ownership`）对应小节，不整篇加载本仓内部包校验章节；
  - 同步更新受控静态测试 `trellis/skills/guru-team/tests/test_434_workflow_prose.py`（第 163–218 行）的章节切分锚点与历史文件读取断言。
- **`clear-technical-writing.md` 保义单语化瘦身**：
  - 将 212 行中英逐段重复正文重构为约 100–115 行的中文主正文，保留必要的英文专有来源信息（**ASD-STE100 Simplified Technical English, Issue 9, 2025-01-15**、STEMG 官网链接、已核对英文页面/FAQ 原始问题标题、未取得完整 PDF/词典的采用边界及**不得宣称中文符合 ASD-STE100 或英文已完整实施/取得认证**的声明）；
  - 100% 保留 `GTW-001`–`GTW-012` 全部编号、强制/建议强度、适用条件、否定、例外、项目术语边界、首次实质输出前完整读取与压缩/子 Agent 重读恢复合同，以及精炼后的代表性正反例。

## 5. 接口与数据

- **Public Skill I/O 与路由接口零变更**：
  - 全部 38 个 active Skill 的 `interface.json`、`schemas/*.json`、`external_exits`、consumer 路由与 `scripts/*.sh` CLI 参数保持 100% 不变；无新增/删除/重命名字段。
- **Preset 受管分发数据契约**：
  - `apply_guru_team_trellis_preset.py` 的 `MANAGED_SPEC_PATHS` 新增两对受管映射（均置于索引 `0` 之后）：
    1. `trellis/presets/guru-team/spec/workflow/clean-design-and-anti-defensive-policy.md` → `.trellis/spec/workflow/clean-design-and-anti-defensive-policy.md`
    2. `trellis/presets/guru-team/spec/workflow/quality-guidelines-historical.md` → `.trellis/spec/workflow/quality-guidelines-historical.md`
  - Skill 包内新增的 `references/adopted-mechanism-review.md` 与 `references/historical-migrations.md` 通过既有 `skill_file_projection.py` 自动递归投影至 `.trellis/guru-team/skills/packages/<skill>/references/` 及 `.agents/skills/`、`.claude/skills/`、`.cursor/skills/`（Codex 共用 `.agents/skills/`）。

## 6. 状态、顺序、正常与失败流程

本批属于无新增运行时状态机的静态规范与受管资产演进，按以下最短直接线性顺序执行：

1. **Canonical 共享规范编写与瘦身**：创建 `clean-design-and-anti-defensive-policy.md` 与 `quality-guidelines-historical.md`，更新 `apply_guru_team_trellis_preset.py` 的 `MANAGED_SPEC_PATHS`，完成 `quality-guidelines.md` 历史剥离与 `clear-technical-writing.md` 单语保义瘦身。
2. **7 个目标 Skill 包与跨包引用重构**：提取 `adopted-mechanism-review.md`，按四热区与注意力布局重构 7 个目标 Skill 的 `SKILL.md`、`references/`、`issue-content.md`、`planning-body.md`、`authoring.md`、`templates/delivery-design.md` 及 `guru-review-change/references/review-method.md`，并同步受控静态测试 `test_434_workflow_prose.py` 及新增 `clean-design-and-anti-defensive-policy.md` 分发校验断言。
3. **活跃工作树受管工具同步**：加载并执行 `guru-upgrade-tools` 从当前工作树完整匹配 canonical 源更新 `.trellis/` 及 4 个默认平台投影，保留活跃 Task/session 状态。
4. **定向工程验证与漂移检查**：运行 `check-dogfood-overlay-drift.sh`、预设分发测试、7 个目标包测试、shared runtime 测试及 `git diff --check`。
5. **提交前知识整合**：经 `guru-maintain-requirements-design-test-ssot` 与 `guru-maintain-architecture-baseline:delivery_promotion(stage=final_integration)` 写入并读回 RDT 与 Architecture 当前单元，随后进入 `TaskCommit` 与独立完整 `Branch Review`。

**正常错误与失败直接返回**：
- 若任一跨包相对链接在平台发现根不可解析或遗漏既有契约必留短语，分发测试与 `test_contract.py` 直接给出确定性非零退出码与缺失路径/短语，原位修正 canonical 源并重新通过 `guru-upgrade-tools` 同步；
- 若 `check-dogfood-overlay-drift.sh` 报漂移或发现 `.new` / `.bak` sidecar，直接阻塞提交，按原安装 owner 核对并消除漂移；不设任何静默 fallback 或降级跳过开关。

## 7. 恢复、兼容、迁移与集成

- **单一直接路径与零额外兼容层（`target_native`）**：本批不改变任何 Public Skill API、JSON Schema、CLI 参数或持久化任务数据格式，无需双读解析器、迁移脚本或运行时恢复协议。
- **已发布消费者与历史测试兼容**：
  - 保留全部 `## Qualification Applicability`（`#qualification-applicability`）、`### Adopted-mechanism review`（`#adopted-mechanism-review`）和 `## Test And Validation Value`（`#test-and-validation-value`）锚点，使既有内部/外部文档引用零断裂；
  - 保留旧版 JSON Schema 与测试夹具文件不动，确保既有 `pinned-old` 运行时拒绝与历史兼容回归测试原样通过；
  - 本活跃 Task 工作树同步采用 `guru-upgrade-tools`（而非要求无旧数据的 plain `apply.sh`），天然保护活跃 Task、Delivery 与 session 绑定状态。

## 8. 验证设计

遵循 `.trellis/spec/workflow/quality-guidelines.md#test-and-validation-value` 与 `Validation Scope Ownership`，仅针对可观察分发行为、链接可达性、契约完整性与注意力瘦身实效设计最小充分验证（不对可变配置值做无关硬编码断言，不扩张为完整多平台外部 Throwaway 矩阵）：

| 验证 ID | 关联要求 / 场景 / AC | 验证层级 | 入口与输入 | 预期可观察结果与独立断言 | 证据边界说明 |
| --- | --- | --- | --- | --- | --- |
| `V01` | `D1-R01`, `D1-R02` / `S01`–`S03` / `AC01` | 内容与结构核验 + 分发集成测试 | 检查 `clean-design-and-anti-defensive-policy.md`、4 个热区目标文件与 `delivery-design.md`，并在 preset 分发测试中验证新受管规范在完整安装与 reapply 后字节一致、无 `.new`/`.bak` | 新规范单屏高密度、无特定技术栈私有绑定，完整覆盖 6 正 + 9 负 + 例外边界；4 个热区与模板反诱导全部到位；安装与二次 reapply 后 `.trellis/spec/workflow/clean-design-and-anti-defensive-policy.md` 与 canonical 字节一致 | 证明规范内容完整性与受管分发行为，不单独证明所有外部业务仓 LLM 运行时输出 |
| `V02` | `D1-R03` / `S01`–`S03` / `AC02` | 注意力布局与瘦身对比核验 + `test_clear_technical_writing.py` / `test_review_sufficiency_distribution.py` / `test_issue_content_distribution.py` / `test_planning_body_distribution.py` | 统计并核对 7 个目标 `SKILL.md`、`references/`、`clear-technical-writing.md`、`quality-guidelines.md` 重构前后行数与章节顺序；运行 4 个分发测试套件 | 7 个 `SKILL.md` 均满足语义置顶、Qualifier 合一、管道下沉与尾部自检；常规必读正文历史墓碑已迁出；`clear-technical-writing.md` 保留 `GTW-001`–`GTW-012` 全部语义且行数显著下降；所有跨包相对链接（含 `adopted-mechanism-review.md`、`issue-content.md`、`planning-body.md`）在全部投影根可解析 | 证明文件结构瘦身、保义完整性与跨投影链接可达性 |
| `V03` | `D1-R04` / `S04` / `AC03` | 受管同步、漂移门禁与包/运行时回归测试 | 执行 `guru-upgrade-tools` 同步当前工作树；运行 `check-dogfood-overlay-drift.sh`、7 个目标 Skill `tests/`、`trellis/skills/guru-team/tests/test_434_workflow_prose.py`、`test_semantic_retrieval_contract.py`、`test_skill_packages.py`、`trellis/skills/guru-team/runtime/tests/`、`test_preset_transaction_installer.py`、`test_tools_only_installer.py`、Python 内存语法编译检查及 `git diff --check` | 全部命令退出码 `0`；canonical、dogfood 与 `antigravity`/`claude`/`codex`/`cursor` 4 平台投影字节完全一致，零漂移、零 `.new`/`.bak` sidecar、零空白错误，活跃 Task/session 完好 | 覆盖本仓普通扩展变更所需的全部定向包/运行时/投影/reapply/drift 验证；完整多平台外部升级/Release Gate Throwaway 矩阵归专门发布 Issue 承担 |

## 9. Canonical 引用、本轮差额与实际未决项

- **Architecture 权威与任务隔离贡献**：
  - 命中单元：`docs/architecture/01-current/system.md`（`ARCH-CUR-068/072/073` 及新增跨栈正负向受管规范与注意力热区当前能力说明）、`docs/architecture/03-domains/ownership.md`（`ARCH-DOM-008/051/055/056`）、`docs/architecture/04-integrations/distribution.md`（`ARCH-INT-039/054/058/059`）、`docs/architecture/06-governance/change-contract.md`（补充架构权威文档通用原则永远置顶、历史与具名限定置底/独立索引约束）。
  - 任务隔离贡献文件：`docs/architecture/contributions/986-design-iron-laws.md`（`status = "proposed"`, `adr.required = false`，不修改共享根 `docs/architecture/README.md`）。在实现与工程自检完成后，于本地提交前经 `guru-maintain-architecture-baseline:delivery_promotion(stage=final_integration)` 整合写入并逐份读回（`integrated_pending_review`），随 `TaskCommit` 进入固定 `B..H` 一次独立完整 `Branch Review` 判定 `reviewed_promoted`。
- **RDT 权威与本轮差额**：
  - 命中单元：`docs/{requirements,design,test}/current/issue-content.md`、`docs/{requirements,design,test}/current/behavior-validation-method.md`、`docs/{requirements,design,test}/current/qualifier-applicability.md`（均隶属 `guru-trellis-rdt` / `active`，不修改共享根 `README.md`）。
  - 晋升路径：采用 `delta_first`，在实现与定向工程验证完成后、本地 `TaskCommit` 前，由 `guru-maintain-requirements-design-test-ssot` 整合本轮跨栈正负向铁律锚点、共享规范精读边界与 Qualifier 样板收拢差额并完成 readback。
- **实际未决项**：无必要未决项。
