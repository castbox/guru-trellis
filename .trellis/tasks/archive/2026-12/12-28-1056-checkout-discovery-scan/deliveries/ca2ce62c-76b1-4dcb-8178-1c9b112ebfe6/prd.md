# 修复多工作树仓库中 guru-create-task 在筛选分支前逐个扫描完整工作区的问题（Delivery D1）需求

## 1. 整体来源与术语

### 1.1 范围绑定与来源表

- **公共 `accepted_scope`**：`.trellis/tasks/12-28-1056-checkout-discovery-scan/prd.md`（`revision: "sha256:71d48537d6990df101be98300cb75279b87fea8ae02bcc8ab49b3ab097b3f916"`）
- **当前 `scope_ref.anchors`**：`["AC1", "AC2", "AC3"]`
- **当前 `planning_root`**：`deliveries/ca2ce62c-76b1-4dcb-8178-1c9b112ebfe6`（`delivery_id: "ca2ce62c-76b1-4dcb-8178-1c9b112ebfe6"`）

| 来源 ID | 可解析 Locator | 章节 / 条款 | 来源角色 | 本批用途 |
| --- | --- | --- | --- | --- |
| `S1` | `https://github.com/castbox/guru-trellis/issues/1056` | `## 背景与问题现象`、`## 范围边界与长上下文注意力保护`、`## 验收标准（仅限本仓库代码 PR 交付）` | 要求（`requirement`） | 定义本切片完整承担的多工作树性能修复范围、三角色分工与 `AC1`–`AC3` 验收标准 |
| `S2` | `https://github.com/castbox/guru-trellis/issues/1056` | `## 根因诊断` | 证据（`evidence`） | 定位 5 个目标运行时文件的冗余子进程调用点与因果边界 |
| `S3` | `https://github.com/castbox/guru-trellis/issues/1056` | `## 实施方案（唯一收敛设计：生成动作 / 约束边界 / 可验证信号）`、`## 架构与反防御约束` | 约定设计（`design_constraint`） | 约束三层职责边界、`rev-parse` 参数与行数/路径校验、两阶段闭合分类优先级及零防御机制，由本切片 `design.md` 第 3 节维护唯一处置矩阵 |
| `S4` | `https://github.com/castbox/guru-trellis/issues/1056` | `## 实施方案 - 1. 工具层` 按需补充读取 `_dirty_paths` 内部辅助原语签名 | 建议（`advisory`） | 约束单目标按需补充脏状态的纯事实语义，具体函数命名由本切片 `design.md` 第 3 节落定 |
| `S5` | `https://github.com/castbox/guru-trellis/issues/1056#issuecomment-8142150862`、`https://github.com/castbox/guru-trellis/issues/1056#issuecomment-8142478830` | 开工审核与复审评论 | 历史（`history`） | 确认与 `#1036` 的阶段边界、`Path(top).resolve() == registration.path` 穿透防护及长上下文注意力保护要求 |
| `S6` | `.trellis/tasks/12-28-1056-checkout-discovery-scan/prd.md` | 第 1–8 节 | 要求（`requirement`） | Task 整体 `accepted_scope` 权威引用 |

### 1.2 本批术语

沿用整体 Task `prd.md` 第 1.2 节定义：**两阶段候选发现**指第一阶段单次列举注册表并对每注册工作树单次 `git rev-parse` 完成全部注册项的拓扑、仓库归属与分支匹配分类，第二阶段仅对通过前置第 1–5 步且需清洁度判定的同分支候选按需执行 `git status`；**正向三元组**指“生成动作 / 约束边界 / 可验证信号”。

## 2. 整体与本批目标、非目标

### 2.1 整体与本批独立交付目标

本切片（Delivery D1，`pull_request`）采用 `full` 全量单切片交付，一次性完整覆盖整体 Task 的 `R1`–`R4` 与 `AC1`–`AC3`：

1. 在 `trellis/skills/guru-team/runtime/task_lifecycle/git_facts.py` 中落实同轮 `registrations` 透传、单次 `git rev-parse` 元数据查询（仓库级 3 行、工作树级 6 行加 `Path(top).resolve() == registration.path` 校验）及单目标按需脏状态补充原语。
2. 在 `checkout_resolution.py` 中落实 `discover_validate_classify` 两阶段按需脏状态读取及 `_fresh_explicit_candidate` 本仓注册表复用与 `foreign` 单目标零脏扫探测。
3. 在 `checkout_acquisition.py`、`composition.py` 与 `packages/guru-create-task/runtime/invoke.py` 中收敛 `_rollback_created`（保留 `include_dirty=True`）、`_created_checkout` 与 `_recover_acquired`（`include_dirty=False`）的单次注册表复用，消除创建前后及恢复路径上的冗余 `worktree list` 与无消费者 `git status`。
4. 补齐多工作树确定性子进程计数断言、边界协议与事务回滚回归测试，并将 canonical 改动同步至 `.trellis/guru-team/` 受管安装投影。

### 2.2 本批排除项与整体非目标

- 不修改上游 Fixed Fork `castbox/Trellis` 的 `.trellis/scripts/task.py`，不触碰 `#1036` 已交付的 `prepare_creation_inputs` 任务身份与分支历史查重逻辑。
- 不修改任何公共 Skill 的 `interface.json`、输入/输出 JSON Schema 或 typed exits。
- 不新增 `clean_required` 等跳过清洁度校验字段，不引入磁盘缓存、工作树索引、并发锁、TOCTOU 重读、自造幂等/回执、调用预算/扫描截断或异常工作树静默跳过逻辑。
- 不修改 `guru-create-task/SKILL.md`、`guru-ensure-task-checkout/SKILL.md`、`.trellis/workflow.md`、`docs/architecture/**` 或 `docs/{requirements,design,test}/**` 正文，不向 Skill 或架构基线写入子进程参数或演进流水账。

## 3. 本批起点、前序结果、依赖与剩余责任

- **前序交付事实**：本切片为当前 Task（`1056-checkout-discovery-scan`，`lifecycle_generation=0`）的首个 Delivery（D1），尚无前序 Delivery。关联历史独立任务 `#1036` 已归档于 `.trellis/tasks/archive/2026-12/12-21-1036-task-identity-scan`，仅解决 `prepare_creation_inputs` 阶段，未收敛 `acquire_checkout` 阶段。
- **本批代码起点与依赖**：基于 `main` 基线提交 `ef708d455f4fe0d33b2c97a2d7a17aa9d68863f6` 创建的隔离任务分支 `fix/1056-checkout-discovery-scan`；依赖标准 Git CLI 与本仓受管 Python 运行时及 `guru-upgrade-tools`（`local_candidate`）受管同步入口。
- **剩余责任与整体 Completion 条件**：本切片覆盖整体 `accepted_scope` 全部条目（`remaining_work = []`）。单次 Delivery PR 合并只产生 `delivered` 事实，仍须经 `guru-review-task-completion` 独立核验整体 `AC1`–`AC3` 与证据后方可判定 Task Completion。

## 4. 本批调用方、场景与流程

| 场景 ID | 真实调用方 | 前置条件 | 触发动作 | 处理行为 | 可观察结果 |
| --- | --- | --- | --- | --- | --- |
| `S01` | `guru-create-task`（`provision_linked_worktree`：`new_branch`、`existing_branch`、`existing_checkout`） | 仓库已注册多个无关脏工作树、游离 `HEAD` 工作树及可选失效/异仓工作树 | 执行 `acquire_checkout` 创建前发现及新建后 `_exact_post_state` 复核 | 创建前与创建后各执行 1 次 `worktree list` 并对每注册工作树执行 1 次 `rev-parse` 完成全部条目第一阶段分类；仅对通过第 1–5 步且 `existing_implementation_state is None` 的同分支目标候选执行 `git status` | 无关脏工作树与游离工作树 `0` 次 `git status`；`new_branch` 创建前 `0` 次 `git status`、创建后仅新建目标工作树 `1` 次 `git status`；目标冲突或脏目录按原错误码阻断 |
| `S02` | `adopt_invocation_checkout`、`_rollback_created`、`_fresh_explicit_candidate`、`_created_checkout`、`_recover_acquired` | 调用点需采纳当前工作树、检查回滚条件、探测显式路径（含异仓目录）或复核/恢复单个已获取工作树 | 执行候选发现或单目标注册事实读取 | `adopt_invocation_checkout` 走两阶段发现；单目标路径均单次读取 `registrations` 传入 `inspect_registered_worktree`：`_rollback_created` 保持 `include_dirty=True`，`_created_checkout`、`_recover_acquired` 与 `foreign` 单点探测使用 `include_dirty=False` | 消除重复 `worktree list`、异仓全工作树扫描及无消费者的 `git status`；回滚在新建工作树变脏时保留目录不误删 |
| `S03` | `branch_resolution`、`guru-bind-task-session`、`guru-reactivate-task`、`guru-rebind-task-branch` | 既有调用方按公开签名调用 `discover_worktree_facts(repository)` 或 `validate_candidate(request, facts)` | 默认参数发现工作树事实或传入 `WorktreeFacts` 校验候选 | `discover_worktree_facts` 默认保持 `include_dirty=True` 并复用同轮 `registrations` 与单次 `rev-parse`；`validate_candidate` 维持纯函数判定语义 | 既有外部调用方零改动兼容，脏文件信息与闭合分类结果完全一致 |

## 5. 完整行为、条件与约束

本切片完整实现整体 Task `R1`–`R4`（对应 `S01`–`S03`）；`S3`、`S4` 的来源设计承诺由本切片 `design.md` 第 3 节唯一处置矩阵承接：

1. **`D1-R1`（承接 `R1` / `S01`–`S03`）工具层 Git 事实批量单次采集与按需脏状态原语**：
   - **生成动作**：`discover_worktree_facts(repository, *, include_dirty: bool = True)` 单次读取 `registrations` 并透传给 `inspect_registered_worktree`；`inspect_repository` 合并为单次 `git rev-parse --show-toplevel --absolute-git-dir --git-common-dir`；`inspect_registered_worktree` 合并为单次 `git rev-parse --show-toplevel --absolute-git-dir --git-common-dir HEAD^{commit} --symbolic-full-name HEAD --`，仅在 `registrations is None` 时列举注册表、仅在 `include_dirty=True` 时读取 `_dirty_paths`；新增对单个已读取基础元数据的 `WorktreeFacts` 按需补充 `dirty_paths` 的纯事实函数。
   - **约束边界**：`discover_worktree_facts` 默认 `include_dirty=True`；`inspect_repository` 不查 `HEAD`，按 `splitlines()` 校验精确 3 行（禁止对整段 `stdout.strip()` 破坏含首尾空格的目录路径）；`inspect_registered_worktree` 将 `HEAD^{commit}` 置于 `--symbolic-full-name` 之前并以 `--` 结尾，按 `splitlines()` 校验精确 6 行 `(top, git_dir, common, head, symbolic, "--")` 且 `Path(top).resolve() == registration.path`，`symbolic == "HEAD"` 映射为 `branch_ref=None`；`git_fact_unavailable` 闭合映射为失效 `WorktreeFacts(..., inspection_error="git_fact_unavailable")`，`invalid_worktree_porcelain` 等非 `git_fact_unavailable` 错误原样抛出。
   - **可验证信号**：`N` 个注册工作树调用 `discover_worktree_facts(repo, include_dirty=False)` 精确执行 `1` 次 `worktree list`、`N` 次 `rev-parse`、`0` 次 `status`、`0` 次 `symbolic-ref`。
2. **`D1-R2`（承接 `R2` / `S01`–`S03`）领域层两阶段闭合候选分类与单目标探测**：
   - **生成动作**：`discover_validate_classify(request)` 第一阶段以 `include_dirty=False` 采集全部注册工作树基础元数据，第二阶段仅对通过第 1–5 步（无 `inspection_error`、`common_dir` 匹配、非游离、`branch_ref == request.branch_ref`、`_artifact_facts` 无冲突、`expected_head` 匹配）且 `request.existing_implementation_state is None` 的同分支候选按需补充脏状态后完成闭合分类；`_fresh_explicit_candidate` 本仓复用单次 `registrations`，异仓 `foreign` 分支仅单次列举异仓注册表定位目标单条并以 `include_dirty=False` 返回 `wrong_repository`。
   - **约束边界**：保留 `CheckoutResolution.candidates` 全部注册工作树条目与 6 步闭合优先级（目标分支失效目录与按需 `git status` `git_fact_unavailable` 均为 `authority_conflict`，非目标分支失效目录为 `invalid_candidate`，非目标分支异仓仍为 `authority_conflict` / `wrong_repository`，同分支脏工作区为 `invalid_candidate` / `dirty_checkout` 并保留 `(path_ref, *facts.dirty_paths)`）；保持 `validate_candidate(request, facts)` 签名与纯判定语义不变。
   - **可验证信号**：非目标分支与游离工作树 `0` 次 `git status`；目标分支脏工作区与 `git status` 失败分别精确返回 `dirty_checkout` 与 `authority_conflict`（`git_fact_unavailable`）。
3. **`D1-R3`（承接 `R3` / `S01`、`S02`）事务与编排层创建前后发现、带脏检回滚与零脏扫身份复核**：
   - **生成动作**：`checkout_acquisition.py` 创建前后与采纳/恢复路径复用两阶段 `discover_validate_classify`；`_rollback_created` 单次读取 `registrations` 并以 `include_dirty=True` 检查目标；`composition.py:_created_checkout` 与 `guru-create-task/runtime/invoke.py:_recover_acquired` 单次读取 `registrations` 并以 `include_dirty=False` 复核目标身份。
   - **约束边界**：`_exact_post_state` 必须对新建目标工作树完成清洁度与 `expected_head` 校验；`_rollback_created` 仅在身份匹配且 `facts.clean` 时移除本事务新建工作树；单次函数调用栈内复用事实，零磁盘缓存、零锁、零开关。
   - **可验证信号**：`new_branch` 创建前 `0` 次 `status`、创建后仅目标 `1` 次 `status`；`_created_checkout` 与 `_recover_acquired` 各 `0` 次 `status`；变脏的新建工作树在回滚时保留。
4. **`D1-R4`（承接 `R4` / `S01`–`S03`）受管投影同步、静态护栏与零文档膨胀**：
   - **生成动作**：通过 `guru-upgrade-tools`（`local_candidate`）将 canonical 变更同步至当前工作树 `.trellis/guru-team/`，保留活动 Task 与会话绑定。
   - **约束边界**：保持无 `clean_required` 字段、无退役映射字面片段（`worktree_path`、`task_workspace`、`source_checkout`、`.trellis/workspace`），保持 `SKILL.md`、`.trellis/workflow.md`、`docs/**` 零修改。
   - **可验证信号**：源码/安装双模式 `check-skill-packages.sh`、`check-dogfood-overlay-drift.sh`、静态护栏单测与 CI 全部通过。

## 6. 本批验收、验证方式与未决项

| 验收 ID | 关联要求 / 场景 | 验证入口与输入 | 预期可观察结果（交付结果 vs 支撑证据） |
| --- | --- | --- | --- |
| `AC1` | `D1-R1`–`D1-R3` / `S01`、`S02` | 真实临时多工作树 Git 夹具（含多个无关脏工作树与游离工作树）下调用 `guru-create-task`（覆盖 `provision_linked_worktree` 三种 `provision_disposition` 与 `adopt_invocation_checkout`）及同规模前后对照实验 | **交付结果**：确定性子进程计数断言通过（无关脏工作树与游离工作树 `0` 次 `git status`，每轮 `discover_validate_classify` `1` 次 `worktree list` + 每工作树 `1` 次 `rev-parse`，`new_branch` 创建后仅目标 `1` 次 `git status`，`_created_checkout` / `_recover_acquired` `0` 次 `git status`）。**支撑证据**：`validation.md` 与 PR 说明记录同规模夹具优化前后 Git 子进程分布与本地耗时观测对照（区分 `#1036` 与 `#1056`，不设秒级阈值门禁） |
| `AC2` | `D1-R1`–`D1-R4` / `S01`–`S03` | 运行 `test_checkout_substrate.py`、`test_composition.py`、`packages/guru-create-task/tests/` 与 `packages/guru-bind-task-session/tests/` | **交付结果**：目标分支 `dirty_checkout`、按需 `git status` 失败 `authority_conflict`（`git_fact_unavailable`）、`head_drift`、产物冲突、异仓 `wrong_repository`（非目标阻断与 `foreign` 单点探测）、同名 `HEAD` 文件、首尾空格目录名、unborn/游离状态、目标/非目标失效目录（含嵌套目录丢失 `.git` 穿透拦截）、`invalid_worktree_porcelain` 透传、`validate_candidate` 兼容、两项静态护栏、创建后目标不符回滚（不删脏目录）与只读恢复全部通过 |
| `AC3` | `D1-R4` / `S01`–`S03` | 运行 `check-skill-packages.sh --json --mode source`、`--mode installed`、`check-dogfood-overlay-drift.sh`、`check-upstream-ownership.sh`、Python 内存语法编译、`git diff --check` 及 GitHub PR CI | **交付结果**：canonical 与 `.trellis/guru-team/` 一致无漂移、零 `.new`/`.bak` 残留、`SKILL.md` / `.trellis/workflow.md` / `docs/**` 零变更，全部本地门禁与 PR CI 通过 |

- **本批未决项**：无阻塞 `requirements_ready` 的需求或范围问题。`S4` 按需脏状态辅助函数命名属 `advisory` 技术细化，在 `design.md` 第 3 节收敛。

## 7. Canonical 引用与本轮差额

| Canonical 权威路径 | 命中标识 / 章节 | 本轮用途 | 本轮实际差额判断 |
| --- | --- | --- | --- |
| `docs/architecture/README.md` | `guru-trellis-architecture` | 定位仓库架构基线职责目录与发现边界 | **无差额（`no_change`）**：不新增或调整职责目录与导航关系 |
| `docs/architecture/00-foundation/design-constitution.md` | `guru-trellis-design-constitution-v1`（`cohesion-change-isolation`、`minimum-necessary-complexity`） | 核验工具/领域/编排三层内聚解耦与零冗余机制 | **无差额（`no_change`）**：候选仅消除无消费者子进程调用，不新增跨层耦合或扩展点 |
| `docs/architecture/03-domains/ownership.md` | 置顶不变量、`ARCH-DOM-022`、`ARCH-DOM-023`、`ARCH-DOM-026` | 约束 C3 checkout substrate、获取溯源与 C6 创建组合职责边界及零机器路径持久化 | **无差额（`no_change`）**：改动完全收敛于既有 C3/C6 运行时内部实现，领域 owner、单写关系与公共契约不变，且按首因注意力原则不写入运行时批次细节 |
| `docs/architecture/06-governance/change-contract.md` | `guru-trellis-architecture-change-contract-v1` | 约束 Planning 两目的独立架构评估与 `no_architecture_impact` 判定边界 | **无差额（`no_change`）**：候选符合 `no_architecture_impact` 轻量路径，无需新增 contribution 或 ADR |
| `docs/requirements/README.md`、`docs/design/README.md`、`docs/test/README.md` | `guru-trellis-rdt` | 核验仓库级需求/设计/测试 SSOT 是否受内部子进程批量收敛影响 | **无差额（`no_docs_update_needed`）**：公开 Skill 输入/输出、阶段语义与外部可观察业务契约均保持等价（与 `#1036` 一致） |
