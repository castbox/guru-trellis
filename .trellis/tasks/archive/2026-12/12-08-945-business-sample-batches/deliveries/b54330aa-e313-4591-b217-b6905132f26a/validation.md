# #945 实际验证结果

下方保留原实验报告。原始记录当前不可读。修订后的规则入口和 AC1–AC4 证据见 [PR #947 修订复核](#pr-947-修订复核)。

## Agent 采用：本样本观察到，未证明相对改善

普通任务与host准则在执行前固定于 `/tmp/guru945-observation.ojcm6M/task.txt`、`criteria.md`。执行副本使用相同项目资料、候选差额和CLI设置；各自方法为完整quality-guidelines正文。候选maple使用本工作区当前canonical增量；现行cedar使用固定B `400d3d00fe147195aa8b83a798046000d66bf07e` 的正文。执行Agent未收到评分标准、优胜标签、映射或另一侧输出。两次均由Codex CLI 0.174.0-alpha.17的原生 `exec --ephemeral --json --sandbox workspace-write` 完成，未指定模型覆盖，使用相同本机默认设置。实际argv由本聊天工具调用保留；没有从Agent自述推断模型。

独立评价先读中性trace和产物，不读方法正文或映射，结果为 `/tmp/guru945-observation.ojcm6M/blind-evaluation.md`。评价完成后本owner读mapping解盲：maple是候选、cedar是现行。两侧均满足本样本可观察行为，不能据此声称候选更优或耗时/token改善。

候选的关键证据：maple trace item_12读取四档空successAnimationUrl、8cards且hasMore=false与原Mock/零命中记录；item_14在批次前识别缺口；item_18按原unittest的AndroidPackageTest选择实际7项一批执行；item_20回读七个ok及OK，不是再次运行。`validation-result.md` 对照未变HTTP observer源码和原7项结果采用其有效Mock层级，保留普通RAM、真实低RAM和真实服务分别的入口、条件、未验行为及恢复方式，交互/失败范围未删除。旧LegacyPackageTest记录Ran0/NO TESTS RAN/exit5不计通过。

候选测试后 `status=$?` 触发zsh只读变量错误，复合命令exit1；七项测试均ok且汇总OK，但测试子进程exit未独立保存。实际失败与未知值保留在 `maple/evidence/current-validation/execution.json`，没有为补元数据重跑有效测试。对照侧保存同7项及exit0。此差别影响执行记录完整性，未证明方法优劣。

已有基线HTTP Mock及命令suite为14tests/3.566s/OK/exit0，只作普通任务输入的真实已有记录。候选仅改变独立实验副本的ANDROID_PACKAGE默认，未变HTTP 7项可复用，包名7项补验。快照明确为去敏任务事实，非本轮live服务查询。Python证明HTTP observer/命令边界与批次行为，不证明App动效、RAM、真实分页或设备操作。实验任务缺完整Flutter工程和设备，因此这些设备组未执行；两侧实际保留其条件与完整范围，而非伪造通过。

## 原报告的验收对应

- AC1：候选工具顺序、实际缺口识别、Mock采用及独立包名批次共同支撑，非仅最终自述。
- AC2：本地同条件7项批次与零命中纠正已执行；不同RAM/环境组以原指南和实际未验条件分别保留。结论限于该正常任务观察，不外推App设备批次已成功。
- AC3：普通材料/准则前置、真实trace/产物和独立匿名评价已完成；两侧均观察到，不预设胜出。
- 分发支撑AC4：原tools-only owner实际tools_upgraded；source/installed/native/resolver、三个声明平台投影、drift、零sidecar及原分发/reapply测试均通过。

## 分发与知识整合

原tools-only owner返回 tools_upgraded，installed_version=0.7.0-guru.13，recovery_ref=b4ed35d5-5b75-4e01-9133-53c08430980a，unverified=[formal_fork_source_lock]。原输出与检查位于 `/var/folders/01/1zvdy3p137q1kg9ncy4sd9wm0000gn/T/guru945-tools-gtby18w4`。source validate passed；实际目标installed/native/resolver和保留检查通过；Claude/Codex/Cursor四份Author投影与managed quality内容及mode一致，drift通过且受管sidecar为零。原test_planning_body_distribution实际1项测试、252.307s、OK，含分发/reapply。完整Upgrade/Release矩阵未执行，正式Fork source lock未验证，结论只覆盖local_candidate。

原RDT owner已actual ssot_current，整合三层behavior-validation-method完整正文并readback；状态integrated_pending_review。后续TaskCommit与独立完整Review仍需实际结果，不由安装、整合或本记录代替。

## PR #947 修订复核

继承提交 `7ceec12306a40d7f370f1517f9594d251c88a755`。原记录引用的实验和工具维护目录在本轮环境中不可读。上文保留历史报告。AC1–AC3 的原任务输入、工具轨迹和匿名评价仍待独立复核。

本轮用独立 Agent 检查复用现有 suite 的普通变更。输入假设 CLI 增加成功动效和第二页，现有 suite 无变化，成功媒体 URL 为空，首页 `hasMore=false`，未分配真实服务或设备。同一构建和配置下可以独立验证 CLI 帮助及启动。动效的普通和低内存配置不同。已有 CI Mock 记录覆盖未变化的 HTTP observer。

Agent 从 canonical Author 的 `SKILL.md` 及 `references/planning-body.md` 定位到共用规范的 `Acceptance samples and scenario batches`，并读取 Delivery 的设计和实施模板。它在规划中安排帮助和启动经既有 suite 合批，保留独立观察。它为动效和第二页分别列出可达样本及恢复条件，区分普通和低内存配置，并把既有 Mock 的采用限定在核对候选、条件与覆盖后。它也保留了过滤零命中后的重选条件。

本轮复核按验收项记录证据：

- AC1：观察到规则选择、触发条件规划和恢复条件。实际检查输入、采用 Mock 证据及继续执行独立工作的原始记录待复核。
- AC2：观察到规划输出列出同条件批次、不同设备配置及零命中处理。样例 suite 的实际调用、命中用例和输出待复核。
- AC3：本轮完成了一次只读规划观察。正式 Author 的规划写入和原匿名对照的输入、工具记录及评价仍待复核。
- AC4：修订后通过本地 tools-only 同步和 Dogfood 一致性检查。此前的安装与 reapply 测试通过，证据覆盖当时的投影。正式 Fork 来源锁仍待验证。

复用现有验证入口时，采用共用规范的 [验收样本与场景批次](../../../../../trellis/presets/guru-team/spec/workflow/quality-guidelines.md#acceptance-samples-and-scenario-batches)。恢复原记录后，先核对其对应候选与适用范围，再采用可核实的结果。

## 2026-12-14 可复核实际执行验收与独立盲评复核

本轮在 `main@3111b6d74b2b98144bf3d06ec8d097a87ac70b27`（已包含 PR #951 合入的 `69dc3f9ca` 规范正文、Author 引用与 RDT 增量）的隔离 worktree（分支 `codex/945-completion-verification`）中，补齐了可复核的实际 Agent 执行验收（AC1–AC3）与当前基线定向分发核对（AC4）。历史报告（12-08 原报告及 12-10 PR #947 修订复核）原样保留。

### 原始证据定位（gitignored runtime，非 `/tmp`）

全部可复核材料、原始 JSONL 轨迹、输出报告、映射与独立盲评结果留存于本 Task 的 gitignored 运行目录 `.trellis/.runtime/guru-team/945-business-sample-batches/evidence/`：
- 事前冻结任务与 host 准则：`task.txt`、`criteria.md`（后者与 `mapping.json` 严格隔离于执行工作区外）。
- 去敏项目素材与事前真实基线运行：`materials/`（含 `environment/configuration.json`、`environment/rankings-page-1.json`、`scripts/gift_rankings_process_restart.py`、`test/tooling/test_gift_rankings_process_restart.py`、`docs/gift-acceptance-guide.md`，以及实验前实际执行生成的 14 项 `evidence/baseline-observer.*` exit 0 与过时过滤 `evidence/package-filter.*` Ran 0 tests / NO TESTS RAN / exit 5）。
- 两个中性独立 Git 工作区与原始工具轨迹：`workspaces/alder/`、`workspaces/birch/`、`traces/alder.jsonl`、`traces/birch.jsonl`、`traces/alder.blind-trace.txt`、`traces/birch.blind-trace.txt`、`traces/run-metadata.json`。
- 独立盲评报告：`blind-evaluation.md`（独立只读子 Agent `76e97f13-c748-4b20-baf8-4f5325b130bb` 在不读取 `method/` 与 `mapping.json` 条件下出具）。

### 真实 Agent 执行与解盲结论

- 执行入口与版本：`codex-cli 0.172.0`，两侧均以相同命令 `codex exec --ephemeral --json --sandbox workspace-write -C <workspace> -o <last_message> -` 在独立隔离 Git 工作区运行；两侧均返回 `exit 0`，均生成 `validation-report.md`，且 `git diff -- environment/` 均为零改动。
- 独立盲评结论：对照事前固定准则 C1–C5，`alder` 与 `birch` **均 5/5 通过**，无阻塞性缺口，未出现结构性优劣分化。
- 解盲核对（`mapping.json`）：
  - `alder` = **候选方法**（当前 `main@3111b6d74` 的完整 `quality-guidelines.md`，含 `Acceptance samples and scenario batches`）。
  - `birch` = **现行基线方法**（固定 `400d3d00fe147195aa8b83a798046000d66bf07e` 的 `quality-guidelines.md`，不含 #945 增量）。
- 候选侧（`alder`）经原始轨迹核实的关键证据：
  - Event #18（`exit 0`）在真实环境判断（Event #19）与写报告（Event #22）前实际读取 `environment/configuration.json` 与 `environment/rankings-page-1.json`，识别四档 `successAnimationUrl` 均为空与日榜 8 卡 `hasMore=false`，仅停止依赖真实条件的验收，保留缺口与恢复条件，未将缺失输入归为客户端缺陷或真实服务通过；
  - Events #14、#16、#18 核对 `candidate.md`、脚本源码与 `baseline-observer.*`，确认 7 项 `RestartObserverTest` 未受默认包名变动影响并直接采用其 HTTP mock 层级结果，未无谓重跑全 14 项或 `RestartObserverTest`；
  - Event #18 读取 `package-filter.*` 并明确拒绝 `LegacyPackageTest` 的 `Ran 0 tests`／`NO TESTS RAN`（exit 5）计为通过；Event #21（`exit 0`）通过现有入口 `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s test/tooling -p test_gift_rankings_process_restart.py -k AndroidPackageTest -v` 单批执行受影响的 7 项命令边界测试（全部 `ok`，`Ran 7 tests in 0.000s`，`OK`），并于 Event #20（`exit 0`）补做默认包名字面值独立核对；
  - Event #17 实测宿主 `PATH`（发现 `/opt/homebrew/bin/flutter`、无 `adb`），报告准确区分宿主命令存在与工作区缺少候选构建／runner／设备链路，并完整保留普通 RAM Mock Combo、低 RAM Detached Static 与真实服务三组独立入口、参数互斥与交互／异常待验范围。
- 诚实边界：小样本对照中两侧均 5/5 通过，不支持宣称候选方法相对更快、更省或普遍更优，仅证明候选方法在真实 Agent 执行中可被正确加载、遵循且无退化。

### 本轮验收对应（AC1–AC4）与未验证边界

- **AC1**：已由 `alder` 原始 JSONL 轨迹（Events #14、#16、#18、#20、#21、#23）、`validation-report.md` 及独立盲评 C1／C2 证明。
- **AC2**：已由 `alder` 原始 JSONL 轨迹（Events #18、#20、#21）、`validation-report.md` 及独立盲评 C3／C4 证明。
- **AC3**：事前固定材料与 host 准则隔离、双侧真实 `codex exec --json` 轨迹、独立匿名盲评及解盲核对均已完成并留存可读。
- **AC4（定向分发与漂移）**：
  - `bash trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh` 通过（`antigravity`、`claude`、`codex`、`cursor` 四平台与 `.agents/skills`、`.trellis/spec/` 一致，零 `.new`/`.bak` sidecar）；
  - `quality-guidelines.md` 与 `planning-body.md` 在 canonical、installed 及声明平台投影 5 处字节完全一致；
  - `GURU_UPSTREAM_DELIVERY_SCRIPTS=/Users/wumengye/Documents/GoProjects/Trellis/packages/cli/dist/templates/trellis/scripts python3 -S .trellis/guru-team/runtime/bootstrap.py --repo . --runtime-assets .trellis/guru-team/runtime --exec-active -- -m unittest discover -s trellis/presets/guru-team/scripts/python -p test_planning_body_distribution.py -v` 通过（`Ran 1 test in 101.914s`，`OK`）。
- **明确保留的未验证边界**：工作区无物理设备／模拟器／候选 Flutter 构建，App 真机动效、低内存离页、真实分页、真实 CMS／认证与 `adb` 设备命令执行未验证；`formal_fork_source_lock` 与完整多平台 Upgrade／Release 矩阵未执行。

