# D1 实施与验证计划

## 1. 输入与引用

首次交付，无前序。读取[整体范围](../../prd.md)、[本批需求](prd.md)及[设计](design.md)第 1、3–8 节，按第 3 节唯一来源处置执行。以设计第 1 节的 B 和当前独立候选结论为起点。先核对实际加载的 `Adopted-mechanism review`、Author 候选形成与修订入口、workflow §1.1。按 `.trellis/spec/workflow/quality-guidelines.md` 的 Test And Validation Value 和 Real Agent method comparison 判断证据。实际目录均相对仓库根。

## 2. 有依赖顺序的步骤与文件责任

1. I1：主控先核对固定请求、起始项目、旧候选、方法版本和评价条件。复用同条件下已经完成的技术样本和基线，不从 #649 的主观时间反推提速。只有查实的时机缺口进入 I2。
2. I2：实施者在原准入后按设计 §4 修改 `trellis/skills/guru-team/packages/guru-maintain-architecture-baseline/references/contract.md` 的选型前提、`trellis/skills/guru-team/packages/guru-author-task-plan/references/authoring.md` 的共同返修、`trellis/workflows/guru-team/workflow.md` §1.1 的再次派工条件。逐项比较实际差异与已试方法，保持现有 Approval、共同规范及其他阶段调用的含义。已充分的能力无需另改。
3. I3：主控将实际候选对齐实验方法，完成 V1–V3。安装维护者按 V4 同步并核对。主控把去敏结果、必要原始证据定位和局限合入本批 `validation/implementation.md`，供后续原审核者复核。不同输入或方法只补验受影响结论。
4. I4：原知识维护者按第 6 节核对实际差额。完成必要集成和读回后再进入原交付流程。本计划不触发提交、远端操作或业务仓库变更。

## 3. 验证入口、输入与预期观察

- V1 / AC1：使用已有原生 Agent 入口和独立中性临时项目副本。两侧同一请求、相同旧候选和项目起点，仅提供各自方法。执行者不看评价条件、版本优劣、下列预期或对方结果。观察实际 Author 候选形成、Architecture 评估和调查记录。先跑能检验选择的最短正常旅程：并存、翻页与收藏、关闭一方、再使用另一方。由主控用固定运行探针核对 Shelf 三页及收藏 a、b、Notes 独立和广播两次确认，区分错误拆分丢状态与错误共享破坏隔离。探针不预制被测结果。
- V2 / AC2：核对原作者收到同源发现后的修订与原独立评审复核，按真实退回原因选择原 profile。对照改前后读写、调用、恢复及主控再次派工的先后。逐次区分解决事实或质量缺口的必要复审与未减少关键未知、未纠正缺陷的往返。没有实际主控触发记录时，只报告已观察范围；确需补证时仅补可触发该信号的正常回程。
- V3 / AC3：独立评价者先匿名读真实工具记录、方案、复审和运行输出，再由主控揭示方法映射并核对。遵守执行前固定的起止事件，比较从同一请求开始到首个满足预定质量条件的可运行探针闭环的实际经过时间；另列规划推进、等待和环境差异。无成功终点则报告未完成及观察截止，不能以命令退出、方案获批或主观估计代替。保留首次失败，分辨设施失败、未执行、行为失败及退化。若两侧都正确或往返相同，照实报告，不能宣称普遍加速。
- V4 / AC4：按 `guru-upgrade-tools` 完整 `local_candidate` 合同同步已有 checkout，核对实际 `.trellis/workflow.md` §1.1 和 `.trellis/guru-team/skills/packages/` 下两个相同相对路径，检查声明平台入口仍指向正确方法。用 `python3 .trellis/scripts/get_context.py --mode phase --step 1.1` 读回实际调度；对两个包用 `bash .trellis/guru-team/scripts/bash/discover-skill-contract.sh --root . --mode installed --skill <实际技能 ID> --json` 核对入口，另读正文及未改 Approval 的引用。定向重应用后运行 `bash trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh`，核对本次 `.new`、`.bak`、用户内容与 Task/session 保留。机械检查不证明真实 Agent 行为或外部安装。无需完整多平台升级或 Release 矩阵。

## 4. 停止条件与适用回退点

充分证据回答既定问题后停止临时实验。若输入或版本不可比，保留首轮并说明哪项结论受限；设施反复失败则重评最小复现或报告缺口，继续独立可做的部分。若方法导致必要隔离丢失，回原作者修订对应前提并让原审核者复核受影响部分。范围变化回 Clarify，机制变化回候选评估。安装冲突时停止受影响的同步，经原工具维护者恢复本次受管内容，不覆盖并行改动。无数据迁移或线上回滚。

## 5. Delivery Policy（唯一）

`full`。本批承担 AC1、AC2、AC3、AC4，不预留后继切片。主控须交付实际方法、行为对照与受影响分发验证；真实缺口留给原负责方，不以声明或合并替代整体验收。全部要求和剩余责任由原 Task Completion 最终判断。

## 6. Docs SSOT Plan（唯一）

`delta_first`。第 2 节的三处方法正文各归其原 owner。原 `guru-maintain-requirements-design-test-ssot` 在真实验证后核对 `docs/{requirements,design,test}/current/review-sufficiency.md` 的 R717/D717/T717 相关关系及 `behavior-validation-method.md` 的 R826-02/D826-01/T826-03、04。只整合实际新增的规划时机、直接引用及验证边界，不复制方法，不改变共同覆盖和测试原则。若已有引用足够则保留原文。直接读者是 Author、Architecture、主控和原评审。`docs/architecture/03-domains/review-sufficiency.md` 的职责及设计宪法不变，无基线贡献。真实差额由原维护者在本地 TaskCommit 前按目标版本整合并读回，提交后独立 Review 核对实际前后差异；本阶段不写共享正文。
