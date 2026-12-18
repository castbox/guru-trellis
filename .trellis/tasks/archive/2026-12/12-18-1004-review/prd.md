# 正式分支审核采用两波三视角整体需求

## 1. 来源与术语

|来源|章节|角色与用途|
|---|---|---|
|[直接来源 #1004](https://github.com/castbox/guru-trellis/issues/1004)|行为要求、范围、约束与验收|确定主审与只读工作者的责任和可观察结果|
|同一 Issue|设计方案|约定设计，约束方法复用和接口兼容|
|同一 Issue|背景与问题|历史案例仅解释动机，不推断其他仓库的私有审核过程|

## 2. 背景与问题

正式主审在同一上下文承担架构、九维、业务和测试审核。独立变更审核已有分治，但实现派发和正式审核缺少直接的检出要求。

## 3. 目标与非目标

目标：让一次正式 Branch Review 就能同时覆盖架构与清洁设计、业务实现与边界、测试有效性三个独立视角，并让清洁设计与反防御规范、测试反证、校验-消费一致性在 Phase 2 实现与 Phase 3.5 审核两处被直接执行。

范围：

- `guru-review-branch` 的 `delivery_branch_review` 审核方法与合同。
- 共享方法 `review-method.md` 与 `quality-guidelines.md#test-and-validation-value`。
- `clean-design-and-anti-defensive-policy.md` 的适用 owner 声明。
- `trellis/workflows/guru-team/workflow.md` 的 Phase 2.1、2.2 与 Phase 3.5 文字，以及对应 dogfood 副本、README 与受管分发清单。
- 受影响的现行 Docs SSOT 单元，由 Planning 选定 Docs 策略后经原 RDT 与 Architecture owner 整合：`docs/architecture/04-integrations/review-execution.md`、`docs/architecture/adr/postcommit-independent-review.md`、`docs/architecture/03-domains/review-sufficiency.md`，以及引用 `guru-review-branch` 的 `docs/requirements/current/`、`docs/design/current/`、`docs/test/current/` 中相关单元（如 `behavior-validation-method.md`、`task-delivery-lifecycle.md`）。历史版本目录不追溯改写。

不在范围：上游 `castbox/Trellis` 源码与 Hook；业务仓库代码；固定审核轮数；审查台账、评分器、关键词扫描脚本；`guru-review-branch` 与其它 Skill 的公共 DTO、typed exit、schema 字段；完整多平台 Throwaway 安装矩阵。

## 4. 真实调用方、场景与流程

S1 实现者执行跨模块变更，经协调者自查后提交。S2 新开独立主审在固定范围先审架构，再汇总两名只读工作者的证据。派发受限时按 R1 处理。S3 修复提交后按 R3 复核。

## 5. 行为要求

### R1 正式 Branch Review 的两波三视角分治

`guru-review-branch:delivery_branch_review` 默认在同一次审核内执行：

- **Wave 1（隔离架构与清洁设计）**：由正式的新开独立 reviewer（即最终的主审本人）在读取任何 Task 叙述之前亲自完成，沿用现有“同一独立 reviewer 先做 Architecture 再做完整审核”的合同与 `guru-maintain-architecture-baseline:delivery_task_impact_sync(stage=branch_review)` 首读顺序，并直接读取 `clean-design-and-anti-defensive-policy.md`。审查职责归属、角色行为解耦、逻辑清晰、减法演进、无 hack 旁路，以及九类负向防御信号。不另派一名架构载体，因此不改变“Architecture 结果来自同一独立 reviewer”的现有规则。
- **Wave 2（两名不同的独立只读 subagent）**：Wave 1 完成后，主审再派发：一名审查业务实现完整度、真实业务分支与边界、校验层与消费层的契约一致性；另一名审查测试有效性、真实声明入口与改动反证。
- **主审综合**：主审亲自核对各视角的原始证据、化解矛盾、补充缺口，亲自完成 AI Review Gate，并沿用现有 `review-branch`、`check-review-gate`、`invoke` 与两个结果槽位。

主审与所有 worker 都不得是该候选的作者或实现者。Wave 2 的 worker 只做只读审查，遇到计划外观察按现有合同只返回候选形状。

九维责任归属：三视角不改变九个充分性维度（requirements、design、implementation、tests、docs_ssot、cross_layer、compatibility、deployment_and_operations、verification_completeness）的最终判断责任，它仍由主审承担，worker 只提供各自视角的证据。三个视角未明确承担的维度及内容（如 docs_ssot、deployment_and_operations、代码与 Docs 减法、公开发布影响）由主审亲自覆盖，不因分治而无人负责。

轻量豁免：纯文档措辞或极小单点改动由主审按实际范围语义判断，可不派发 worker，但仍须在现有 `adequacy_review` 各维度 summary 与 `delivery_review` 中体现三个视角各自的覆盖结论（不新增字段）；不设行数或文件数阈值。凡涉及跨层、多模块装配、重构或新增业务链路，必须派发。

派发能力不足的处理：Wave 2 worker 因平台并发或嵌套派发限制无法执行、未完成，或缺少必要独立性时，主审按现有调度规则分批或顺序派发；仍无法执行则沿用现有 `blocked` 路径，写明实际限制与已覆盖范围，不静默降级为单人审核，也不声称完整覆盖。

需与合同中“assigned generic/CLI reviewer 直接执行、不为同一职责再派发”的现有规则明确区分：该规则针对同一职责重复派发，本要求针对三个不同职责的分治。

### R2 三个检出动作

以下三个动作由对应视角在审核时执行。其中第 1、3 项已有现行来源，不得再写第二份定义，只补充适用边界；只有第 2 项的“校验层与消费层口径收敛”是新增定义：

1. **改动反证核对**：对 diff 中每个核心行为分支（校验、失败中止、权限、边界拒绝），说明“删除或回滚这段生产代码后，哪条经真实声明入口的测试会失败”；只能经内部 helper 命中，或删除后仍全部通过，按测试有效性缺陷处理。该动作是 `quality-guidelines.md#test-and-validation-value` 第 5 条的既有 AI 审核方法，仅把适用范围收紧为 Branch Review 对 diff 内每个核心行为分支逐项应用，仍不是强制变异测试门禁。
2. **校验-消费一致性核对**：同一输入在校验层与消费层的归一化、解析、默认值与哨兵值解释必须收敛为同一规则；出现两套口径按实现缺陷处理。
3. **防御性设计来源追溯**：diff 中新出现的锁、重试、降级/fallback、开关、幂等、账本、预算、自造加解密/签名、错误文本匹配等，必须追溯到已确认的核心业务交付目标；追溯不到的，当轮按负向信号直接要求删除，不降级为建议。该动作直接引用 `adopted-mechanism-review.md` 第 2 节与清洁设计规范，不另写判定标准，仅要求 Wave 2 两名 worker 也在各自视角对 diff 中新增机制执行。

### R3 修复后的复核

不增加固定轮数。首轮无发现即可通过。存在发现并提交修复后，`fresh_final_review` 由主审联合发现该类问题的对应视角，复核“修复增量与受影响消费者”；影响范围无法界定时回到完整三视角。该行为沿用现有 finding 闭环与 `fresh_final_review` 语义。

### R4 规范直达实现与审核

- `clean-design-and-anti-defensive-policy.md` 的适用 owner 声明增加 Phase 2 实现与 Phase 3.5 Branch Review。
- `workflow.md` Phase 2.1 的实现与检查派发清单（含 context manifests）包含该规范与上述三个检出动作的出处。
- Phase 2.2 提交前，实现协调者在当前会话中自答三个问题：核心改动删除后哪条真实入口测试会失败；校验与消费是否共用同一输入规则；本次每个保护分支、抽象、开关是否都有已确认的业务依据。不新增正式 Check、artifact、gate 或台账。
- `guru-review-branch` SKILL 与合同直接要求在审核前完整读取该规范，不再依赖间接引用。

## 6. 约束与依赖

- 复用 `guru-review-change` 已验证的两波分治与 `review-method.md`，把分治的适用范围扩展到正式 Branch Review；两个 Skill 各自保留自己的入口、typed exit 与结果，不互相调用。
- 不新增 Skill、DTO 字段、schema、typed exit、持久化状态或脚本判断；脚本仍只执行客观校验与记录。
- 单一来源：动作 1 锚定 `quality-guidelines.md#test-and-validation-value` 第 5 条，动作 3 引用 `adopted-mechanism-review.md` 与清洁设计规范，仅动作 2 的口径收敛要求作为新增定义写入 `review-method.md`，其它位置只引用；canonical 在 `trellis/` 下，dogfood 副本通过现有 managed preset 同步机制更新。

### 适用来源

- 来源证据：`castbox/ai-chat-roleplay-backend#3798` 固定范围 `c12c766b..bacda9ee` 的三视角审核报告（本地会话 36e8927c，仅作出处）。
- 权威：`trellis/skills/guru-team/packages/guru-review-branch/`、`trellis/skills/guru-team/packages/guru-review-change/references/`、`trellis/presets/guru-team/spec/workflow/{clean-design-and-anti-defensive-policy,review-sufficiency,quality-guidelines}.md`、`trellis/workflows/guru-team/workflow.md`、`docs/architecture/04-integrations/review-execution.md`。
- 必须保持 Interface 与 typed exit 兼容；独立性、首读隔离与单次审核两结果槽位的现有合同不变。
- 遵守 AGENTS.md 的验证范围：只做与变更相关的 package/runtime、canonical/dogfood/installed、reapply/drift 定向验证，不跑完整多平台矩阵。
- 已安装项目通过既有 `guru-upgrade-tools` 与受管 preset 同步获得变更；公共输入、输出、typed exit 与 schema 均不变，因此不新增迁移合同。需确认升级后受管文件不被回退、`.new`/`.bak` 按原 owner 处理。

## 7. 可观察验收与验证方式

- AC01 阅读 `guru-review-branch` SKILL 与合同可明确得到：默认的两波三视角分治、轻量豁免判断、修复后的受损视角复核、对清洁设计规范的直接必读；与既有“不为同一职责再派发”规则无冲突。
- AC02 三个检出动作各只有一份定义：动作 1 在 `quality-guidelines.md` 第 5 条，动作 3 在 `adopted-mechanism-review.md`，动作 2 的新增口径在 `review-method.md`，其它文件仅引用且不与既有来源重复。
- AC03 `workflow.md` Phase 2.1/2.2 与 Phase 3.5 文字、清洁设计规范的适用 owner 声明已更新；canonical 与 dogfood 副本一致，`check-dogfood-overlay-drift.sh` 无漂移；受管文件的安装与重新应用结果与 canonical 字节一致（沿用 `test_review_sufficiency_distribution.py` 类分发证据，不新增只锁定文案的断言）。
- AC04 现有 `delivery_branch_review` 的 gate/record/check/invoke 契约测试保持通过，公共输入输出与 typed exit 不变。
- AC05 受影响的现行 Docs SSOT 单元已由原 owner 整合，且与上述 Skill 与 workflow 正文一致。
- AC06 真实 Agent 方法验证（本 Issue 必需，按 `quality-guidelines.md` 的 Real Agent method comparison 应用）：在一个真实的多模块已提交范围上由新开 reviewer 按新流程审核一次，核对过程事实，而不要求复现固定发现数：Wave 1 由主审本人在读取 Task 叙述前完成；Wave 2 为两名不同的独立只读 worker；主审 Gate 引用原始证据；派发能力不足时按 `blocked` 如实报告；公共输出与 typed exit 不变。
- AC07 检出效果对照（单独报告，不阻塞交付）：在 `castbox/ai-chat-roleplay-backend#3798` 固定范围上记录是否检出测试入口绕过与校验-消费不一致两类，仅说明方法效果；未执行时标为未验证边界。

AC01、AC02 核对 S1 至 S3 的 R1 至 R4。AC03 至 AC05 核对分发、接口和文档。AC06 观察 S2。AC07 仅作补充观察。

## 8. 实际未决项

无。
