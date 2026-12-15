# #630 三系统运行与安装一致性需求增量

导航别名：`RDT-REQ-NATIVE`；`R630/BEH630`；`三系统兼容`。原语义 owner：`guru-maintain-requirements-design-test-ssot`。这些检索别名继承自 Git `f75f0f5dd078a0c2c4c9a54ac861383774162806:docs/requirements/current/README.md` 的原 current 条目；该来源定位原晋升状态及所属完整正文，不将知识状态扩大为实现/安装通过。原定义、来源与关系保持。

状态：current；适用基线 RDT current-main-0.7.0-guru.111 / Architecture .102。来源为 [Issue #630](https://github.com/castbox/guru-trellis/issues/630) 的行为1–6、CI证据责任及十项验收。当前完整定义单元为 native-compatibility；不替代Task/Delivery、Completion、知识维护或其他未迁移定义。

| Identity | 完整行为与边界 |
| --- | --- |
| R630-01 / BEH630-01 | macOS/Linux/原生Windows支持中文空格repo和已注册worktree；按本机Path语义识别同一root，保留真实不同checkout身份；本地file URI正确解析盘符、中文空格与schema相对引用。 |
| R630-02 / BEH630-02 | Python→原生Bash→activated managed Python保持路径和JSON语义，明确Git for Windows Bash实际来源及执行；公开inline与stdin形式保持既有支持。Guru UTF8文件/JSON/提交消息及Git协议明确编码，真实错误不被忽略或掩盖。 |
| R630-03 / BEH630-03 | 安装/维护使用既有单executable --python合同，显式失败不fallback；Unix仅python3和Windows命令/含空格路径可用。日常wrapper只用activated hash-locked runtime。激活前失败保留旧pointer和可用环境。上游py -3命令串由固定Fork原生owner解析，不成为Guru executable。 |
| R630-04 / BEH630-04 | Guru-owned声明文本从canonical到安装/正常checkout具有明确LF策略。仅精确CRLF→LF匹配canonical或有效previous-managed字节身份时恢复；原raw installed hash校验保持。binary/lock/精确身份排除，用户真实编辑与attributes块外内容保留，unknown仍.new并阻塞，既有升级.bak规则保持。 |
| R630-05 / BEH630-05 | 自有修复来自canonical并同步dogfood/声明投影，正常apply/reapply及当前固定Fork update/tools_install后仍生效（#630 的 .5 来源观察保持历史身份；本轮 .6 采用要求见 R687-01..03）；不得patch上游trellis-*资产。source lock、实际build、目标安装身份和新进程维护证据分别核对。 |
| R630-06 / BEH630-06 | 复用#631定向CI，以独立driver/target和受影响baseline证明具体失败及候选通过；真实三系统安装/脚本、Windows非UTF8中文提交、正常LF/CRLF及解释器可见性分层记录。不放宽matcher接纳任意安装失败。验收聚焦命令行Python runtime、目录相关脚本和实际公开wrapper；三系统均不要求真实Codex或其他Agent会话，不要求OpenAI账号、模型推理或GPU。脚本结果不声明实际Agent会话成功；已有会话失败不阻塞本Task完成。 |

上述要求不增加全Agent×全OS/全部installer历史组合、hostile输入、竞态/锁或额外fault-injection义务。规范性安装细则分别归canonical installer/upstream-ownership；本单元定义其必要行为与边界，不复制公共Skill接口。知识晋升、实现验证、Task Completion及软件Release分开判断。

本单元修订：`630-script-validation-2026-10-20`。当前验收以 [Issue #630](https://github.com/castbox/guru-trellis/issues/630) 的脚本范围为准。前驱定义见 [cf07d082固定正文](https://github.com/castbox/guru-trellis/blob/cf07d082c046b8e5e3c5050a603f22285821b215/docs/requirements/current/native-compatibility.md)；其真实Agent会话义务仅在该历史版本成立。本次直接修订当前完整单元，不改历史贡献或全局RDT版本入口。

## #687 当前固定来源采用

本节来源为 [Issue #687](https://github.com/castbox/guru-trellis/issues/687)。适用完整前驱为 Git `7718d129bcb2055d77c7f43d0e4edca9aee313ea:docs/requirements/current/native-compatibility.md`。本节只接续当前来源采用关系；上文 #630 义务与其历史 .5 观察保持原义。

| Identity | 完整行为与边界 |
| --- | --- |
| R687-01 / BEH687-SOURCE | 当前 Guru 来源采用锁定 castbox/Trellis `17015f987166f4106034f115d23212446f16d536` / CLI-Core `0.7.0-castbox.6`。canonical source lock、受管投影和当前公开版本映射一致；核对真实 merge parents/tree/main CI、Release 四附件与 CLI 精确 Core 依赖。同版本号不代替来源身份；已发布 Guru .6 的历史 .5 配对不改写。 |
| R687-02 / BEH687-TOOLS | 原 tools-only owner 至少在一个隔离已有目标完成真实 source_locked 采用。完整、干净、匹配 Guru/Fork source/build、API、字节和 mode 校验继续生效；Task/session、用户内容和 peer 保留。来源不匹配时沿原合同阻止写入，普通失败仍用原恢复入口；来源锁更新不等于目标已安装。 |
| R687-03 / BEH687-STOP | 当前 workflow 仅支持 pull_request 时，原阶段 owner 仍可通过已安装公开 Core/Python stop 撤回合法保留的 manual/local_commit。原 owner、阶段、evidence 和匹配重试约束保持；peer/history 保留，selection 合法释放。stop 不新增不支持 profile 的创建能力，不表示 delivered、Task Completion 或 Closure。 |

本轮来源采用以定向 source/installed、ownership、reapply/drift、sidecar 和实际安装回归验证；它不重新承担 #630 全部三系统验收。设计和测试分别由[同一当前设计](../../design/current/native-compatibility.md)、[同一当前测试](../../test/current/native-compatibility.md)定义，实际观察由 [#687 Test](../../requirements-design-test-contributions/687-adopt-castbox6/test.md) 单写。原生命周期 [R657-03](task-delivery-lifecycle.md) 保持；完整累计矩阵、Guru 软件 Release、真实业务升级和原 Backend 收尾保持独立范围。

## Current-schema Task worktree 副本迁移

本节来源为 [Issue #752](https://github.com/castbox/guru-trellis/issues/752)。适用完整前驱为 Git `2ab135ed2d3908966785bb23ad42ada0790f0c81:docs/requirements/current/native-compatibility.md`。本节接续 R630-05、R687-01/02 的来源与迁移关系；上文 #687 的 `17015f9` 采用及其观察保持历史截止，不代表本节当前锁定来源。

current-schema 指 Task schema 2.0。authority 是原 branch binding 与 live registered checkout 对应的唯一执行来源。peer 是正常 Git checkout 继承的同 Task 非权威记录；保留记录不赋予它第二套生命周期权威。

| Identity | 完整行为与边界 |
| --- | --- |
| R752-01 / BEH752-AUTHORITY | 原 Upgrade owner 将同一 common-dir 下全部 eligible registered project roots 纳入 Plan2。依据原 binding 与实际 checkout 选择唯一 authority，不忽略 peer roots，不创建或修改 binding 以消除冲突。 |
| R752-02 / BEH752-PRESERVE | 合法 current-schema peer 的原 Task bytes、modes 和业务元数据保留。peer 不产生额外 lifecycle、session selection、Delivery、migration artifact 或 Guru private-owner conversion；即使 TaskId 相同，也不能将 selected workspace 外或未投影 Task 交给私有 owner。 |
| R752-03 / BEH752-REJECT | Task 内容、generation、source、原 binding 或实际 checkout 不一致，或 authority 非唯一时，preview 在写前阻止迁移。不得静默合并、丢弃、重建、改写原记录或把 current record 伪装成 legacy。合法 JSON 格式差异不能被误当业务差异，保留仍须保持各自原字节。 |
| R752-04 / BEH752-RECOVERY | dry-run、执行、同冻结计划 resume 和 rollback 覆盖多 workspace current copies。恢复保持原 source pair、Plan2 和 rollback anchors；原业务或 topology 正常变化时不刷新旧计划使其通过。rollback 先检查后来工作，再恢复原 Task/session bytes/modes并仅删除本次新增资产，不 reset Git 或重写远端。 |
| R752-05 / BEH752-PAIR | Guru 采用完整匹配的 Fork CLI/Core schema/executor 和精确 source lock：`b4f1665143bd4ecf3a290d426ad62293fc13ea42`，tree `9ba2f6c8a32f63fe9a6ca36ccc90f12b50d9cb67`，main CI `42440325190`，CLI/Core `0.7.0-castbox.6`。同版本号不证明匹配；构建、受管投影与目标实际安装分别核验。至少一个含多个 registered worktrees 的代表性安装完成升级，再通过目标 own installed runtime 验证 authority、Task/session、peer 保留及私有转换排除。 |

设计责任由[当前 Design](../../design/current/native-compatibility.md) D752-01..05，验证策略由[当前 Test](../../test/current/native-compatibility.md) T752-01..05 承接。公共 Task/session/schema/group 和执行器只归 Fork；Guru 保留原安装、语义判断和私有迁移编排职责，不新增 copy ledger、第二判定算法或业务数据 writer。旧冻结计划沿原匹配 package pair 恢复；新 selector 必须由理解它的完整 successor 消费，不 patch installed CLI、node_modules 或不可变 tag。

本节不改变 #630 原三系统范围、#687 原 tools-only/stop 合同或其它 Task/Delivery 生命周期。完整多平台 Release 矩阵、远端 immutable marketplace、Guru tag/npm Release 与真实业务仓升级不由本节专项证明。实际执行只由 [#752 Test](../../requirements-design-test-contributions/752-current-task-worktree-copies/test.md) 单写；知识接受不代表这些验证或 Task Completion 已完成。

## #734 上游 Hook 能力采纳与收敛追溯

本节来源为 [Issue #734](https://github.com/castbox/guru-trellis/issues/734) 及分拆已交付子项（`#778`、`#779`、`#975`、`#976`、`castbox/Trellis#75` PR `#77`）。适用完整前驱为 Git `fe7abe5087ae30fde04fdcef4ecfb0b58ed44f1e:docs/requirements/current/native-compatibility.md`。本节接续 `#630`、`#687`、`#752` 的当前上游来源采用关系；上文历史条款与历史观察保持原义与原截止边界。

| Identity | 完整行为与边界 |
| --- | --- |
| R734-01 / BEH734-SOURCE | 当前 Guru 上游来源锁更新至 `castbox/Trellis` 提交 `d58304c6617ef5e5fbf4fc1509decaf2c5ca3cb9`（parents `51c4adcfa9358bc0994bd42258fae6fb8a67c222` / `54c031b1b5091c2536642adfea8159d3fc41162b`、tree `cb4be58ab9f928d4d7ded60e0807b0fb30619984`、push CI `49316054576`、CLI `0.7.0-castbox.6`、`package_manager: pnpm@10.32.1`）。因 `packages/cli/src/types/ai-tools.ts` 在 `51c4adcf..d58304c6` 未发生变化，现有 22 平台 pinned inventory 元数据（`51c4adcf` / `trellis-ai-tools-2026-12-14`）保持不变。 |
| R734-02 / BEH734-HOOKS | 通过 `guru-upgrade-tools` 与隔离构建的精确 `castbox/Trellis@d58304c6` 包同步 dogfood 与四默认平台投影（`antigravity`、`claude`、`codex`、`cursor`），不修改共享主 checkout 且不手工 patch 上游文件。同步后：`.codex/hooks.json` 注册 `SessionStart` 并移除 `SubagentStart` 角色白名单 matcher；`.codex/hooks/session-start.py` 支持 `cwd` 向上查找 `.trellis` 根目录与非字符串守卫；`.claude/settings.json` 注册 `SessionStart(resume)`；四平台 `inject-subagent-context.py` 同步为 `d58304c6` 模板（`codex`/`claude`/`antigravity` 通用子代理接收简洁 `# Trellis Workspace Context` 且不内联 PRD/验收叙事，Antigravity `PreToolUse` 出口显式返回 `decision: allow`，Cursor 通用子代理保持原静默行为）；保留 Task/session 与 `AGENTS.md` 用户指令，零 overlay drift、零 `.new`/`.bak` sidecar、`.codex/skills/` 无 `guru-*` 残留。 |
| R734-03 / BEH734-TRACEABILITY | 完整记录 `#734` 原始正文条款到已交付子项（`#778`、`#779`、`#975`、`#976`、`castbox/Trellis#75`）、本轮采纳交付及明确退出项的逐项收敛映射（唯一逐项映射表见 [#734 追踪](../../requirements-design-test-contributions/734-adopt-upstream-hooks-traceability/traceability.md)），支撑整任务 Completion 与 Closure 追溯。 |
| R734-04 / BEH734-NONDEFENSIVE | 严守非防御性收敛边界：不引入或恢复原始 `#734` 草稿中已退出的 B1–B4 调用预算、消息台账、20+3 收尾门禁、`handoff-write`、30 KB 整读守卫、派工参数守卫、并发/排他锁、固定重跑上限、轮询阶梯、`scope_too_large` 第五出口或基础设施失败兜底（`castbox/Trellis#76` 已按 `NOT_PLANNED` 关闭）。 |

设计责任由[当前 Design](../../design/current/native-compatibility.md) `D734-01..04`、验证策略由[当前 Test](../../test/current/native-compatibility.md) `T734-01..04` 承接，实际执行与未验证边界由 [#734 Test](../../requirements-design-test-contributions/734-adopt-upstream-hooks-traceability/test.md) 单写。本节不改变公共 Guru Skill Interface、typed exit、Task/Delivery 状态模型，也不替代完整多平台 Release / Throwaway installer 升级矩阵、npm/tag 发布、真实外部业务仓升级或整任务 Completion。

### #734 第 1 代修订：上游 PR #78 采纳、真实事件冒烟、actual prelude 不变量与追溯勘误

本小节来源为 [Issue #734](https://github.com/castbox/guru-trellis/issues/734) 第 1 代重激活交付（Task `734-adopt-upstream-hooks-traceability/g1`、Delivery `4a3f544d-c413-4aed-b33b-2becfa18d4c2`）及 Wave-1 已合并节点（`castbox/Trellis#75` PR `#78` @ `313ff7a0`、`#976` gen-1 PR `#985`/`#987`、`#975` gen-1 PR `#988`/`#989`）。适用完整前驱为 Git `01585d86b3b0a11fecee96f7f13e857b40bebbcd:docs/requirements/current/native-compatibility.md`。上文第 0 代（`d58304c6`）条款与第 0 代隔离贡献保持历史原义不变。

| Identity | 完整行为与边界 |
| --- | --- |
| R734-05 / BEH734-PR78-SOURCE | 当前 Guru 上游来源锁更新至 `castbox/Trellis` 提交 `313ff7a0f3a3f900d30e417d13d6675225c72c14`（parents `d58304c6617ef5e5fbf4fc1509decaf2c5ca3cb9` / `abbde9f27b66de205e215a112ddcad9dac330a7a`、tree `61c350435ec041fe2f516aeb3a1b1a1f1eb3689e`、push CI `49478440307` 5/5 通过、CLI `0.7.0-castbox.6`、`package_manager: pnpm@10.32.1`）。因 `packages/cli/src/types/ai-tools.ts` 在 PR `#78` 未变更，现有 22 平台 pinned inventory（`51c4adcf` / `trellis-ai-tools-2026-12-14`）保持不变。经 `guru-upgrade-tools` 与隔离构建的精确 `313ff7a0` 包同步四默认平台（`antigravity`、`claude`、`codex`、`cursor`）`inject-subagent-context.py` 与 dogfood 投影，不修改共享主 checkout、不手工 patch 上游文件、零 drift、零 `.new`/`.bak` sidecar、`.codex/skills/` 无 `guru-*`。 |
| R734-06 / BEH734-REAL-HOOK-SMOKE | 修正测试策略中与真实平台注册事件不符的描述：Claude Code 为 `.claude/settings.json` `PreToolUse`（独立 matcher `Task`、`Agent`）+ `SessionStart(resume)`，Cursor 为 `.cursor/hooks.json` `preToolUse`（matcher `Task|Subagent`），移除不存在的 Claude `SubagentStart` 与 Cursor `subagentStart`。对同步后的四平台真实脚本直接冒烟验证 PR `#78` 两项 P1 修复与平台边界：外部 `TRELLIS_CONTEXT_ID` 不被通用子代理借用；Antigravity `browser`/`image-generator` 纯透传 `{"decision":"allow"}` 且零 `Prompt` 改写、`self`/`research` 精简注入且不内联 PRD；Cursor 通用 `Subagent` 静默透传、`trellis-research` 正常注入；Codex `SessionStart` 与 `SubagentStart(default)` 正常输出。 |
| R734-07 / BEH734-PRELUDE-INVARIANT | 在 Architecture Baseline 集成单元 `docs/architecture/04-integrations/review-execution.md` 与 canonical `trellis/skills/guru-team/packages/guru-maintain-architecture-baseline/references/contract.md`（同步至 dogfood 与四默认平台发现副本）中固化跨仓通用子代理 Hook `actual prelude` 不变量；沿用既有三份 ADR，不新增 ADR 或机械 prelude 扫描器。 |
| R734-08 / BEH734-G1-TRACEABILITY | 保持第 0 代隔离贡献 `docs/requirements-design-test-contributions/734-adopt-upstream-hooks-traceability/` 0 修改，新建第 1 代隔离贡献并更新 `#734` 最新全量收敛映射（见 [#734 gen-1 追踪](../../requirements-design-test-contributions/734-adopt-upstream-hooks-traceability-gen1/traceability.md)）：`R2` 退出项表述更正为“固定 5 锚点复核触发值（非硬上限）改为语义判断”；`R4` 运行态证据路径更正为 `.trellis/.runtime/guru-team/evidence/<task-id>/`（补充 `#976` gen-1 PR `#985`/`#987`）；`R1/R2` 补充 `#975` gen-1 PR `#988`/`#989`；`B4` 补充 `castbox/Trellis#75` PR `#78`（`313ff7a0`，CI `49478440307`）采纳与直接冒烟证据。继续严守非防御性收敛边界，不引入 B1–B4 防御机制或 `scope_too_large`。 |

第 1 代设计责任由[当前 Design](../../design/current/native-compatibility.md) `D734-05..08`、验证策略由[当前 Test](../../test/current/native-compatibility.md) `T734-05..08` 承接，实际执行与未验证边界由 [#734 gen-1 Test](../../requirements-design-test-contributions/734-adopt-upstream-hooks-traceability-gen1/test.md) 单写。本小节不新增公共 Guru Skill Interface、typed exit 或 Task/Delivery 状态字段，也不替代完整多平台 Release / Throwaway installer 升级矩阵、npm/tag 发布、真实外部业务仓生产升级或多平台生产 IDE 会话验收。
