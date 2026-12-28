# 修复多工作树仓库中 guru-create-task 在筛选分支前逐个扫描完整工作区的问题（Delivery D1）实施与验证计划

## 1. 输入与引用

### 1.1 规划与范围输入

- **整体 `accepted_scope`**：`.trellis/tasks/12-28-1056-checkout-discovery-scan/prd.md`（`revision: "sha256:71d48537d6990df101be98300cb75279b87fea8ae02bcc8ab49b3ab097b3f916"`，`anchors: ["AC1", "AC2", "AC3"]`）。
- **本切片 PRD 与唯一来源设计处置**：`deliveries/ca2ce62c-76b1-4dcb-8178-1c9b112ebfe6/prd.md`、`deliveries/ca2ce62c-76b1-4dcb-8178-1c9b112ebfe6/design.md`（第 3 节 `DC-01`–`DC-09` 唯一处置矩阵）。
- **前置架构候选评估**：`guru-maintain-architecture-baseline:delivery_task_impact_sync(stage=planning, planning_purpose=candidate_assessment)` 已返回 `baseline_current`（`impact_kind="no_architecture_impact"`）。
- **本批起点**：首次切片 D1（无前序 Delivery），开发基线 `B = ef708d455f4fe0d33b2c97a2d7a17aa9d68863f6`（`main`），任务工作树 `/Users/wumengye/Documents/GoProjects/guru-trellis-worktrees/1056-checkout-discovery-scan`（分支 `fix/1056-checkout-discovery-scan`）。

### 1.2 实施与检查必须实际加载的规范引用

| 规范路径 | 具体章节 | 用途 |
| --- | --- | --- |
| `.trellis/spec/workflow/clear-technical-writing.md` | 全文（`GTW-001`–`GTW-012`） | 代码注释、`validation.md`、提交说明与 PR 正文的清晰准确表达及证据分层 |
| `.trellis/spec/workflow/clean-design-and-anti-defensive-policy.md` | 全文（第 1–3 节） | 执行 6 项正向要求与 9 类负向信号四层边界（零开关、零锁、零缓存真值、零配额、零伪安全机制） |
| `.trellis/spec/workflow/quality-guidelines.md` | `## Test And Validation Value`（含第 5 条核心分支反证检查）及 `## Validation Scope Ownership`、`## Python Syntax Check` | 指导行为驱动断言、每个核心改动分支的失败反证、本仓最小可靠验证范围与内存语法检查 |
| `.trellis/guru-team/skills/packages/guru-review-change/references/review-method.md` | `## Validation and consumption` 及三视角审查方法 | 核验 `git_facts` 输出帧校验与 `checkout_resolution` / `checkout_acquisition` 消费规则一致 |
| `.trellis/guru-team/skills/packages/guru-maintain-architecture-baseline/references/adopted-mechanism-review.md` | 第 2 节直接完成路径与额外机制默认不可准入规则 | 确保单次调用栈参数透传为最短直接路径，不引入持久化或协调开销 |
| `.trellis/guru-team/skills/packages/guru-author-task-plan/references/planning-body.md` 及 `templates/delivery-{prd,design,implement}.md` | 全文 | 保持实施、自检与提交后独立审查对规划契约的完整承接 |

## 2. 有依赖顺序的步骤与文件责任

每次文件写入或编辑前，先在任务工作树执行 `.trellis/guru-team/scripts/bash/check-task-checkout-boundary.sh --json --task .trellis/tasks/12-28-1056-checkout-discovery-scan` 确认边界正常。

| 步骤 ID | 前置依赖 | 责任模块 / Owner | 实际文件 | 具体改动行为与可审核产物 | 完成观察 |
| --- | --- | --- | --- | --- | --- |
| `Step 1` | Delivery Activation（`implementing`） | Phase 2 实施协调者（观测基线采集） | `.trellis/.runtime/guru-team/evidence/1056-checkout-discovery-scan/baseline-benchmark.json`（gitignored 运行时证据） | 在独立临时多工作树 Git 夹具（含多个无关脏工作树与游离工作树）上记录修改前 `discover_validate_classify` 与 `guru-create-task`（`provision_linked_worktree:new_branch`）的 Git 子进程调用分布与耗时基线 | 获得可复现的修改前子进程计数与本地耗时观测数据，且零仓库受跟踪文件变更 |
| `Step 2` | `Step 1` | C3 工具层（`ARCH-DOM-022`） | `trellis/skills/guru-team/runtime/task_lifecycle/git_facts.py` | 1) `inspect_repository` 合并为单次 3 行 `rev-parse`（不查 `HEAD`，`splitlines()` 校验 `len == 3 and all(rows)`）；2) `inspect_registered_worktree` 合并为单次 6 行 `rev-parse`（`HEAD^{commit}` 在 `--symbolic-full-name HEAD --` 前，校验 `len == 6 and rows[5] == "--" and all(rows[:5])` 及 `Path(top).resolve() == registration.path.resolve()`，`symbolic == "HEAD"` -> `None`），按 `registrations` 与 `include_dirty` 按需执行；3) 新增并导出 `populate_worktree_dirty_paths(facts)`；4) `discover_worktree_facts(repository, *, include_dirty: bool = True)` 单次列举并透传 `registrations` 与 `include_dirty` | `git_facts.py` 语法与导入正常，不含任何退役映射字面片段 |
| `Step 3` | `Step 2` | C3 领域层与事务/C6 编排层（`ARCH-DOM-022/023/026`） | `trellis/skills/guru-team/runtime/task_lifecycle/checkout_resolution.py`、`checkout_acquisition.py`、`composition.py`、`trellis/skills/guru-team/packages/guru-create-task/runtime/invoke.py` | 1) `checkout_resolution.py` 实现 `_evaluate_candidate(..., populate_dirty_on_demand)`、`discover_validate_classify` 两阶段按需脏检、保持 `validate_candidate` 纯判定不变、收敛 `_fresh_explicit_candidate` 本仓注册表复用与 `foreign` 单目标 `include_dirty=False` 探测；2) `checkout_acquisition.py:_rollback_created` 单次读取 `registrations` 并显式传 `include_dirty=True`；3) `composition.py:_created_checkout` 与 `guru-create-task/runtime/invoke.py:_recover_acquired` 单次读取 `registrations` 并显式传 `include_dirty=False` | 5 个 canonical 运行时文件全部满足 `DC-01`–`DC-09` 且静态护栏（无 `clean_required`、无退役映射字面片段）保持通过 |
| `Step 4` | `Step 3` | C3/C6 测试套件 | `trellis/skills/guru-team/runtime/task_lifecycle/tests/test_checkout_substrate.py`、`test_composition.py`、`trellis/skills/guru-team/packages/guru-create-task/tests/test_contract.py` | 补充多工作树确定性 Git 子进程计数断言（覆盖 `discover_worktree_facts(include_dirty=False)`、`discover_validate_classify`、`foreign` 单点探测、`_rollback_created`、`guru-create-task` 四种获取路由/处置与 `recover_created_task_result`）及边界协议回归（同名 `HEAD` 文件、首尾空格工作树目录名、unborn 仓库、嵌套子目录丢失 `.git` 的目标/非目标分支分类、目标分支按需 `git status` 失败 `authority_conflict`、新建工作树变脏回滚保留、`validate_candidate` 兼容），并在同夹具采集修改后子进程计数与耗时对照 | 全部新增与既有单元测试（含 `guru-bind-task-session`、`guru-ensure-task-checkout`）通过，获得完整前后对照数据 |
| `Step 5` | `Step 4` | 受管投影同步与工程自检（`guru-upgrade-tools`） | `.trellis/guru-team/**`（受管同步产物）、`.trellis/tasks/12-28-1056-checkout-discovery-scan/deliveries/ca2ce62c-76b1-4dcb-8178-1c9b112ebfe6/validation.md` | 使用 `trellis/skills/guru-team/packages/guru-upgrade-tools`（`profile="install"`, `source_mode="local_candidate"`）将 canonical 变更同步至当前工作树 `.trellis/guru-team/`，运行双模式包校验、overlay 漂移检查、上游权属检查、Python 内存语法编译与零文档膨胀检查，编写精炼 `validation.md` 并完成 Phase 2.2 三问工程自检 | canonical 与 installed 受管投影一致、零 `.new`/`.bak`、`SKILL.md` / `.trellis/workflow.md` / `docs/**` 零 diff，具备进入 Phase 3.4 `guru-create-task-commit` 的完整工程证据 |

本切片无临时限制，无需后继 Delivery 解除限制或补充迁移。

## 3. 验证入口、输入与预期观察

按依赖顺序执行以下验证（原始详细输出存至 `.trellis/.runtime/guru-team/evidence/1056-checkout-discovery-scan/`，不在规划文档预填通过结论）：

1. **`V1` C3/C6 核心基板与组合回归 + 确定性子进程计数验证**（对应 `design.md` `V1`/`V2`、`AC1`/`AC2`）：
   - 命令：`python3 -m unittest discover -s trellis/skills/guru-team/runtime/task_lifecycle/tests -p 'test_*.py'`
   - 预期观察：`test_checkout_substrate.py`、`test_composition.py` 等全部用例通过；其中多工作树子进程计数用例精确断言 `1` 次 `worktree list`、每工作树 `1` 次 `rev-parse`、非目标/游离工作树 `0` 次 `status`，且全部 `rev-parse` 边界协议、闭合分类、按需 `status` 失败 `authority_conflict`、回滚保护与静态护栏通过。
2. **`V2` `guru-create-task` 与关联生命周期包契约回归**（对应 `design.md` `V1`/`V2`、`AC1`/`AC2`）：
   - 命令：`python3 -m unittest discover -s trellis/skills/guru-team/packages/guru-create-task/tests -p 'test_*.py' && python3 -m unittest discover -s trellis/skills/guru-team/packages/guru-bind-task-session/tests -p 'test_*.py' && python3 -m unittest discover -s trellis/skills/guru-team/packages/guru-ensure-task-checkout/tests -p 'test_*.py' && python3 -m unittest discover -s trellis/skills/guru-team/packages/guru-reactivate-task/tests -p 'test_*.py' && python3 -m unittest discover -s trellis/skills/guru-team/packages/guru-rebind-task-branch/tests -p 'test_*.py'`
   - 预期观察：覆盖 `provision_linked_worktree`（`new_branch`、`existing_branch`、`existing_checkout`）、`adopt_invocation_checkout`、`recover_created_task_result` 的多工作树确定性子进程计数断言与既有外部调用方兼容回归全部通过。
3. **`V3` 同规模多工作树优化前后对照观测**（对应 `design.md` `V3`、`AC1` 支撑证据）：
   - 入口：在隔离临时目录构造含多个无关脏工作树与游离工作树的同规模真实 Git 夹具，采集 `Step 1`（修改前）与 `Step 4`（修改后）`guru-create-task` / `acquire_checkout` 的 Git 子进程分布与本地耗时。
   - 预期观察：`git status` 由全工作树线性扫描降至仅新建目标工作树 `1` 次，`git worktree list` 消除按工作树重复列举，每工作树基础元数据合并为 `1` 次 `rev-parse`；如实记录前后子进程分布与耗时并区分 `#1036` 与 `#1056`。
4. **`V4` 受管投影同步、零文档膨胀与仓库门禁**（对应 `design.md` `V4`、`AC3`）：
   - 命令：完成 `guru-upgrade-tools`（`local_candidate`）同步后依次执行：
     - `bash .trellis/guru-team/scripts/bash/check-skill-packages.sh --json --mode source`
     - `bash .trellis/guru-team/scripts/bash/check-skill-packages.sh --json --mode installed`
     - `bash trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh`
     - `bash trellis/presets/guru-team/scripts/bash/check-upstream-ownership.sh --repo . --json`
     - `quality-guidelines.md#python-syntax-check` 规定的 `compile(..., dont_inherit=True)` 内存语法检查（不使用 `py_compile` / `compileall` 避免生成未跟踪字节码）
     - `python3 .trellis/scripts/task.py validate --task .trellis/tasks/12-28-1056-checkout-discovery-scan`、`git diff --check`、全工作树 `.new`/`.bak` 扫描及 `SKILL.md` / `.trellis/workflow.md` / `docs/**` 零变更核验。
   - 预期观察：全部校验返回 `0` 且无漂移、无 sidecar、无长上下文文档膨胀。
5. **明确未验证边界**：
   - 完整多平台 Throwaway 安装矩阵按 `.trellis/spec/workflow/quality-guidelines.md#validation-scope-ownership` 归专门兼容性/Release Gate Issue 承担，不在本单扩张执行。
   - 远端 GitHub Actions CI 在 Phase 3.6 `guru-publish-task-delivery` 推送并创建/就绪 PR 后通过 `gh pr checks --repo castbox/guru-trellis` 实时核验。

## 4. 停止条件与适用回退点

- **依赖或边界异常停点**：若 `check-task-checkout-boundary.sh` 失败，立即停止写入并按原 `guru-ensure-task-checkout` / `guru-bind-task-session` 诊断，不手工改写映射；若实施中发现超出本批准规划的废弃资产、兼容性需求或架构边界变化，在编辑或加测试前立即停止，按 `.trellis/workflow.md` §2.1 执行 qualifier 与 `implementation_discovery` 路由；若 `guru-upgrade-tools` 报告未解决冲突或 `.new`/`.bak` sidecar，停止在 `guru-upgrade-tools` 门禁按原 owner 排查，绝不手工覆盖 `.trellis/guru-team/`。
- **本地回退点**：Phase 2 全部修改均发生在隔离任务工作树 `fix/1056-checkout-discovery-scan` 内，无数据库迁移、外部配置变更或提前远端发布副作用；在 `guru-create-task-commit` 前可直接针对具体受影响文件在工作树内修正重跑受影响测试。
- **证据充分停止条件**：当 `V1`–`V4` 全部通过且每个核心改动分支均有对应入口测试反证覆盖时，即停止追加重复红绿回退或额外基准实验。

## 5. Delivery Policy（唯一）

- **Selected Policy**：`full`
- **`task_scope`**：
  1. 收敛 `git_facts.py`、`checkout_resolution.py`、`checkout_acquisition.py`、`composition.py` 与 `packages/guru-create-task/runtime/invoke.py` 的同轮工作树注册表复用、单次 `rev-parse` 元数据查询与两阶段按需脏状态读取（`R1`–`R3`）。
  2. 补齐真实多工作树确定性 Git 子进程计数断言、边界协议与有界回滚回归测试，并记录优化前后对照观测（`AC1`、`AC2`）。
  3. 完成 canonical 至 `.trellis/guru-team/` 受管同步与双模式包/漂移门禁验证，保持公共 Skill 接口、`SKILL.md` 与架构基线/RDT 零膨胀（`R4`、`AC3`）。
- **`delivery_slice`**：本切片（Delivery D1，`ca2ce62c-76b1-4dcb-8178-1c9b112ebfe6`）一次性完整交付上述全部 `task_scope`（覆盖 `AC1`、`AC2`、`AC3`）；本任务仅优化本仓内部 Python 运行时子进程采集，不新增或变更任何跨仓/客户端消费的 `.proto` / OpenAPI 对外接口。
- **`remaining_work`**：`[]`（无延期至后继切片的剩余开发或文档迁移工作）。
- **`independent_delivery_conditions`**：
  1. `V1`、`V2` 全部单元与跨包契约回归通过，确定性子进程计数断言与闭合错误/回滚行为成立；
  2. `V3` 同规模多工作树前后对照事实已记录于 `validation.md` 与 PR 说明；
  3. `V4` canonical 与 `.trellis/guru-team/` 受管安装投影同步一致，全部包/漂移/语法检查及提交后独立 `guru-review-branch` 通过。
- **`validation_boundaries`**：本地真实多工作树 Git 夹具回归、前后子进程/耗时观测、源码与安装双模式受管门禁及 PR GitHub Actions CI 在本切片内验证；完整多平台 Throwaway 安装矩阵不在本普通缺陷 Issue 范围内；单次 Delivery PR 合并不等同于整项 Task Completion，合并后仍由 `guru-review-task-completion` 独立裁决整体完成状态。
- **`remaining_work_owner`**：`guru-review-task-completion`（本切片无剩余未分配开发切片，合并后由 Completion owner 核验全量 `accepted_scope` 与归档收尾前置）。

## 6. Docs SSOT Plan（唯一）

- **Selected Strategy**：`no_docs_update_needed`
- **依据与本轮差额**：
  - **Requirements / Design / Test SSOT**（`docs/requirements/README.md`、`docs/design/README.md`、`docs/test/README.md`，原维护 owner `guru-maintain-requirements-design-test-ssot`）：本切片不改变任何公共 Skill 的 `interface.json`、输入/输出 JSON Schema、typed exits 或用户可观察的生命周期规则，外部行为契约无差额。
  - **Architecture Baseline**（`docs/architecture/README.md`、`docs/architecture/00-foundation/design-constitution.md`、`docs/architecture/03-domains/ownership.md` `ARCH-DOM-022/023/026`、`docs/architecture/06-governance/change-contract.md`，原维护 owner `guru-maintain-architecture-baseline`）：独立 `candidate_assessment` 已判定 `no_architecture_impact`；所有优化均保持单次函数调用栈局部，且按长上下文首因注意力保护要求不向 `SKILL.md` 或架构基线写入运行时子进程细节或批次流水账，因此无需创建 task-owned contribution、ADR 或执行 Phase 2 `final_integration` 晋升写入。
- **直接消费者与核验时点**：Phase 3.5 提交后独立 `guru-review-branch`（含 `stage=branch_review` 架构评估）与 Phase 3.6 `guru-publish-task-delivery`（含 `stage=publication` 架构资格检查）核验候选 diff 确实满足 `no_change` / `no_docs_update_needed`。
