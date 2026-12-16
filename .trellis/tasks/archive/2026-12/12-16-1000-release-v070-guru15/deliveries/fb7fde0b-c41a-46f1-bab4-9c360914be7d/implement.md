# D2 安装实施计划

## 1. 输入与引用

整体 R2、本批 prd.md §6、design.md §3 规定采用范围。读取 #1001 的合入来源及 guru-upgrade-tools/references/contract.md 的安装和恢复条件。

## 2. 有依赖顺序的步骤与文件责任

I1 核对干净来源和锁定 Fork，使用来源的 preview.sh 读取目标与平台选择。I2 按真实差异用 prepare.sh 和 invoke.sh 刷新受管清单、共享包和平台副本，保留用户内容。I3 验证后提交实际差异。

## 3. 验证入口、输入与预期观察

V3 对应 AC02。比对目标 .trellis/guru-team/extension.json、.trellis/.version、Fork 锁与合入来源，验证受管字节、权限和四平台清单。V4 运行目标 check-skill-packages.sh --root . --mode installed --json、来源 check-dogfood-overlay-drift.sh --repo .、目标 get_context.py 与 read-continuation-context.sh。原生任务及会话可用，无未处理边车，保留既有任务、用户配置和其他工作区。仅证明本目标安装。

## 4. 停止条件与适用回退点

来源变化或未完操作先回原工具。安装失败按原操作恢复，保护业务改动。设施故障先定位，必要条件未满足不交付。V3 和 V4 充分后停止，不扩大矩阵。

## 5. Delivery Policy

staged 的末批。D1 已合入，本批以 AC02 可独立验收。合入且整体两项要求齐备后由 Completion 复核，归档及正式发布另行执行。仅 Refs #1000。

## 6. Docs SSOT Plan

no_docs_update_needed。原 RDT 及架构维护方在提交前核对 prd.md §7 的 R724-01、D724-03、T724-01 和 ARCH-INT-015、023。既有安装说明已在 D1 更新，安装实例不改变定义。若出现实际差额先回原维护方整合读回，再交独立审核。
