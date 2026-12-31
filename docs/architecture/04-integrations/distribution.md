# INTEGRATION

**受管投影与跨包有界读取置顶原则**：canonical `trellis/**` 规范与 Skill 包（含按需参考短文件）是唯一分发源，经声明式清单 `preset_managed_inventory.py` 与预设安装器投影至目标仓 `.trellis/**` 及所选平台发现根，保持字节、mode、相对链接锚点与受管哈希一致并保护用户本地编辑；跨包引用 `quality-guidelines.md#test-and-validation-value` 一律在 `## Validation Scope Ownership` 前停止，避免把本仓内部矩阵/包校验规则泄漏至普通业务仓加载窗口。

## 分发入口与白名单

按[架构入口](../README.md)选定适用 Git 版本。原 Architecture 维护方依[项目变更合同](../06-governance/change-contract.md)整合，投影与实际采用分别核验。

- `ARCH-INT-001`：canonical registry/interface/schema/runtime 经 preset inventory 投影到 dogfood 与平台 Skills；version/mode/bytes 必须一致。
- `ARCH-INT-002`：Trellis marketplace 通过 `trellis/index.json` 与 workflow id `guru-team` 暴露；preset 在 workflow 安装后补齐 runtime/platform assets。

`ARCH-INT-006`　完整 provider 包含匹配的 workflow、preset、Skill 包、runtime、schema 与入口。单一投影规则由 [installed.py](../../../trellis/skills/guru-team/runtime/installed.py) 定义，`skill_file_projection.py` 和 `validate.py` 单向复用。

| 位置 | 投影与消费 |
| --- | --- |
| 运行时包 `.trellis/guru-team/skills/packages/<id>/` | 保留 DTO 校验链和原包的 runtime、schemas、examples、consumers、interface.json、commands.json 与 errors。排除 tests 和 evals。共享消费者从 `.trellis/guru-team/skills/consumers/` 加载 |
| Shared `.agents/skills` 和所选平台发现根 | 仅投影 `SKILL.md`、`references/**`、`templates/**`、`agents/**` 和 `interface.json` 声明的公共 `scripts/<wrapper>`。排除 `schemas/`、`examples/`、`evals/`、`consumers/`、`interface.json`、`commands.json`、`runtime/`、`tests/` 与 `errors/` |
| Codex | 复用 Shared 根，去重后只留一份公共投影。仅选择 `codex` 才安装专属包和 `agents/openai.yaml`，保留原平台适用性及原生能力前置 |

旧 `.codex/skills/guru-*`、遗留 `.agent/skills/` 及退出白名单的旧平台文件与离线评测资产沿既有 `previous_manifest` 差集与 `LEGACY_MANAGED_ASSET_HASHES` 冲突保护机制清理，用户修改/未知内容保留并沿原冲突重试。完整采用决策见 [ADR-CODEX-SHARED-SKILLS](../adr/codex-shared-skills.md) 与 [ADR-SKILL-PROJECTION-WHITELIST](../adr/skill-projection-whitelist.md)。

- `ARCH-INT-012`：installer、source/installed validator、compatibility matrix、throwaway、runtime 与
  platform projection 从每个 package Interface 读取唯一 public wrapper path，验证 exact bytes/mode/launcher
  与 private-script leak。不依赖 `invoke.sh` 文件名。离线评测资产
  （`packages/*/evals/`、`adapters/eval/**`、17 个 `skill-eval*.schema.json`、`runtime/eval_runner.py`、
  `discover-skill-evals.sh`、`run-skill-evals.sh`）均为 `source-only`，仅在 `guru-trellis` 源码仓通过
  `--mode source` 执行，不再向目标业务仓分发；业务仓安装校验禁止残留离线评测资产，installed smoke 经
  `discover-skill-contract.sh` 与 `run-skill-command.sh` 直接验证运行时链路。详见
  [ADR-SKILL-PROJECTION-WHITELIST](../adr/skill-projection-whitelist.md)。

- `ARCH-INT-023`：Trellis 维护完整平台清单和原生模板。Guru preset 维护投影描述符和 Guru
  受管文件。新仓使用 Guru 默认安装说明时，Trellis init 和无平台参数的 preset 安装均选择
  Antigravity、Claude、Codex、Cursor。guru-trellis dogfood 使用同一集合。新装显式传入可重复的
  `--platform` 参数时，preset 按指定集合安装。OpenCode 仅通过显式选择安装，其 `.opencode`
  原生投影由代表性实际加载验证。平台描述符数量与实际安装的平台数量分别核对。
  各平台公共投影继续排除 package-private `tests/`。

  已有仓的原维护 owner 保留 Trellis 原生清单与 Guru 受管清单的现有选择。当前升级未明确排除
  Antigravity 时，维护 owner 将其加入目标选择。目标尚未纳管该平台时，先确认实际已装版本和
  匹配 Fork 的 `init --add-platforms` 能力。若需要升级才能取得该能力，先按原维护入口完成
  版本或 schema 收敛。使用匹配的 CLI 独立补装并读回原生平台与模板，随后根据当前安装重新
  预览 Guru 维护计划。已纳管的平台沿现有升级入口刷新。原 owner 先完成或恢复尚未结束的维护事务，
  再执行补装。每次操作按其执行前的真实安装状态准备，沿原合同处理用户文件、Task、session、
  受管冲突和恢复。只有核对两层实际投影后，才能报告补装完成。
  默认集合和维护顺序见 [ADR-ANTIGRAVITY-DEFAULT-PLATFORM](../adr/antigravity-default-platform.md)。

`ARCH-INT-032`　active registry、Interface selector、workflow、extension manifest、installed 和实际声明的平台入口使用同一候选。Completion 沿 Interface 1.7 选择两个 evidence-refresh authoring variants。旧 schema 1.4–1.6 的历史字节保持。安装器只在 known bytes 或 manifest hash 匹配时删除退役受管脚本。未知修改保留并报告冲突。实际前驱清理由 exact candidate 的 predecessor existing-install cell 验证，不用 focused clean 或静态投影代替。

## Capability 与 installation consistency 边界

- Capability-loss gate 只比较 `workflow`、`task_data`、`docs_authority`，用于判断升级前后
  用户可观察 workflow capability 是否丢失。
- `skill_api` 与 interface/schema/command projection、distribution、managed/installed file
  inventory、mode、template hash、sidecar、声明平台 parity 及 extension identity/version
  binding 属于独立 consistency/installation gate。任一不一致仍 fail closed 并阻塞 release，
  但其变化本身不构成 capability loss。

- `ARCH-INT-014`：框架与扩展来源分离：`trellis/presets/guru-team/source/trellis-source.json`
  是唯一框架来源记录，preset 仅投影到 `.trellis/guru-team/trellis-source.json`。
  README 准备链与 verifier 使用显式 checkout、固定 SHA 和 Fork 自身构建/Node bin；
  失败不回退到原 npm 包或全局 CLI，不复制 dist、不新增 launcher 或打包分发系统。
  current source record 同时绑定精确 commit 与成功的上游 CI run；CI 证据不替代本地 build marker
  和实际模板/CLI 校验。full 历史验证需独立 predecessor checkout/SHA；focused 只证明当前 candidate 场景。

`ARCH-INT-008`　installed manifest 中不可变的 `repo/ref/commit` 只定位扩展来源。安装器向选定目标写入，分别核对目标及来源。不得从可变 main、全局包、隐藏 checkout 或旧回退解析来源。验证器不成为 lifecycle 步骤。

`ARCH-INT-016`　指定 Fork 的 official CLI 生成框架文件。Guru 只维护 workflow、Skill、runtime、installer、spec 与平台消费者并经 preset 投影。Task 定位使用 metadata、Git common-dir/branch/worktree、ignored 映射与显式 caller authority。旧人员身份和 workspace 数据仅按保存合同核原始字节和模式，不用于选择、恢复、迁移或归属。已安装入口区分 public input、recorded owner result 与 recorder metadata。来源取自实际读取，派生值由原 recorder 计算，上游 opaque token 原样传递。

`ARCH-INT-055`　上游公共 `GitCandidateContent` 与 source lock、manifest/ownership、安装能力诊断和升级目标成套采用，不保留摘要双路 fallback。

`ARCH-INT-060`　canonical runtime、installer、原source lock与声明平台经完整matching preset分发；本项目具体Fork来源及精确CLI/Core配对由canonical source lock单写，实际build与目标采用分别验证。Guru文本属性从实际inventory派生，精确EOL恢复后仍原raw validation；unknown编辑和sidecars按原合同处理，不覆盖上游`trellis-*`。新进程update/maintain、同provider preview/force、同recovery_ref recover/resume后再Guru reapply及真实入口是集成验收。三系统脚本/安装、Windows实际Codex、source/dogfood/projection、软件Release分层记录，不互相替代；#630当时的实际结果唯一见[#630 Test](../../requirements-design-test-contributions/630-native-compatibility/test.md)；#687 当时的固定来源采用与installed停止回归结果唯一见[#687 Test](../../requirements-design-test-contributions/687-adopt-castbox6/test.md)。

`ARCH-INT-050`（#566）：完整 source-loaded maintenance 与 matching CLI/Core 配对；checkout-local pointer 隔离 primary/linked，声明平台与受控 dogfood 成套验证。正式 source lock 保持，旧运行图采用独立。 责任见[贡献](../contributions/566-single-checkout-upgrade.md)与 ADR-027，实际结果和边界见[唯一 Test](../../requirements-design-test-contributions/566-single-checkout-upgrade/test.md)。不表示正式依赖/业务采用、软件发布或 Task Closure。

## 工作流和公开入口

- `ARCH-INT-003`：Git/GitHub 是 base、Issue、PR、merge、release live facts provider；Task archive 中的 closeout history 不替代 live provider。
- `ARCH-INT-004`：RDT 只消费 Architecture public locator/version/status；Bootstrap 只消费两个 child owner 的 minimal schema-validated result。
- `ARCH-INT-005`：`get_context.py` 从 `.trellis/spec/**/index.md` 提供 Agent 读取入口，但 projection 不复制 authority 正文。

- `ARCH-INT-007`：项目 Architecture check 通过 current descriptor/result identity、applicability、rule/decision/GAP refs、before/after、evidence/unavailable reason 与 freshness 接入 semantic owner；公共 runtime 只校验一一绑定和 route consistency，不执行或解释项目语义。

- `ARCH-INT-010`：normal-scenario 与 solution-mechanism qualification 在同一 caller candidate boundary
  按各自触发条件分别执行；机制 owner 的 `mechanism_revision_required` 只返回原 owner remove/replace，不能变成 scope
  confirmation。canonical/installed/platform projections 保持同一 package identity。

- `ARCH-INT-019`：#419 continuation通过唯一workflow block连接existing Interface consumers与producer-owned
  recovery。SessionStart、UserPromptSubmit、显式start/continue和自然语言续接加载同一block；upstream
  candidate提供extractor和thin entry，Guru只提供workflow内容与Guru-owned package projection。

`ARCH-INT-044`　Author package、目的专属Architecture planning3.0、原Clarify内容职责、Approval及Discovery合同由canonical marketplace/preset投影至shared/dogfood/声明平台。当前Task/Delivery scope采用scope_ready2.0两次承接，Task根PRD只由scope-only Author写，accept_scope只由原Clarify acceptance执行；旧#292 private4/scope_ready1、旧profile和status consumer不作为current fallback。原两目的评估、qualifier Author input、最小projection和各owner保持；旧planning2.0无purpose入口退出，中断调用fresh原owner重入，非Planning采用当前6.0/Delivery4.0，pinned历史validation assets保留。完整matching切换和在途恢复见[MIGRATION-657](../../../trellis/presets/guru-team/MIGRATION-657.md)。live registry/Interface定义inventory。按 [ADR-850-DEFAULT-WORDING-RETIREMENT](../adr/850-default-wording-retirement.md) 退出独立Wording及专属scanner/receipt，当前后继版本与受控consumer按MIGRATION-850成套切换，不覆盖已发布schema path/id。显式Issue/draft及Markdown全文各由原Clarify/review-change有界只读承接；旧固定provider已开始操作先原对象恢复再匹配更新。

`ARCH-INT-048`（#548，#657 current承接）：created生产者/consumer、Discovery/Review/verifier和scope managed spec经完整matching workflow/preset/packages成套采用；公共created wire和初始Creation validator保持，consumer按真实public phase进入原continuation而非无条件初始Author。旧完整安装沿原tools/upgrade owner切换，已发生副作用由原producer恢复，不复制原机private runtime，不补造current pass。plain apply遇旧数据preflight如实报告拒绝，tools-only投影与代表clean安装证据分开，不能批量迁移无关archive或手写.version绕过。managed hashes、用户内容、mode和sidecar按原机制处理。[#548 Test](../../requirements-design-test-contributions/548-creation-recovery/test.md)保留其历史对象，当前实际结果仅由[#657 Test](../../requirements-design-test-contributions/657-workflow-continuation-conflicts/test.md)记录；原业务、全平台Agent、Release仍独立。

`ARCH-INT-064`（#795 reviewed source）：Discovery current profile/schema/example、owner-result 结构诊断顺序与恢复说明沿 canonical `trellis/skills/guru-team/packages/guru-discover-change-context/`、`trellis/presets/guru-team/spec/workflow/` 和原 preset 将完整方法、schema 和示例交运行时，只将白名单资产交所选平台。pre_task 4.0、context_request 2.0、Git-object owner-result 4.0 与 context_ready 5.0 作为当前组合；同步来源 owner-result 3.0 保留原合法资产和 consumer。旧示例不删除，但当前 Interface 的 example/schema/id 必须指向相互匹配的版本。

安装 owner 同步受影响的 `.trellis/guru-team/**`、Agent 平台副本和 managed spec；不手改受管副本，不覆盖用户修改或悬空 sidecar。定向 package、distribution、dogfood drift 与 sidecar 结果分别判断；本单元不证明完整多平台 Throwaway、Upgrade/Release 或业务采用。

`ARCH-INT-038`、`ARCH-INT-039`　root qualification 与调用方、schema、workflow、共同 spec 随 marketplace/preset 同步，受管 spec 由 `MANAGED_SPEC_PATHS` 分发。`ARCH-INT-041`、`ARCH-INT-042`、`ARCH-INT-043` 的正式出口、中间命令、Intake 和 task-free 调用方按完整匹配版本采用。旧输入按原迁移合同重入，不保留双读或 current-checkout 回退，不改 upstream brainstorm、start、continue、extractor 或 hooks。

`ARCH-INT-054`（#599）：现有 managed-spec 映射将唯一清晰写作正文安装到 `.trellis/spec/workflow/clear-technical-writing.md`。有界 AGENTS、canonical workflow 的 Phase Index/continuation、公共 Guru Skills 及 22 个声明平台的 Guru finish 入口引用该正文；不修改官方 `trellis-*` 资产。已有安装通过匹配 workflow 更新和完整 preset reapply 采用，原用户区块与 `.new`/`.bak` 冲突机制保持。实际 Codex 加载、恢复、独立 child 及缺失后恢复与安装投影分别由[唯一 Test](../../requirements-design-test-contributions/599-clear-technical-writing/test.md)记录；不推定其他平台行为、业务安装或完整 Upgrade/Release 矩阵通过。

`ARCH-INT-058`　preset 将 `guru-author-task-plan` 的共享正文 `references/planning-body.md`、四类规划模板 `templates/{task-prd,delivery-prd,delivery-design,delivery-implement}.md` 和嵌套过程示例 `examples/planning-body/**` 递归安装至 Author 运行时包。所选平台发现根按白名单接收共享正文和四份模板，示例仅留在运行时包。规划写作和范围入口引用同一正文，不复制语言规范或模板规则。分发不修改上游 seed、generator、hook 或官方 Agent。已有项目通过匹配的 workflow 和 preset 更新，保留用户本地修改与 `.new`、`.bak` 冲突处理机制。

`ARCH-INT-059`　preset 将 Issue 共同正文与示例递归安装至 Clarify 运行时包。`guru-clarify-requirements`、`guru-review-change-request` 和 `guru-create-issue` 按各自职责读取同一份 [Issue 内容规范](../../../trellis/skills/guru-team/packages/guru-clarify-requirements/references/issue-content.md) 和原 Author 来源规则。Clarify 运行时包提供简略请求、详细缺陷、局部修订和验收边界四个过程示例（含 `acceptance-boundary`）。平台发现根只接收白名单文件，示例留在运行时包。保留语言规则、上游 seed/generator/hook/official agents、写入、freshness 和恢复职责。已有安装按匹配 workflow 与 preset/packages 更新并核用户文件、sidecar 和 reapply。

## #986 受管正负向规范与按需短参考分发一致性（关联 `ARCH-INT-039` / `ARCH-INT-054` / `ARCH-INT-058` / `ARCH-INT-059`）

- `clean-design-and-anti-defensive-policy.md` 与 `quality-guidelines-historical.md` 在 `preset_managed_inventory.py`（由 `apply_guru_team_trellis_preset.py` 加载并原名导出）的 `MANAGED_SPEC_PATHS` 中追加于 `[0]`（`clear-technical-writing.md`）之后，纳入受管资产哈希、reapply、`.new` 用户本地修改保护与漂移校验。
- Skill 包内新增的独立短参考 `guru-maintain-architecture-baseline/references/adopted-mechanism-review.md` 及各包按需历史参考 `references/historical-migrations.md` 经 `skill_file_projection.py` 递归分发至 `.trellis/guru-team/skills/packages/` 与所选平台发现根，跨包相对链接与稳定锚点（`#qualification-applicability`、`#adopted-mechanism-review`、`#test-and-validation-value`）在 canonical、dogfood 与声明平台投影中一致可达。

[局部就绪](../../../trellis/skills/guru-team/packages/guru-review-change-request/references/issue-intake.md)、[范围接续](../../../trellis/skills/guru-team/packages/guru-clarify-requirements/references/scope-continuation.md)和[候选操作](../../../trellis/skills/guru-team/packages/guru-author-task-plan/references/delivery-candidate-operations.md)同样通过 `references/**` 分发。公共入口指向同一份包内方法。受管安装保留原锚点和完整运行时路径。

## 身份与交付

`ARCH-INT-033`（#454 generation 7 current）：固定 official Fork、canonical Guru package、
dogfood task/session 脚本、installed 和声明平台入口消费同一 TaskId/source 与
五字段 binding 合同。Cleanup 的显式选择只投影 call-local candidate ID，
不创建 mapping、resource ownership 或 session 历史；Reactivate 读取本代准确共享 Finish 历史；
terminal cleaned receipt 仅供对应本机资源 consumer，不作为跨环境准入。

- `ARCH-INT-026`：C3 provenance marker只在transaction-created linked worktree的Git administrative
  directory与同一acquisition owner之间流转；public DTO、task/session binding、resource ledger、installed/platform
  projection均不携带marker。Recovery以fresh live facts + exact marker闭合，direct handoff retirement结束恢复窗口。

- `ARCH-INT-027`　C4 与 C5 通过 branch、revision 和 resource identity 对齐。Discovery 只消费 registered worktree 与 local `refs/heads/*` live facts并排除 retained
  `refs/heads/guru-task-lifecycle/*` control refs；same-checkout rebind只创建一个 absent ref并保持HEAD/index/worktree
  bytes，existing-target rebind只接受clean exact artifact与ancestor-compatible target。

- `ARCH-INT-028`　官方会话存储单写。当前 Task 2.0 的 Delivery 查询要求 schema 3 绑定，`delivery_id` 为空时返回 `no_current_delivery`。旧绑定由上游迁移后再执行。C4 仅通过 `OwnershipPort` 读取 C5。校验已建立的 binding、ownership、incarnation 关系。自动选择唯一合法 candidate，零/多个由用户选择，显式未发现 target 仍经相同 live validator。
  对 remote delivery 只按当前 incarnation 和 Git 祖先关系推进 HEAD，不引入 ledger-wide transaction token。

- `ARCH-INT-029`　C6 组合创建与激活输入。`new_branch | existing_branch | existing_checkout` 分别投影实际新建或复用的 branch/
  worktree ownership，adopt route 不携带 provision disposition；context key 缺失仍完成 task lifecycle。Phase C 不读写旧 mapping/path。

`ARCH-INT-030`　Bind 的[五个成功出口](../../../trellis/skills/guru-team/packages/guru-bind-task-session/schemas/public-output.schema.json) `session_resumed`、`session_rebound`、`task_switched`、`reactivate_rebound`、`session_manually_recovered` 均交付 TaskLifecycleDTO（`task_id`、`lifecycle_generation`）和 `resume_target`。`explicit_task_mode` 只交付 TaskLifecycleDTO。直接消费者重新派生 TaskRef。`binding_blocked` 投影 ReasonDTO（`reason_code`、`reason_refs`）。

`ARCH-INT-046`（#531、#752）：canonical workflow/Skill/registry、independent Delivery I/O/projection、installer managed spec 和 shared/Claude/Codex/Cursor 入口成套演进；22 平台声明由原 descriptor 管理，不覆盖 provider bundled 参考。matching Plan2 对同一 common-dir 的全部 eligible registered workspaces 保持完整 inventory，按原 binding 和 live checkout 选择唯一 authority；current-schema defer peer 经公共 V2 parser 与 authority 完整 parsed record 等价校验，保留原 bytes/modes 和业务元数据，不进入额外 lifecycle、session selection、Delivery 或 Guru private-owner conversion。source candidate、实际 installed 采用、同冻结计划 resume 和 rollback 分别提供证据；源码/CI 或同版本号不代替完整匹配 CLI/Core build 与目标 own installed runtime。旧冻结计划和 checkpoint 使用原 package pair 与原 anchors，不换包续跑。本轮 current-schema peer 的匹配 source、代表性多 workspace installed、恢复/回滚和未验证范围由[#752 唯一 Test](../../requirements-design-test-contributions/752-current-task-worktree-copies/test.md)拥有；新观察不改写 #531 截止点。旧 active/archived 公共数据仍归上游 Plan2，私有发布/收尾事实仍归原 Guru owner。

`ARCH-INT-020`　独立完整 Review 和适用 Architecture 资格通过后，`guru-publish-task-delivery` 判断 readiness，准备中文 Refs-only 载荷和准确预览。确认后才执行远端动作。Delivery Merge 接收精确 reviewed head、PR identity 和 publication state，验证真实资格后才合并。受控双亲 merge commit trailers 记录稳定 Task identity、schema version 与 reviewed head。通过目标分支 first-parent 历史及 GitHub PR/merge identity、repository/base 和双亲重建 Delivery fact。旧操作与同一 PR 的恢复见 MIGRATION-900。

`ARCH-INT-021`、`ARCH-INT-031`　Completion、Closure、Finish、Cleanup、Reactivate 仅通过各消费者必要的 task/receipt/route 字段交接，不跨包读取私有恢复状态。Closure Result/Transaction refs 交 Finish，Finish ResourceSealRefDTO 交 Cleanup。manual 与 machine-handoff 各有独立入口及消费者。Issue 不由 Delivery PR 关闭。仅 Closure 处置来源，保留 open 必须有具体 current authority 依据，无 Issue 不制造身份。

`ARCH-INT-047`（#547）：retain_open 由 matching Closure/Finish、输入/snapshot schema 及原 marketplace/preset 声明平台投影成套采用，不能把新 action 交给旧 consumer。受控新候选的 installed public chain、reapply/drift/sidecar 结果仅由[唯一 Test](../../requirements-design-test-contributions/547-retain-source-open/test.md)拥有；当前 app 完整旧安装与原 CMS 采用/恢复保持未验证，官方远端 init、真实 upgrade 与完整 Release matrix 分列边界。无新 fallback、安装 writer 或软件轴变化。

`ARCH-INT-049`（#557）：manual recovery profile、显式 query2、原 Completion 合同与 workflow/preset/声明平台成套采用，最低组合与 query1 消费者退出见[贡献](../contributions/557-manual-merged-delivery-recovery.md)及 canonical MIGRATION-557；[唯一 Test](../../requirements-design-test-contributions/557-manual-merged-delivery-recovery/test.md)区分 matching installed 与旧完整 source carrier。没有软件轴或旧业务安装切换。

`ARCH-INT-052`（#569）：原query1/2输入保持，current result3.0与受控consumer按[MIGRATION-569](../../../trellis/presets/guru-team/MIGRATION-569.md)成套演进，旧result1/2仅历史validation assets，无runtime fallback。canonical/shared/声明平台经完整matching preset采用；作者完整旧carrier保留。代表性官方clean init、installed公开链及reapply/drift结果与外部/业务/Release边界只由[唯一Test](../../requirements-design-test-contributions/569-fixed-cutoff-history-query/test.md)承接。

## 公开执行资料与原生产能力

Guru业务Agent通过正式安装的workflow、Skill及其引用正文、Interface、命令help、profile schema/authoring示例和实际命令结果执行。Skill独占step-local调用合同，workflow只拥有全局顺序、mandatory invocation和typed exit consumer。当前profile、历史支持入口和实际输入载体必须明确，完整结果不能冒充正常authoring输入。

原implementation owner选择内容范围、固定development baseline和paths。原delivery_projection执行器在Git checkout、C4与当前pull_request Delivery前置下，公开构造既有Git Candidate所需的确定性事实，复用同Delivery固定B优先、实际前序交付与既有内容算法；原Delivery operation继续执行begin-check/rework。公开构造不新增scope/pass/route判断、持久状态或第二算法，不要求业务Agent导入Guru私有实现。上游既有git_free Candidate内容引用入口与其consumer保持原边界，不因桥接增加无Git Delivery支持。

AI 写语义，原 producer 的公共身份原样传递，recorder 计算私有派生字段。先完整捕获 exit/stdout/stderr，按各包规则提取 receipt.result、checker receipt 和唯一正式出口。运输或 checker 成功不产生阶段结果。普通输入错误或 stale 回原合同与恢复入口，内部故障保留已确认范围并交维护 owner。

eval只在其声明边界建立合法历史前提或隔离环境、外部替身、路径映射、运输和观测。当前native语义前提由Agent实际产生；正常必需导航和事实能力来自生产owner，不能由adapter补充隐藏调用知识或私有身份。native验证范围由当前accepted scope规定；实际执行的案例在模型外比较预期出口，取消项不产生通过结论。源码诊断和修订后新run不改写原失败。

canonical package/runtime/workflow/preset和声明平台沿完整matching安装与原tools owner成套采用。用户内容、Task/session、sidecar、mode、reapply和drift保持原合同；源修改不证明目标已采用。旧完整安装保持原合同或由原owner成套切换，不新增长期双parser。实际安装、Agent行为、受控外部provider、真实发布/部署及Release矩阵分别报告，不互相推定。

C4 的原 discovery 在 `already_established` 时，将原 resolver 的 TaskId、generation、binding_revision 作为最小 `result.binding_ref` 交给 Closure；未建立时不提供引用。typed `binding_established`、建立/ownership/recovery与原存储保持。该读投影不形成第二 binding authority。

legacy finalize 的精确 REVIEW envelope由原 package公开；原 observe receipt 的 `result.result` 供 observations。原 owner在任何 target-native/next-owner重执行前诊断缺必需字段，保留既有profile区别、成功额外字段、两层receipt和原观察/route/identity比较。Planning freshness与qualification file-set token的公开配方分别说明各自原算法，不提供当前语义答案或互换身份。

公共 JSON 参数在原 public entry 边界解析，已解析对象薄传原 schema、plan 和执行流程。Publication 不复用私有 Task/transaction 文件读取来解释 CLI JSON，也不为选择 profile 重复消费 stdin。原 private file reader、语义 Gate、确认边界、事务、输出及恢复保持。六个 legacy intermediate 的声明载体由既有公共 reader 承接；Publish/Merge/Finish 恢复固定 B 的 inline/file/stdin 承诺，Approval/Check/Branch Review 明确本次 additive 表示收敛，保留原文件优先、相对路径、symlink 文件和 stdin 成功域。其它 owner-private plan/recovery 读取不随之扩大。

Discovery 执行 AI 先核 Sync transition 与公开 Git 事实，原 record/check observer 随后重读并派生其私有观察，不增加独立 observer API。无 Issue 的本地文本 draft 可以按公开正向例自行捕获来源；其它合法 capture 与实际 producer identity 保持，不建立唯一新摘要算法。这些当前说明和载体适配沿 MIGRATION-713 成套采用，不把模型额外提示、临时文件或测试专属答案变成生产入口。

`ARCH-INT-051`（#567）：canonical workflow/Skills/runtime/schema/eval/preset 的固定候选与阶段适用性同步演进，正常在途采用按 [MIGRATION-567](../../../trellis/presets/guru-team/MIGRATION-567.md)成套切换。ARCH-INT-013/045 的旧默认 base-advance/祖先与全链重跑片段由本条和 ADR-028 替代；原 ordinary/resolved/committed/continuity 与同操作恢复仍由原 owner 承担。旧 Merge gate 和 Finish transaction 只在各自 bounded recovery 中先验证旧格式，再由原 owner 转为当前私有请求；不保留默认 guard 或通用 dual reader。完整 source+matching installed、shared/Claude/Codex/Cursor 与自身 reapply/drift 的实际层次由[唯一 Test](../../requirements-design-test-contributions/567-fixed-development-baseline/test.md)单写。作者 checkout 的完整旧 graph 保留，工具/旧数据采用归 #566；不由受控样本推断真实业务安装、远端 marketplace、live GitHub 策略或完整 Release 矩阵通过。

`ARCH-INT-053`（#578）：三 canonical owner contracts、直接冲突派发文案与现有 quality-guidelines 共同按 [MIGRATION-578](../../../trellis/presets/guru-team/MIGRATION-578.md)完整 matching preset 采用；活跃旧 Task 保留原完整安装。当前合法 Delivery installed wrapper 仅证明本地公开绑定，Release/Upgrade矩阵、source-lock精确安装、remote marketplace和业务采用仍以[唯一 Test](../../requirements-design-test-contributions/578-cross-owner-validation-facts/test.md)边界为准。

`ARCH-INT-062`（#637）：唯一共享候选合同、七原 packages、workflow/continuation、22 个受控平台入口与 managed specs 经原 marketplace/preset 成套分发。[MIGRATION-637](../../../trellis/presets/guru-team/MIGRATION-637.md)显式替代无因新 reviewer/相同完整重审，并保留 fresh_final_review wire 的当前最终覆盖含义。旧完整安装固定，或原维护 owner 先恢复实际未完事务，再 matching 切换、同 key 由原阶段判断；source 编辑或验证位置安装不热迁移开发 Task，不读取或重建其它 owner 私有状态。原用户内容/sidecar、mode、reapply/drift 和正式结果绑定保持。#637 的实际 installed/Agent/GitHub/#636 组合及未验证边界唯一见 [#637 Test](../../requirements-design-test-contributions/637-candidate-review-reuse/test.md)；#638 当前组合结果与边界见 [#638 Test](../../requirements-design-test-contributions/638-shared-current-promotion/test.md)。这些结果不推定业务采用、生产、全平台 Agent 或完整 Release 矩阵通过。

## 跨环境恢复的匹配分发

`ARCH-INT-063`：正式 schema1 archive reactivation 通过已选完整 Fork 的公开 `inspectFormalArchiveReactivation`、`prepareFormalArchiveReactivation` 及同一维护 executor 消费；Guru transport 只做方法/capability 核验和薄适配。`maintenance_api:1.0` 及普通 conversion、manual resume 保代合同不改义；写前核实际 formal capability，不因相同 CLI/Core 版本推定支持。公共数据/native reader 由 Trellis 官方工具 owner 更新，Guru preset 不补丁接管官方脚本。

唯一框架来源继续是 canonical `trellis-source.json`，installed source 文件只是其投影；历史规划的精确来源不被后续修复 commit 重写。来源采用核准确 merge/parents/tree、成功 main CI、同源 Core→CLI build、build-origin 与实际 capability。它不证明目标已安装或 Guru native 消费成功。正式依赖采用、local matching candidate、目标安装和软件 Release 分层报告。

Reactivate 新 shared-archive aggregate/schema、Publish 两个 remote recovery profiles、Closure 共享结果 profile、独立 payload schema、commands/interfaces/typed consumers、workflow 与声明平台必须成套切换，迁移合同为 [MIGRATION-635](../../../trellis/presets/guru-team/MIGRATION-635.md)。新输入保持闭合；旧 bare-key/seal Reactivate 路径不静默改义。普通 local Publish/Closure 与原 manual archive_resume 保留自身合同，旧完整安装可固定原 source，或由原维护 owner完成 matching 切换。同 key 恢复不从 private 状态补造 gate、Delivery 或授权。

source/dogfood 原 tools-only owner 在保留全部 Task/session 下投影工具；若 plain apply 因旧数据未通过 preflight，须如实报告，不得计作 reapply 成功。完整 preset/apply/reapply 在唯一受支持代表安装 profile 证明，不迁移无关旧 archive、绕过 preflight 或强写 `.version`。用户内容、官方 hashes、mode、`.new`/`.bak` 仍按原安装合同处理；同一 candidate 的 Guru 与 Trellis 投影分别检查。原 Task 有后续合法工作时，回退不能覆盖它。

实际 source/package、installed/native、Agent、受控 provider、真实 GitHub、资源隔离及未验证边界仅由 [#635 Test](../../requirements-design-test-contributions/635-portable-lifecycle/test.md)记录。独立 common-dir 原生两条再次 Finish、活动 ref、Open Draft/Ready、MERGED、Closure、资源/双 Task 和旧样本是原 #635 的行为范围；不从 unit、SDK inspect、代码投影或知识晋升推定其通过。普通安装最多一个代表 profile，完整 Upgrade/Release 多平台矩阵仍归专门 owner。

`ARCH-INT-057`（#577）：maintenance transport 在原 API1.0 基础能力之上接受 additive `task_resume` 并转发公开 `prepareArchivedTaskResume`，归档 profile 写前核实实际能力。actual pair digest、source_locked 的正式 lock/build/mode 与完整匹配 source 保持；本增量不 repin。Identity/Bind 复用目标 installed 公共模块，canonical Skill/runtime/workflow/spec 经原 preset 成套投影。原 upgrade owner 对 receipt 明确记录 dirty 的真实 source commit 只保留逐路径候选资格；clean metadata mismatch、缺对象、未知 preimage 和原 bytes 检查均不放宽。受控 `local_candidate`、正式依赖采用、业务安装和 Release 矩阵分别报告；实际 reapply/drift/sidecar、代表性旧安装和未验证边界由 [唯一 Test](../../requirements-design-test-contributions/577-manual-archive-resume/test.md) 单写，不以知识晋升补齐。责任与迁移读 [贡献](../contributions/577-manual-archive-resume.md)、ADR-027 和 [MIGRATION-577](../../../trellis/presets/guru-team/MIGRATION-577.md)。

## 发布与证据

- `ARCH-INT-009`：仓库私有正式发布入口通过既有 owner 的 declared typed result 串行连接 preparation
  与 post-merge exact candidate；PR/Release payload 从 live Issue、exact diff、当前验证与 candidate
  identity 即时生成。owner-private lifecycle metadata、授权和阶段状态不进入 tracked handoff，任何
  delivery、durable docs、配置、schema、script 或 test 变化仍使对应 owner evidence stale。

- `ARCH-INT-015`：repository-private release orchestration 的每个实际准备 Delivery 采用当前原链：
  stable Planning/Activation -> 实现与工程自检 -> 必要 Architecture/RDT 完整整合及 readback -> 原 TaskCommit
  -> 原 constructor/begin_check 固定完整 B..H -> 同次新独立 Review 的 Architecture、九维及完整范围判断
  -> 真实 check/full_review 两槽 -> publication Architecture eligibility
  -> guru-publish-task-delivery readiness -> Publication preview/confirmation/execute
  -> expected-head Merge -> Completion。知识整合仅 integrated_pending_review；实际提交后
  独立 before/after 通过才是 reviewed_promoted。真实后继内容仍须提交并补足受影响独立覆盖。
  不建立独立 candidate/final Check、固定晋升前后第二轮或 early Draft/source-only TaskCommit 路线。

  若正式 source_locked 实际采用需要先有完整干净来源，由原 Clarify/Author 在同 Task 分配顺序切片。
  D1 完整交付来源、自身安装/消费者/分发验证及必要知识；真实 delivered 后，Completion 对未实施采用
  返回 additional_delivery_required，原 Creation 才建 D2 并进入独立 Planning/Activation。原 tools 从真实
  delivered 的完整干净匹配来源更新实际目标，D2 将全部安装 after 和必要文档纳入自己的完整质量交付链。
  D1 自身缺陷或必需验证失败不能留给 D2；未交付提交、dirty 来源或临时安装不代替正式采用。
  原 source lock、CLI/Core 配对、preservation、managed bytes/mode、native、sidecar 与 drift 责任保持。

  全部准备业务满足后才由原 Completion、reference-only Closure no_mutation、Finish 终态归档及
  bookkeeping、精确 Cleanup 收口。Stage 2 在准备交付和终态归档合入后，重新读取 main 的真实 lineage，
  冻结唯一 exact commit/tree；此前准备候选和 gates 不作发布 pass。完整前驱 diff、定向安装/前驱升级、
  actual dogfood、scanner、独立候选判断及 annotated tag、tag-pinned smoke、正式 Release、选定本地收敛、
  最终 Issue close 仍由原发布合同和 live Issue 的精确边界承担，不能因分切片而减少。

本条现行关系由 #808 私有消费者采用 #794 后承接；有效依据为当前 ARCH-DOM-053、ARCH-GOV-008/009、
  change-contract 与 MIGRATION-794。旧合法在途操作仍按 MIGRATION-794 的完整 matching provider 恢复，不转换旧 pass。ADR-POSTCOMMIT-INDEPENDENT-REVIEW 已收敛为 accepted/current；本条与该决定、R900/D900 和 #900
  共同承接当前 readiness/execute 关系，同时保留 #794 的原始归属和历史观察。
  取舍是复用原 owner、公共阶段和 staged Delivery 以去除来源/采用循环；代价为每个真实切片完整验证和审查。
  上游改变来源锁定、Delivery 完成定义或 TaskCommit consumer 时，由原范围/Architecture owner 重评。
  具体入口及恢复只由私有 release 合同与各原公共 Skill 单写，本单元不复制 schema、增加公共协议或发布账本。

## Phase 2 recorder 输入退出的匹配分发

当前新候选按 [ADR-POSTCOMMIT-INDEPENDENT-REVIEW](../adr/postcommit-independent-review.md) 和 [执行分工](./review-execution.md) 由提交后同一次审核形成两槽结果。旧 #710、#713 的语义 authoring、完整 6.0 结果消费、两类内容 token 和 stale 恢复仅按原适用范围处理，不重算旧结果制造新审核。早期 Draft 只恢复已发生动作，待执行远端动作须先通过当前独立 Review 和 readiness。

canonical 仍经原 preset/工具 owner 投影 dogfood、installed 和声明平台；当前 Task/session、用户定制、mode、hash 与 sidecar 由原机制保护。不因普通 apply 的历史数据前置而迁移无关 Task。目标实际采用、定向 reapply/drift 与一个必要代表 clean 安装分别验证，不扩完整 Upgrade/Release 矩阵。local_candidate 的正式 source-lock 未验证必须在原结果保留，不能从版本相同推定通过。

以下恢复仅适用于原 Check 已发生的规划回退。保留 scope_decisions，`planning_route=reapprove_plan` 使用具体 `revision_actions`、空 `proposal_refs` 和原 Author `delivery_approval_revision`。真实范围变化保留相应 proposal_refs 并回原 Clarify。current_scope 记录本身不形成新需求选择。

首次planning_stale由原recorder从明确的原公共Check输入及当时的Delivery/Planning事实，派生原key、scope_ref、plan_ref、Planning result id、candidate及三份规划evidence的最小rollback_binding。该字段只保存在既有Check私有6.0结果，直接consumer只有同owner已回退恢复profile；不进入后继handoff。正常11字段语义authoring及其他结果用途保持，普通通过结果不增加恢复绑定。binding随原结果的正常后继record替换或原owner退休，不产生第二checkpoint、跨阶段账本、授权记录或全链digest。

原Check的已回退恢复在当前AI判断之后，核对原input/result、原绑定及当前同Task/generation/Delivery与C4。它核scope_ref/accepted_scope、plan_ref、三规划字节、candidate的固定B/HEAD/内容/paths，并要求当前仍在planning且Planning、Check、full_review、readiness结果已清。恢复不经过要求当前Planning pass的普通Check前置，只验证并投影原交接，不再次rework、写pass或覆盖candidate与业务改动。需纠正交接时，原Check保留旧6.0字节并重新判断分类、动作及路线；新结果仍受同次绑定约束。普通recorder的dry-run只生成新结果，不覆盖原结果；它不能以已清Planning的普通校验代替恢复校验。身份、范围、计划或内容真实变化时返回受影响原owner，不将任意planning对象视为原次回退。

旧无rollback_binding的6.0结果只在原Check声明的恢复输入中转换。原owner从实际仍持有的原公共query，或由原公共parser读取精确Git Task对象取得同key的原Planning/candidate事实，核原Planning result id后提取原绑定。不能用当前scope/plan补造原事实，也不读取旧Activation私有checkpoint。来源不足时保留具体blocked和原Planning/Clarify重新判断路线；历史Planning只作原事实，不要求当前已清结果槽恢复pass。旧非空refs交给Author的不可执行路径退出，旧结果不直接交新consumer。职责、取舍、代价及重审条件见 [ADR-CHECK-PLANNING-RECOVERY](../adr/check-planning-recovery.md)。

修复前现场使用目标checkout之外的完整matching Guru provider，保留目标原HEAD、candidate、规划、tracked工具及业务字节。provider提供完整workflow/router、Check package、consumer合同和managed runtime；原owner从其公开Check wrapper使用既有 `--root <目标checkout>` 调用恢复。launcher在provider根选择runtime，Check的root明确目标；公开命令元数据和help声明该参数及目标兼容前置。目标自己的Task schema2、Delivery API1.0、C4和真实选择继续拥有身份与状态。目标缺兼容公共API、身份/选择不符或原来源缺失时保留原诊断停止，不加载provider私有Task实现作fallback。

先由原Check恢复未变目标，再由完整provider所提供的原Author/Clarify consumer承接实际输出并进入当前重规划。确定不再复用旧结果后，才由原tools owner按另行审查的写集成套采用目标工具；恢复本身不安装或更新目标。先原地更新tracked工具会改变旧结果覆盖的内容和candidate，此时由受影响原owner判断真实变化，不能补旧token、忽略工具差额或放宽内容校验继续旧恢复。后续implementation从真实after构造新candidate并按当前质量链重审。该顺序只复用既有wrapper/root与目标公共API，不新增身份环境覆盖、备用runtime、远程执行服务、恢复状态或账本。

上述公开能力仍按 [MIGRATION-713](../../../trellis/presets/guru-team/MIGRATION-713.md)与完整匹配安装采用。Check规划交接与已回退恢复的差额按 [MIGRATION-775](../../../trellis/presets/guru-team/MIGRATION-775.md)成套切换Check package、workflow/router、consumer schema和Author来源说明；旧完整安装保持原合同或由原owner切换。原recovery identity与已完成transition保留，不单更新producer后交旧consumer，不保留长期历史parser或第二执行链。原#710/#713观察和其他独立能力的迁移含义不改写。当前Task的实际source、installed、consumer、恢复行为及未验证边界由原测试与正式结果记录；本单元不推定其通过。

## 历史与后继

| 原身份与别名 | 状态和后继 |
| --- | --- |
| [ARCH-INT-008、ARCH-INT-011、ARCH-INT-012、ARCH-INT-013、ARCH-INT-017、ARCH-INT-018](./distribution-history.md#closeout) | superseded · Finalizer、guru-restore-archived-task、closing keyword、ADR-010 / EVD-028。后继 ARCH-INT-020、051、063，wrapper 仍按 Interface 选择 |
| [ARCH-INT-015、ARCH-INT-016、ARCH-INT-019、ARCH-INT-020、ARCH-INT-021、ARCH-INT-022](./distribution-history.md#closeout) | historical · #392 私有发布由 ARCH-INT-015 接续。#408/#419 原观察与 #435/#436/#443 激活前投影见历史，后继 ARCH-INT-016、019、030、032、033 与 #900 |
| [ARCH-INT-023、ARCH-INT-024、ARCH-INT-025、ARCH-INT-027、ARCH-INT-028、ARCH-INT-029、ARCH-INT-030、ARCH-INT-031、ARCH-INT-032、ARCH-INT-033](./distribution-history.md#activation) | superseded · #452 默认集合与 #454 切片中的旧绑定（含 schema 2 会话）、祖先要求、未激活状态。后继 ARCH-INT-023、033、051 |
| [ARCH-INT-034、ARCH-INT-035、ARCH-INT-036、ARCH-INT-037、#503、EVD-049、EVD-051、EVD-052](./distribution-history.md#versions) | historical · #467 至 #503 的固定来源与当时升级观察。后继 ARCH-INT-014、060 |
| [ARCH-INT-038、ARCH-INT-039、ARCH-INT-040、ARCH-INT-041、ARCH-INT-042、ARCH-INT-043](./distribution-history.md#versions) | historical · #382/#383/#468/#453/#250/#521 计数、旧激活和测试。现行 ARCH-INT-044、046、048 |
| [ARCH-INT-044、ARCH-INT-045、ARCH-INT-046、ARCH-INT-055、ARCH-INT-058、ARCH-INT-059、ARCH-INT-060、#986](./distribution-history.md#adoption) | historical · #530、#531、旧 pin、示例投影与受管同步观察。现行 ARCH-INT-006、051、060 |
| [ARCH-INT-056、ARCH-INT-061、#710、#713](./distribution-history.md#review) | superseded · 重复 Check 与 early Draft 新发布资格。后继 ADR-POSTCOMMIT-INDEPENDENT-REVIEW，旧操作见[恢复边界](#phase-2-recorder-输入退出的匹配分发) |

### #503 身份职责后继（.76）

[ARCH-INT-037 固定来源与 EVD-052](./distribution-history.md#503-身份职责后继76) 保留 `.76` 观察，当前来源由 ARCH-INT-014 确定。
