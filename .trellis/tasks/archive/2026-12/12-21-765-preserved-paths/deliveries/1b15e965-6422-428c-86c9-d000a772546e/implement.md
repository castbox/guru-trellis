# D1 实施与验证计划

## 1. 输入与引用

首次交付从 design.md §1 的 B 出发。整体 PRD §5–7 和本批 PRD §4–7 定义范围。设计承诺仅见 design.md §3。按官方上下文的正文模板、架构约束、清晰写作和质量指南 Test And Validation Value 判定可观察行为。

## 2. 有依赖顺序的步骤与文件责任

- I1 在 trellis/skills/guru-team/runtime 的 parent_git.py 复用配置和薄判定。packages/guru-create-task-commit/runtime/common.py 校验排除交集。先做 V1 和 V2。
- I2 在 guru-reconcile-task-base 的 common、execute、resolved 及实际校验消费者落实合并边界。在 base_selection 和 guru-sync-base 对齐同步条件与冲突诊断。在 guru-rebind-task-branch 入口与 task_lifecycle/rebind.py 对齐两端及恢复。用对应包测试和原清理测试验证 V3–V5。
- I3 更新各包合同、trellis/workflows/guru-team 下 README 和配置模板说明，按需调整受管规范，原工具入口同步 dogfood。实施者完成工程验证后，知识维护者整合 §6 的拟写。无后继切片。

## 3. 验证入口、输入与预期观察

使用受管 Python、锁定 Fork 与真实临时 Git 仓库。按包运行 unittest discover -s 对应 tests，定向选择下列场景。
- V1 提交三态差异并比较 HEAD、索引及工作树。检查错误选择含改名源的拒绝。
- V2 运行 test_preserved_projection.py，已提交同路径仍受审。对镜像与真实版本、来源、摘要混合变化作 AI 判断，说明影响。
- V3 执行合并、检查及适用恢复。核对仅保留改动时无 stash、树和父序正确，混合、暂存及覆盖失败保留原件。检查 resolved 例外与既有普通 stash 回归。
- V4 真实远端快进和失败，验证状态字段与路径提示。合并及同步覆盖未暂存删除和上游改写。
- V5 重绑原树和已有目标，比较两端字节，验证暂存、清单外、未配置拒绝与清理拒绝。
- V6 用 guru-upgrade-tools local_candidate 同步并重复应用，核对配置保留、原生入口，运行 check-skill-packages.sh 的 source/installed、check-dogfood-overlay-drift.sh、语法、模式、sidecar、任务和 git diff --check。排除正式锁定采用、业务生产及完整升级发布矩阵。

## 4. 停止条件与适用回退点

任一必需分支未覆盖或失败，交回对应实现者定位并补验。设施异常保留实际缺口。范围变化回 Clarify，机制变化回架构评估。只处理本批改动，工具中断由原操作恢复。无数据迁移。证据足以判定六项验收后停止扩展。

## 5. Delivery Policy

full。D1 覆盖 AC01 至 AC06。所有入口保持文件且正确拒绝冲突、投影一致后可交付。无延期项，合入 main 后由 Completion 复核整体。

## 6. Docs SSOT Plan

delta_first。guru-maintain-requirements-design-test-ssot 在 docs/requirements-design-test-contributions/765-preserved-paths 下补齐 docs/{requirements,design,test}/current/parent-git-content.md 的保留政策、设计与测试关系。架构 owner 按 design.md §9 整合父仓领域与决策。工程验证后、TaskCommit 前各自核对真实目标并整合读回。供提交后独立审核和后续维护使用。
