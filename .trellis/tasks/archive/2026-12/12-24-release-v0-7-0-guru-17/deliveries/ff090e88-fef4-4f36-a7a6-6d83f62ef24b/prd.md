# D2 更新仓库实际安装到 Guru Trellis v0.7.0-guru.17 需求

## 1. 整体来源与术语

- 公共 `accepted_scope`：`.trellis/tasks/12-24-release-v0-7-0-guru-17/prd.md`（`sha256:a3097b22566d8f9c0652828de65ffa05f6701fdcdbb5ca27db2ee5e96c7215ce`）
- 本批 `planning_root`：`.trellis/tasks/12-24-release-v0-7-0-guru-17/deliveries/ff090e88-fef4-4f36-a7a6-6d83f62ef24b`

| 标识 | 可解析位置 | 章节 / 条款 | 角色 | 本批用途 |
| --- | --- | --- | --- | --- |
| SRC-1 | `https://github.com/castbox/guru-trellis/issues/1049` | `发布目标`、`交付与验收` 第 1 条 | 要求 | 定义 D1 合入后以 `source_locked` 更新并验证本仓实际安装的义务 |
| SRC-2 | `.agents/skills/release-guru-trellis-version/references/contract.md` | `Complete Source Before Actual Adoption` | 约定设计 | 规定 D2 从 D1 干净合入提交通过 `guru-upgrade-tools`（`source_locked`）更新本仓 `.trellis/guru-team/` 及四平台投影，保留任务/归档/会话/配置 |
| SRC-3 | `https://github.com/castbox/guru-trellis/pull/1050` | 已合入提交 `84199970812360b768476cbbce71820c585c95b9` | 证据 | D1 完整可分发 canonical 源码提交，作为 D2 `source_locked` 唯一干净来源 |

## 2. 整体与本批目标、非目标

- **本批独立交付目标**：从已合入 `main` 的干净 D1 提交 `84199970812360b768476cbbce71820c585c95b9` 加载 `guru-upgrade-tools` 并以 `dependency_mode=source_locked` 更新本任务工作树的实际安装（`.trellis/guru-team/` 及四平台受管投影）至 `0.7.0-guru.17`，保留任务、历史归档、会话与用户配置，完成实际安装校验并以 `Refs #1049` 合入 `main`。
- **覆盖的整体要求**：`REQ-04`（D2 实际采用部分）、`REQ-05`（D2 引用边界）、`AC-03`、`AC-04`。
- **本批排除项**：不修改 D1 已交付的 canonical 源码与公开 README；不变更 `.trellis/.version`（保持 `0.7.0-castbox.6`）；不迁移或转换历史任务归档；不执行阶段二精确候选冻结、打标签、冒烟、GitHub Release 或关闭 `#1049`。

## 3. 本批起点、前序结果、依赖与剩余责任

- **前序事实**：D1（`2bcd8746-1489-43bc-8925-4dd12bdb9b6f`）已通过独立完整 Branch Review 与三平台 CI，经 PR `#1050` 合入 `main`（合入提交 `84199970812360b768476cbbce71820c585c95b9`，`delivery_result_id: delivery:84199970812360b768476cbbce71820c585c95b9`）。
- **本批起点**：当前工作树 `HEAD` 为 `f9b7e274d5f4b22547ba9399d8518684dae69b72`，已安装 `.trellis/guru-team/extension.json` 仍为 `0.7.0-guru.16`。
- **依赖**：干净 detached checkout（`84199970812360b768476cbbce71820c585c95b9`）与已构建的匹配 Fork checkout（`/Users/wumengye/Documents/GoProjects/Trellis`，`313ff7a0f3a3f900d30e417d13d6675225c72c14`）。
- **剩余责任与整体 Completion 关系**：D2 合入 `main` 后，本 Task 全部接受范围（`REQ-01`–`REQ-05`、`AC-01`–`AC-04`）均已交付，随后进入整体 Completion（`completed`）、`reference_only` Closure（`no_mutation`）与 Finish 归档。

## 4. 本批调用方、场景与流程

- **SC-D2-01（`guru-upgrade-tools` `source_locked` 实际采用）**：
  - 调用方：发版执行者与后续阶段二候选 dogfood 身份核验。
  - 前置条件：D1 已合入 `origin/main`（`84199970812360b768476cbbce71820c585c95b9`），本地匹配 Fork 构建（`313ff7a0`）就绪。
  - 触发动作：从干净来源 `84199970812360b768476cbbce71820c585c95b9` 运行 `guru-upgrade-tools` 的 `preview.sh` -> `prepare.sh` -> `invoke.sh`（`dependency_mode=source_locked`）更新本任务工作树。
  - 可观察结果：`.trellis/guru-team/extension.json` 的 `extension.version` 为 `0.7.0-guru.17`、`source.commit` 为 `84199970812360b768476cbbce71820c585c95b9`，`.trellis/guru-team/skills/` 中 `guru-upgrade-installation` 已同步至 `0.7.0-guru.17`，`.trellis/.version` 保持 `0.7.0-castbox.6`，任务/归档/会话/配置完整保留，且 `check-skill-packages.sh --mode installed` 与 `check-dogfood-overlay-drift.sh` 通过。

## 5. 完整行为、条件与约束

- 仅通过 `guru-upgrade-tools` 公共 `preview.sh` / `prepare.sh` / `invoke.sh` 完成实际采用，禁止手工编辑 `.trellis/guru-team/extension.json` 或受管安装副本。
- 保留 `.trellis/tasks/`、历史归档、`.trellis/workspace/`、会话指针及 `.trellis/guru-team/config.yml` 用户配置。
- `AGENTS.md` 按 `guru-upgrade-tools` 合同以 `action=custom` 保留自定义正文并幂等渲染 Guru 区块。
- D2 PR 仅使用 `Refs #1049`，不含关闭关键词。

## 6. 本批验收、验证方式与未决项

- **AC-D2-01**：`guru-upgrade-tools` 返回 `upgraded`（或等效成功终态），目标工作树 `.trellis/guru-team/extension.json` 的 `extension.version == "0.7.0-guru.17"` 且 `source.commit == "84199970812360b768476cbbce71820c585c95b9"`，`.trellis/.version == "0.7.0-castbox.6"`。
- **AC-D2-02**：运行 `./.trellis/guru-team/scripts/bash/check-skill-packages.sh --root . --mode installed --json` 与 `./trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh --repo .`，全部通过且零未解 sidecar/冲突。
- **AC-D2-03**：核对 `git diff` 仅包含受管工具安装更新与本批 Task/Delivery 规划文件，任务、历史归档与用户配置均未受损；D2 PR 仅使用 `Refs #1049`。
- **未决项**：无阻塞进入设计的未决项。

## 7. Canonical 引用与本轮差额

- Architecture authority：`docs/architecture/README.md`、`docs/architecture/04-integrations/distribution.md`（`ARCH-INT-015`）；本批按既定 `source_locked` 工具更新流程同步受管副本，无架构边界或接口变更（`no_architecture_impact`）。
- RDT authority：`docs/requirements/README.md`、`docs/design/README.md`、`docs/test/README.md`；无 RDT 权威差额。
