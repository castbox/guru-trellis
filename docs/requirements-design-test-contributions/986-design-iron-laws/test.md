# #986 跨技术栈正负向设计铁律与注意力瘦身验证策略与实际观察

适用起点：`main@b87c24257461109d611225a2159049a0890bf759`。
承接 [Requirements](requirements.md) `R986-01..R986-04` 与 [Design](design.md) `D986-01..D986-04`，整合目标为 `docs/test/current/{issue-content.md,behavior-validation-method.md,qualifier-applicability.md}`。

## 验证策略表

| Identity / 对应 | 验证入口、范围与可观察断言 |
| --- | --- |
| `T986-01 / SC986-CLEAN-ISSUE` → `R986-01 / D986-01` | 运行 `guru-create-issue`、`guru-clarify-requirements`、`guru-review-change-request` 全量包测试、`test_stage0_fixtures.py` 与 `test_issue_content_distribution.py`（22 声明平台真实 writer/reapply），验证 `issue-content.md` 及三入口首尾铁律、相对链接、`semantic-retrieval.md` 归属与首个 Python 示例块契约完整保持。 |
| `T986-02 / SC986-CLEAN-POLICY-AND-WRITING` → `R986-02 / D986-02` | 运行 `test_clear_technical_writing.py`、`test_review_sufficiency_distribution.py`（含新增 `clean-design-and-anti-defensive-policy.md` 与 `quality-guidelines-historical.md` 字节一致性与受管哈希断言）、`test_bytecode_hygiene.py`、`test_434_workflow_prose.py` `quality-guidelines` 专项测试，验证 `GTW-001`–`GTW-012` 语义完整、新受管规范 22 平台分发闭环与有界小节读取规则。 |
| `T986-03 / SC986-PLANNING-ARCH-TASKFREE` → `R986-03 / D986-03` | 运行 `guru-author-task-plan`、`guru-approve-task-plan`、`guru-maintain-architecture-baseline`、`guru-execute-task-free-change`、`guru-review-change` 包测试与 `test_planning_body_distribution.py`（22 声明平台真实 writer/reapply），验证规划正文/设计模板、独立架构评估、规划审批与 Task-free 热区铁律及跨包 `#adopted-mechanism-review` 链接可达。 |
| `T986-04 / SC986-ATTENTION-ADOPTION` → `R986-04 / D986-04` | 使用锁定 `castbox/Trellis@d58304c6617ef5e5fbf4fc1509decaf2c5ca3cb9` 的隔离构建执行 `guru-upgrade-tools`（`install` + `local_candidate`），核验 `tools_upgraded`、`check-dogfood-overlay-drift.sh`、`check-upstream-ownership.sh`、`runtime.validate`（`source`/`installed`）、`verify_dogfood_platform_selection.py`、`verify_dogfood_upstream_projection.py`、`test_delivery_contract_graph.py`、`test_tools_only_installer.py`、`test_preset_transaction_installer.py`、零 `.new`/`.bak` sidecar、18 个常规必读文件行数净缩减对比与 `git diff --check`。 |

## 实际执行观察（观察截止：提交前工程验证，隔离工作树 `feat/986-design-iron-laws`）

- **受管同步与平台投影一致性（`T986-04`）**：
  - 使用隔离构建 `castbox/Trellis@d58304c6617ef5e5fbf4fc1509decaf2c5ca3cb9`（两共享主 checkout 保持 0 修改）运行 `guru-upgrade-tools` `preview -> prepare -> invoke`，正式返回 `{"exit_id":"tools_upgraded","installed_version":"0.7.0-guru.14","recovery_ref":"8fceb273-472a-41bd-b9e4-73bdcddf97b5","unverified":["formal_fork_source_lock"]}`。
  - `compiled_python_files: 807` 内存语法检查通过；`check-dogfood-overlay-drift.sh --repo .`（`status=ok`）、`check-upstream-ownership.sh --repo . --json`（`status=ok, errors=[]`）、`verify_dogfood_platform_selection.py`（`status=ok`，4 默认平台 `antigravity`/`claude`/`codex`/`cursor`）、`verify_dogfood_upstream_projection.py`（`status=ok`，204 文件 `errors=[]`）全部通过；递归 `.new`/`.bak` 扫描为 `0`。
  - `runtime.validate --mode source --json`（41 active packages, 122 commands, `status=passed`）与 `runtime.validate --mode installed --json`（9,909 managed files, `conflict_count=0`, `sidecar_count=0`, `status=passed`）全部通过。
- **22 平台真实分发与预设安装回归（`T986-01`、`T986-02`、`T986-03`、`T986-04`）**：
  - `test_clear_technical_writing.py`：`Ran 1 test in 88.253s — OK`。
  - `test_review_sufficiency_distribution.py`（含 `clean-design-and-anti-defensive-policy.md` 与 `quality-guidelines-historical.md` 受管投影与哈希校验）：`Ran 1 test in 29.837s — OK`。
  - `test_issue_content_distribution.py`：`Ran 1 test in 89.900s — OK`。
  - `test_planning_body_distribution.py`：`Ran 1 test in 91.691s — OK`。
  - `test_tools_only_installer.py`（3/3 `OK`）、`test_bytecode_hygiene.py` 文档内存编译校验（3/3 适用项 `OK`）、`test_preset_transaction_installer.py` 新装与重应用规范闭合（15/16 `OK`，1 项为未触碰的历史 `production-current-5.0.json` 与 `manifest-6.0` 存量差异）。
- **包合同与共享图回归（`T986-01`、`T986-03`、`T986-04`）**：
  - `guru-create-issue`（18/18 `OK`）、`guru-clarify-requirements`（39/39 `OK`）、`guru-review-change-request`（27/27 `OK`）、`guru-author-task-plan`（22/22 `OK`）、`guru-approve-task-plan`（33/34 `OK`，1 项为未触碰的 `workflow.md` 存量文本断言）、`guru-maintain-architecture-baseline`（57/57 `OK`）、`guru-execute-task-free-change`（11/11 `OK`）、`guru-review-change`（16/16 `OK`）、`test_stage0_fixtures.py`（10/10 `OK`）、`test_delivery_contract_graph.py`（`OK`）、`test_434_workflow_prose.py` `quality-guidelines` 专项（3/3 `OK`）通过。
- **注意力瘦身量化观察与格式检查（`T986-02`、`T986-04`）**：
  - 18 个原常规必读 Markdown 文件总行数由 **7,219 行收敛至 5,887 行（净减 1,332 行，-18.5%）**：其中 `clear-technical-writing.md` 212 → 67（-145 行 / -68.4%），`guru-clarify-requirements/SKILL.md` 354 → 152（-202 行），`guru-maintain-architecture-baseline/SKILL.md` 291 → 128（-163 行），`guru-approve-task-plan/SKILL.md` 277 → 124（-153 行），`guru-review-change-request/SKILL.md` 187 → 121（-66 行），`guru-create-issue/SKILL.md` 142 → 106（-36 行），`issue-content.md` 100 → 65（-35 行），`quality-guidelines.md` 2064 → 1751（-313 行），`guru-maintain-architecture-baseline/references/contract.md` 964 → 846（-118 行）；新增受管规范 `clean-design-and-anti-defensive-policy.md` 仅 31 行，提取按需短参考 `adopted-mechanism-review.md` 仅 88 行。
  - `git diff --check` 与 `task.py validate .trellis/tasks/12-15-986-design-iron-laws`（`implement.jsonl` 8 项、`check.jsonl` 8 项）均通过。

## 未验证边界

- 本轮采用本地未提交 canonical 变更运行 `guru-upgrade-tools`（`local_candidate`），按合同保留 `unverified: ["formal_fork_source_lock"]`。
- 本轮按普通工作流/规范/Skill Issue 验证范围执行定向包测试、22 平台预设 writer/reapply 分发测试与 dogfood 4 默认平台同步，不执行完整多平台 Throwaway 升级/Release 矩阵或外部业务仓库真实生产会话对比（归专门兼容性/Release Gate Issue）。
- 上述提交前工程验证与知识整合（`integrated_pending_review`）不替代 `TaskCommit` 后的独立 `guru-review-branch` 完整范围审核、远端 CI 或整任务 `Task Completion`。
