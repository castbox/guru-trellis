# 独立审查的执行条件与正式结果

Identity：`guru-review-execution-boundary`。状态：`integrated_pending_review`。Owner：原 Architecture 维护方；公共执行方法由原 Architecture／Review／Bind packages 拥有。本文记录提交前整合定义。

## 责任与顺序

独立 review 的实际执行者先在最小工程规则下核 actual prelude、对象定位与职责所需读写能力，再按原 authority-first 顺序作语义判断。Task／Delivery 和实际 design_facts 是待审对象，不是实施者先前 pass；不预载本 Task PRD、验收、实现总结、先前通过或 scope defense。其他 Task 历史 authority 只保其原范围，不替代当前判断，也不一律表示污染。

### 正式审核的执行分工

[正式审核合同](../../../trellis/skills/guru-team/packages/guru-review-branch/references/contract.md#two-waves-and-three-perspectives) 在同一固定 B..H 内区分主审和只读工作者。三者均须独立于候选创作和实现。主审先亲自完成架构与清洁设计审核，之后才读取 Task 叙述并默认派发两名不同的独立工作者。业务工作者核对实现与边界，测试工作者核对实际入口和测试有效性。两者只读并返回证据，计划外只报候选。主审核实原始证据、解决矛盾、补充缺口，独占正式判断与两槽写入。

禁止重复转派主审自身职责，第二波工作者只承担不同的证据职责。跨层、多模块装配、重构与新增业务链路必须派发。其余仅纯措辞或极小单点可按实际影响由主审亲自覆盖并在原结果中说明三个视角。必要派发受限、未完成或缺独立性时，分批或顺序安排。仍不能完成则说明实际限制和覆盖缺口，返回 `blocked`。

### 跨仓通用子代理 Hook `actual prelude` 不变量

上游 `castbox/Trellis` 独占跨平台 Hook 模板所有权，Guru 不 patch 上游 Hook 或 agent 定义；针对四默认平台（`antigravity`、`claude`、`codex`、`cursor`）的通用子代理 Hook 注入，独立审查隔离必须满足以下跨仓边界不变量：

- **允许注入范围**：上游通用子代理 Hook 的 `actual prelude` 仅允许提供简洁的工作区、调用方／活动任务指针、`.trellis/spec/` 目录与 `.trellis/workflow.md` 入口定位。
- **禁止内联与跨会话隔离**：禁止在通用子代理 prelude 中内联任务 PRD、验收标准、实现总结、先前 pass 或 scope defense；上游通用 Hook 必须绑定当前会话自身上下文，禁止经由环境变量 `TRELLIS_CONTEXT_ID` 跨会话借用其他会话的活动 Task。
- **显式目标优先**：Hook 注入的工作区或任务指针仅作定位提示，永不覆盖调用方或用户显式指定的独立审查对象、仓库根目录或活动 Task／Delivery 定位（同时适用于正式 `guru-maintain-architecture-baseline`／`guru-review-branch` 审查与无 Task 的 `guru-review-change` 审查）。
- **平台行为边界**：Antigravity 内置非工作区子代理（`browser`、`image-generator`）保持纯透传（`{"decision":"allow"}` 且不改写 `Prompt`），Antigravity 的 `self`、`research` 与 Codex、Claude Code 通用子代理接收上述精简工作区上下文；Cursor 通用子代理保持静默（`trellis-research` 等专用 Trellis 角色保留原上游行为）。
- **单一可复用合同与重评条件**：可复用公共合同由 `trellis/skills/guru-team/packages/guru-maintain-architecture-baseline/references/contract.md` 独占正文，由 `guru-review-branch` 与 `guru-review-change` 引用消费而不复制正文，不新增机械 prelude 扫描器。若上游 Hook 注入结构、平台触发机制、非工作区透传子代理集合或独立审查首读隔离要求发生变化，原 Author 与 Architecture owner 须重新评估本不变量。

能力查询只报告当前对象读取与所需目录的唯一临时 create/write/rename/delete 事实。它不建立 Task／Delivery 选择，不写正式 session／Task 记录，不产生 semantic pass、发布资格或未来权限承诺。临时对象用后清理，已有文件保持；失败保留实际操作、脱敏位置、异常类别及可取得 errno，无法取得时不猜测。没有读过证明、能力 ledger 或授权持久化。

## 最小写集与单写

原 Bind／Selection 使用 Git common-dir 下的 `trellis/sessions`。正式 Review 使用原 Task 的 `task.json` 和 JSON writer 同目录临时项，以及本 checkout 的 `.trellis/.runtime/guru-team/owner-checkpoints/<task-directory>/<Delivery>/review-gate.json`。必要 call-local carrier 使用后清理。源码、测试、文档与其他 Task 不属于 reviewer 写入职责，固定候选需保持。启动者按实际载体配置必要范围，不以全盘访问替代最小范围判断。

这些写集按原实际职责适用：`candidate_assessment` 有 context 时保留原绑定／选择职责，confirmed no-context 保留原显式对象路径；`branch_review` 保留完整正式写集。`final_plan` 遵从 ADR-EXPLICIT-REVIEW-OBJECT，完整显式对象可只读校验，合法已有选择复用；无绑定／选择时不恢复、不写选择、不探测上述写能力，即使 session 目录不可写也不能据此阻塞。不同选择、损坏绑定和真实冲突仍回原 owner；例外不扩展到 Author／Approval／Activation 或其他 stage。

目录 probe 不等于正式写入成功。实际需要绑定／选择的原入口仍由 Identity／Ensure／Bind／Selection 完成状态校验；原 reviewer 独立判断，原 recorder/checker/invoke 顺序记录 check 与 full_review 及其真实 predecessor。不同合法选择、真实身份／阶段／内容错误由原 owner 处理，不借环境身份或绕过 public API。

保留原 writer 可直接修正本次启动写范围遗漏，并复用既有双槽和恢复边界。迁移只读语义 reviewer 与结果 writer 会增加结果交接及 owner／provenance 变更，本次未采用。能力 probe 增加一次当次临时 I/O，只在实际写职责需要时使用；它不要求长生命周期状态或完整读取缓存。若真实职责需要扩大写集、增加结果 owner 或持久状态，回原 Author／Architecture 重新判断，不能靠扩大权限掩盖变化。

## 失败与恢复

原 Bind 对 projection 读取、既有 session 读取、写入及读回保留真实分层。稳定 `official_session_write_failed` 不专指写权限；最小技术诊断供当次 caller 定位，不能泄露 payload、context 或原异常敏感文本。底层官方 API 已丢失 errno 时明确未知，不编造故障原因。

同 candidate 部分结果写入后，原同 owner checkpoint 承接未完步骤，恢复采用真实已写公共槽，只补缺步。checkpoint 退休后，原 public results 承接 lost stdout。没有完整语义覆盖时必须补真实审查；不得空写 pass、重复 gate 或无因重跑全套工程命令。合规同 reviewer 优先续审，覆盖丢失或影响无法界定时按原合同补足。

generic／CLI 已承担审查职责则直接完成，不递归派发同职责。无反馈时核本次原句柄、事件和阻塞／结果缺失，存活不能证明完成；沿原 blocked/re-entry，不作无变化循环等待或新开。actual prelude 不合规时不能假装遗忘来恢复独立性，应选择可满足原条件的干净受支持设施。

## 知识与证据边界

完整当前 authority 与必要关系由 current-knowledge 发现与读取；根入口不逐 Task 追记历史。历史按影响追溯，不能用摘要缓存、路径剪枝或父 read marker 替代实际全文。未迁移业务仓由其原 owner 按匹配知识采用，Guru 修复不直接改业务私有文档。R929／D929／T929 的完整需求、设计与验收分别由 RDT 原 owner 维护在 `docs/requirements/current/task-delivery-lifecycle.md`、`docs/design/current/task-delivery-lifecycle.md`、`docs/test/current/task-delivery-lifecycle.md`；`#734` gen-1 上游 Hook 采纳、真实平台事件冒烟与追溯收敛由 RDT 原 owner 维护在 `docs/{requirements,design,test}/current/native-compatibility.md` 及 [#734 gen-1 验证记录](../../requirements-design-test-contributions/734-adopt-upstream-hooks-traceability-gen1/test.md)；公共方法及精确接口仍由原 packages 和 [MIGRATION-929](../../../trellis/presets/guru-team/MIGRATION-929.md) 拥有。

`#929` 原维护采用的工程观察及首次失败保持原观察截止，见 [#929 验证记录](../../requirements-design-test-contributions/929-review-execution/test.md)：query 10 项和 postcommit recovery 11 项通过；后者使用 fixture 语义，只证明组件正式写入、前驱和恢复逻辑。Bind runtime 15、contract 3、portable 2、control 19、composition 20 项通过来自实施方结果，不以数量推断真实 Agent 或 sandbox 通过。

真实 Codex sandbox 的 query 样本中，缺 sessions 写范围时 `create_temporary_file` 失败，异常为 PermissionError、errno 为 1；只增加精确 sessions 范围后，四处必要目录 probe 成功。另一个有 context、无绑定的 `final_plan` 样本在 session 不可写时只读完成，没有 write probe 或新建绑定。三组正式 Task／session 字节保持，且没有 probe 残留。这些观察只证明该对象、载体和目的下的当次能力，不替代完整 Review。

`#929` 当时 matching tools 正式返回 `tools_upgraded`，安装版本为 `0.7.0-guru.12`。已读取的原结果覆盖 source／installed、ownership、drift、native、help 及 preservation；选定平台为 Claude／Codex／Cursor，无 sidecar，106 个保持 roots 无变化。首次 target-resolver 的 runtime_dependency_missing／rc2 与最终 sequential resolver rc0 均保留；底因未定位，不推断为并发或权限问题。`formal_fork_source_lock` 仍未验证，local candidate 采用不代表正式源锁或 Release 通过。

能力、正式 Bind、完整独立 Review、恢复与安装／采用各自记录真实观察，任何一项不能替代其他项。截至 `#929` 原整合观察截止，V3 的真实 fresh Agent 完整正式 Review、V5 的真实直接执行／历史处理和中性方法对照仍未验证；平台额外委托注入及内部 worker 无反馈底因仍未知；进行中的 call-local 对照不提前计入结果；完整多平台 Release 矩阵与业务后端修复不在 `#929` 证据范围。

`#734` gen-1 的上游 Hook 采纳与四平台真实事件脚本冒烟观察由 [#734 gen-1 验证记录](../../requirements-design-test-contributions/734-adopt-upstream-hooks-traceability-gen1/test.md) 独立维护；完整多平台 Release / Throwaway installer 升级矩阵、npm/tag 发布、真实外部业务仓生产升级、多平台真实 IDE 生产会话端到端验收以及 `local_candidate` 模式的 `formal_fork_source_lock` 保持为 `#734` gen-1 未验证边界。本单元不将源码、fixture、脚本冒烟绿色或单次成功写为普遍 `root_cause_fixed`，也不声明通用时间或 token 成本降幅。`#994` 仅执行首部注意力重排，不改变上述任何规范条款、重评条件或工程／未验证边界。

## 适用来源与整合边界

本单元初始定义来自 [Issue #929](https://github.com/castbox/guru-trellis/issues/929)、Task `929-review-startup-recovery/g0`、Delivery `166dac49-79f1-4190-82e3-fd51ca1915a0` 的已接受 Planning，以及[原隔离贡献](../contributions/929-review-execution.md)和其[完整 proposed leaf](../contributions/929-review-execution/proposed/docs/architecture/04-integrations/review-execution.md)（固定前驱 before authority 为 Git `63e71ffd72300dee4f5bfdc030c2a5f342b97f32`）。

本单元第 1 代内容修订来自 [Issue #734](https://github.com/castbox/guru-trellis/issues/734)（Task `734-adopt-upstream-hooks-traceability/g1`、Delivery `4a3f544d-c413-4aed-b33b-2becfa18d4c2`）及上游 [castbox/Trellis#75](https://github.com/castbox/Trellis/issues/75)（PR `#77` @ `d58304c6`、PR `#78` @ `313ff7a0f3a3f900d30e417d13d6675225c72c14`），以及[第 1 代隔离贡献](../contributions/734-generic-subagent-prelude-invariant.md)和其[完整 proposed leaf](../contributions/734-generic-subagent-prelude-invariant/proposed/docs/architecture/04-integrations/review-execution.md)（固定 before authority 为 Git `01585d86b3b0a11fecee96f7f13e857b40bebbcd`）。

#994 整合时独立审核尚未完成。该次首部注意力重排来自 [Issue #994](https://github.com/castbox/guru-trellis/issues/994)（Task `994-historical-drift-review-execution-primacy/g0`、Delivery `eb8342be-f2da-4a9d-8873-f9efd1e47abe`）以及[本批隔离贡献](../contributions/994-historical-drift-review-execution-primacy.md)和其[完整 proposed leaf](../contributions/994-historical-drift-review-execution-primacy/proposed/docs/architecture/04-integrations/review-execution.md)。该次固定 before authority 为 Git `36d88b0afa304240de2d0008063cf309ccdde72d` 下的 Architecture Baseline、design constitution 和 change contract。根 authority identity 保持 `guru-trellis-architecture`。

原 Architecture maintenance owner 在 `final_integration` 消费实际实现、工程结果和完整 proposal，写入本单元并读回。该整合不产生独立质量 pass、发布资格或整体完成结论。TaskCommit 应纳入真实 after，随后由独立 committed reviewer 判断固定 B..H 的 before/after。原贡献保留其当时的候选状态和观察截止，不成为第二份 current 定义。该次沿用 ADR-POSTCOMMIT-INDEPENDENT-REVIEW、ADR-KNOWLEDGE-NAVIGATION-ISOLATION 和 ADR-EXPLICIT-REVIEW-OBJECT，不新增 ADR 或共享登记。

本次职责调整见 [#1004 架构贡献](../contributions/1004-review.md)。原架构维护方在提交前整合并读回，状态为 `integrated_pending_review`。
