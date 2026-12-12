# Antigravity 安装与升级实施计划

## 1. 输入与引用

整体范围见 [Task PRD](../../prd.md)。本批行为和验收见 [Delivery PRD](prd.md) 的 R1–R4 与 AC1–AC3。来源处置和顺序见 [设计](design.md) 第 3、6、7 节。

## 2. 有依赖顺序的步骤与文件责任

1. I1。核验 Trellis #70 与 #71 的合并来源。确认主分支 CI 后构建精确候选，更新 `trellis/presets/guru-team/source/trellis-source.json`。
2. I2。同步 canonical extension、ownership schema、平台清单、校验和定向验证。更新 README 新装命令，使用 Antigravity 默认投影。
3. I3。修改完整匹配来源的两个升级 owner 合同。使用官方补装能力，保留已有平台，核实冲突、版本收敛和重新预览的顺序。
4. I4。按适用维护 owner 在本仓同步受管安装。核对 `.agent/workflows/`、`.agent/skills/`、模板哈希与受管清单。
5. I5。运行 V1–V4。完成后把实测事实和必要未验证边界交给原 RDT 与 Architecture owner。提交范围须包含两个 owner 实际整合的定义。

## 3. 验证入口、输入与预期观察

- V1。锁定 Fork 构建通过。运行 `check-dogfood-overlay-drift.sh` 和原生 dogfood 投影验证器。观察受管入口、hash、mode 以及未处理 sidecar。
- V2。以匹配 CLI 运行 marketplace 初始化和 `apply.sh`。观察默认平台包含 Antigravity、Claude、Codex、Cursor，且两层入口可读。定向测试显式选择和重复安装。
- V3。用既有三平台样本运行实际 `guru-upgrade-tools` 和适用的安装升级组合。分别检查有活跃 Task 和空目录，观察已有平台、规范、配置、Task/session 和用户 workflow 的内容保持情况，以及追加后原生和 Guru 入口均真实生效。
- V4。在独立验证结果中列出桌面会话已覆盖范围、正式来源锁与真实安装的结果。记录未覆盖的完整发布、归档和全平台验证矩阵。

## 4. 停止条件与适用回退点

缺来源锁或合并 CI 时停止正式采用。已有事务由其原 owner 恢复。普通文件冲突或安装环境不兼容时先找出缺失路径与当前工具，再修正后重跑相关验证。达到本批可观察验收后停止扩大测试范围。

## 5. Delivery Policy（唯一）

full。本批承担整体 R1–R4 和 AC1–AC3。完成要求包含当前版本的新装、既有仓补装、已纳管刷新、仓库投影和来源锁验证。Task Completion 仍需原 owner 核对整体结果。

## 6. Docs SSOT Plan（唯一）

delta_first。差额涉及业务仓默认平台和两层 owner 的维护顺序。原 RDT owner 在本地 TaskCommit 前更新当前安装指南与相关 owner 合同。原 Architecture owner 整合并读回平台归属与分发定义。提交后的独立 Review 核验实际 after。
