# Finish 顺序修复实施计划

## 1. 输入与引用
依据整体 PRD R3、本批 prd.md 的 S1/S2、design.md 第3节及第6节。以 #1028 已合入的实现为起点。review-method.md 的 Validation and consumption 用于核对相同文件口径。

## 2. 有依赖顺序的步骤与文件责任
1. 在 trellis/skills/guru-team/packages/guru-finish-task 的 runtime/invoke.py 调整两个互斥路径，tests/test_finish_contract.py 补前置错误与文件类型回归。
2. 经 guru-upgrade-tools 同步安装执行器与 extension.json，保持其他配置和任务状态。

## 3. 验证入口、输入与预期观察
V1、V2 按 quality-guidelines.md 的 Test And Validation Value 先复测月份路径、Closure 漂移、活动目录冲突，再用匹配 Fork 脚本运行 python3 -m pytest 的 Finish 包，核对 AC02 缺件无发布及成功回读。运行 check-skill-packages.sh 和 check-dogfood-overlay-drift.sh，核对源码与安装副本。无需完整发布矩阵。

## 4. 停止条件与适用回退点
前置错误或缺件退化则修复后复测。环境失败先查依赖。同步中断按原事务恢复。覆盖上述观察即停止扩展，保留其他任务。

## 5. Delivery Policy
full。本批覆盖 AC02 修复，前代已交付 AC01、AC03。整体完成须结合两代事实核验，无延后切片。

## 6. Docs SSOT Plan
no_docs_update_needed。docs/{requirements,design,test}/current/completion-closure.md 的 R1027、D1027、T1027 已规定发布前校验，未改变职责或接口。由原 RDT owner 核对，供提交与完整审查。docs/architecture/03-domains/ownership.md 无差额。
