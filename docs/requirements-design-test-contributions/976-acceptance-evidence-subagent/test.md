# Issue #976 测试增量与定向工程观察

适用起点 `origin/main@cec9945db1194a4453a6c8d672c972aced066658`，对应 `R976-01..03` 与 `D976-01..02`。

## T976-01 / SC976-GUIDELINES：规范完整性与去重审核

- **入口与输入**：通读 `trellis/presets/guru-team/spec/workflow/quality-guidelines.md`、`trellis/presets/guru-team/spec/workflow/workflow-contract.md`、`trellis/workflows/guru-team/workflow.md` 完整 diff 与邻近上下文，对照 Issue `#976`、`#735`/`#747`/`#779`/`#826`/`#945`、`clear-technical-writing.md` 与 `review-sufficiency.md`。
- **预期与观察**：三项约定完整准确，与 `#779`/`#945` 无重复或口径冲突，未引入重跑预算、轮询阶梯、并发排他锁、具体栈预检兜底或新增 Skill/DTO/生命周期阶段。自检完成；最终语义放行由提交后独立 `guru-review-branch` 审核判断。

## T976-02 / SC976-DISTRIBUTION：分发、4 平台投影、reapply/drift 与 sidecar 验证

- **同步与校验命令（均在隔离 worktree 执行）**：
  1. `guru-upgrade-tools`（`install` + `local_candidate`，匹配本地 `0.7.0-castbox.6` CLI/Core `51c4adcfa9358bc0994bd42258fae6fb8a67c222`）：返回 `tools_upgraded`（`installed_version=0.7.0-guru.14`，`unverified=[formal_fork_source_lock]`）。
  2. `cmp` 校验 3 对 canonical 与 `.trellis/` dogfood 文件：全部字节一致（`CMP_ALL_IDENTICAL`）。
  3. 递归扫描 `.new` / `.bak` sidecar：零残留。
  4. `check-skill-packages.sh --json --mode source` 与 `--mode installed`：均 `passed`（41 active packages、122 commands、`selected_platforms=["antigravity","claude","codex","cursor"]`、0 conflicts、0 sidecars）。
  5. `check-upstream-ownership.sh --repo . --json` 与 `check-dogfood-overlay-drift.sh --repo .`：均通过（`status=ok`，4 默认平台投影与 managed specs 无漂移）。
  6. 定向 Python 单元测试（24/24 通过）：`test_dogfood_platform_selection.py`、`test_upstream_ownership.py`（含托管 Python 下的 `jsonschema` 用例）、`test_tools_only_installer.py` 及 `test_clear_technical_writing.py`（完整安装与 reapply 85.577s `OK`）。
- **未验证边界**：本次为普通规范变更，未执行完整多平台 Throwaway installer / 升级 / Release 矩阵；工具同步采用 `local_candidate`（`formal_fork_source_lock` 未验）；未执行真实多平台端到端 Agent 行为对照实验。
