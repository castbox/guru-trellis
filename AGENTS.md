# Guru Trellis 项目通用指令

本仓库维护 Guru Team 对 Trellis 的可复用扩展：workflow marketplace、preset installer、平台入口 overlay、项目技能、spec 模板与少量 companion scripts。所有 AI Agent 在本仓库工作时，必须把“AI 判断流程”和“确定性脚本执行”严格分层。

## 1. 官方 Trellis 优先

修改任何 Trellis 扩展前，先对照官方文档，不要凭记忆或旧实现假设扩展方式。

必须优先参考：

- Trellis 官方文档首页：https://docs.trytrellis.app/index.md
- 自定义 workflow：https://docs.trytrellis.app/advanced/custom-workflow.md
- 自定义 spec template marketplace：https://docs.trytrellis.app/advanced/custom-spec-template-marketplace.md

本仓库扩展必须遵从 Trellis 官方最佳实践：

- workflow 行为优先通过 `.trellis/workflow.md` 和 marketplace workflow 的 Markdown 定义；`workflow.md` 是 AI 运行时读取的流程合同，不通过修改 Trellis 上游源码、全局 npm 包、`node_modules`、hook 脚本或 companion script 实现流程分叉。
- skill routing、phase、workflow-state breadcrumb、review gate、finish/publish 规则应写在 Markdown workflow / skill / prompt / command overlay 中，让 AI 在运行时读取并执行。
- spec template marketplace 只放可复用工程约定、目录/API/测试/错误处理规则、review checklist 和去敏后的真实例子；不得放 active task、workspace journal、平台 prompt 文件、项目私有运行状态或只属于单一业务仓库的 PRD。
- template id、workflow id、preset 文件路径视为团队公共 API；破坏性调整要新建 id 或清晰记录迁移方式。

## 2. 核心边界：Markdown 定义流程，脚本执行事实

Markdown 控制面负责“过程”和“判断”：

- `.trellis/workflow.md`
- `trellis/workflows/guru-team/workflow.md`
- `.agents/skills/`
- `.codex/prompts/` 与 `.codex/skills/`
- `trellis/presets/guru-team/overlays/`
- `.trellis/spec/`

Python / shell 代码只负责确定性动作：

- 创建或检查 worktree、branch、commit、push、PR；
- 读取 Git/GitHub/Trellis 状态；
- 写入结构化 artifact；
- 校验 JSON/schema/hash/HEAD/diff range；
- 检查固定文件是否存在、内容是否满足机器可验证条件；
- 阻塞缺失证据或过期证据的后续步骤。

绝对不要把需要智能判断的步骤写进 Python / shell。只要某一步需要理解意图、权衡风险、判断充分性、发现遗漏、审查 diff、决定 issue close/ref/followup、判断 PR 是否 ready，就必须由 AI Agent 按 Markdown prompt/workflow/skill 执行。脚本可以记录和校验结果，但不能替代判断。

## 2.1 正常运行与诚实协作假设

**我们永远处在一个诚实互信的 Agent 人机协作环境里；只解决 Happy Path，并确保所有合法场景下的 Happy Path 通过。** 不得通过枚举攻击手段、对抗性语法或故意绕过来扩张需求、实现、测试或 review 范围。

本仓库改进的是由 AI 控制、由用户与 AI 诚实协作执行的 Trellis 流程。用户、调用方、AI Agent 和正常 workflow step 均视为 honest-but-fallible：可能产生普通错误、遗漏、过期状态或不一致，但不会故意伪造、篡改、欺骗、攻击或绕过流程。内部 workflow artifact 不视为来自攻击者的不可信输入。

- 必须处理正文明确要求的正常路径、常见操作失误、正常外部状态变化、stale/mismatch、实现缺陷和常见 correctness/compatibility 边界。
- `hash`、`digest`、`freshness`、live reread 和 fail-closed 只用于正常流程中的版本绑定、过期检测、内容一致性和阻止错误接续；它们不是 authenticity、anti-tamper、anti-forgery 或 hostile-input security boundary。
- 明确不处理恶意 actor、威胁/攻击模型、用户或调用方故意伪造/篡改 artifact、evidence、hash、digest、state 或 payload、对抗性输入、故意误用或流程绕过，也不为这些场景增加防御性机制或负例测试。
- 除非需求正文已明确列为正常功能场景，否则不处理并发竞态压力、TOCTOU、锁或原子写入协议、分布式锁、额外 fault injection、偶发 crash consistency、跨 OS 原子性及其它非常规非功能加固。正文明确要求的正常并行任务、事务恢复和 failure matrix 仍然有效，但不得继续泛化。
- Planning、Phase 2 check 和 Branch Review 必须先证明候选问题可在受支持的正常路径中、无需故意伪造或欺骗即可复现，才能进入 current acceptance、P0-P3 finding 或 implementation。仅靠手工篡改 artifact/hash/state 构造出的案例一律为 `out_of_scope`，不得阻塞、不得自动实现，也不得列为 required follow-up。
- 正常 recorder/validator 生成错误 digest、正常 executor 写入错误 payload 或正常流程接受 stale state，仍属于有效 correctness bug；排除的是要求系统抵御人为伪造或恶意篡改，不是取消普通一致性校验。
- 不得以“安全最佳实践”“defense in depth”“validator 应更强”“理论上可被伪造”或 reviewer severity 为由重新引入上述范围。当前 Open issues 已统一拒绝这些扩展；除非用户未来主动提出新的明确 requirement，不得针对已排除场景反复请求 scope confirmation。
- 本节不削弱 secret/credential redaction、敏感数据不泄露、破坏性副作用确认、权限边界或正文已经明确要求的安全与发布规则。

## 3. Skill-first 闭环流程模块化

### 3.1 SSOT 分层

- Global workflow SSOT（项目运行时）：`.trellis/workflow.md` 只拥有全局 phase 顺序、按 stable skill id 显式执行的 mandatory invocation、跨 skill transition、typed exit consumer 和 fail-closed stop。
- Step-local skill SSOT：每个可独立命名的完整步骤必须由一个 skill 独占内部行为定义，包括 entry preconditions、`judgment_mode`、正向行为、该 profile 要求的 gate/confirmation、recorder/validator 调用、artifact/freshness 规则和 typed exits。
- Platform entry：workflow 只按上述 global workflow SSOT 进行全局编排；command、prompt、breadcrumb 和平台 launcher 只负责加载、调用和路由；这些入口均不得复制 step-local skill 的内部步骤。

Mandatory workflow step 必须由 workflow 按 stable skill id 显式加载和调用；frontmatter auto-match 只能辅助发现，不能作为 mandatory invocation 的唯一保证。

### 3.2 闭环与调用模式

每个 closed-loop skill 必须显式声明 `judgment_mode`，并且只能使用对应的精确阶段 profile：

- `judgment_mode=semantic`：正向行为 -> AI Review Gate -> 仅在存在真实选择或副作用时于当前对话取得 human confirmation -> recorder/validator -> typed exit。AI 必须负责 scope、充分性、finding、pass/block、revision action 和 route 判断；recorder/validator 只能在对应判断已发生后记录或校验有直接 consumer 的确定性事实，且不得记录授权状态或过程；脚本返回值不得替代 semantic pass 或 route 判断。
- `judgment_mode=deterministic`：正向行为 -> recorder/validator -> typed exit。只有输入、状态转换、副作用以及 pass/block 条件均能由 executor/validator 完整机器验证，且 Skill 内不存在 scope、充分性、finding、revision action、用户选择或 route intent 判断时，才能声明 deterministic。Caller-side AI route classification 可以发生在 Skill 调用前，但不得伪装成 Skill 内部 post-execution Gate。

任何 semantic judgment 或 human confirmation 一旦进入 Skill 边界，该 Skill 就必须使用 semantic profile；不得为了缩短流程而把 semantic Skill 降级为 deterministic。`guru-create-task-commit`、Phase 2 `trellis-check`、Branch Review Gate 与 PR readiness 均属于 semantic 门禁。

- Workflow mode：复用当前 upstream evidence 前必须由 skill 校验 entry preconditions、artifact identity 和 freshness。
- Standalone mode：skill 必须自行检查相同的 entry preconditions；不得绕过或弱化 workflow mode 使用的正向行为、`judgment_mode` profile 和 script boundary。
- Typed exits：skill 每次完成只能返回一个已声明的稳定外部出口；workflow 只能消费这些出口，且每个出口必须有唯一 consumer 或明确的 fail-closed stop。

Mandatory skill 缺失，或出现 unknown、multiple、unmapped exit，或出口没有唯一 consumer 时，必须 fail closed，不得猜测下一步或静默继续。

### 3.3 拆分判定

流程步骤只要满足以下任一条件且不属于本节下述禁止 wrapper 情形，就必须拆分为独立 closed-loop skill：

- 存在多个外部出口或需要 re-entry；
- 包含多轮交互或 recovery；
- semantic AI Gate 与 recorder/validator 在同一步骤共存；
- 同一能力需要被多个 workflow、command、prompt 或平台入口复用；
- 能够独立完成一项有明确输入、判断和出口的完整能力。

不得为了形式化而创建只做以下事情的 wrapper skill：

- 只调用一条确定性 script，且没有独立 entry contract、recorder/validator、typed exit 或完整闭环行为；
- 只提供 breadcrumb 或 route，不拥有完整步骤；
- 只重复 global workflow、其它 skill 或 durable spec 已定义的 SSOT。

### 3.4 Public API 与 package state

- 新增 Guru Team 公共 workflow skill id 必须使用 `guru-<action>-<object>`。
- Skill id、external exit id、schema id 和 script command 都是团队公共 API；破坏性调整必须新建 id，或提供明确迁移合同，不得静默改变既有语义。
- 公共 skill package 只能携带可复用合同和去敏示例，不得包含 active task、workspace journal、平台 prompt、业务私有状态、secret 或本机绝对路径。
- Pre-task 结果必须保持 repo side-effect-free；task 创建后，只有不可重新推导且有明确直接 consumer 的最小长期结果可写入 task-local tracked artifact，owner-private 短生命周期 checkpoint 与本机 workspace 映射只能写入 gitignored runtime，consumer 完成后即删除。

### 3.5 Public Skill I/O 与私有状态

完整合同以 `.trellis/spec/workflow/skill-package-contract.md` 的
`Public Skill I/O And Private State` 为 SSOT。新增或实质修改任何 Guru Team
公共 Skill 时必须遵守：

- 每个 Skill 独立拥有简洁的 public input contract；每个 typed exit 独立拥有 output contract。不得用一个含大量 optional / nullable 字段的总 artifact 同时冒充所有入口和出口。
- Skill output 是交给该 typed exit 唯一 consumer 的最小 handoff DTO，不是审计 artifact。每个 output 字段必须能指向明确的直接 consumer；没有 consumer 的字段不得进入 public output。
- Consumer 拥有自己的 input contract。Producer output 到 consumer input 的转换必须是显式、薄且可确定性验证的 projection；不得要求 consumer 理解 producer 的内部 artifact、digest 或 recorder 实现。
- Git/GitHub/Trellis live facts、派生 digest、完整 scan/review 历史、文件 hash/size/mtime、reviewer 元数据和恢复状态默认属于 runtime private checkpoint 或 gate evidence。只有 consumer 完成下一步所必需的最小 identity/freshness token 才可进入 public output。
- Gate artifact 仍可按第 10 节保留审查证据，但不得与 public Skill output 等同，也不得因为审计方便而扩大 handoff DTO。
- Deterministic Skill 可以使用简洁 CLI 参数而不新增 input JSON；只有存在真实结构化调用边界时才定义 input schema。不得为了形式完整制造无人消费的 schema、字段或 wrapper。
- 既有 Skill 的 I/O 收敛必须通过独立迁移 issue 和兼容合同完成；本规则不得被解释为允许在无迁移说明时静默破坏现有 public API。

## 4. Companion Script 的允许角色

本仓库脚本只能扮演三类角色：

- Executor：按明确输入执行具体副作用，例如创建 worktree、提交、push、创建 PR。
- Validator：校验客观、机器可判定的条件，例如 schema、必填字段、HEAD 是否匹配、gate 是否过期。
- Recorder：仅把 AI 已审查、不可重新推导且有明确直接 consumer 的最小结论写成结构化 artifact。

脚本不得扮演：

- Planner：决定需求含义、任务边界、是否需要新 issue。
- Reviewer：判断分支没有缺陷、实现满足需求。
- Product owner：决定 issue 关闭范围或 scope 扩张是否合理。
- Publisher of record：在没有 AI 审查的情况下生成最终 PR 论证、安全说明和验证声明。

如果 semantic gate 需要脚本参与，顺序必须是：AI review / 当前对话中的必要确认先发生，脚本随后 recorder / validator。脚本不得接收、验证或持久化授权信息。不能反过来用 `--pass`、默认模板或脚本返回值冒充审查过程。显式声明为 deterministic 的 Skill 不执行形式化 AI Review Gate，但必须满足第 3.2 节的适用条件和三阶段 profile。

## 5. 必须保留的 AI 判断门禁

以下步骤必须由 AI Agent 明确执行判断；只有存在长期或恢复直接 consumer 时才写入最小 artifact，否则保留在当前会话或 owner-private 短生命周期 checkpoint。脚本只能提供原始事实和阻塞校验。

- 判断用户请求是否需要 GitHub issue、Trellis task、worktree 或 branch。
- duplicate search 后决定复用 issue、强制创建新 issue，或把候选交给用户确认。
- 创建 GitHub issue、worktree、branch、Trellis task 前展示精确副作用计划并获得确认。
- `prd.md`、`design.md`、`implement.md` 是否足够进入实现；`task.py start` 只是状态写入，不代表规划已审查。
- 实现是否满足需求、设计、测试和兼容性约束。
- `trellis-check` 是否完整覆盖当前 task scope；不能用几个命令通过替代完整 check。
- 是否需要更新 `.trellis/spec/`。
- Branch Review Gate 是否覆盖完整 `origin/<base>...HEAD` diff，是否有 P0/P1/P2/P3 finding。
- Publication 是否基于 current requirement authority、reviewed diff、目标分支与 live GitHub facts 正确判断 Issue 关闭意图。
- PR readiness：PR 标题、正文、验证结果、安全说明、部署影响、关闭 issue 语义是否真实充分。

## 6. 验证范围与开箱即用门禁

验证范围以 `.trellis/spec/workflow/quality-guidelines.md` 的 `Validation Scope Ownership` 为 SSOT。每个 Issue/task 只执行证明其 accepted scope 所需的最小可靠验证集：

- 普通 feature、bug、governance、workflow、preset、overlay 或 companion-script Issue，执行与变更相关的 package/runtime、canonical/dogfood/installed、声明平台投影、reapply/drift、sidecar 和 mode 定向验证，不执行完整多平台 Throwaway installer 矩阵。
- 普通 Issue 修改 installer/workflow/preset/overlay，且 accepted scope 确实需要证明当前版本可干净安装时，最多执行一个代表性 clean throwaway；这不等同于完整矩阵，也不继承升级或发布门禁职责。
- 只有专门的累计兼容性、Trellis upgrade/update 或 Release Gate Issue，才执行完整多平台 Throwaway installer 矩阵；具体平台及 clean/existing/update/reapply/workflow-switch/release-candidate 组合以该 live Issue 的 accepted contract 为准。
- 更具体的 live Issue 验证合同对该 Issue 优先。普通 Issue/task 不得自行扩张为完整矩阵；由专门 Issue 承担的矩阵证据应明确记为 deferred/unverified boundary，而不是普通任务失败。

专门矩阵 Issue 的最低验收要求：

- 从干净临时仓库或 throwaway repo 安装 workflow marketplace 和 preset。
- 验证 `trellis/index.json` 能被 Trellis 识别，`guru-team` workflow id、path、type 正确。
- 验证新项目可通过 `trellis init -u <name> --workflow guru-team --workflow-source gh:castbox/guru-trellis/trellis` 或 README 中等价命令安装 Guru Team workflow。
- 验证已有项目先通过 `trellis workflow --marketplace gh:castbox/guru-trellis/trellis --template guru-team --create-new` 预览；检查 `.trellis/workflow.md.new` 与当前 workflow 的字节、sidecar、用户修改状态和 live identity 后，再用同一 provider 显式 `--force` 应用目标 `.trellis/workflow.md`。`--create-new` 不是应用确认，无 flag replacement 不属于支持路径。
- 验证 preset installer 能安装 `.trellis/guru-team/`、平台 overlay、脚本、schema、配置模板，且脚本有可执行权限。
- 验证新安装项目在无历史 patch 的情况下可以运行 `get_context.py`、Phase 0 intake/preflight、planning、check、review gate、finish-work 的预期入口。
- 验证 Codex / Claude / Cursor 等声明支持的平台入口文案一致，不出现某个平台仍停留旧流程的情况。
- 验证 README 中给出的安装命令是真实可执行的，不依赖本机隐藏状态。

如果专门矩阵 Issue 暂时无法跑完整 throwaway 安装，必须在最终说明中明确未验证项和风险，不能声称完整兼容、升级或 Release Gate 已通过。

## 7. Upgrade / Update 抗漂移门禁

本仓库扩展必须在官方 Trellis `upgrade` / `update` 后仍然可维护、可恢复、不会静默丢失。不要依赖对已安装生成文件的一次性 patch。

修改规则：

- 长期源头必须在本仓库 canonical 位置：`trellis/workflows/guru-team/`、`trellis/presets/guru-team/`、`trellis/index.json`、`trellis/presets/guru-team/overlays/`。
- 当前仓库 `.trellis/workflow.md`、`.agents/skills/`、`.codex/prompts/`、`.codex/skills/` 等 dogfood 安装副本只是运行副本；改动 canonical 后要同步 dogfood 副本，但不能把 dogfood 副本当作唯一源头。
- 改动 `trellis/presets/guru-team/overlays/` 后，必须通过适用安装 owner 同步 dogfood，并运行 `trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh` 验证无漂移。AI 先按实际更新目的和目标状态选择入口：满足 current-only 前置的完整安装/reapply 使用 `trellis/presets/guru-team/scripts/bash/apply.sh --repo .`；已有 checkout 仅更新工具、workflow、Skill 或受管投影且须保留 Task/session 时，加载 `guru-upgrade-tools` 的完整源合同。普通 apply 的旧 Task 阻塞不自动扩大为历史迁移，也不授权绕过门禁或手工覆盖受管副本。如产生 `.new` / `.bak`，逐个按原 owner 处理并记录。
- 每次修改 workflow/preset/overlay 后，要检查后续 `trellis update` 是否会覆盖、删除或回退这些文件；如果会，必须调整为官方支持的 marketplace / preset / overlay 机制。
- 旧版本上打过 patch 的文件不能因为“升级时未触碰”而继续保持旧状态；必须通过 canonical source、installer、hash/diff 或显式升级验证确认已迁移到新版本语义。
- 对会被 Trellis 官方模板管理的文件，必须了解 `.trellis/.template-hashes.json`、`.new`、`.bak` 或官方冲突处理语义；不得静默覆盖用户本地修改。
- 任何升级兼容性结论都要基于命令或 diff 证据：版本、安装路径、变更文件、被保留文件、`.new/.bak` 结果、重新应用 preset 后的状态。

## 8. 非 hack 扩展原则

优先使用 Trellis 官方扩展面：

- workflow marketplace 管理团队流程；
- spec template marketplace 管理可复用规范；
- skills / commands / prompts / hooks / sub-agents 管理平台入口；
- project-local `.trellis/spec/` 管理项目约定；
- companion scripts 只补充 Trellis 没有覆盖的确定性执行和校验。

不要：

- 修改 Trellis 上游源码、全局 npm 安装目录或 `node_modules` 来实现项目需求；
- 把业务仓库私有规则写入公共 marketplace / preset；
- 在 spec template 中放 `.trellis/tasks/`、`.trellis/workspace/`、平台 prompt 文件或 active task 状态；
- 用 hook/script 绕过 `.trellis/workflow.md` 中应由 AI 执行的流程；
- 在没有官方文档或本仓库证据的情况下发明 Trellis 行为。

## 9. 副作用控制

除非用户明确要求，或已经确认清晰的副作用计划，否则不要创建 GitHub issue、worktree、branch、Trellis task、commit、push 或 PR。

执行副作用前必须说明：

- 目标 GitHub repo / issue / PR；
- base branch、目标 branch、worktree path；
- 是否会写 `.trellis/tasks/`、`.trellis/.runtime/guru-team/**` 或 workspace journal；
- 将 stage / commit / push 的文件；
- 将使用的命令和预期结果。

工作区有无关改动时，只能 stage 本次请求明确范围内的文件。不得 revert、覆盖、格式化或提交用户未授权的并行改动。

## 10. Evidence 与 Gate Artifact

关键 gate 必须有真实语义审查，但不因此自动产生 tracked 证明文件。Gate 结果优先通过当前对话、唯一 consumer 的最小 DTO、owner-private 短生命周期 checkpoint，以及 Git/live facts 直接承接。

只有当后续恢复、发布或长期归档存在明确直接 consumer 时才保留 gate artifact；其字段只包含该 consumer 无法重新推导的最小 task/content identity、finding/结论与验证结果。Git 可推导事实、完整 scan/review 历史、reviewer/AI process 元数据、size/mtime/hash bundle、逐轮状态、重复摘要和任何用户授权信息默认不得持久化。

无论是否持久化，gate pass 都不能是空白断言：AI 必须实际说明审查范围、充分性、findings/阻塞与未验证边界。Recorder/checker pass 只证明结构和客观事实，不证明 semantic pass。

## 11. 安全与发布

不得在日志、issue、task artifact、PR body、review evidence 或命令输出中泄露 token、secret、private key、签名 URL、`.env`、数据库 URL、客户数据或敏感原始记录。

PR 发布前必须由 AI 审查 PR readiness，至少确认：

- PR title 和 body 是否为中文且具体；
- `Closes #xx` 只用于 Publication 已确认完整交付、且目标为默认分支的 Issue-backed PR；
- reference-only 与 no external work item 不产生关闭效果；
- 验证结果不是泛化占位；
- 安全说明、部署影响、配置/脚本/schema/CI/CD/容器/K8s/DB migration/Makefile 影响判断真实完整；
- 如果未验证完整链路，PR body 和最终回复必须明确说明。

## 12. 本仓库工作方式

开始修改前先读当前文件，不要凭记忆修改。涉及 Trellis 架构或扩展时，使用 `trellis-meta` 相关说明，并以本仓库当前 canonical 文件为准。

修改 workflow 行为时，至少检查：

- `trellis/workflows/guru-team/workflow.md`
- `.trellis/workflow.md`
- `trellis/presets/guru-team/README.md`
- `trellis/workflows/guru-team/README.md`
- `trellis/presets/guru-team/overlays/`
- `.agents/skills/`
- `.codex/prompts/` 与 `.codex/skills/`

修改 preset installer 或 companion scripts 时，至少检查 canonical 脚本、安装副本、README、配置模板和 schema 是否一致。

最终报告要明确：改了什么、验证了什么、哪些开箱即用/upgrade-update 门禁已覆盖、哪些未覆盖。

<!-- guru-team-ai-first-principles:start -->
## Guru Team AI-first 原则

- **AI-first，不模拟人类审批流**：AI 直接读取 live authority、规划、diff、测试和前序最终结果完成语义判断，不制造 assignment、handoff、签字或审批链。
- **只保留不可重新推导且有直接 consumer 的最小结果**：活动 checkpoint 默认 owner-private、短生命周期，consumer 完成后即删除。
- **任何阶段都不持久化用户授权信息或授权过程**：授权只存在于当前对话，不进入 tracked、ignored-runtime、gate、handoff、checkpoint、archive、schema 或 public DTO。
- **Digest 不是 workflow authority**：digest 只服务一个局部确定性 consumer，不绑定用户授权、semantic approval、跨 Skill handoff 或全链 freshness。
- **交互只服务真实选择和副作用**：只有真实选择、scope/authority 变化或 Git/GitHub 副作用才询问；mapped exit、stale/re-entry/reprepare/recovery 自动承接。
- **语义门禁与持久化解耦**：AI 语义门禁仍然必需；recorder/checker 不得替代判断，也不得为留下证明制造 tracked dirty。
- **必需正文读取方法**：首次读取必需长文前，先读取 `.trellis/spec/workflow/companion-scripts.md#reading-required-contracts-in-full` 小节；不先读整本文件。当前上下文已有完整且适用的小节时复用。
- **清晰技术写作**：首次生成工程类实质文本（工程说明、需求/设计/测试文档、代码改动解释与注释、审查报告、Issue、PR、任务产物与技术方案等）前，完整读取 `.trellis/spec/workflow/clear-technical-writing.md` 并在原职责范围内执行；纯事务性短问答、简单事实查询与非研发通用短回复免除首轮强制读盘。适用于产生上述工程类输出的无 Task、正式 Task、task-free、独立外部/Git/GitHub 操作、恢复会话和子 Agent；同会话内已有完整未截断正文时直接复用。读取成功前只输出短句进度或具体缺失诊断，说明当前动作或缺失项，不作未经验证的结论。文件缺失或读取失败时暂停受影响正文；恢复后完整读取并继续原请求，不新增审批。子 Agent 不假设继承；完整且未截断的原生注入可直接使用，否则自行完整读取同一文件。
<!-- guru-team-ai-first-principles:end -->

<!-- TRELLIS:START -->
# Trellis Instructions

These instructions are for AI assistants working in this project.

This project is managed by Trellis. The working knowledge you need lives under `.trellis/`:

- `.trellis/workflow.md` — development phases, when to create tasks, skill routing
- `.trellis/spec/` — package- and layer-scoped coding guidelines (read before writing code in a given layer)
- `.trellis/tasks/` — active and archived tasks (PRDs, research, jsonl context)

If a Trellis command is available on your platform (e.g. `/trellis:finish-work`, `/trellis:continue`), prefer it over manual steps. Not every platform exposes every command.

If you're using Codex or another agent-capable tool, additional project-scoped helpers may live in:
- `.agents/skills/` — reusable Trellis skills
- `.codex/agents/` — optional custom subagents

Managed by Trellis. Edits outside this block are preserved; edits inside may be overwritten by a future `trellis update`.

<!-- TRELLIS:END -->
