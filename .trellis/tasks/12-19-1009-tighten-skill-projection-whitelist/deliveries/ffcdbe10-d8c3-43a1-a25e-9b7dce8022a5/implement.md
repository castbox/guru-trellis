# Delivery D2（gen 1）：修复 Issue #1009 合并后评审 8 项回归与残留实施与验证计划

## 1. 输入与引用

- **整体范围**：`.trellis/tasks/12-19-1009-tighten-skill-projection-whitelist/prd.md`
- **本批 PRD 与 Design**：`deliveries/ffcdbe10-d8c3-43a1-a25e-9b7dce8022a5/{prd.md,design.md}`
- **Architecture 候选结论**：独立 `candidate_assessment` 返回 `baseline_current` / `no_architecture_impact`（遵循 `ARCH-INT-006`、`ARCH-INT-012`、`ADR-SKILL-PROJECTION-WHITELIST`）
- **起点**：`main` 基线 `2222c7cca43432f819ed2842f916dbe4b4a860ca`，隔离 worktree `/Users/wumengye/Documents/GoProjects/guru-trellis-worktrees/12-20-1009-skill-projection-whitelist-gen1`

## 2. 有依赖顺序的步骤与文件责任

| 步骤 ID | 前置依赖 | 责任模块与文件 | 改动行为 | 完成观察 |
| --- | --- | --- | --- | --- |
| `S1` | 无 | `trellis/skills/guru-team/runtime/installed.py`、`trellis/skills/guru-team/runtime/validate.py` | `filter_platform_public_files` 先调用 `filter_installed_package_files` 并用 `isinstance` 安全提取 `wrapper`；内联删除无外部调用的 `public_files`；已安装残留校验收紧为 `skills_root / "adapters"`；`validate.py` `platform_root` 分支显式拒绝 symlink、非白名单顶层目录与空禁用目录 | `check-skill-packages.sh --mode source` 通过，无外部引用残留 |
| `S2` | `S1` | `trellis/skills/guru-team/packages/guru-verify-extension-installation/runtime/owner.py`、`tests/test_contract.py` | `extension_verification_installed_asset_facts()` 复用 `filter_installed_package_files(package_source_root, package_sources)`；补充含 `evals/` 与 `tests/` 目录的回归单测 | `guru-verify-extension-installation/tests/test_contract.py` 全绿 |
| `S3` | `S1` | `trellis/skills/guru-team/adapters/eval/{delivery_production.py,production_fixtures.py,archived_fixtures.py,check_legacy_fixture.py,branch_authoring.py,eval_support.py,run_stage_result_chain.py,shared.sh,codex.sh,claude.sh,cursor.sh}`、`trellis/skills/guru-team/runtime/eval_runner.py` 及对应单测 | 移除 staging 模块对已安装 `evals/evals.json` 的读取；`check_legacy_fixture.py` 与 `branch_authoring.py` 改读源码包夹具；4 个 `.sh` wrapper 删除已安装回退分支；`run_stage_result_chain.py` 移除 `--mode installed`；`eval_runner.py` 与 `eval_support.py` 复用 `runtime.installed` 常量；补充生产 staging 回归用例 | `adapters/eval/` 单测与 `verify_throwaway_python_routing.py check-inventory` 全绿 |
| `S4` | `S1` | `trellis/presets/guru-team/scripts/python/{test_preset_transaction_installer.py,test_verify_trellis_upgrade_contract.py,test_public_skill_examples.py}` | 修复 `assert_stage0_contract_state` 平台白名单断言；修复 `test_capability_projection_is_compact_and_complete` 的 `skill_package_files_and_modes` 断言；补强 `_run_installed_smokes` 实际调用次数断言与 `MatrixError` 负例；在 `test_public_skill_examples.py` 补齐嵌套 `tests/`/`evals/`、symlink、空禁用目录、`wrapper: null` 与 `skills/adapters` 回归用例 | `test_preset_transaction_installer.py`、`test_public_skill_examples.py` 与目标 upgrade contract 用例全绿 |
| `S5` | `S1`–`S4` | 本仓 dogfood 副本（`.trellis/guru-team/` 等） | 通过 `guru-upgrade-tools` 同步本仓 dogfood，运行 `V-R1`–`V-R5` 全套验证 | `check-dogfood-overlay-drift.sh` 零漂移，`V-R1`–`V-R5` 全绿 |

## 3. 验证入口、输入与预期观察

| 验证 ID | 对应设计 / AC | 实际命令 / 入口 | 预期观察 | 未验证边界 |
| --- | --- | --- | --- | --- |
| `V-R1` | `design.md` §8 / `AC-R1` | 运行 `guru-verify-extension-installation/tests/test_contract.py` | 含 `evals/` + `tests/` 新用例在内全量通过 | 单包契约单测，不跑完整多平台矩阵 |
| `V-R2` | `design.md` §8 / `AC-R2` | 运行 `adapters/eval/` 受影响测试（含新增生产 staging 回归测试）、`verify_throwaway_python_routing.py check-inventory`、`discover-skill-evals.sh --mode source`、`run-skill-evals.sh --mode source` 及 `run_stage_result_chain.py --mode installed` 负例 | 全部通过且 `--mode installed` 被拒绝 | 不调用真实外部 LLM API |
| `V-R3` | `design.md` §8 / `AC-R3` | 设定真实 `GURU_UPSTREAM_DELIVERY_SCRIPTS` 运行 `test_preset_transaction_installer.py` 全量测试，以及 `test_verify_trellis_upgrade_contract.py` 目标用例（含新增 `MatrixError` 负例与 `skill_package_files_and_modes` 核验） | 全部目标用例通过（保留第 1957 行历史遗留未越界修改） | 不改动无关历史失败断言 |
| `V-R4` | `design.md` §8 / `AC-R4` | 运行 `test_public_skill_examples.py`、`test_skill_packages.py`、`test_apply_guru_team_trellis_preset.py`、`test_dogfood_platform_selection.py`、`test_bytecode_hygiene.py` | 全部通过，覆盖 `P2-1`/`P3-1` 所有新增正负用例 | 定向回归测试 |
| `V-R5` | `design.md` §8 / `AC-R4` | 运行 `guru-upgrade-tools` dogfood 同步、`check-dogfood-overlay-drift.sh`、`validate_upstream_ownership.py`、`check-skill-packages.sh`（`source` + `installed`）、`verify-managed-python-runtime.sh` | dogfood 零漂移，全部门禁通过，零 `.pyc`/`.pyo` 残留 | 不扩张完整多平台 Throwaway 矩阵 |

## 4. 停止条件与适用回退点

- 若 `V-R1`–`V-R5` 任一验证失败，定位根因并修复，不得放宽断言碰绿。
- 若发现超出 Issue #1009 `accepted_scope` 的新需求分歧，停止并回原 `guru-clarify-requirements`。
- 本批仅在独立 worktree 分支执行本地代码与 dogfood 变更，无外部数据库或线上发布副作用，失败可在本地分支直接修正。

## 5. Delivery Policy（唯一）

- **Selected Policy**：`full`
- **覆盖范围**：一次性修复合并后独立评审提出的全部 8 项 Findings（`P1-1`–`P1-4`、`P2-1`–`P2-3`、`P3-1`），无剩余 gen 1 切片。
- **完成条件**：`V-R1`–`V-R5` 全绿 → `TaskCommit` 形成固定候选 → 独立 Branch Review 通过 → Publication 发布 PR 并合并至 `main` → gen 1 Completion、Closure、Finish 与 Cleanup 全流程完成。

## 6. Docs SSOT Plan（唯一）

- **Selected Strategy**：`no_docs_update_needed`
- **依据**：独立 `candidate_assessment` 已判定 `no_architecture_impact`；`docs/architecture/04-integrations/distribution.md`、`docs/architecture/adr/skill-projection-whitelist.md`、`docs/requirements/current/codex-skill-distribution.md` 与受管 Spec 已在 D1 中完整更新，本批仅将遗漏消费者、验证脚本与测试对齐至既有权威合同。
