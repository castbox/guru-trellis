## T944：续跑调用方收敛与定向验证

覆盖 [R944](../../requirements/current/task-delivery-lifecycle.md#r944标准续跑调用方收敛与同会话共享合同复用) 与 [D944](../../design/current/task-delivery-lifecycle.md#d944调用方收敛至-899-只读入口与单向阅读职责)。

| 场景 → 要求 / 设计 | 真实入口与输入 | 观察结果与边界 |
| --- | --- | --- |
| T944-01 → R944-01/02、D944-01 | `trellis/skills/guru-team/tests/test_active_task_continuation_integration.py`（真实上游 `inject-workflow-state.py` 与 `get_context.py`）及 `trellis/presets/guru-team/scripts/python/test_clear_technical_writing.py`（全平台安装与 reapply） | 原生 hook 注入包含同会话无变化复用提示、`Load the sole continuation` 与非门禁声明；原生 continuation 提取包含同会话切换 Skill 复用与丢失/新会话重读提示且短读法位于 `clear-technical-writing.md` 之前（4/4 与 1/1 通过）。经核查全仓 41 个 `SKILL.md` 后确认无需批量修改无关 `SKILL.md`。 |
| T944-02 → R944-03/04、D944-02/03 | `trellis/skills/guru-team/tests/test_read_continuation_context.py`、`guru-author-task-plan/tests/test_receiving_session.py`、`guru-bind-task-session/tests/test_contract.py`、`guru-establish-task-branch-binding/tests/test_contract.py` | 真实临时 Git 工作树与已安装 Delivery API 下，已绑定 `no_current_delivery` 跨 checkout 经 `read-continuation-context.sh` 取得 `task_ref`/`checkout_path` 后直进 `guru-create-delivery:delivery_selection` 成功且 `--delivery-record -` 与原生结果一致（10/10 通过）；`#912` 接收会话（10/10）、Bind（3/3）与 Branch（9/9）合同回归全部通过；Bind `SKILL.md` 与 `task-carrier-recovery.md` 均已移除旧 `task.py current --json` / `delivery.py current --json` 双命令拼接。 |
| T944-03 → 全部、D944 | `guru-upgrade-tools`（`install` + `local_candidate`）同步后执行 `check-skill-packages.sh --mode source/installed`、`check-upstream-ownership.sh`、`check-dogfood-overlay-drift.sh`、`git diff --check` | source/installed 包校验、所有权与 4 平台 dogfood 漂移全部通过，零 `.new`/`.bak` 残留。 |

未验证边界：本次同步采用 `local_candidate`（`unverified=[formal_fork_source_lock]`），不扩展为完整多平台 Throwaway installer、升级或 Release 矩阵，也不为本项重跑整套多代理独立审查流水线或采集跨宿主长期节省比例。
