# D1 实施与验证计划

## 1. 输入与引用

以整体 prd.md 第 5–7 节、本批 prd.md 场景和 design.md 第 3 节为准。首次交付从固定 B 开始。按 AGENTS.md 第 2、6、7 节区分判断、验证与受管同步，沿用候选评估中的原职责。

## 2. 有依赖顺序的步骤与文件责任

1. 在 Clarify 的 references/issue-content.md 修改第 2–4 节，整合模板与原裁剪、验收、反防御要求。按设计矩阵更新四个消费点。
2. 更新 canonical workflow 的 Gate、启动表和无任务块，同步真实提示测试及分发测试的引用覆盖。
3. 使用 guru-upgrade-tools 同步当前 checkout 的 workflow、运行包及受管平台投影，保留任务与会话。完成下述本地验证，交原文档维护者整合。
4. 提交后独立审查完整差异，通过后发布 PR 并等待 CI。

## 3. 验证入口、输入与预期观察

- V1 运行 python3 trellis/skills/guru-team/tests/test_no_task_breadcrumb.py，检查实际注入的审核和创建、修订分流及工作流一致性。
- V2 运行 python3 trellis/presets/guru-team/scripts/python/test_issue_content_distribution.py 和 bash trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh，验证安装、重应用、链接、无漂移和无遗留冲突文件。
- V3 按 design 第 8 节模拟编号审核、直接修改、短单及人工备忘，复核精确符号与异常分支不丢失。运行四包受影响测试和源、安装检查。查看 gh pr checks 的全部实际结论。无需外仓、部署、模型效果比较或完整升级矩阵。

## 4. 停止条件与适用回退点

来源变化回 Clarify，机制变化回 Author 和架构评估。冲突由安装 owner 保留本地内容再处理。失败先定位实际入口，修复后重验受影响项。环境缺失注明未验证，不替代验收。证据充分即停止。无数据迁移，回退仅涉及本次文件和匹配投影。

## 5. Delivery Policy（唯一）

full。D1 承担 R1–R4，AC1–AC3 全部达成且 PR 合入 main 后由 Completion 判断整体完成。无剩余切片或外部交付。

## 6. Docs SSOT Plan（唯一）

delta_first。由 guru-maintain-requirements-design-test-ssot 在工程验证后、TaskCommit 前整合并读回 docs/{requirements,design,test}/current/issue-content.md 中 R986、D986、T986 对应的行为边界、消费关系及验证差额，供独立审查与后续维护使用。保留历史观察。架构引用见设计第 9 节，原职责不变，不改共享导航。
