# D1 编排实施与验证

## 1. 输入与引用

首次交付，按整体 prd.md 第 4–7 节、本目录 prd.md 及 design.md 第 3 节承接 #1057。按 quality-guidelines.md 的 Test And Validation Value 和 Validation Scope Ownership 选择证据。

## 2. 有依赖顺序的步骤与文件责任

1. 实施者重排 trellis/presets/guru-team/spec/workflow/issue-orchestration.md，落实五阶段、四段提示、三视角及两个适配器。
2. 在 trellis/skills/guru-team/packages/guru-orchestrate-issue-* 同步两个入口、合同、示例、串行 interface 和 forward-cases，调整直接受影响的隔离断言及 tests/test_instruction_only_packages.py。按分界标题检验实际读取范围。
3. 通过 guru-upgrade-tools 同步本工作树，保留 Task 与会话。完成 V1–3 后整合第 6 节，核实实际写入并提交。独立完整审核后推送，向 dev 发 Refs #1057 PR。

## 3. 验证入口、输入与预期观察

- V1/AC01 独立执行两包 tests/forward-cases.md 合成场景，核对准入、静默派发、盲审修复、早停和终态，不触发真实外部操作。
- V2/AC02 核对标题隔离与身份，运行 python3 -m unittest trellis/skills/guru-team/tests/test_instruction_only_packages.py，覆盖发现、投影和 reapply。
- V3/AC03 分别运行 .trellis/guru-team/scripts/bash/check-skill-packages.sh --json --mode source 及 --mode installed、trellis/presets/guru-team/scripts/bash/check-upstream-ownership.sh --repo . --json 和 trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh。检查零漂移、零 .new/.bak、模式和实际入口。不外推双宿主线上行为或完整升级矩阵。

## 4. 停止条件与适用回退点

缺源或方案改变回原职责，冲突保留用户内容，安装异常按原操作恢复。验证失败定位受影响分支并补验，设施不足明确未验证项，不重复无新依据的试验。证据充分即停止。无数据迁移或部署。

## 5. Delivery Policy（唯一）

full，覆盖 AC01、AC02、AC03，五阶段和图链入口必须一致。无剩余切片。整体 Completion 另核实际交付。本次止于合并前。

## 6. Docs SSOT Plan（唯一）

delta_first。guru-maintain-requirements-design-test-ssot 在 docs/{requirements,design,test}/current/issue-orchestration.md 整合两段行为、调度与验证。guru-maintain-architecture-baseline 在 docs/architecture/{03-domains,adr}/dag-local-dispositions.md 整合责任与取舍。两者供编排维护者与审核者使用，分别从隔离候选在提交前 final_integration 写入读回，提交后检查完整差额。保持原导航。
