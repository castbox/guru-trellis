# Delivery D1 工程验证记录（`1056-checkout-discovery-scan`）

## 1. 验证范围与环境

- **任务与切片**：`task_id="1056-checkout-discovery-scan"`，`delivery_id="ca2ce62c-76b1-4dcb-8178-1c9b112ebfe6"`（`Delivery Policy: full`，覆盖 `AC1`、`AC2`、`AC3`）。
- **工作树与开发基线**：`/Users/wumengye/Documents/GoProjects/guru-trellis-worktrees/1056-checkout-discovery-scan`（分支 `fix/1056-checkout-discovery-scan`，`B = ef708d455f4fe0d33b2c97a2d7a17aa9d68863f6`）。
- **原始证据目录**（gitignored）：`.trellis/.runtime/guru-team/evidence/1056-checkout-discovery-scan/{baseline-benchmark.json,after-benchmark.json}`。

## 2. 同规模多工作树优化前后对照观测（`V3`，`N = 30` 存量工作树）

在独立临时目录构造真实 Git 仓库（`1` 个主工作树 + `24` 个无关脏链接工作树［均含已修改跟踪文件与未跟踪目录文件］+ `5` 个游离脏工作树，共 `30` 个存量注册工作树），包装 `runtime.task_lifecycle.git_facts._git` 实测真实子进程调用分布与本地耗时，并显式区分历史 `#1036`（任务身份与分支历史查重）与本单 `#1056`（checkout 发现、获取与复核）：

| 观测阶段 | 指标 | 优化前（`main@ef708d455`） | 优化后（本切片） | 关键收敛事实 |
| --- | --- | --- | --- | --- |
| 单次 `discover_validate_classify`（`#1056` C3 发现与分类） | 总 Git 调用数 | `211` | `31` | 消除按工作树重复列举与非目标脏扫 |
| ↳ 子命令分布 | `worktree list` / `rev-parse` / `symbolic-ref` / `status` | `31` / `120` / `30` / `30` | `1` / `30` / `0` / `0` | 非目标分支与游离工作树 `status` 降至 `0` |
| ↳ 本地耗时（观测值） | `elapsed_ms` | `2938.94 ms` | `413.94 ms` | 耗时仅作本地支撑证据，不设秒级门禁 |
| `#1036` `prepare_creation_inputs`（身份查重，非 `#1056` 主修改点） | 总 Git 调用数（耗时） | `17`（`237.97 ms`） | `9`（`181.59 ms`） | `inspect_repository` 3 合 1 `rev-parse` 顺带减少 8 次 `rev-parse`，`status` 恒为 `0` |
| `#1056` checkout 获取与创建后复核（`acquire_checkout(new_branch)` + `_created_checkout`，不含 `#1036`） | 总 Git 调用数 | `472` | `79` | 创建前后两轮发现 + 控制态复核全链路收敛 |
| ↳ 子命令分布 | `worktree list` / `rev-parse` / `symbolic-ref` / `status` / `worktree add` | `68` / `277` / `63` / `63` / `1` | `5` / `72` / `0` / `1` / `1` | 创建前 `0` 次 `status`；全流程仅对新建目标工作树执行 `1` 次 `status` |
| ↳ 本地耗时（观测值） | `approx_elapsed_ms` | `7589.29 ms` | `2189.22 ms` | 消除 62 次冗余全工作区 `git status` 与 63 次重复 `worktree list` |
| 完整 `guru-create-task`（`#1036` + `#1056` 合计） | 总 Git 调用数（耗时） | `489`（`7827.26 ms`） | `88`（`2370.81 ms`） | `status` 由 `63` 次降至 `1` 次（仅新建目标工作树） |
| `#1056` `recover_created_task_result`（只读结果恢复） | 总 Git 调用数（耗时） | `44`（`637.93 ms`） | `14`（`345.07 ms`） | `worktree list: 4 -> 2`，`rev-parse: 35 -> 11`，`symbolic-ref: 2 -> 0`，`status: 2 -> 0` |

## 3. 单元、契约与仓库门禁结果（`V1`、`V2`、`V4`）

1. **C3/C6 核心基板回归与确定性子进程断言（`V1`/`V2`）**：
   - 执行受管 Python 运行时 `unittest`（`runtime.task_lifecycle.tests.test_{archive_resume_identity,branch_substrate,checkout_substrate,composition,contracts,control_stores,git_object_reader,identity,lifecycle_helpers}`）：**189 项测试通过（4 项环境跳过）**。
   - 覆盖 `discover_worktree_facts(include_dirty=False|True)`、`discover_validate_classify` 两阶段按需脏检、`validate_candidate` 零子进程纯判定兼容、`status.showUntrackedFiles=invalid` 目标分支按需 `status` 失败 `authority_conflict`（无关分支异常不影响目标解析）、`populate_worktree_dirty_paths` 非 `git_fact_unavailable` 错误直传、工作区同名 `HEAD` 文件、含首尾空格的工作树目录名、unborn 仓库与裸仓、嵌套子目录丢失 `.git` 的目标/非目标分支分类、`select_or_specify(..., explicit_target=...)` 对本仓非目标脏路径（`0` 次 `status`、单次 `registrations` 复用）、本仓目标分支脏路径（按需 `status` 闭合返回 `dirty_checkout`）、本仓目标分支干净路径及 `foreign` 异仓显式路径单点探测（`worktree list` 单次复用且 `0` 次 `status`）、非目标分支异仓注册 Stage 1 `wrong_repository` 阻断、`_rollback_created` 单次 `registrations` 复用计数（`worktree == 2`）与变脏新建工作树保护、`_created_checkout` / `recover_created_control_state` `0` 次 `status` 及两项静态护栏（无 `clean_required`、无退役映射字面片段）。
2. **`guru-create-task` 与关联生命周期包契约回归（`V1`/`V2`）**：
   - `packages/guru-create-task/tests/test_contract.py`：**27 项测试全部通过**（含多工作树下 `adopt_invocation_checkout`、`provision_linked_worktree`［`new_branch`、`existing_branch`、`existing_checkout`］与 `recover_created_task_result` 确定性子进程计数断言）。
   - 关联消费方回归：`guru-bind-task-session`（20 项）、`guru-ensure-task-checkout`（4 项）、`guru-establish-task-branch-binding`（9 项）、`guru-rebind-task-branch`（5 项）、`guru-reactivate-task`（`test_reactivate_contract.py` 12 项、`test_delivery_reactivate.py` 7 项、`test_existing_implementation.py` 非外部候选套件 11 项）全部通过。
3. **受管投影同步与本仓静态/包门禁（`V4`）**：
   - `guru-upgrade-tools`（`profile="install"`, `dependency_mode="local_candidate"`, 搭配 `trellis-source.json` 锁定提交 `313ff7a0f3a3f900d30e417d13d6675225c72c14` 构建）：返回 `exit_id="tools_upgraded"`（`installed_version="0.7.0-guru.17"`, `unverified=["formal_fork_source_lock"]`），精确同步 `.trellis/guru-team/` 5 个运行时文件与 `extension.json`，对 `.trellis/scripts/**`、`AGENTS.md`、`.trellis/workflow.md`、任务与会话状态零改动。
   - `check-skill-packages.sh --json --mode source`：`status="passed"`（`active_packages=41`, `commands=123`, `package_test_count=193`）。
   - `check-skill-packages.sh --json --mode installed`：`status="passed"`（`managed_file_count=3133`, `conflict_count=0`, `sidecar_count=0`, `selected_platforms=["antigravity","claude","codex","cursor"]`）。
   - `check-dogfood-overlay-drift.sh`：`status="ok"`。
   - `check-upstream-ownership.sh --repo . --json`：`status="ok"`（`errors=[]`）。
   - 内存 Python 语法检查（`compile(..., dont_inherit=True)`，`python3 -B`）：**413 个 Guru Python 文件通过**，零 `__pycache__` 字节码生成。
   - `task.py validate`、`git diff --check`、全工作树 `.new`/`.bak` 扫描：全部通过；`SKILL.md`、`.trellis/workflow.md`、`docs/architecture/**` 与 `docs/{requirements,design,test}/**` 零变更。

## 4. 明确未验证边界

- `guru-upgrade-tools` 在本地未提交候选态使用 `dependency_mode="local_candidate"`，按契约标记 `unverified=["formal_fork_source_lock"]`。
- 完整多平台 Throwaway 安装矩阵按 `.trellis/spec/workflow/quality-guidelines.md#validation-scope-ownership` 归专门兼容性/Release Gate Issue 承担，不在本普通缺陷 Issue 扩张执行。
- 远端 GitHub Actions CI 将在 Phase 3.6 `guru-publish-task-delivery` 推送并创建/就绪 PR 后通过 `gh pr checks --repo castbox/guru-trellis` 实时核验。
