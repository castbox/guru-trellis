# #630 测试策略与证据

导航别名：`RDT-TST-NATIVE`；`R630/BEH630`；`三系统兼容`。原语义 owner：`guru-maintain-requirements-design-test-ssot`。这些检索别名继承自 Git `f75f0f5dd078a0c2c4c9a54ac861383774162806:docs/test/current/README.md` 的原 current 条目；该来源定位原晋升状态及所属完整正文，不将知识状态扩大为实现/安装通过。原定义、来源与关系保持。

状态：current。本单元拥有测试策略；实际执行、首失败与未验证边界由文末定位的贡献Test单写。需求、设计和追踪只定义行为、责任与关系，不复制实际结果。

| Identity | 入口与可观察结果 |
| --- | --- |
| T630-01 | 独立driver在原生三系统真实中文空格repo/注册worktree运行root/authority、file URI schema相对引用；Windows受影响基线命中具体差异、候选通过，Unix结果保持。 |
| T630-02 | 原targeted CI clean CLI init/preset安装；安装后的真实公开wrapper运行manifest成功与普通schema不完整两例，核对返回码/JSON；旧inline和新stdin均按公开合同工作。记录实际Git Bash而不是WSL。 |
| T630-03 | 真实解释器可见性和失败恢复：Unix仅python3、Windows显式命令/含空格路径、显式无效失败不fallback，日常wrapper只用activated runtime；bootstrap失败保留旧pointer/环境。 |
| T630-04 | Windows cp1252/PYTHONUTF8=0及三系统真实TaskCommit fixture：消息文件bytes、发布前读回与最终commit一致，真实hook修改仍被检测，index/tree检查不旁路。 |
| T630-05 | 正常Git LF/CRLF clone/checkout与真实apply/reapply/installed validation；声明文本稳定或精确恢复，真实编辑.new、原.bak及用户attributes块外保护，更深冲突不被忽略。不得伪造manifest/hash构造通过。 |
| T630-06 | 按当前source lock核对固定Fork clean build及实际目标版本（#630 当时的 .5 观察保留在原Test；本轮 .6 采用见T687-01..05）；新进程update、maintain tools_install→Guru reapply→入口，Windows上游py -3与Guru单executable分开；同provider --create-new预览/--force应用和同recovery_ref新进程recover/resume。 |
| T630-07 | driver file::selector、旧选择/错误和失败继续回归；canonical/dogfood/installed、ownership及受影响声明平台投影、reapply/drift和sidecar。安装缺陷不冒用unittest expected matcher。 |
| T630-08 | withdrawn：原Windows真实Codex会话验收义务已撤销；旧定义及已有失败只作历史观察，不重新赋予Python测试含义。当前必需脚本能力由T630-01..07覆盖。 |

实际执行、首失败、修复与未验证边界只由 [#630唯一Test](../../requirements-design-test-contributions/630-native-compatibility/test.md) 维护。知识晋升不证明实际执行；脚本验收不宣称Windows实际Agent或正式发布完成。

本单元修订：`630-script-validation-2026-10-20`。当前验收以 [Issue #630](https://github.com/castbox/guru-trellis/issues/630) 的脚本范围为准。前驱定义见 [cf07d082固定正文](https://github.com/castbox/guru-trellis/blob/cf07d082c046b8e5e3c5050a603f22285821b215/docs/test/current/native-compatibility.md)；其真实Agent会话义务仅在该历史版本成立。本次直接修订当前完整单元，不改历史贡献或全局RDT版本入口。

## T687：当前 .6 采用的定向策略

适用完整前驱为 Git `7718d129bcb2055d77c7f43d0e4edca9aee313ea:docs/test/current/native-compatibility.md`。本策略承接 R687-01..03 / D687-01..03 和原 R630-03/05、D630-05 的有效条件，不将 #630 的旧执行重标为本轮结果。

| Identity | 入口与可观察结果 |
| --- | --- |
| T687-01 → R687-01/D687-01 | 核对真实 .6 merge/parents/tree/main CI、Release 四附件 SHA256 和 CLI 精确 Core 依赖；所选 Fork 正常 build 与 canonical lock 匹配。上游 CI、附件、源码 build 与本轮目标安装分别报告。 |
| T687-02 → R687-01/D687-01 | canonical/installed source lock、manifest target/requires/tested、原精确版本检查与当前说明一致；已发布 Guru .6 的历史 .5 配对保持。 |
| T687-03 → R687-02/D687-02 | 一个隔离已有目标运行原 source_locked preview/prepare/invoke，取得真实 tools_upgraded、unverified=[]；目标 API/字节/mode 匹配，Task/session/用户内容/peer 在前后比较中保持。干净本地来源快照只证明本地匹配采用，不冒充远端 marketplace 安装或 Guru 发布。 |
| T687-04 → R687-03/D687-03 | 在实际维护后的 installed Core/Python 公开 stop 分别处理合法历史 manual/local_commit；核 stopped、peer/history、selection 合法释放、匹配重试及空 evidence 拒绝，无 Completion/Closure。样本由原合法路径形成，不手改业务 Task 或扩大 workflow profiles。原 R657-03/D657-03/T657-05 仍拥有整体 stop/release 原则。 |
| T687-05 → R687-02/D687-02 | 运行受影响维护/source-contract 回归、source/installed、ownership、reapply/drift 与递归 sidecar 检查；保留原严格 source/build/API、字节/mode 及用户内容规则。 |

本轮实际执行、首失败与未验证边界仅由 [#687 Test](../../requirements-design-test-contributions/687-adopt-castbox6/test.md) 维护；原 [#630 Test](../../requirements-design-test-contributions/630-native-compatibility/test.md) 的环境、旧失败和观察截止保持。新 Guru 软件 Release、完整累计平台矩阵、真实业务升级、实际 Agent 会话和原 Backend 收尾未由本策略声称已验证。知识 promotion 不代替实际安装或任何正式生命周期结果。

## Current-schema Task copies 的迁移验证策略

本节承接 R752-01..05 / D752-01..05；完整前驱为 Git `2ab135ed2d3908966785bb23ad42ada0790f0c81:docs/test/current/native-compatibility.md`。上文 #630/#687 的结果和当时缺口保持原观察截止，不作为本轮通过结论。

| Identity / 对应 | 入口、输入与独立可观察结果 |
| --- | --- |
| T752-01 → R752-01/02/03、D752-01/02 | 在 matching Fork source 运行 public migrate2 schema/executor 集成：真实 registered worktrees、原 branch binding、一个 current authority及 defer2 peers。核对完整 inventory、唯一实际 authority、peer 原 bytes/modes/metadata和无新增 Delivery/migration；合法格式差异仍保留原raw。内容/generation/source/binding/checkout mismatch、authority歧义和无authority peer在preview拒绝且零写入。 |
| T752-02 → R752-01..04、D752-01..04 | Guru test_delivery_upgrade.py 使用明确真实 CLI/Core，current authority/peer topology进入原 preview/invoke。核 Task/session 前后 raw/modes、private peer conversion 拒绝、同plan resume与rollback；允许隔离 preset 外部依赖，但如有替换必须将结论限定为组件集成，SKIP不记通过。 |
| T752-03 → R752-02/04/05、D752-03..05 | 至少两个 registered roots 的代表性正式 source_locked 升级，完整 preset与目标own installed runtime真实运行。独立比较原 Task/session/peer bytes、modes、业务元数据和原binding实际checkout；通过public query核无额外 selection/Delivery、private-owner exclusion。执行同计划恢复和rollback并核原preimages恢复，不能用mock installed validation证明此项。 |
| T752-04 → R752-05、D752-05 | 核实际 merge/parents/tree/mainCI、干净同源Core/CLI build和marker、canonical/installed lock与package字节/modes。通过原guru-upgrade-tools同步dogfood，运行受影响source/installed package、ownership、声明平台/drift、递归sidecar/mode与命中语法/diff检查。source/CI、build、组件、实际安装分别报告。 |
| T752-05 → R752-01..05 | 独立 Architecture phase2和完整candidate Check审实现及全部proposed。原RDT/Architecture final_integration实际写回后，implementation重新绑定actual after，最终Check、TaskCommit、固定development B..H完整独立Review与readiness覆盖真实内容；知识候选或安装成功不替代这些原owner结果。 |

实际命令、首次失败、修复、环境与未验证边界只由 [#752唯一 Test](../../requirements-design-test-contributions/752-current-task-worktree-copies/test.md) 单写。现有仍适用的 legacy/mixed、恢复与严格 source 校验采用其真实证据，只补 current peer 的独立缺口，不添加同质实验或无来源的攻击/竞态/故障矩阵。完整多平台 Release 矩阵、远端 marketplace、新 Guru 软件 Release、真实业务升级和实际 Agent 会话未由本专项策略证明。

## #734 上游 Hook 能力采纳定向验证策略

本节承接 `R734-01..04` / `D734-01..04`；适用完整前驱为 Git `fe7abe5087ae30fde04fdcef4ecfb0b58ed44f1e:docs/test/current/native-compatibility.md`。上文 `#630`、`#687`、`#752` 的结果与截止边界保持原义。

| Identity / 对应 | 入口、输入与独立可观察结果 |
| --- | --- |
| T734-01 → R734-01 / D734-01 | 核对 canonical 与 installed `trellis-source.json` 字节一致；使用隔离构建的精确 `castbox/Trellis@d58304c6` 目录运行 `validate_fork_source` 核验 commit/parents/tree/CI `49316054576`/build marker/`template_count=213`/CLI `0.7.0-castbox.6`；运行 `check-upstream-ownership.sh --repo . --json` 及 `test_guru_platform_inventory`、`test_upstream_ownership`、`test_fork_preparation`。 |
| T734-02 → R734-02 / D734-02 | 通过 `guru-upgrade-tools` 完成 `preview -> prepare -> invoke` 并核验 `tools_upgraded`；运行 `check-dogfood-overlay-drift.sh --repo .`、`runtime.validate --root . --mode source --json`、`runtime.validate --root . --mode installed --json`、`verify_dogfood_platform_selection.py --repo . --json`、`verify_dogfood_upstream_projection.py --repo-root . --fork-source <isolated-fork-build> --json`；递归扫描 `.new`/`.bak` sidecar 为 0；检查 `.codex/skills/` 无 `guru-*`。 |
| T734-03 → R734-02 / D734-02 | 检查同步后的 `.codex/hooks.json`、`.codex/hooks/session-start.py`、`.claude/settings.json` 与四平台 `inject-subagent-context.py`，并以最小标准输入直接冒烟调用四平台真实注册事件：Codex `session-start.py` 与 `SubagentStart(default)`、Claude Code `PreToolUse`（`.claude/settings.json` 独立 matcher `Task`、`Agent`）与 `SessionStart(resume)`、Antigravity `PreToolUse`（`toolCall.name=invoke_subagent`）及 Cursor `preToolUse`（`.cursor/hooks.json` matcher `Task|Subagent`，通用 `explore` 静默透传与 `trellis-research` 注入对照）（注：第 0 代原表格曾误写 Claude `SubagentStart(Explore)` 与 Cursor `subagentStart(explore)`，第 1 代已按真实注册配置更正；更完整的两项 P1 修复实测见下方 `T734-07`）；运行 `test_dogfood_platform_selection`、`test_verify_dogfood_upstream_projection`、`test_codex_shared_skill_migration`（设置 `GURU_UPSTREAM_DELIVERY_SCRIPTS` 指向隔离构建模板目录）。 |
| T734-04 → R734-03 / R734-04 / D734-03 / D734-04 | 核对两共享主 checkout 保持原 `HEAD` 且 clean；运行 `git diff --check` 与 `task.py validate`；完整回读本贡献与三层 `native-compatibility.md`，核对 `#734` 映射完整性、共享 README 未修改、无已退出防御性机制引入。 |

实际执行命令、观察结果、夹具前置与未验证边界只由 [#734 唯一 Test](../../requirements-design-test-contributions/734-adopt-upstream-hooks-traceability/test.md) 单写。完整多平台 Release / Throwaway installer 升级矩阵、npm/tag 发布、真实外部业务仓部署升级及多平台生产 IDE 会话未由本专项策略证明；知识整合不替代提交后的独立 `guru-review-branch`、CI 执行或整任务 `Task Completion`。

### #734 第 1 代定向验证策略（PR #78 采纳、真实事件冒烟与 actual prelude 不变量）

本小节承接 `R734-05..08` / `D734-05..08`；适用完整前驱为 Git `01585d86b3b0a11fecee96f7f13e857b40bebbcd:docs/test/current/native-compatibility.md`。上文 `#630`、`#687`、`#752` 及 `#734` 第 0 代的观察结果与截止边界保持原义。

| Identity / 对应 | 入口、输入与独立可观察结果 |
| --- | --- |
| T734-05 → R734-05 / D734-05 | 核对 canonical 与 installed `trellis-source.json` 字节一致并精确锁定 `313ff7a0f3a3f900d30e417d13d6675225c72c14`（tree `61c350435ec041fe2f516aeb3a1b1a1f1eb3689e`、CI `49478440307`、CLI `0.7.0-castbox.6`）；使用隔离构建目录运行 `validate_fork_source` 核验 build marker 与 `template_count=213`；运行 `check-upstream-ownership.sh --repo . --json` 及 `test_guru_platform_inventory`、`test_upstream_ownership`、`test_fork_preparation` 确认 22 平台 inventory 与所有权 0 错误。 |
| T734-06 → R734-05 / R734-07 / D734-05 / D734-07 | 先改 canonical `trellis-source.json` 与 `guru-maintain-architecture-baseline/references/contract.md`，再经 `guru-upgrade-tools`（`preview -> prepare -> invoke`）取得 `tools_upgraded`；运行 `check-dogfood-overlay-drift.sh --repo .`、`runtime.validate --mode source --json`、`runtime.validate --mode installed --json`、`verify_dogfood_platform_selection.py --repo . --json`、`verify_dogfood_upstream_projection.py --repo-root . --fork-source <isolated-fork-build> --json`；`cmp -s` 核对 `contract.md` canonical 与四处 dogfood/平台发现副本字节完全一致；递归扫描 `.new`/`.bak` sidecar 为 0；检查 `.codex/skills/` 无 `guru-*`。 |
| T734-07 → R734-06 / R734-07 / D734-06 / D734-07 | 直接冒烟同步后真实 dogfood Hook 脚本并设置正反对照：Claude Code `PreToolUse(Agent)` 基线与带外部 `TRELLIS_CONTEXT_ID` 跨会话隔离、`SessionStart(resume)`；Antigravity `PreToolUse(invoke_subagent)` 下 `browser` 与 `image-generator` 纯透传（`{"decision":"allow"}` 零 `Prompt` 改写）、`self` 与 `research` 带外部 `TRELLIS_CONTEXT_ID` 跨会话隔离且不内联 PRD、以及 `self` 带本会话 `conversationId` 的正对照；Cursor `preToolUse(Subagent)` 通用 `explore` 静默透传与 `trellis-research` 注入对照；Codex `SessionStart` 与 `SubagentStart(default)` 跨会话隔离；并运行 `test_dogfood_platform_selection`、`test_verify_dogfood_upstream_projection`、`test_codex_shared_skill_migration` 与 `guru-maintain-architecture-baseline/tests`（`GURU_UPSTREAM_DELIVERY_SCRIPTS` 指向隔离构建模板目录）。 |
| T734-08 → R734-07 / R734-08 / D734-07 / D734-08 | 清理临时构建目录并核对两共享主 checkout 保持原 `HEAD` 且 clean；核对第 0 代 RDT 贡献 `734-adopt-upstream-hooks-traceability/` 0 修改、Architecture 隔离贡献 `734-generic-subagent-prelude-invariant.md` 保持 `proposed` 不可变、所有共享 README/索引/ADR 0 修改；完整回读 `docs/architecture/04-integrations/review-execution.md`、第 1 代 RDT 隔离贡献与三层 `native-compatibility.md`；运行 `git diff --check` 与 `task.py validate`。 |

第 1 代实际执行命令、正反对照观察、首次失败与未验证边界只由 [#734 gen-1 唯一 Test](../../requirements-design-test-contributions/734-adopt-upstream-hooks-traceability-gen1/test.md) 单写。完整多平台 Release / Throwaway installer 升级矩阵、npm/tag 发布、真实外部业务仓生产升级、多平台真实 IDE 生产会话验收以及 `local_candidate` 模式的 `formal_fork_source_lock` 未由本专项策略证明；知识整合不替代提交后的独立 committed Architecture 审核、`guru-review-branch` 或 GitHub Actions `Targeted native CI`。
