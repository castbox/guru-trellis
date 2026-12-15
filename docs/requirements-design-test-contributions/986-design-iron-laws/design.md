# #986 跨技术栈正负向设计铁律与注意力收敛设计贡献

来源：[Issue #986](https://github.com/castbox/guru-trellis/issues/986) 与本 Delivery 批准的 `design.md`。
适用前驱：`main@b87c24257461109d611225a2159049a0890bf759`。承接 [Requirements](requirements.md) `R986-01..R986-04`。

## D986-01 / CON986-CLEAN-ISSUE：Issue 内容规范重组与三入口首尾锚定

承接 `R986-01`，整合目标：`docs/design/current/issue-content.md`。

- 重组 `trellis/skills/guru-team/packages/guru-clarify-requirements/references/issue-content.md`（100 → 65 行），在 §1 引用 `.trellis/spec/workflow/clean-design-and-anti-defensive-policy.md`、§2 将无依据负向信号与业务目标分离并要求当轮直接剔除、§3 约束验收只观察业务边界与完整正常/错误分支（禁止对配置键值作测试断言）、§4 植入出稿/过审前正负向铁律终检清单。
- 重构 `guru-create-issue/SKILL.md`（142 → 106 行）、`guru-clarify-requirements/SKILL.md`（354 → 152 行）与 `guru-review-change-request/SKILL.md`（187 → 121 行）为首部核心语义职责 + 中部 profile/机械调用 + 尾部 `Pre-Exit Design & Scope Gate` 布局，保留全部相对链接（`issue-content.md`、`issue-review-comment.md`）与 `semantic-retrieval.md` 归属边界（仅 `clarify` 引用，`review-change-request` 不引用）。

## D986-02 / CON986-CLEAN-POLICY-AND-WRITING：跨技术栈受管规范、历史剥离与清晰写作单语收敛

承接 `R986-02`，整合目标：`docs/design/current/behavior-validation-method.md`。

- 新增 canonical 受管规范 `trellis/presets/guru-team/spec/workflow/clean-design-and-anti-defensive-policy.md`（31 行），定义 6 项正向准则、9 类负向信号及核心业务交付目标唯一例外边界；在 `apply_guru_team_trellis_preset.py` 的 `MANAGED_SPEC_PATHS` 中保留 `[0]` 为 `clear-technical-writing.md`，将新规范与 `quality-guidelines-historical.md` 追加其后，统一受管哈希与漂移校验。
- `quality-guidelines.md`（2064 → 1751 行，净减 313 行）在 `## Test And Validation Value` 标题下显式声明跨包消费方只做有界小节读取（至 `## Validation Scope Ownership` 前），并将已退役 `#454/#389` 历史夹具迁入 `quality-guidelines-historical.md`，保留原单处内存 `compile(` 代码块与 Codex 执行根术语。
- `clear-technical-writing.md`（212 → 67 行，净减 145 行）收敛为紧凑中文主正文加 ASD-STE100 Issue 9 已核对英文来源表与 `GTW-001`–`GTW-012` 规则表，`review-sufficiency.md` 在共同权限加载点同步引用 `clean-design-and-anti-defensive-policy.md` 与有界 `Test And Validation Value` 小节。

## D986-03 / CON986-PLANNING-ARCH-TASKFREE：规划模板、架构基线置顶原则与注意力热区植入

承接 `R986-03`，整合目标：`docs/design/current/qualifier-applicability.md`。

- 更新 `guru-author-task-plan`（`SKILL.md`、`references/planning-body.md`、`references/authoring.md` 与 `templates/delivery-design.md`）：`delivery-design.md` §4 强制角色职责解耦及稳定身份与精确 `literal`/展示文案分离，§6 与 §7 显式禁止为填满模板诱导防御性状态、锁、幂等表、账本、预算、非核心业务加密签名/防重放、特性启停开关或兜底降级。
- 更新 `guru-maintain-architecture-baseline`（`SKILL.md` 291 → 128 行、`references/contract.md` 964 → 846 行）、`guru-approve-task-plan`（`SKILL.md` 277 → 124 行、`references/contract.md` 332 → 298 行）与 `guru-execute-task-free-change/SKILL.md`（112 → 92 行），在首尾注意力热区锚定正负向设计铁律，并在 `guru-maintain-architecture-baseline` 中确立架构基线文档“通用原则与绝对职责边界永远置顶，历史演进与具名限定置底或置入独立历史/索引文件”的组织约束。

## D986-04 / CON986-QUALIFIER-AND-ADOPTED-REF：Qualifier 单段合并、Adopted-Mechanism 短参考与历史墓碑剥离

承接 `R986-04`，整合目标：`docs/design/current/qualifier-applicability.md`。

- 在命中 `Qualification Applicability` 的目标 `SKILL.md` 中，将分散在文首、文中、文尾的三处 `normal / solution / root` 样板合并为单个紧凑 `## Qualification Applicability` 节（保留 `#qualification-applicability` 锚点及三份 `references/applicability.md` 短条件按需读取机制）。
- 将 `Adopted-mechanism review` 从 `guru-maintain-architecture-baseline/references/contract.md` 提取为独立短文件 `references/adopted-mechanism-review.md`（88 行，保留 `#adopted-mechanism-review` 锚点），并同步更新 `guru-maintain-architecture-baseline`、`guru-approve-task-plan` 与 `guru-review-change/references/review-method.md` 的相对链接。
- 将 `clarify`、`review-change-request`、`author`、`approve`、`maintain-architecture-baseline` 中的历史 `Retired / pinned-old / MIGRATION` 说明剥离至各自包内 `references/historical-migrations.md`，常规运行时零默认加载；不新增任何脚本分类器、状态存储或公共 API 变更。
