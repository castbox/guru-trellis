# #986 跨技术栈正负向设计铁律与注意力收敛需求贡献

来源：[Issue #986](https://github.com/castbox/guru-trellis/issues/986) 及其[审核评论](https://github.com/castbox/guru-trellis/issues/986#issuecomment-7723301971)。
适用前驱：`main@b87c24257461109d611225a2159049a0890bf759`；Task `986-design-iron-laws`（`generation=0`），Delivery `ef1540a9-9912-4fb6-85b7-65e0e8f978d0`。
状态：由原 RDT owner 在工程验证完成后整合至对应 `current` 单元并逐份回读（`integrated_pending_review`，待 `TaskCommit` 与独立 `guru-review-branch` 审核）。

## R986-01 / BEH986-CLEAN-ISSUE：Issue 创建与审核热区正负向铁律锚定

整合目标：`docs/requirements/current/issue-content.md`。

- `issue-content.md` 及 `guru-create-issue`、`guru-clarify-requirements`、`guru-review-change-request` 在创建、澄清与就绪审核热区必须应用跨技术栈工程设计与反防御受管规范 `.trellis/spec/workflow/clean-design-and-anti-defensive-policy.md`。
- 正文只表达业务行为、职责归属、完整分支条件与边界外沿可观察结果，不预设技术栈防御性机制或非核心业务交付目标的自研加密/签名/`KeyRing`/重放随机数/参数 TTL、特性启停开关、对配置键值的测试断言、并发锁、幂等表、账本、调用预算与基础设施失败兜底。
- 除该项本身即为当前需求明确的核心业务交付目标外，上述无依据负向信号须在当轮草稿或审核中直接剔除或退回，不转化为待确认产品选项、风险提示或强制后续跟进；真实身份认证、权限校验、敏感信息脱敏与密码哈希责任完整保留。

## R986-02 / BEH986-CLEAN-POLICY-AND-WRITING：跨技术栈工程规范单写、有界读取与清晰写作瘦身

整合目标：`docs/requirements/current/behavior-validation-method.md`。

- 建立跨技术栈通用受管工作流规范 `clean-design-and-anti-defensive-policy.md`，单写 6 项正向设计要求、9 类跨栈负向信号及唯一例外边界（核心业务交付目标 + 真实认证/鉴权/脱敏/密码哈希保留），不与具体语言、框架、数据库、云服务或特定仓库耦合。
- `quality-guidelines.md#test-and-validation-value` 保持测试有效性、边界、替身语义与每轮证据去重/复用的唯一跨阶段方法，明确按小节有界读取（至 `## Validation Scope Ownership` 前），并将其末尾已退役历史夹具说明剥离至独立 `quality-guidelines-historical.md`。
- `clear-technical-writing.md` 由中英逐段重复压缩为中文主正文加必要的已核对 ASD-STE100 Issue 9（2025-01-15）英文专有来源术语与采用边界，100% 保留 `GTW-001`–`GTW-012` 编号、义务强度、复合条件保义、未知执行者禁编造、`literal`/脱敏及加载自检责任。

## R986-03 / BEH986-PLANNING-ARCH-TASKFREE：规划、架构评估、规划审批与 Task-free 热区铁律内聚

整合目标：`docs/requirements/current/qualifier-applicability.md`。

- Phase 1 规划（`guru-author-task-plan` 的 `SKILL.md`、`planning-body.md`、`authoring.md` 与 `delivery-design.md` 模板）必须显式落实角色行为充分解耦、稳定业务身份与精确 `literal`/展示文案分离，以及状态/迁移/风险章节不诱导额外防御性状态字段、锁、幂等表、账本、预算、非核心业务加密签名/防重放、特性启停开关或降级兜底。
- 独立架构评估（`guru-maintain-architecture-baseline`）、规划审批（`guru-approve-task-plan`）与 Task-free 执行（`guru-execute-task-free-change`）在各自原门禁内对称核查上述正负向铁律；同时规定架构基线与领域权威文档必须保持通用原则与绝对职责边界永远置顶，历史演进说明与具名限定置底或置于独立历史/索引文件。

## R986-04 / BEH986-ATTENTION-COMPAT：注意力机制布局重构与零公共合同破坏

整合目标：`docs/requirements/current/qualifier-applicability.md`。

- 7 个目标 Skill（`guru-create-issue`、`guru-clarify-requirements`、`guru-review-change-request`、`guru-author-task-plan`、`guru-approve-task-plan`、`guru-maintain-architecture-baseline`、`guru-execute-task-free-change`）按“核心语义判断置顶（Primacy）、机械接口与确定性命令置中后、退出前强自检清单置尾（Recency）”收敛结构。
- 分散的三段式 `normal / solution / root` 资格适用样板合并为单一紧凑 `## Qualification Applicability` 段落，100% 保留原按需触发 `references/applicability.md`、未触发不全文加载/不发空判定的语义与 `#qualification-applicability` 锚点；已退役历史 `MIGRATION / Retired / pinned-old` 墓碑从常规必读路径剥离至按需参考，且 `Adopted-mechanism review` 拆出独立短文件供跨包有界读取。
- 零破坏既有公共 Skill I/O、JSON Schema、typed exits、CLI 参数与路由图；经 `guru-upgrade-tools` 同步 dogfood 与 4 默认平台投影（`antigravity`、`claude`、`codex`、`cursor`），零漂移、零 `.new`/`.bak` sidecar。
