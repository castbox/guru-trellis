# D2 更新仓库实际安装到 Guru Trellis v0.7.0-guru.17 设计

## 1. 设计目标、需求承接与内容基线

- **承接需求与 AC**：本批承接 `.trellis/tasks/12-24-release-v0-7-0-guru-17/prd.md` 的 `REQ-04`（D2 实际采用）、`REQ-05`（D2 引用边界）、`AC-03`、`AC-04` 及 D2 `prd.md` 的 `AC-D2-01`–`AC-D2-03`。
- **内容基线**：前序 D1（`2bcd8746-1489-43bc-8925-4dd12bdb9b6f`）已经 PR `#1050` 合入 `main`（合入提交 `84199970812360b768476cbbce71820c585c95b9`）；D2 开发基线为 D1 交付 HEAD `f9b7e274d5f4b22547ba9399d8518684dae69b72`，PR 目标为 `castbox/guru-trellis` `main`。
- **Architecture 结论**：独立 `candidate_assessment` 返回 `baseline_current`（`impact_kind: no_architecture_impact`，`freshness_identity: sha256:6c056800771a6971d3a91de261ebd91727b88fd87c77d794d53aa53ac9673ea0`），符合 `ARCH-INT-014` / `ARCH-INT-015` / `ARCH-INT-050`。

## 2. 当前系统、边界与目标差额

- **前序已实现能力**：D1 已在 `origin/main`（`84199970812360b768476cbbce71820c585c95b9`）交付 `0.7.0-guru.17` 完整 canonical 清单、`guru-upgrade-installation` 源码消费者与公开 README。
- **本批差额**：当前工作树 `.trellis/guru-team/extension.json` 与 `.trellis/guru-team/skills/` 仍停留在 `0.7.0-guru.16`；本批通过 `guru-upgrade-tools`（`dependency_mode=source_locked`）将实际受管安装更新至 `0.7.0-guru.17`（来源 `84199970812360b768476cbbce71820c585c95b9`）。
- **不改边界**：不修改 canonical 源码（`trellis/`）与公开 README；保持 `.trellis/.version` 为 `0.7.0-castbox.6`；保留 `.trellis/tasks/`、历史归档、`.trellis/workspace/`、会话指针及 `.trellis/guru-team/config.yml`。

## 3. 来源设计处置（唯一）

| 来源 locator / 条款 | 原承诺 | 处置 | 具体正文落点 | 理由 | 影响 | 上游处置 |
| --- | --- | --- | --- | --- | --- | --- |
| `.agents/skills/release-guru-trellis-version/references/contract.md#Complete-Source-Before-Actual-Adoption` | D1 合入后，D2 从干净匹配来源加载 `guru-upgrade-tools`，经 `source_locked` 执行 preview/prepare/invoke 并验证受管投影与保留行为 | `retain` | 本批 `design.md` §4/§6 与 `implement.md` §2/§3 | 严格遵守单向工具维护边界，不手工改写受管副本或迁移历史任务 | D2 仅通过 `guru-upgrade-tools` 更新 `.trellis/guru-team/` 及受管投影 | 无需上游变更 |
| `.agents/skills/release-guru-trellis-version/references/contract.md#Whole-Preparation-Completion-And-Reference-Only-Closure` | D2 准备 PR 仅使用 `Refs #1049`，不含关闭关键词 | `retain` | 本批 `implement.md` §5 与 Publication 正文 | 保持 `#1049` 在阶段一结束后仍为 OPEN | D2 PR 仅写 `Refs #1049` | 无需上游变更 |

## 4. 模块、职责与设计取舍

- **干净来源（临时 detached worktree）**：在 `/tmp` 下以 `git worktree add --detach` 检出 `84199970812360b768476cbbce71820c585c95b9`（或复用干净来源目录），作为 `guru-upgrade-tools` 的完整 canonical 执行源；执行完即移除临时 worktree。
- **匹配 Fork 来源**：使用已构建且 `HEAD` 与 `dist/.guru-source-commit` 均为 `313ff7a0f3a3f900d30e417d13d6675225c72c14` 的 `/Users/wumengye/Documents/GoProjects/Trellis`。
- **执行入口**：调用干净来源中的 `trellis/skills/guru-team/packages/guru-upgrade-tools/scripts/{preview.sh,prepare.sh,invoke.sh}`（`dependency_mode=source_locked`），不绕过原 owner 或手工修改受管文件。

## 5. 接口与数据

无新增 API、Schema 字段或数据迁移。仅复用既有 `guru-upgrade-tools` 公共 `install`（`dependency_mode=source_locked`）接口更新 `.trellis/guru-team/extension.json` 与受管技能包副本。

## 6. 执行顺序、正常分支与结构化错误返回

1. 创建指向 `84199970812360b768476cbbce71820c585c95b9` 的干净临时 detached source worktree。
2. 从该干净来源执行 `guru-upgrade-tools/scripts/preview.sh` 检查目标工作树（`/Users/wumengye/Documents/GoProjects/guru-trellis-worktrees/release-v0-7-0-guru-17`）现状、受管清单与 `AGENTS.md` 快照。
3. 组装经审查的 `private-prepare` 输入（`AGENTS.md` 使用 `action=custom`、workflow 使用 `ownership=custom`、四默认平台 `antigravity/claude/codex/cursor`），调用 `prepare.sh` 冻结单次操作计划。
4. 调用 `invoke.sh` 执行 `source_locked` 工具更新并核对返回 `upgraded`。
5. 清理临时 detached source worktree，运行 `VAL-D2-01`–`VAL-D2-03` 验证。

## 7. 真实兼容、事务衔接与切片集成（按需）

D2 直接承接 D1 合入后的干净来源 `84199970812360b768476cbbce71820c585c95b9`，完成后本 Task 全部两批（D1 + D2）即告完成，可进入整体 Completion（`completed`）、`reference_only` Closure（`no_mutation`）与 Finish 归档。

## 8. 验证设计

| 验证 ID | 对应需求 / AC | 测试层 | 入口与输入 | 预期观察 | 证据边界 |
| --- | --- | --- | --- | --- | --- |
| VAL-D2-01 | REQ-04 / AC-D2-01 | 安装身份与来源核验 | 读取 `.trellis/guru-team/extension.json` 与 `.trellis/.version` | `extension.version == "0.7.0-guru.17"`、`source.commit == "84199970812360b768476cbbce71820c585c95b9"`、`source.tree_state == "clean"`、`.trellis/.version == "0.7.0-castbox.6"` | 证明本任务工作树实际安装身份与来源匹配 |
| VAL-D2-02 | REQ-04 / AC-D2-02 | 已安装包与漂移校验 | `./.trellis/guru-team/scripts/bash/check-skill-packages.sh --root . --mode installed --json` 与 `./trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh --repo .` | 均退出码 0，0 conflicts，0 sidecars，overlay 无漂移 | 证明受管包、四平台投影与权限完整一致 |
| VAL-D2-03 | REQ-04, REQ-05 / AC-D2-03 | 保留与 diff 卫生检查 | `git status --short`、`git diff --check`、检查 `.trellis/tasks/` 与 `.trellis/guru-team/config.yml` | 仅包含受管安装更新与 D2 规划文件，无残留 `.new`/`.bak`，任务与用户配置完整保留 | 不替代阶段二精确候选门禁与主工作区最终核验 |

## 9. Canonical 引用、本轮差额与实际未决项

- Architecture / RDT authority：同 D1（`no_architecture_impact`，无 RDT/Architecture 晋升需求）。
- 实际未决项：无。
