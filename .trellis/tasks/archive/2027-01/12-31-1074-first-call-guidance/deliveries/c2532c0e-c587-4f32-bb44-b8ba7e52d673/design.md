# 标准流程调用指引设计

## 1. 设计目标、需求承接与内容基线

覆盖 D1 PRD 的 AC-A/B/C/D。首次调用者从当前入口取得正确形状，核验结果后继续。B 与规划观察 H0 均为建树时的 main@89ab2408a253d0e5ffbb7ae8380748ccbca08c16。内容含 B 到实际提交 H 的全部变化，PR 目标为 main。按 docs/architecture/README.md、00-foundation/design-constitution.md 与 06-governance/change-contract.md，独立 candidate_assessment 判定影响现行架构表述，采用 target_native，保持原决策。

## 2. 当前系统、边界与目标差额

无前序交付。trellis/skills/guru-team/packages 下 Clarify 的 invoke.py 使用 Path.cwd()，Readiness 的 issue_review.py 区分来源与全链目标，runtime/delivery_projection/candidate_cli.py 要求显式路径。工具已有准确校验。改动限于首次调用时可见的生成依据、引用和现行知识组织。

## 3. 来源设计处置（唯一）

下表逐项承接 [#1074 实施方案](https://github.com/castbox/guru-trellis/issues/1074)。各项不偏离来源，无需修改上游。

|条款、原承诺|处置与落点|理由和影响|
|---|---|---|
|1A 工作目录、签名和验收绑定|retain，§5 A、§6|把相邻参数隔开，只有验收成功写范围|
|1B 干净树路径与完整操作|retain，§5 B、§6|从已审差异取得非空文件，保留确定性内容计算|
|1C1 来源信封|retain，§5 C|区分来源和下游目标，消除错 kind|
|1C2 两阶段提取|retain，§5 C、§6|仅嵌套回执进入最终调用|
|2① 十维局部就绪与全链分开|retain，§4 Readiness|去除 4.0 专属字段干扰|
|2② 三拓扑与范围参考|retain，§4 Clarify|首读即可选入口，原锚点可达|
|2③ 候选参考与交接|retain，§4 Author 和 TaskCommit|一个方法服务两个阶段|
|2④ 路径、白名单与受管分发|retain，§7|四平台保持同一能力|
|3 现行优先、历史下沉及原 owner 晋升|retain，§7、§9|保留稳定身份、后继和证据边界|

## 4. 模块、职责与设计取舍

- guru-review-change-request 的 SKILL.md 先分三种局部 profile 与全链。references/issue-intake.md 自足解释十维、输入、出口和局部回程，保留共享 issue-content.md。全链读 contract.md。
- guru-clarify-requirements 置顶三种拓扑。把范围判断、分配和验收移入 references/scope-continuation.md。原 contract.md 的 delivery-scope-revision 等锚点只作导航。
- guru-author-task-plan 把固定范围和操作移入 references/delivery-candidate-operations.md。authoring.md 保留 fixed-delivery-range 和 public-implementation-operations 导航。guru-create-task-commit 的入口与合同、trellis/workflows/guru-team 的 workflow.md 和 references/routing.md 直指同一方法。路由仅交接身份、目录与位置。
- 只移动负向警告仍需猜测输入。增加宽松解析会改变错误语义。选择原 Skill 就地提供动作、边界和信号，脚本不新增分支。短参考增加一次选读，避免每次载入无关路径。当公开签名改变时，由原 owner 同步更新并复验消费者。

## 5. 接口与数据

A　三个 Schema2 profile 在 Task 所在 worktree 的仓库根（含 .trellis/scripts 的目录，不能进入 TaskRef 子目录）把 public_input 与 owner_result 交 invoke.sh --invocation - --json，后者内嵌相同输入并承接 source_selection、revision_refs。只受 --invocation 文件或 - 和可选 --json。两种写作前判断禁带 authority。验收成功绑定实际 requirements_locator 与原始字节 sha256 修订，blocked 可省。standalone_issue_requirements、standalone_wording_review 也直调。standalone_review 等保留三步。

B　在同一 worktree 仓库根从 pre_review_committed 取 task_ref、delivery_key、branch_review_commit。构造器用 --root .、--task、--delivery-key、--head、--paths。先复用同批 B，再取唯一最近前序已交付祖先，否则显式 --development-base 或 --observed-target 二选一。干净树也检查 git diff --name-only B H 的内容文件，含已删文件，至少一项，排除目录及任务、会话和私有元数据。保留原脏增量规则。原样传 candidate，另给 api_version=1.0、operation=begin_check、key、owner_role=implementation、owner_id=guru-delivery-implementation-projection、expected_phase=implementing。delivery.py begin-check --task 使用 --input 内联或树外普通文件，用后清理，不接受 stdin。

C　existing_issue_intake 和 issue_review_return 在仓库根使用 schema_version=1.0、public_input、owner_context.change_request、owner_result。来源为 kind=issue、repo、number、title、body、updated_at，与 issue.repo_ref 和 number 一致。2.0 无 transition 与全链字段。record、check、invoke 同用 --root . --invocation - --json。前两步禁带 validation_receipt。将 recorded.result 整体交给 owner_result，只把 checked.result.validation_receipt 交最终 validation_receipt。全链 4.0 同样提取，保留实际 transition 和原专属字段。standalone_issue_readiness 直接 invoke。

## 6. 执行顺序、正常分支与结构化错误返回

AI 先审来源、真实选择和业务条件，后调用原工具。C 的 formal_exit=false 仅供同一 owner 使用，正式 exit_id 才路由。A 的 scope_ready 按 task_key 区分写作和已发布范围。B 核对 base_ref、head_ref、paths 和工具生成的 content_ref 后进入 checking。多传 root 或缺路径报 invalid_arguments，错来源报 stale_identity，多传 status 报 schema_mismatch。失败停止下游，保留原诊断，回原 owner。未消费的临时资料由调用者清理，真实写入结果按原恢复合同确认。

## 7. 真实兼容、事务衔接与切片集成

保持完整 .trellis/guru-team/skills/packages/ 字面定位。通过原 references 白名单和 guru-upgrade-tools 同步工作流、受管包和四平台。保留配置、会话和用户修改，冲突归安装 owner。四份现行主文前置各自不变量，在同目录分离历史。原稳定 ID、别名、锚点和有效例外继续可达，历史行指明替代范围、后继和原始观察。没有新 API、持久化或迁移层。

## 8. 验证设计

V1 对 AC-A/B/C 在等价起点执行隔离的真实 Agent 新旧对照，先盲读原始工具动作及首次输出，再核公开状态。V2 用公开入口复核四类原拒绝和实际引用消费者，复用现有投影、scope、Candidate 和就绪测试。V3 对 AC-D 比对原文与现行或历史落点、引用、稳定 ID 及四平台受管结果。V4 读取 PR CI。首错、环境失败和未执行分开，证据覆盖对应判断即停止。小样本不支持推算成功率。

## 9. Canonical 引用、本轮差额与实际未决项

docs/{requirements,design,test}/current/required-contract-reading.md 承接 R848/D848/T848 的按需入口、既有完整读取和证据分层，补本轮四处调用。架构隔离贡献见 docs/architecture/contributions/1074-first-call-guidance.md。无决策、权限、GAP 或兼容退出调整，无需 ADR。原维护者在提交前整合并读回。无未决项。
