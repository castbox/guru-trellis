# 修复多工作树仓库中 guru-create-task 在筛选分支前逐个扫描完整工作区的问题整体需求

## 1. 来源与术语

### 1.1 来源清单

| 来源 ID | 可解析 Locator | 章节 / 条款 | 来源角色 | 本 Task 用途 |
| --- | --- | --- | --- | --- |
| `S1` | `https://github.com/castbox/guru-trellis/issues/1056` | `## 背景与问题现象`、`## 范围边界与长上下文注意力保护`、`## 验收标准（仅限本仓库代码 PR 交付）` | 要求（`requirement`） | Direct Source：定义多工作树场景下的性能退化问题、三角色分工、纳入/排除边界及 `AC1`–`AC3` 可观察验收条件 |
| `S2` | `https://github.com/castbox/guru-trellis/issues/1056` | `## 根因诊断` | 证据（`evidence`） | 提供代码基线精确路径、行号、调用链与 12/338 工作树采样实测对照事实 |
| `S3` | `https://github.com/castbox/guru-trellis/issues/1056` | `## 实施方案（唯一收敛设计：生成动作 / 约束边界 / 可验证信号）`、`## 架构与反防御约束` | 约定设计（`design_constraint`） | 定义三层单向解耦职责、Git 子进程合并命令、输出帧行数与拓扑校验顺序、两阶段闭合分类优先级及反防御约束 |
| `S4` | `https://github.com/castbox/guru-trellis/issues/1056` | `## 实施方案 - 1. 工具层` 按需补充读取 `_dirty_paths` 辅助原语签名 | 建议（`advisory`） | 仅约束单目标按需补充脏状态的纯事实语义，具体函数命名由选定 Delivery `design.md` 第 3 节唯一落定 |
| `S5` | `https://github.com/castbox/guru-trellis/issues/1056#issuecomment-8142150862`、`https://github.com/castbox/guru-trellis/issues/1056#issuecomment-8142478830` | 开工审核与复审评论 | 历史（`history`） | 记录开工前对 `#1036` 职责切分、正向三元组、`Path(top).resolve() == registration.path` 嵌套目录穿透校验及长上下文注意力保护的核定结论 |
| `S6` | `docs/architecture/03-domains/ownership.md`、`docs/architecture/00-foundation/design-constitution.md`、`.trellis/spec/workflow/clean-design-and-anti-defensive-policy.md` | `ARCH-DOM-022`、`ARCH-DOM-023`、`ARCH-DOM-026`；`cohesion-change-isolation`、`minimum-necessary-complexity`；正负向四层边界 | 约定设计（`design_constraint`） | 约束 C3/C6 运行时职责归属、当次调用栈事实生命周期、零机器路径持久化与零无依据防御机制 |

Direct Source 为 GitHub Issue `castbox/guru-trellis#1056`。

### 1.2 核心术语

- **两阶段候选发现**：第一阶段仅列举 1 次工作树注册表并对每个已注册工作树执行 1 次 `git rev-parse` 读取拓扑、仓库归属、`HEAD` 与符号分支引用；第二阶段仅对通过拓扑、仓库归属、分支匹配、任务产物与 `expected_head` 校验且需清洁度判定的同分支候选执行 `git status`。
- **正向三元组（生成动作 / 约束边界 / 可验证信号）**：以明确状态采集或分类动作定义“做什么”，以闭合兼容与错误边界定义“不越界什么”，以独立可复现的确定性断言信号裁决“是否达成”。
- **`authority_conflict` 与 `invalid_candidate`**：C3 闭合候选分类结果；目标分支注册目录失效或异仓混入等权威冲突归为 `authority_conflict` 并优先阻断获取，非目标分支不匹配、游离 `HEAD` 或目标分支工作区存在未提交改动归为 `invalid_candidate`。

## 2. 背景与问题

`#1036`（历史归档 `.trellis/tasks/archive/2026-12/12-21-1036-task-identity-scan`）已收敛 `guru-create-task` 前置 `prepare_creation_inputs` 的任务身份与分支历史查重开销；但在多工作树仓库中（如历史案例 `Issue 4746` 约 335 个已注册工作树，以及本机约 170 个工作树执行 `guru-create-task` 耗时约 3 分 32 秒），`acquire_checkout` 阶段仍存在随无关工作树数量和工作区文件规模线性乃至平方级退化的瓶颈：

- **当前实际行为**（路径相对 `trellis/skills/guru-team/`，受管安装副本位于 `.trellis/guru-team/`）：
  1. `checkout_acquisition.py`（`adopt_invocation_checkout:141`、`_exact_post_state:165`、`provision_linked_worktree:347, 414`、`recover_checkout_acquisition:434`）调用 `checkout_resolution.py:discover_validate_classify`（第 `196–199` 行），后者默认以 `include_dirty=True` 调用 `git_facts.py:discover_worktree_facts`，在分支匹配筛选前对全部 `N` 个已注册工作树无差别执行 `git status --porcelain=v1 -z --untracked-files=all`。而在 `_candidate`（`checkout_resolution.py:143–172`）中，非目标分支、游离 `HEAD`、失效目录与异仓条目均在第 `150–158` 行提前返回，根本不消费 `dirty_paths`。
  2. `discover_worktree_facts`（`git_facts.py:215–217`）读取 `registrations` 后未传给 `inspect_registered_worktree`（第 `175, 184–185` 行），导致单轮额外重复执行 `N` 次 `git worktree list --porcelain -z`。
  3. `inspect_registered_worktree`（`git_facts.py:179–183`）串行调用 `inspect_repository`（3 次 `rev-parse`）加 `rev-parse --verify HEAD^{commit}` 与 `symbolic-ref -q HEAD`，每个工作树启动 5 次基础元数据 Git 子进程。
  4. `_fresh_explicit_candidate`（`checkout_resolution.py:208–211`）在 `foreign` 异仓探测分支调用 `discover_worktree_facts(foreign)` 全量扫描异仓所有工作树；`_created_checkout`（`composition.py:83–86`）与 `_recover_acquired`（`packages/guru-create-task/runtime/invoke.py:122–126`）在仅需核验身份字段时未复用 `registrations` 且默认执行了冗余 `git status`。
- **期望行为与具体差额**：在不改变任何闭合分类优先级、失败阻断、回滚安全与公开接口契约的前提下，消除单轮重复 `worktree list`、将每工作树 5 次元数据查询合并为 1 次 `git rev-parse`，并将 `git status` 推迟至同分支候选前置校验通过之后按需执行，同时消除单目标身份复核与异仓单点探测中的冗余全量/脏状态扫描。

## 3. 目标与非目标

### 3.1 整体目标与承担范围

1. **三角色职责解耦**：保持大模型 Agent（按 `guru-create-task/SKILL.md` 理解需求与决策获取路由）、确定性运行时工具（`runtime/task_lifecycle/` 与 `packages/guru-create-task/runtime/invoke.py` 精确采集 Git 事实并执行闭合分类/事务回滚）与独立可复现客观证据（真实多工作树夹具下的确定性子进程计数断言、边界回归与受管门禁）各司其职。
2. **收敛多工作树候选发现与单点复核开销**：在 `git_facts.py`、`checkout_resolution.py`、`checkout_acquisition.py`、`composition.py` 与 `packages/guru-create-task/runtime/invoke.py` 中落实同轮注册表复用、单次 `rev-parse` 元数据查询与两阶段按需脏状态读取。
3. **同步受管投影并完备回归证据**：将 canonical 运行时改动同步至本仓 `.trellis/guru-team/` 受管安装投影，补齐多工作树确定性子进程计数断言、边界协议与事务回滚回归测试，并满足全部包检查与漂移门禁。

### 3.2 明确非目标与排除项

- 不修改上游 Fixed Fork `castbox/Trellis` 的 `.trellis/scripts/task.py`，不改写 `#1036` 已交付的 `prepare_creation_inputs` 身份与分支历史查重逻辑。
- 不修改 `guru-create-task`、`guru-ensure-task-checkout`、`guru-bind-task-session` 等任何公共 Skill 的 `interface.json`、输入/输出 JSON Schema 与 typed exits。
- 不在 `CheckoutRequest` 或 `CheckoutAcquisitionPlan` 上新增跳过清洁度检查的开关或字段（如 `clean_required`），不引入磁盘缓存、工作树索引文件、并发锁、调用预算/扫描截断或静默跳过异常工作树的降级逻辑。
- 不修改 `guru-create-task/SKILL.md`、`guru-ensure-task-checkout/SKILL.md`、`.trellis/workflow.md`、`docs/architecture/**` 或 `docs/{requirements,design,test}/**` 长期文档正文，严禁向 Skill 或架构基线注入运行时子进程参数、批次演进记录或耗时对比表。
- 整体 Task Completion 责任以本仓库代码与受管投影 PR 合入 `main` 且 `AC1`–`AC3` 全部满足为准，不含跨仓修改或独立运维发布动作。

## 4. 真实调用方、场景与流程

| 场景 ID | 真实调用方 | 前置条件 | 触发动作 | 处理行为 | 可观察结果 |
| --- | --- | --- | --- | --- | --- |
| `S01` | `guru-create-task`（`provision_linked_worktree`：`new_branch` / `existing_branch` / `existing_checkout`） | 仓库包含多个无关脏工作树、游离 `HEAD` 工作树及可选失效/异仓条目 | 调用 `acquire_checkout` 执行创建前候选发现与（新建后）`_exact_post_state` 复核 | 创建前与创建后各列举 1 次注册表、每注册工作树执行 1 次 `rev-parse` 完成全部注册项第一阶段分类；仅对通过第 1–5 步且需清洁度判定的同分支目标候选按需执行 `git status` | 无关脏工作树与游离工作树触发 `0` 次 `git status`；`new_branch` 创建前 `0` 次 `git status`、创建后仅对新建目标工作树触发 `1` 次 `git status`；所有冲突或脏目标候选按原错误码闭合阻断 |
| `S02` | `checkout_acquisition._rollback_created`、`checkout_resolution._fresh_explicit_candidate`、`composition._created_checkout`、`guru-create-task/runtime/invoke._recover_acquired` | 已定位单个目标路径（含回滚检查、显式目标路径/异仓目录探测、创建后返回前复核或输出丢失只读恢复） | 单点核验目标工作树注册身份及（仅回滚路径需要的）清洁度 | 单次读取 `registrations` 并显式传入 `inspect_registered_worktree`：回滚路径保持 `include_dirty=True`；`_created_checkout`、`_recover_acquired` 与 `foreign` 单点探测传 `include_dirty=False`（异仓不再扫描全部异仓工作树） | 单点身份复核与异仓探测零冗余 `worktree list` 与零无消费者 `git status`；回滚路径在新建工作树变脏时保留目录绝不误删 |
| `S03` | 既有外部调用方（`branch_resolution`、`guru-bind-task-session`、`guru-reactivate-task`、`guru-rebind-task-branch`） | 调用公开函数 `discover_worktree_facts(repository)` 或 `validate_candidate(request, facts)` | 按既有签名与默认参数发起工作树事实发现或单候选校验 | `discover_worktree_facts` 默认保持 `include_dirty=True` 并复用同轮 `registrations` + 单次 `rev-parse`；`validate_candidate(request, facts)` 保持纯函数签名与基于传入 `facts` 的判定语义 | 既有调用方零代码改动保持完整脏文件列表与候选判定语义兼容，同时自动受益于注册表复用与单次 `rev-parse` |

## 5. 行为要求

以下要求采用“生成动作 / 约束边界 / 可验证信号”正向三元组定义；`S3` 已约定的技术约束在此完整保留，并由选定 Delivery `design.md` 第 3 节给出唯一处置与具体代码落点。

### `R1` 工具层同轮注册表复用、单次 `rev-parse` 元数据查询与按需脏状态补充（关联 `S01`–`S03`、`S1`、`S3`、`S4`）

- **生成动作**：
  1. `git_facts.py:discover_worktree_facts(repository, *, include_dirty: bool = True)` 单次调用 `registrations = list_worktree_registrations(repository)`，并向 `inspect_registered_worktree` 显式传入 `registrations=registrations, include_dirty=include_dirty`。
  2. `git_facts.py:inspect_repository(context_path)` 将 3 次 `rev-parse` 合并为单次 `git rev-parse --show-toplevel --absolute-git-dir --git-common-dir`。
  3. `git_facts.py:inspect_registered_worktree` 将 5 次元数据子进程合并为单次 `git rev-parse --show-toplevel --absolute-git-dir --git-common-dir HEAD^{commit} --symbolic-full-name HEAD --`；仅当 `registrations is None` 时回退列举 1 次注册表；仅当 `include_dirty=True` 时调用 `_dirty_paths(registration.path)`。
  4. 在 `git_facts.py` 提供对单个已读取基础元数据的 `WorktreeFacts` 按需补充读取 `_dirty_paths` 的纯事实原语（函数命名属 `S4` `advisory`）。
- **约束边界**：
  - `discover_worktree_facts` 默认参数必须保持 `include_dirty=True`。
  - `inspect_repository` 不得查询 `HEAD`（保持尚无初始提交的 unborn 仓库可正常读取仓库根与 git 目录）；输出必须按 `splitlines()` 切分（禁止对整段 `stdout.strip()` 裁切首尾含空格的目录名）并校验精确 **3 行** `(top, git_dir, common)`，不满足时抛出 `LifecycleContractError("git_fact_unavailable", ...)`。
  - `inspect_registered_worktree` 中 `HEAD^{commit}` 必须位于 `--symbolic-full-name` 之前，尾部必须带 `--` 以消除工作区存在同名 `HEAD` 文件时的歧义；输出按 `splitlines()` 校验精确 **6 行** `(top, git_dir, common, head, symbolic, "--")` 且 `Path(top).resolve() == registration.path`（防止嵌套子目录丢失 `.git` 后向上穿透命中父仓库），`symbolic == "HEAD"` 映射为 `branch_ref=None`。
  - 目录缺失、裸仓库、unborn `HEAD`、嵌套目录穿透、`rev-parse` 失败或按需 `_dirty_paths` 抛出 `exc.code == "git_fact_unavailable"` 时，统一映射为失效 `WorktreeFacts(..., common_dir=None, git_dir=None, head=None, branch_ref=None, dirty_paths=(), inspection_error="git_fact_unavailable")`；任何非 `git_fact_unavailable` 的 `LifecycleContractError`（如 `invalid_worktree_porcelain`）必须原样向上抛出，严禁吞错降级。
- **可验证信号**：对 `N` 个已注册工作树调用 `discover_worktree_facts(repository, include_dirty=False)` 精确触发 `1` 次 `git worktree list` 与 `N` 次 `git rev-parse`，触发 `0` 次 `git status` 与 `0` 次 `git symbolic-ref`。

### `R2` 领域层 C3 两阶段闭合候选分类与单目标显式探测（关联 `S01`–`S03`、`S1`、`S3`）

- **生成动作**：
  1. `checkout_resolution.py:discover_validate_classify(request)` 第一阶段调用 `discover_worktree_facts(request.repository, include_dirty=False)` 完成全部已注册工作树的基础元数据采集与前置筛选；第二阶段仅对通过前置第 1–5 步且 `request.existing_implementation_state is None` 的同分支候选调用按需脏状态补充原语，再生成最终闭合 `CheckoutCandidate`。
  2. `checkout_resolution.py:_fresh_explicit_candidate(request, target_path)` 在本仓路径读取 1 次 `registrations` 复用于目标 `inspect_registered_worktree`；在 `foreign` 异仓回退分支仅读取 1 次 `list_worktree_registrations(foreign)` 定位 `target_path.resolve()` 单条注册项并以 `include_dirty=False` 读取事实返回 `wrong_repository`。
- **约束边界**：
  - 严禁跳过非目标分支工作树的第一阶段元数据采集与分类；`CheckoutResolution.candidates` 必须完整保留全部已注册工作树条目，并严格维持既有 6 步闭合分类优先级：
    1. `facts.inspection_error` 非空：目标分支（`registration.registered_branch_ref == request.branch_ref`）归为 `authority_conflict`（`git_fact_unavailable`），其余归为 `invalid_candidate`（`git_fact_unavailable`）；
    2. `facts.common_dir != request.repository.common_dir`：归为 `authority_conflict`（`wrong_repository`，非目标分支亦必须阻断）；
    3. `facts.branch_ref is None`：归为 `invalid_candidate`（`detached_checkout`）；
    4. `facts.branch_ref != request.branch_ref`：归为 `invalid_candidate`（`branch_mismatch`）；
    5. 同分支候选依次校验 `_artifact_facts(facts, request)` 与 `expected_head`（不符归为 `authority_conflict` 或 `head_drift`）；
    6. 同分支候选终检：`existing_implementation_state is not None` 走既有 `capture_implementation_state`；否则按需补充脏状态后判定（按需读取抛出 `git_fact_unavailable` 时归为同分支 `authority_conflict` / `git_fact_unavailable`；`dirty_paths` 非空归为 `invalid_candidate` / `dirty_checkout` 并保留 `(path_ref, *facts.dirty_paths)`；干净归为 `valid`）。
  - 公开函数 `validate_candidate(request: CheckoutRequest, facts: WorktreeFacts) -> CheckoutCandidate` 必须保持签名与基于传入 `facts` 的纯判定语义不变。
- **可验证信号**：非目标分支与游离工作树触发 `0` 次 `git status`；同分支脏工作树精确返回 `dirty_checkout` 及完整 `dirty_paths`；同分支按需 `git status` 失败精确返回 `authority_conflict`（`git_fact_unavailable`）；非目标分支异仓条目仍返回 `authority_conflict`（`wrong_repository`）。

### `R3` 事务与编排层创建前后两阶段发现、安全回滚与零脏扫单点复核（关联 `S01`、`S02`、`S1`、`S3`）

- **生成动作**：
  1. `checkout_acquisition.py` 中 `adopt_invocation_checkout`、`provision_linked_worktree` 创建前与创建后 `_exact_post_state` 及 `recover_checkout_acquisition` 统一通过两阶段 `discover_validate_classify(request)` 完成候选发现与后置核验。
  2. `checkout_acquisition.py:_rollback_created` 单次读取 `registrations = list_worktree_registrations(request.repository)` 定位 `target_path.resolve()`，并以 `registrations=registrations, include_dirty=True` 调用 `inspect_registered_worktree`。
  3. `composition.py:_created_checkout` 与 `packages/guru-create-task/runtime/invoke.py:_recover_acquired` 单次读取 `registrations = list_worktree_registrations(repository)` 定位目标注册项，并以 `registrations=registrations, include_dirty=False` 调用 `inspect_registered_worktree`。
- **约束边界**：
  - `provision_linked_worktree` 创建后 `_exact_post_state` 必须对刚建好的唯一目标工作树实际执行清洁度与 `expected_head` 核验，目标不符时保持闭合阻断与有界回滚。
  - `_rollback_created` **必须保留 `include_dirty=True`**，仅当本事务新建工作树身份精确匹配且 `facts.clean` 为真时才执行移除，防止误删已产生未提交改动的工作区。
  - `_created_checkout` 与 `_recover_acquired` 仅核验 `inspection_error`、`git_dir`、`branch_ref`、`head`，不得对已校验通过的目标再执行无消费者的 `git status`。
- **可验证信号**：设既有已注册工作树数为 `N`，`provision_linked_worktree`（`new_branch`）创建前轮次精确触发 `1` 次 `worktree list` + `N` 次 `rev-parse` + `0` 次 `status`，创建后轮次精确触发 `1` 次 `worktree list` + `(N + 1)` 次 `rev-parse` + `1` 次目标 `status`；`_created_checkout` 与 `_recover_acquired` 各仅触发 `1` 次 `worktree list` + `1` 次 `rev-parse` + `0` 次 `status`；新建工作树变脏时回滚不删除该目录。

### `R4` 受管投影同步、静态护栏与长上下文注意力保护（关联 `S01`–`S03`、`S1`、`S5`、`S6`）

- **生成动作**：完成 canonical `trellis/skills/guru-team/` 修改后，通过本仓受管工具同步更新 `.trellis/guru-team/` 安装投影并运行源码/安装双模式包检查与 overlay 漂移检查。
- **约束边界**：
  - 保持 `CheckoutRequest` 与 `CheckoutAcquisitionPlan` 不暴露 `clean_required` 等跳过清洁度校验字段；保持 `git_facts.py`、`checkout_resolution.py`、`checkout_acquisition.py` 零退役映射字面片段（不含 `worktree_path`、`task_workspace`、`source_checkout`、`.trellis/workspace`）。
  - 保持 `guru-create-task/SKILL.md`、`guru-ensure-task-checkout/SKILL.md`、`.trellis/workflow.md`、`docs/architecture/**` 与 RDT SSOT 正文不变，不写入子进程细节或演进流水账。
- **可验证信号**：静态护栏单测、`check-skill-packages.sh --json --mode source`、`check-skill-packages.sh --json --mode installed` 与 `check-dogfood-overlay-drift.sh` 全部零错误通过，且 `SKILL.md` / `.trellis/workflow.md` / `docs/**` 在候选 diff 中零变更。

## 6. 约束与依赖

- **架构与生命周期约束（`ARCH-DOM-022` / `ARCH-DOM-023` / `ARCH-DOM-026`）**：工作树注册表与 `WorktreeFacts` 仅在单次函数调用栈内传递复用，不落盘任何缓存文件、索引、账本或内部版本号，机器路径不进入持久化任务/会话/分支权威。
- **反防御与 Fail-Closed 约束**：严格遵守 `AGENTS.md §2.1` 与 `.trellis/spec/workflow/clean-design-and-anti-defensive-policy.md`，零并发锁/租约/CAS、零 TOCTOU 重读循环、零自造幂等/回执、零调用预算/扫描截断、零功能开关；任何 Git 命令失败或损坏的 porcelain 输出均按既有 `LifecycleContractError` 闭合阻断。
- **外部运行环境依赖**：依赖标准 Git CLI（支持 `git worktree list --porcelain -z`、`git rev-parse --show-toplevel --absolute-git-dir --git-common-dir HEAD^{commit} --symbolic-full-name HEAD --` 与 `git status --porcelain=v1 -z --untracked-files=all`）及本仓受管 Python 运行时；无新增第三方库、持久化存储或外部网络依赖。无数据迁移（无任何持久化数据结构变化）。

## 7. 可观察验收与验证方式

| 验收 ID | 关联要求 / 场景 | 验证入口与输入 | 预期可观察结果与证据边界 |
| --- | --- | --- | --- |
| `AC1` | `R1`、`R2`、`R3` / `S01`、`S02` | 在包含多个无关脏工作树与游离工作树的真实临时 Git 多工作树夹具中，调用 `guru-create-task` 覆盖 `provision_linked_worktree`（`new_branch`、`existing_branch`、`existing_checkout`）与 `adopt_invocation_checkout`，记录全部 Git 子进程调用并采集同规模夹具优化前后对照 | 自动化测试确定性断言：无关脏工作树与游离工作树 `0` 次 `git status`；每轮 `discover_validate_classify` 仅 `1` 次 `git worktree list` 且每注册工作树仅 `1` 次 `git rev-parse`；`new_branch` 创建后仅新建目标工作树 `1` 次 `git status`；`_created_checkout` 与 `_recover_acquired` `0` 次 `git status`。同时在验证记录与 PR 说明中给出优化前后 Git 子进程分布与本地耗时对照（耗时作观测证据，不设秒级硬门禁，并明确区分 `#1036` 身份查重阶段与 `#1056` checkout 获取阶段） |
| `AC2` | `R1`、`R2`、`R3`、`R4` / `S01`–`S03` | 执行 `trellis/skills/guru-team/runtime/task_lifecycle/tests/test_checkout_substrate.py`、`test_composition.py`、`packages/guru-create-task/tests/` 与 `packages/guru-bind-task-session/tests/` | 目标分支 `dirty_checkout`（含完整 `dirty_paths`）、目标分支按需 `git status` 失败时的 `authority_conflict`（`git_fact_unavailable`）、`head_drift`、任务产物冲突、非目标分支异仓 `wrong_repository` 与 `foreign` 单点探测、工作区同名 `HEAD` 文件、首尾空格目录名、unborn/游离状态、目标与非目标分支失效目录（含嵌套子目录丢失 `.git` 后的 `authority_conflict` vs `invalid_candidate`）、`invalid_worktree_porcelain` 透传、`validate_candidate` 外部调用兼容、两项静态护栏、创建后目标不符拦截、下游失败有界回滚（不删脏工作树）与只读恢复全部通过 |
| `AC3` | `R4` / `S01`–`S03` | 在当前任务工作树完成受管同步后执行 `.trellis/guru-team/scripts/bash/check-skill-packages.sh --json --mode source`、`--mode installed`、`trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh`、Python 内存语法编译检查及 PR 发布后的本仓 GitHub Actions CI | canonical 与 `.trellis/guru-team/` 受管安装投影一致无漂移、零 `.new`/`.bak` 残留、`SKILL.md` / `.trellis/workflow.md` / `docs/**` 零变更膨胀，本地门禁与 PR CI 全部通过（完整多平台 Throwaway 安装矩阵按 `Validation Scope Ownership` 归专门矩阵/发布门禁 Issue，记为明确未执行边界） |

## 8. 实际未决项

- **阻塞性未决项**：无。Direct Source `castbox/guru-trellis#1056` 的范围、闭合分类规则、Git 协议边界与验收口径均已明确且无歧义，满足进入 `scope_requirements_ready` 与 Clarify `accept_scope` 的条件。
- **技术实现细化项（非需求未决项）**：`S4` 中按需补充单个 `WorktreeFacts.dirty_paths` 的内部辅助函数签名属 `advisory` 建议，由选定 Delivery 的 `design.md` 第 3 节唯一落定具体函数名与调用接线。
