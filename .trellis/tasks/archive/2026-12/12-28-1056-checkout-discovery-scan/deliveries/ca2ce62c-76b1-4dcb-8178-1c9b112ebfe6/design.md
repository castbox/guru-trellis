# 修复多工作树仓库中 guru-create-task 在筛选分支前逐个扫描完整工作区的问题（Delivery D1）设计

## 1. 设计目标、需求承接与内容基线

### 1.1 需求承接与设计目标

本设计承接整体 Task `accepted_scope`（`.trellis/tasks/12-28-1056-checkout-discovery-scan/prd.md`，`sha256:71d48537d6990df101be98300cb75279b87fea8ae02bcc8ab49b3ab097b3f916`）与 Delivery D1 `prd.md` 的全部需求 `D1-R1`–`D1-R4`、场景 `S01`–`S03` 及可观察验收 `AC1`–`AC3`，作为全量单切片（`Delivery Policy: full`）一次性消除多工作树仓库中 `guru-create-task`（及共享 C3/C6 checkout 发现与单点复核路径）在分支筛选前的全盘 `git status`、重复 `git worktree list` 与每工作树 5 次元数据子进程开销。

### 1.2 固定内容范围与基线绑定

按 `.trellis/guru-team/skills/packages/guru-author-task-plan/references/authoring.md#fixed-delivery-range` 区分三类基准：

- **开发内容基线 `B`**：`ef708d455f4fe0d33b2c97a2d7a17aa9d68863f6`（来源：`guru-sync-base:synced` 选定的 `main` 分支决策提交）。
- **Planning 观察点 `H0`**：`ef708d455f4fe0d33b2c97a2d7a17aa9d68863f6`（当前尚未产生实现提交；正式候选提交 `H` 由 Phase 3.4 `guru-create-task-commit` 生成并经 `construct-delivery-candidate.sh` 绑定固定 `B..H`）。
- **Delivery 内容范围与 PR 目标**：内容范围为 `B..H` 覆盖的 canonical 运行时模块、回归测试与 `.trellis/guru-team/` 受管同步投影；PR 目标仓库与分支为 `castbox/guru-trellis` 的 `main`。

### 1.3 架构权威与候选评估结论

- **架构基线**：`docs/architecture/README.md`（`guru-trellis-architecture`，`status=active`）及 `docs/architecture/03-domains/ownership.md`（置顶不变量、`ARCH-DOM-022`、`ARCH-DOM-023`、`ARCH-DOM-026`）。
- **设计宪法**：`docs/architecture/00-foundation/design-constitution.md`（`guru-trellis-design-constitution-v1`，`status=current`）。
- **变更合同**：`docs/architecture/06-governance/change-contract.md`（`guru-trellis-architecture-change-contract-v1`，`guru-trellis-architecture-change-concerns-v1`）。
- **独立 `candidate_assessment` 结论**：独立子 Agent 已完成 `delivery_task_impact_sync(stage=planning, planning_purpose=candidate_assessment)` 审查并返回 `exit_id="baseline_current"`、`impact_kind="no_architecture_impact"`（`freshness_identity="sha256:c01a8060bfae7815023920191e25fadfc5eb0910305843db600146642a91c9f4"`），确认改动完全收敛于既有 C3/C6 确定性运行时内部调用栈，无领域权属、公共接口或权威定义变更。

## 2. 当前系统、边界与目标差额

- **前序切片状态**：本切片为当前 Task 的首个 Delivery（D1），无前序 Delivery。历史任务 `#1036` 已收敛 `composition.py:prepare_creation_inputs` 的任务身份与分支历史查重，不在本切片改动范围内。
- **当前状态与目标差额**（路径相对 `trellis/skills/guru-team/`）：

| 模块路径 | 当前基线行为（`main@ef708d455`） | 本切片目标状态 |
| --- | --- | --- |
| `runtime/task_lifecycle/git_facts.py` | `discover_worktree_facts` 未将 `registrations` 传给 `inspect_registered_worktree`（重复 `N` 次 `worktree list`）且固定读取脏状态；`inspect_repository` 启动 3 次 `rev-parse`；`inspect_registered_worktree` 启动 5 次元数据子进程 | `discover_worktree_facts(repository, *, include_dirty: bool = True)` 透传同轮 `registrations` 与 `include_dirty`；`inspect_repository` 合并为 1 次 3 行 `rev-parse`；`inspect_registered_worktree` 合并为 1 次 6 行 `rev-parse`（含 `Path(top).resolve() == registration.path.resolve()`）；新增按需脏状态原语 `populate_worktree_dirty_paths` |
| `runtime/task_lifecycle/checkout_resolution.py` | `discover_validate_classify` 全量读取 `dirty_paths` 后在 `_candidate` 中丢弃非目标分支结果；`_fresh_explicit_candidate` 未复用 `registrations`，`foreign` 分支扫描异仓全部工作树 | `discover_validate_classify` 第一阶段 `include_dirty=False` 采集全部注册项基础元数据，第二阶段仅对通过第 1–5 步且 `existing_implementation_state is None` 的同分支候选调用 `populate_worktree_dirty_paths`；`_fresh_explicit_candidate` 本仓复用单次 `registrations`、异仓单点 `include_dirty=False` 探测 |
| `runtime/task_lifecycle/checkout_acquisition.py` | 创建前后走全量脏扫发现；`_rollback_created` 先 `find_registration` 再无 `registrations` 调用 `inspect_registered_worktree`（重复 `worktree list`） | 创建前后与采纳/恢复自动走两阶段 `discover_validate_classify`；`_rollback_created` 单次读取 `registrations` 并显式保持 `include_dirty=True` |
| `runtime/task_lifecycle/composition.py` | `_created_checkout` 先 `find_registration` 再无 `registrations` 且默认 `include_dirty=True` 调用 `inspect_registered_worktree` | `_created_checkout` 单次读取 `registrations` 并以 `registrations=registrations, include_dirty=False` 复核身份 |
| `packages/guru-create-task/runtime/invoke.py` | `_recover_acquired` 先 `find_registration` 再无 `registrations` 且默认 `include_dirty=True` 调用 `inspect_registered_worktree` | `_recover_acquired` 单次读取 `registrations` 并以 `registrations=registrations, include_dirty=False` 复核身份 |

- **严格不改边界**：不改 `.trellis/scripts/**`、`prepare_creation_inputs`、任何公共 Skill `interface.json` / Schema / typed exits、`SKILL.md`、`.trellis/workflow.md`、`docs/architecture/**` 与 `docs/{requirements,design,test}/**`。

## 3. 来源设计处置（唯一）

下表对 `castbox/guru-trellis#1056` 中的全部规范性设计约束（`S3`、`S6`）与建议项（`S4`）逐条给出唯一处置：

| 承诺 ID | 来源 Locator / 条款 | 原承诺内容 | 处置 | 具体设计落点 | 理由与影响 | 上游处置 |
| --- | --- | --- | --- | --- | --- | --- |
| `DC-01` | `https://github.com/castbox/guru-trellis/issues/1056` `## 实施方案 - 1. 工具层` | `discover_worktree_facts(repository, *, include_dirty: bool = True)` 单次读取 `registrations` 并显式传入 `inspect_registered_worktree(..., registrations=registrations, include_dirty=include_dirty)`，默认保持 `include_dirty=True` | `retain` | 第 4.1、5.1、6.1 节（`git_facts.py:discover_worktree_facts`） | 消除单轮 `N` 次重复 `worktree list`，并零改动兼容 `branch_resolution`、`guru-bind-task-session`、`guru-reactivate-task`、`guru-rebind-task-branch` | 无需上游修订 |
| `DC-02` | `https://github.com/castbox/guru-trellis/issues/1056` `## 实施方案 - 1. 工具层` | `inspect_repository(context_path)` 合并为单次 `git rev-parse --show-toplevel --absolute-git-dir --git-common-dir`，不查询 `HEAD`，按 `splitlines()` 切分（禁止整段 `stdout.strip()`）并校验精确 3 行 `(top, git_dir, common)` | `retain` | 第 4.1、5.1、6.1 节（`git_facts.py:inspect_repository`） | 3 次子进程合并为 1 次，保留 unborn 仓库与首尾空格目录名兼容性 | 无需上游修订 |
| `DC-03` | `https://github.com/castbox/guru-trellis/issues/1056` `## 实施方案 - 1. 工具层` | `inspect_registered_worktree` 合并为单次 `git rev-parse --show-toplevel --absolute-git-dir --git-common-dir HEAD^{commit} --symbolic-full-name HEAD --`，`HEAD^{commit}` 在前、尾部 `--`，按 `splitlines()` 校验精确 6 行 `(top, git_dir, common, head, symbolic, "--")` 且 `Path(top).resolve() == registration.path`，`symbolic == "HEAD"` 映射 `branch_ref=None`，`git_fact_unavailable` 闭合映射且不吞非 `git_fact_unavailable` 错误 | `retain` | 第 4.1、5.1、6.1 节（`git_facts.py:inspect_registered_worktree`） | 5 次元数据子进程合并为 1 次，同时防止工作区同名 `HEAD` 文件歧义与嵌套子目录丢失 `.git` 穿透父仓库 | 无需上游修订 |
| `DC-04` | `https://github.com/castbox/guru-trellis/issues/1056` `## 实施方案 - 1. 工具层`（`advisory`） | 提供对单个已定位 `WorktreeFacts` 按需补充读取 `_dirty_paths` 的纯事实原语，遇到 `_dirty_paths` 抛出 `git_fact_unavailable` 时采用与 `inspect_registered_worktree` 相同的闭合失效映射且不吞其它合同错误 | `retain` | 第 4.1、5.1、6.1 节：函数签名定名为 `populate_worktree_dirty_paths(facts: WorktreeFacts) -> WorktreeFacts` | 以无业务筛选逻辑的纯事实函数承接 `advisory` 签名，保持工具层与领域层单向解耦 | 无需上游修订 |
| `DC-05` | `https://github.com/castbox/guru-trellis/issues/1056` `## 实施方案 - 2. 领域层` | `discover_validate_classify(request)` 第一阶段对全部注册项执行 `include_dirty=False` 元数据检查（保留完整 `CheckoutResolution.candidates` 与第 1–5 步分类优先级），第二阶段仅对通过第 1–5 步且 `existing_implementation_state is None` 的同分支候选按需补充脏状态后完成第 6 步闭合判定；保持 `validate_candidate(request, facts)` 签名与纯判定语义不变 | `retain` | 第 4.2、5.2、6.2 节（`checkout_resolution.py:_evaluate_candidate`、`validate_candidate`、`discover_validate_classify`） | 非目标分支与游离工作树降至 `0` 次 `git status`，同时完整保留非目标分支 `wrong_repository` 阻断、同分支 `dirty_checkout` 与 `git_fact_unavailable` -> `authority_conflict` 语义 | 无需上游修订 |
| `DC-06` | `https://github.com/castbox/guru-trellis/issues/1056` `## 实施方案 - 2. 领域层` | `_fresh_explicit_candidate(request, target_path)` 本仓路径读取 1 次 `registrations` 复用；`foreign` 异仓探测仅在 `list_worktree_registrations(foreign)` 中定位 `target_path.resolve()` 单条并以 `include_dirty=False` 返回 `wrong_repository` | `retain` | 第 4.2、5.2、6.2 节（`checkout_resolution.py:_fresh_explicit_candidate`） | 消除显式路径复核重复 `worktree list` 及异仓全工作树无差别扫描 | 无需上游修订 |
| `DC-07` | `https://github.com/castbox/guru-trellis/issues/1056` `## 实施方案 - 3. 事务与编排层` | `provision_linked_worktree` 创建前、创建后 `_exact_post_state`、`adopt_invocation_checkout`、`recover_checkout_acquisition` 走两阶段 `discover_validate_classify`；`_rollback_created` 单次读取 `registrations` 传入 `inspect_registered_worktree(..., registrations=registrations, include_dirty=True)` | `retain` | 第 4.3、5.3、6.3 节（`checkout_acquisition.py`） | 收敛创建前后两轮发现子进程数，并在回滚路径保留 `include_dirty=True` 确保绝不误删变脏的新建工作树 | 无需上游修订 |
| `DC-08` | `https://github.com/castbox/guru-trellis/issues/1056` `## 实施方案 - 3. 事务与编排层` | `composition.py:_created_checkout` 与 `guru-create-task/runtime/invoke.py:_recover_acquired` 单次读取 `registrations` 定位目标并传入 `inspect_registered_worktree(..., registrations=registrations, include_dirty=False)` | `retain` | 第 4.3、5.3、6.3 节（`composition.py`、`packages/guru-create-task/runtime/invoke.py`） | 消除创建后控制态建立与只读恢复路径的重复 `worktree list` 和无消费者 `git status` | 无需上游修订 |
| `DC-09` | `https://github.com/castbox/guru-trellis/issues/1056` `## 范围边界与长上下文注意力保护`、`## 架构与反防御约束`；`S6` | 单次调用栈内事实生命周期、零防御性机制、Fail-closed `LifecycleContractError` 直传、保留两项静态护栏（无 `clean_required`、无退役映射字面片段）、`SKILL.md` 与架构基线/RDT 零膨胀 | `retain` | 第 4–9 节全局与静态验证 `V3` | 符合 `ARCH-DOM-022/023/026`、`minimum-necessary-complexity` 与 `clean-design-and-anti-defensive-policy.md` | 无需上游修订 |

## 4. 模块、职责与设计取舍

### 4.1 工具层：`runtime/task_lifecycle/git_facts.py`（纯技术事实采集，零业务筛选）

- **单一职责边界**：只负责调用 Git CLI 采集仓库根/目录事实、工作树注册表、单工作树基础元数据与工作区脏文件列表，绝不感知 `CheckoutRequest`、目标分支或候选分类规则。
- **核心设计**：
  - `inspect_repository(context_path)`：单次执行 `_git(["rev-parse", "--show-toplevel", "--absolute-git-dir", "--git-common-dir"], cwd=context)`，对 `stdout.splitlines()` 校验 `len(rows) == 3 and all(rows)`，不调用整段 `.strip()` 以保留含首尾空格的合法目录名，不查询 `HEAD` 以兼容 unborn 仓库。
  - `inspect_registered_worktree(repository, registration, *, registrations=None, include_dirty=True)`：单次执行 `_git(["rev-parse", "--show-toplevel", "--absolute-git-dir", "--git-common-dir", "HEAD^{commit}", "--symbolic-full-name", "HEAD", "--"], cwd=registration.path)`，校验 `len(rows) == 6 and rows[5] == "--" and all(rows[:5])` 且 `Path(top).resolve() == registration.path.resolve()`；`symbolic == "HEAD"` 映射为 `branch_ref=None`；仅当 `registrations is None` 时调用 `list_worktree_registrations(repository)`；仅当 `include_dirty=True` 时调用 `_dirty_paths(registration.path)`。
  - `populate_worktree_dirty_paths(facts: WorktreeFacts) -> WorktreeFacts`：当 `facts.inspection_error is not None` 时原样返回；否则调用 `_dirty_paths(facts.path)` 并通过 `dataclasses.replace(facts, dirty_paths=...)` 返回新不可变实例；捕获 `exc.code == "git_fact_unavailable"` 时返回与 `inspect_registered_worktree` 一致的闭合失效 `WorktreeFacts(..., common_dir=None, git_dir=None, head=None, branch_ref=None, topology="registered", dirty_paths=(), inspection_error=exc.code)`，其余 `LifecycleContractError` 原样抛出。
  - `discover_worktree_facts(repository, *, include_dirty: bool = True)`：单次获取 `registrations = list_worktree_registrations(repository)`，逐项调用 `inspect_registered_worktree(repository, row, registrations=registrations, include_dirty=include_dirty)`。

### 4.2 领域层：`runtime/task_lifecycle/checkout_resolution.py`（C3 闭合候选分类，`ARCH-DOM-022`）

- **单一职责边界**：独占 `CheckoutRequest` 到 `CheckoutCandidate` / `CheckoutResolution` 的 6 步闭合优先级判定，不执行任何工作树创建/删除或持久化写入。
- **核心设计**：
  - 提取单一内部判定函数 `_evaluate_candidate(request: CheckoutRequest, facts: WorktreeFacts, *, populate_dirty_on_demand: bool = False) -> CheckoutCandidate`：按固定第 1–5 步依次检查 `facts.inspection_error`、`facts.common_dir != request.repository.common_dir`、`facts.branch_ref is None`、`facts.branch_ref != request.branch_ref`、`_artifact_facts(facts, request)` 与 `request.expected_head`；仅当全部通过且 `request.existing_implementation_state is None` 时，若 `populate_dirty_on_demand=True` 则调用 `facts = populate_worktree_dirty_paths(facts)`（若产生 `inspection_error` 则复用第 1 步映射为 `authority_conflict`），再检查 `not facts.clean` 返回 `dirty_checkout` 或 `valid`。该单函数结构避免重复读取 `task.json` 或复制第 1–5 步条件。
  - `validate_candidate(request, facts)` 与 `_candidate(request, facts)` 保持 `populate_dirty_on_demand=False`，对传入 `facts` 做纯内存判定，100% 兼容外部调用方。
  - `discover_validate_classify(request)` 调用 `discover_worktree_facts(request.repository, include_dirty=False)` 后对全部条目执行 `_evaluate_candidate(request, row, populate_dirty_on_demand=True)` 并交 `classify_candidates`。
  - `_fresh_explicit_candidate(request, target_path)` 在本仓分支单次调用 `list_worktree_registrations(request.repository)` 匹配 `target_path.resolve()`，以 `include_dirty=False` 读取基础元数据后交 `_evaluate_candidate(..., populate_dirty_on_demand=True)`；在 `foreign` 异仓分支单次调用 `list_worktree_registrations(foreign)` 定位 `target_path.resolve()` 并以 `include_dirty=False` 调用 `inspect_registered_worktree` 返回 `wrong_repository`。

### 4.3 事务与编排层：`checkout_acquisition.py`、`composition.py` 与 `packages/guru-create-task/runtime/invoke.py`

- `checkout_acquisition.py`：`adopt_invocation_checkout`、`provision_linked_worktree`（创建前与创建后 `_exact_post_state`）、`recover_checkout_acquisition` 直接复用两阶段 `discover_validate_classify`；`_rollback_created` 单次调用 `list_worktree_registrations(request.repository)` 定位 `target_path.resolve()` 并显式传 `registrations=registrations, include_dirty=True`。
- `composition.py:_created_checkout` 与 `packages/guru-create-task/runtime/invoke.py:_recover_acquired`：单次调用 `list_worktree_registrations(repository)` 定位目标并以 `registrations=registrations, include_dirty=False` 调用 `inspect_registered_worktree`。

### 4.4 替代方案比较与取舍

1. **已排除方案 A：第一阶段仅凭 `git worktree list` 的 `registered_branch_ref` 过滤，直接跳过非目标分支工作树的 `rev-parse`**。排除理由：仅读 `worktree list` 无法检测非目标分支注册项的 `common_dir` 异仓漂移（`wrong_repository`，属于必须阻断的 `authority_conflict`）与嵌套子目录丢失 `.git` 穿透父仓库问题，且会破坏 `CheckoutResolution.candidates` 包含全部注册工作树条目的闭合语义。单次 `rev-parse` 已将 338 工作树两轮元数据查询降至毫秒/亚秒量级，无需牺牲闭合安全性。
2. **已排除方案 B：在 `.git/trellis/` 或内存全局单例中缓存工作树状态**。排除理由：违反 `ARCH-DOM-022`（机器路径与瞬态工作树事实不持久化）及 `clean-design-and-anti-defensive-policy.md`（不制造缓存真值与防变重读复杂度）；单次调用栈参数透传已彻底消除重复列举。

## 5. 接口与数据

### 5.1 内部 Python 函数契约差额

| 模块 | 函数签名 | 输入 / 默认值契约 | 输出与失败语义 |
| --- | --- | --- | --- |
| `git_facts.py` | `inspect_repository(context_path: Path \| str) -> RepositoryFacts` | 任意工作树根或子目录路径 | 单次 3 行 `rev-parse` 返回 `RepositoryFacts`；非工作树、裸仓或行数异常抛 `LifecycleContractError("git_fact_unavailable", ...)` |
| `git_facts.py` | `inspect_registered_worktree(repository: RepositoryFacts, registration: WorktreeRegistration, *, registrations: tuple[WorktreeRegistration, ...] \| None = None, include_dirty: bool = True) -> WorktreeFacts` | 保持既有签名与默认参数 `registrations=None, include_dirty=True` | 单次 6 行 `rev-parse` + `Path(top).resolve() == registration.path.resolve()`；`git_fact_unavailable` 返回 `WorktreeFacts(..., inspection_error="git_fact_unavailable")`，其余合同错误原样抛出 |
| `git_facts.py` | `populate_worktree_dirty_paths(facts: WorktreeFacts) -> WorktreeFacts`（新增并导出至 `__all__`） | 已完成基础元数据采集的 `WorktreeFacts` | 若无 `inspection_error` 则调用 `_dirty_paths(facts.path)` 填充 `dirty_paths`；`git_fact_unavailable` 返回闭合失效 `WorktreeFacts`，其余合同错误原样抛出 |
| `git_facts.py` | `discover_worktree_facts(repository: RepositoryFacts, *, include_dirty: bool = True) -> tuple[WorktreeFacts, ...]` | 新增关键字参数 `include_dirty: bool = True`（默认保持 `True`） | 单次 `list_worktree_registrations` 透传给全部 `inspect_registered_worktree` |
| `checkout_resolution.py` | `validate_candidate(request: CheckoutRequest, facts: WorktreeFacts) -> CheckoutCandidate` | 签名与参数完全不变 | 纯内存校验传入 `facts`（不触发额外子进程） |
| `checkout_resolution.py` | `discover_validate_classify(request: CheckoutRequest) -> CheckoutResolution` | 签名完全不变 | 两阶段采集与闭合分类，输出 `CheckoutResolution` 结构完全不变 |

### 5.2 公共 Skill 接口与持久化数据

- 所有公共 Skill `interface.json`、输入/输出 JSON Schema、typed exits、`task.json`、C4 `BranchBindingStore`、C5 `ResourceLedgerStore` 及 `PROVENANCE_MARKER_NAME` 持久化结构**零变化**。
- `CheckoutRequest` 与 `CheckoutAcquisitionPlan` 不新增任何字段（保持无 `clean_required`）。

## 6. 执行顺序、正常分支与结构化错误返回

以 `guru-create-task` 的 `provision_linked_worktree(new_branch)` 主路径为例，单一直接线性执行顺序与分支返回如下（无新增状态机或中间协调层）：

1. **创建前候选发现（`checkout_acquisition.py:provision_linked_worktree` -> `discover_validate_classify`）**：
   - 执行 1 次 `git --git-dir=<common_dir> worktree list --porcelain -z` 解析 `N` 条 `WorktreeRegistration`（损坏记录直抛 `invalid_worktree_porcelain`）。
   - 对每条注册项执行 1 次 `git rev-parse --show-toplevel --absolute-git-dir --git-common-dir HEAD^{commit} --symbolic-full-name HEAD --`（`include_dirty=False`，`0` 次 `git status`）：
     - 目录不存在、unborn `HEAD`、同名 `HEAD` 文件无碍解析而损坏 `.git` 或嵌套目录穿透（`Path(top).resolve() != registration.path.resolve()`）时生成 `inspection_error="git_fact_unavailable"`：若 `registered_branch_ref == request.branch_ref` 归为 `authority_conflict` 并立即阻断，否则归为 `invalid_candidate`。
     - `common_dir != request.repository.common_dir` 归为 `authority_conflict`（`wrong_repository`）并立即阻断。
     - `branch_ref is None` 归为 `invalid_candidate`（`detached_checkout`）；`branch_ref != request.branch_ref` 归为 `invalid_candidate`（`branch_mismatch`）。
   - 若为 `existing_checkout` 或目标分支已检出，同分支候选继续检查 `_artifact_facts` 与 `expected_head`；通过且 `existing_implementation_state is None` 时进入第二阶段执行 1 次 `populate_worktree_dirty_paths`：
     - `git status` 失败（`git_fact_unavailable`）-> 归为 `authority_conflict`（`git_fact_unavailable`）阻断；
     - `dirty_paths` 非空 -> 归为 `invalid_candidate`（`dirty_checkout`，携带 `(path_ref, *facts.dirty_paths)`）阻断；
     - 干净 -> 归为 `valid`。
2. **创建链接工作树与创建后复核（`_exact_post_state`）**：
   - 执行 `git worktree add -b <short_branch> <target> <expected_head>`。
   - 调用 `_exact_post_state(request, target)` -> `discover_validate_classify(request)`：`1` 次 `worktree list` + `(N + 1)` 次 `rev-parse` + **仅对新建目标工作树 `1` 次 `git status`**，核验唯一有效候选路径等于 `target`。
3. **下游任务创建与身份复核 / 异常有界回滚**：
   - 正常路径：`post_acquire` 创建 `task.json` 后调用 `establish_created_control_state` -> `_created_checkout`，执行 `1` 次 `worktree list` + `1` 次目标 `rev-parse`（`include_dirty=False`，`0` 次 `status`）确认注册身份一致并写入 C4/C5 控制态。
   - 异常回滚路径：任一步骤抛出异常进入 `_rollback_created`，对本事务新建工作树执行 `1` 次 `worktree list` + `1` 次 `inspect_registered_worktree(..., registrations=registrations, include_dirty=True)`，仅当 `common_dir`、`branch_ref`、`head` 精确匹配且 `facts.clean` 为真时执行 `git worktree remove`。
4. **反防御四层边界核验**：全链路无功能开关、无配置键值断言、无并发锁/租约/CAS/TOCTOU 重读循环、无自造幂等键/回执表、无非账务账本/内部版本号、无调用配额/扫描上限截断、无多级 fallback、无自造加解密/签名/摘要链。

## 7. 真实兼容、事务衔接与切片集成（按需）

- **既有内部/跨包调用方兼容**：`branch_resolution.py:discover_branch_candidates`、`packages/guru-reactivate-task/runtime/shared_finish.py`、`packages/guru-bind-task-session`、`packages/guru-rebind-task-branch` 均通过默认参数调用 `discover_worktree_facts(repository)`、`inspect_registered_worktree(repository, registration)` 或 `validate_candidate(request, facts)`。保持 `include_dirty: bool = True` 默认值与 `validate_candidate` 纯判定语义后，上述调用方无需修改即可保持完整脏文件行为并获得注册表复用与单次 `rev-parse` 加速。
- **既有创建事务与输出丢失恢复衔接**：`PROVENANCE_MARKER_NAME` 写入/校验/移除时机与 `_recover_acquired`（`recover_created_task_result`）身份核验保持不变；`_recover_acquired` 仅校验 `inspection_error`、`branch_ref`、`head` 与 `topology`，传 `include_dirty=False` 与原返回契约完全一致。
- **切片集成**：本切片为 `full` 单次闭环交付，无跨切片过渡状态、双读双写或待删除临时兼容层。

## 8. 验证设计

遵循 `.trellis/spec/workflow/quality-guidelines.md#test-and-validation-value`（从消费者可观察行为与契约边界派生独立断言，不对秒级耗时或可变配置设硬阈值门禁）：

| 验证 ID | 对应要求 / 场景 / AC | 测试层与入口 | 输入与夹具设计 | 预期可观察结果与证据限制 |
| --- | --- | --- | --- | --- |
| `V1` | `D1-R1`–`D1-R3` / `S01`、`S02` / `AC1` | 单元与包契约测试（`test_checkout_substrate.py`、`packages/guru-create-task/tests/test_contract.py`） | 真实临时多工作树 Git 夹具（含主工作树、多个无关脏工作树、游离工作树），包装 `git_facts._git` 记录真实子进程命令分布，执行 `discover_worktree_facts(..., include_dirty=False)`、`discover_validate_classify`、`_fresh_explicit_candidate(foreign)`、`_rollback_created` 及 `guru-create-task` 的 `provision_linked_worktree`（`new_branch`、`existing_branch`、`existing_checkout`）与 `adopt_invocation_checkout`、`recover_created_task_result` | 确定性断言：`discover_worktree_facts(repo, include_dirty=False)` 精确 `1` 次 `worktree list` + `N` 次 `rev-parse` + `0` 次 `status`/`symbolic-ref`；无关脏工作树与游离工作树 `0` 次 `status`；`new_branch` 创建前 `0` 次 `status`、创建后仅目标工作树 `1` 次 `status`；`_created_checkout`、`_recover_acquired`、`foreign` 单点探测 `0` 次 `status` |
| `V2` | `D1-R1`–`D1-R4` / `S01`–`S03` / `AC2` | 边界协议与回归测试（`test_checkout_substrate.py`、`test_composition.py`、`packages/guru-create-task/tests/`、`packages/guru-bind-task-session/tests/`） | 构造工作区同名 `HEAD` 文件、含首尾空格的工作树目录名、尚无提交的 unborn 仓库、嵌套子目录删除 `.git` 文件（目标分支 vs 非目标分支）、目标分支 `status.showUntrackedFiles=invalid` 触发按需 `git status` 失败、目标分支 `dirty_checkout`、`invalid_worktree_porcelain`、回滚时新建工作树变脏、`validate_candidate` 外部调用及两项静态护栏 | 全部闭合错误码（`authority_conflict` vs `invalid_candidate`、`git_fact_unavailable`、`wrong_repository`、`dirty_checkout` 含完整 `dirty_paths`、`invalid_worktree_porcelain` 直传）、有界回滚（脏新建工作树不被误删）与既有回归用例全部通过 |
| `V3` | `D1-R1`–`D1-R3` / `S01` / `AC1`（支撑证据） | 本地同规模多工作树前后对照实验（原始输出写入 `.trellis/.runtime/guru-team/evidence/1056-checkout-discovery-scan/`，结论摘要写入 `validation.md` 与 PR 说明） | 在含多个无关脏工作树（带未跟踪/修改文件）与游离工作树的同规模真实临时 Git 仓库中，对比基线与新实现的 `acquire_checkout` / `guru-create-task` Git 子进程调用分布与本地耗时 | 如实记录优化前后 `worktree list`、`rev-parse`、`symbolic-ref`、`status` 调用次数与本地耗时对照，明确区分 `#1036` 身份查重阶段与 `#1056` checkout 获取阶段（仅作观测支撑证据，不设秒级门禁） |
| `V4` | `D1-R4` / `S01`–`S03` / `AC3` | 受管投影同步与本仓静态/包门禁 | 执行 `guru-upgrade-tools`（`local_candidate`）同步 `.trellis/guru-team/`，运行 `check-skill-packages.sh --json --mode source`、`--mode installed`、`check-dogfood-overlay-drift.sh`、`check-upstream-ownership.sh`、Python 内存语法编译、`task.py validate`、`.new`/`.bak` 扫描及 `git diff` 范围核验 | 源码与受管安装投影零错误、零漂移、零 `.new`/`.bak` 残留，`SKILL.md` / `.trellis/workflow.md` / `docs/**` 零变更；满足 `AC1`–`AC3` 本地证据充分条件即停止追加冗余实验（完整多平台 Throwaway 矩阵属专门矩阵 Issue 边界，PR GitHub Actions CI 在 Phase 3.6 发布后核验） |

## 9. Canonical 引用、本轮差额与实际未决项

| 体系 | Canonical 引用 | 本轮差额与晋升责任 |
| --- | --- | --- |
| Architecture Baseline | `docs/architecture/README.md`、`docs/architecture/00-foundation/design-constitution.md`、`docs/architecture/03-domains/ownership.md`（`ARCH-DOM-022/023/026`）、`docs/architecture/06-governance/change-contract.md` | `no_architecture_impact` / `promotion_state=no_change`：不修改领域边界或架构决定，不创建 task-local contribution 或 ADR，无需 Phase 2 `final_integration` 晋升写入 |
| Requirements / Design / Test SSOT | `docs/requirements/README.md`、`docs/design/README.md`、`docs/test/README.md` | `no_docs_update_needed`：公共 Skill 契约与业务生命周期语义不变，无需 RDT 增量或晋升写入 |

- **实际未决项**：无。全部来源设计承诺已在第 3 节唯一收敛，可直接进入 `implement.md`、独立 `final_plan` 架构评估与 `guru-approve-task-plan`。
