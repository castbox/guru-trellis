# .14 可分发源码实施与验证计划

## 1. 输入与引用

读取本批 [需求](prd.md)、[设计](design.md) 第3节、[整体需求](../../prd.md)、#957 全文及 ARCH-INT-015／023。基线为 `95409731`，首批没有前序交付。

## 2. 有依赖顺序的步骤与文件责任

1. 更新 `trellis/guru-team-extension.json` 和三份 README 的当前版本及安装说明。维持 CLI 轴、现有 Fork 锁和历史证据。
2. 扩展私有发版合同的公共投影、归属、重复应用和实际验收命令。同步已存在的私有发现副本，更新受影响的合同回归断言。
3. 完成源码和安装验证。核对实际差异与完整 D1 交付范围。交付经 review 和 PR 合入后，Completion 将剩余实际采用交给后继。

## 3. 验证入口、输入与预期观察

按 design 第8节执行 D1-V1、D1-V2。运行私有 `tests/test_contract.py`、source/installed skill validator、四个公共平台投影校验和 `git diff --check`。使用已锁定 candidate Fork 和独立临时仓运行 README 的默认组合及 preset reapply。检查四平台、源码 `.14` 和无未解 sidecar。D1 只验证当前分发源码，D1-V3 在冻结后的正式候选执行。

## 4. 停止条件与适用回退点

版本值、文档条件、受管投影、验证命令或安装出现缺口时，修复本批并重跑受影响检查。D1 失败不能交给采用批次；正式发行操作不在 D1 执行。

## 5. Delivery Policy（唯一）

`staged`。当前 D1 为可独立合入的源码。退出条件为本批实现、安装验证、完整审核及合入。D2 只在真实 D1 delivered 后建立，并从实际已合入的干净源码验证 `source_locked` 狗粮采用。整体 Completion 要求两批业务交付及准备条件满足，终态归档后才移交正式发布。

## 6. Docs SSOT Plan（唯一）

`delta_first`。三份 README 更新当前版本说明及必要安装条件。私有发版合同是检查正文的唯一来源，发现副本按字节同步。原 RDT 文档 owner 在 TaskCommit 前按当前差额读回这四处权威。Architecture 继续使用现行分发单元，暂无共享架构晋升。正式阶段消费最终候选的文档和私有 Skill。
