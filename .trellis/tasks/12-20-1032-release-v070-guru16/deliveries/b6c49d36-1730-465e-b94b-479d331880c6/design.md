# D1 分发源码设计

## 1. 设计目标、需求承接与内容基线

以开工时 main 的 b4b22a5961fa5de9850d3739b485f530d5e0b5bb 为 B 和规划 H0。内容范围为 B 至本批实际提交，PR 目标 main。承接 S-A、R1、R3 与 AC1。依据 docs/architecture/README.md、00-foundation/design-constitution.md 和 06-governance/change-contract.md，候选评估认定既有职责不变。

## 2. 当前系统、边界与目标差额

本批无前序。分发清单、升级执行器和输出约束当前指向 .15。目标为 0.7.0-guru.16，保留 CLI 0.7.0-castbox.6 和原锁定构建。本仓受管安装在下一批更新。

## 3. 来源设计处置

|来源及承诺|处置|落点、原因与影响|上游处理|
|---|---|---|---|
|#1032 发布目标，保留 CLI 和 Fork|retain|§2、§8 使用相同构建，扩展修订不要求升级原生工具|无偏离|
|发版合同 Stage 1 先交付完整分发源|retain|§4–6 同步直接消费者，避免新版本结果被旧约束拒收|无偏离|
|发版合同 Complete Source Before Actual Adoption 要求合入后采用|retain|§7 为实际升级保留干净来源，临时安装只验证本批|由 D2 接续|

## 4. 模块、职责与设计取舍

trellis/guru-team-extension.json 提供安装版本。trellis/skills/guru-team/packages/guru-upgrade-installation/runtime/owner.py 的 TARGET_GURU 用于识别目标及生成结果。仅改清单会使来源校验失败，因此原位同步升级端与 §5 的消费者，不增加版本分支。根、preset 与 workflow README 分别负责版本选择、安装和工作流指引。

## 5. 接口与数据

upgraded 的 installed_version 为 0.7.0-guru.16。同步包内 schemas/public-upgraded-output.schema.json、examples/public-upgraded-output.json 及包内和共享的 consumers/stop/production/upgrade-installation-upgraded.schema.json。保持字段及不匹配拒绝路径。

## 6. 执行顺序、正常分支与结构化错误返回

先校验来源与构建再安装，重装后核对版本、权限及平台。沿用升级入口对已达目标、来源不匹配和冲突的处理。正式 Release 不可见时说明引导选择已发布版本。

## 7. 真实兼容、事务衔接与切片集成

保留现有平台和历史版本说明。D1 合入前不更新本仓安装。D2 核对实际合入提交，从干净来源执行 source_locked。若缺少来源则停在采用前，不修改历史任务。

## 8. 验证设计

V1 以包校验、升级测试、文档检查验证 R1 的来源与输出兼容。V2 在临时仓用锁定 CLI 安装和重装四平台，检查实际文件及权限以验证 R3。两者证明 AC1，不证明真实采用或远端发布。

## 9. Canonical 引用、本轮差额与实际未决项

沿用本批 prd.md §7 的 R724-01、D724-01、T724-01 和 ARCH-INT-015、023。仅更新版本引用，投影和交付职责不变，无架构贡献、ADR 或未决项。
