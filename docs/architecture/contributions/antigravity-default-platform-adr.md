# 已有仓库采用 Antigravity 默认平台

ADR-ANTIGRAVITY-DEFAULT-PLATFORM，状态 proposed。归属 Task antigravity-default-platform，Delivery 9e0af830-2d81-493b-93bf-3fe8fce74de3。

新装由 Trellis 和 Guru preset 按四平台默认集合各自生成投影。已有仓升级保留原有平台，并添加当前升级选择中的 Antigravity。

选择使用 Trellis #71 的独立平台安装入口。它能为已有仓补装 Antigravity，并保持空 Task 目录和其他平台的模板归属。普通重复 init 在空 Task 目录会进入初始化恢复，不满足当前需求。

已安装版本与目标 CLI 匹配且目标 CLI 具备独立补装能力时，Trellis 先写入原生文件和模板哈希。原 Guru 维护 owner 重新观察安装，再冻结受管投影计划。版本不匹配时，先用原维护入口完成版本收敛，再执行同样的补装与投影流程。

补装与后续维护各自使用执行前的真实状态。后续失败由原维护事务的恢复入口处理。已经纳管的 Antigravity 可由后续正常升级刷新。

当 Trellis 的公共维护 API 能在同一事务中选择并纳管新增平台时，重新评估这两个步骤是否应合并。
