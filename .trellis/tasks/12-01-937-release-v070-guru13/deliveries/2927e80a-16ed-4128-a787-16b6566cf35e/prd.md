# D2 实际受管工具采用需求

## 1. 来源

[整体 PRD](../../prd.md) 与本 Delivery 的公共 scope_ref 选择 AC02。[Issue #937](https://github.com/castbox/guru-trellis/issues/937) 定义准备验收。仓库发布合同规定完整来源交付后，才能由原 tools owner 正式采用。

## 2. 目标与边界

在准备 worktree 实际安装 `0.7.0-guru.13`，并将安装后内容交付到 `main`。保持 CLI `0.7.0-castbox.6`。正式候选冻结、tag 和 Release 在准备归档后执行。

## 3. 起点与依赖

D1 [PR #938](https://github.com/castbox/guru-trellis/pull/938) 已合并为 `d8bd16f783503b0d36a47d341f652290692f46fe`。实际审核提交 `d129f4a49351764f639192f20f05e4db86bb7600` 提供干净、完整的 canonical 来源。依赖其锁定 Fork 和可运行 CLI/Core。后续由 Task Completion 和 Finish 核对两次交付并完成归档。

## 4. 调用方与流程

维护者在 AC01 已完成后，从精确匹配来源加载 `guru-upgrade-tools`。完成预览和准备后，原入口在正式 Task worktree 执行安装。维护者读回实际安装、平台入口及保留结果，经独立审核后交付。

## 5. 行为与约束

使用 `source_locked` 根绑定、匹配 CLI/Core 和原恢复接口。保留 Task、archive、workspace、session、用户配置和其他 checkout。若工具安装、所有权或冲突验证报告未完成，则保留实际事务并按原入口恢复。准备 PR 使用 `Refs #937`。

## 6. 可观察验收

- D2-AC1：安装入口返回 `tools_upgraded`，无来源锁定缺口。相比固定输入，实际目标 manifest、CLI 记录和受管资产符合 `.13` 与锁定的 Fork。
- D2-AC2：实际目标的 installed validator、ownership、dogfood drift、原生续接入口、sidecar 和 diff 检查通过。原入口验证 Task/session、项目配置与 peer 保留。
- D2-AC3：审核并合并本批实际安装内容，Completion 验证两批结果。无待决定需求。

## 7. Canonical 引用

适用 Architecture ARCH-INT-001、008、009、014、015 和现行 native compatibility R630-05、D630-05、T630-06/07。使用原发布及维护入口，新增版本采用事实由安装结果提供。
