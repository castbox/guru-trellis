# D2 受管安装采用设计

## 1. 目标和内容基线

交付 AC02。固定开发基线 B 和当前规划 H0 都是前序实际交付的审核提交 `d129f4a49351764f639192f20f05e4db86bb7600`，它已通过 PR #938 进入目标 `castbox/guru-trellis:main`。后续 Review 固定本批完整 B..H。候选 Architecture 评估认为现有工具职责仍适用。

## 2. 当前边界与目标差额

D1 已提供完整 canonical 源和版本消费者。当前 task worktree 安装仍为 .12。D2 使用已经由 main 包含的干净 D1 源和锁定的 CLI/Core 进行实际采用。

## 3. 来源设计处置

| 来源 | 原承诺 | 处置 | 落点 |
| --- | --- | --- | --- |
| 发布合同 Stage 1 的实际采用 | 完整源码实际交付后，运行原 source_locked 安装 | retain | 第4至7节绑定真实来源、目标和原工具事务。 |
| #937 验收第1项 | 安装内容、工具版本与源锁一致 | retain | 第5、8节核实际目标版本、来源与投影。 |
| 原 tools owner 的保留规则 | 保留 Task、会话、用户文件与其他受管安装 | retain | 第6至8节使用原计划与验证。 |

## 4. 模块与职责

`guru-upgrade-tools` 读取已交付完整来源，预览目标、原安装和版本。固定 Fork 的 public maintenance API 写上游工具。原 preset 依据同一来源写 Guru 管理的投影与来源清单，验证目标和相关保留状态。

## 5. 接口与数据

原 `install` 输入显式目标 checkout、完整源 SHA 和 `source_locked`。保留有本地配置差异的 `.trellis/config.yaml`。以当前 AGENTS 内容作为 public custom 输入。选择 Claude、Codex、Cursor，Codex 从 Shared 发现。安装结果须为 `tools_upgraded`、版本 `.13` 且没有形式化来源缺口。

## 6. 顺序与异常

源码和 CLI 校验后调用原只读 preview 和 prepare。检查实际路径与计划后通过 `invoke.sh` 应用同一计划。原工具 owner 保存并校验业务和工具边界。成功后读取真实目标文件和入口。缺失输入或所有权范围有变化时复核，正常部分执行通过同一工具恢复入口继续。

## 7. 兼容与交接

保留公开接口、Task 和 session 结构、peer 和用户配置。使用原工具 owner 的精确恢复。当前应用后的安装内容经独立 Review 再合入 main；准备 Task 的完成和归档另由原 owner 判断。

## 8. 验证设计

核对 source_locked 原出口、实际目标来源/CLI/文件，运行目标 installed validator、源码 ownership、dogfood drift、当前续接读取、sidecar 和 diff 检查。使用原安装验证保留内容。预计变化为安装 provenance 和版本相关受管投影。

## 9. Canonical 引用与未决项

沿用 Architecture ARCH-INT-001、008、009、014、015 及现行 native compatibility R630-05、D630-05、T630-06/07。原安装和发布合同继续适用。无新的架构机制或待决定事项。
