# 第 1 代交付后纠错：跨技术栈正负向铁律边界收敛与预设静态清单拆分架构候选贡献

Identity：`architecture-contribution-986-design-iron-laws-gen1`。状态：`proposed`。归属 Task `986-design-iron-laws`（`lifecycle_generation=1`）与 Delivery `3db9a302-730f-43e3-b363-56817cd67b8b`。

固定 before 为 `4dcaa4503e0f5c84ff35509ba4c00185c56a34ed` 的 `docs/architecture/`（`guru-trellis-architecture`、`guru-trellis-design-constitution-v1`、`guru-trellis-architecture-change-contract-v1`）。独立 `candidate_assessment`（`freshness_identity=sha256:4c0f9573ae1187bbe2d399ec176c452e502dd19d5728d9f3c90bb35ee04fe790`）结论为 `architecture_impact`、`change_path=target_native`、`adr.required=false`，适用 `ADR-005`、`ADR-009`、`ADR-022`、`ADR-024`、`ADR-CONDITIONAL-QUALIFICATION`、`ADR-EXPLICIT-TASK-QUALIFICATION`、`ADR-REVIEW-SUFFICIENCY`、`ADR-KNOWLEDGE-NAVIGATION-ISOLATION` 与 `ADR-POSTCOMMIT-INDEPENDENT-REVIEW`。保留第 0 代历史贡献快照 `docs/architecture/contributions/986-design-iron-laws.md` 原样不改。

## 完整拟写目标（Proposed Targets）

在规划批准、完整实现与定向工程验证完成后，由原 Architecture 维护 owner 通过 `delivery_promotion(stage=final_integration)` 窄更新以下四处当前单元（同时将 `#986` 跨栈通用职责原则融入对应当前主题规则前部、批次演进记录置底，不修改共享根索引 `docs/architecture/README.md`，不新增 ADR）：

1. **`docs/architecture/01-current/system.md`（`ARCH-CUR-068`、`ARCH-CUR-072`、`ARCH-CUR-073` 关联当前能力）**：
   - 对齐 `clean-design-and-anti-defensive-policy.md` 的四层适用边界（无依据 9 类机制当轮剔除、用户显式确认核心业务交付物本身例外、真实认证/权限过滤/脱敏/密码哈希保留、协议固有 `timeout/cancel` 与不确定性 LLM API 既有有界调用重试保留）；
   - 记录 7 个需求/规划/架构/Task-free Skill 的首部高密度近距锚点与按 `profile / stage / typed_exit` 分域的尾部 `Pre-Invoke Semantic Self-Check`、`quality-guidelines.md#test-and-validation-value` 止于 `## Validation Scope Ownership` 前的跨包有界读取边界（及 `#250/#577/#636` 活跃验证章节保留于 `quality-guidelines.md`），以及全部 41 个 active Skills 公共 I/O、闭合 JSON Schema 与路由图零改动。
2. **`docs/architecture/03-domains/ownership.md`（`ARCH-DOM-005`、`ARCH-DOM-008`、`ARCH-DOM-041`、`ARCH-DOM-051`、`ARCH-DOM-055`、`ARCH-DOM-056` 关联职责边界）**：
   - 明确 `guru-author-task-plan` 仅对 Delivery profiles 调用 `author_candidate_set`（整体范围 `requirements_scope_set` 归 `guru-clarify-requirements` 独占，Author 整体范围争议经 `clarify_scope` 返回），以及 `guru-maintain-architecture-baseline` 中 `guru-review-branch/scripts/inspect-review-execution.sh` 仅用于 `planning` 与 `branch_review`（`implementation_discovery` 直接核查原生 prelude 与对象定位器）；
   - 明确 `preset_managed_inventory.py` 单一职责承载预设静态受管规范/源路径、共享 Schema 白名单、历史废弃脚本哈希与受管区块常量，而 `apply_guru_team_trellis_preset.py` 保留安装事务逻辑与顶层 `MANAGED_ASSET_PATHS` AST 字面量并重导出兼容符号。
3. **`docs/architecture/04-integrations/distribution.md`（`ARCH-INT-001`、`ARCH-INT-039`、`ARCH-INT-054`、`ARCH-INT-058`、`ARCH-INT-059` 关联分发一致性）**：
   - 记录 `apply_guru_team_trellis_preset.py` 通过同目录 `SCRIPT_MODULE_DIR / "preset_managed_inventory.py"` 按路径加载静态受管清单（兼容 `guru-upgrade-installation` 与 `guru-upgrade-tools` 的跨源动态加载且避免 `sys.modules` 跨 checkout 串读，`MANAGED_SPEC_PATHS[0]` 仍为 `clear-technical-writing.md`）；
   - 校准分发验证覆盖表述：22 声明平台投影覆盖由 `test_issue_content_distribution.py` 与 `test_planning_body_distribution.py` 提供，而 `test_review_sufficiency_distribution.py` 覆盖 `claude`/`codex`/`cursor` 三平台投影加项目共享 `.trellis/spec/workflow/` 受管规范字节、`extension.json` 哈希、reapply、零 sidecar 与本地编辑 `.new` 冲突保护（具体观察唯一定位至 `#986` 第 1 代测试记录）。
4. **`docs/architecture/06-governance/change-contract.md`（架构权威文档首尾组织纪律）**：
   - 保持“通用架构原则、核心不变量与绝对职责边界永远置顶，历史批次演进说明与具名过渡/例外限定置底或置于独立历史/索引文件”的规范性约束处于治理章节前部核心规则位，并将第 0/1 代批次整合出处说明置底。

本切片完整设计见 [D2 design.md](../../../.trellis/tasks/12-15-986-design-iron-laws/deliveries/3db9a302-730f-43e3-b363-56817cd67b8b/design.md)。

## 项目检查九关注点（Required Concerns）

| 关注点 | 本批判断（`applicable` / `not_applicable` 与依据） |
| --- | --- |
| `authority-binding` | `applicable`：Planning 绑定 `guru-maintain-architecture-baseline:planning:3.0`（`candidate_assessment` 与 `final_plan`），绑定固定基线 `guru-trellis-architecture`（`4dcaa4503e0f5c84ff35509ba4c00185c56a34ed`）与 `guru-trellis-architecture-change-contract-v1`。 |
| `constitution-binding` | `applicable`：绑定 `guru-trellis-design-constitution-v1`（`current`）；通过消除多热区重复长清单、恢复单一职责边界、拆出静态受管清单模块使非生成源码 `< 3000` 行，直接践行概念与语义完整性、职责内聚与变化隔离、最小必要复杂度及技术债务单向收敛。 |
| `boundary-and-decision` | `applicable`：采用 `target_native`；遵循 `ADR-005`、`ADR-009`、`ADR-022`、`ADR-024`、`ADR-CONDITIONAL-QUALIFICATION`、`ADR-EXPLICIT-TASK-QUALIFICATION`、`ADR-REVIEW-SUFFICIENCY`、`ADR-KNOWLEDGE-NAVIGATION-ISOLATION` 与 `ADR-POSTCOMMIT-INDEPENDENT-REVIEW`，无需新增 ADR（`adr.required=false`）。 |
| `owner-and-single-writer` | `applicable`：各语义 Skill 单一 owner 保持不变（`requirements_scope_set` 唯一归属 `guru-clarify-requirements`，`author_candidate_set` 唯一归属 Delivery 级 `guru-author-task-plan`）；`clean-design-and-anti-defensive-policy.md` 单写跨栈正负向完整准则；`apply_guru_team_trellis_preset.py` + `preset_managed_inventory.py` / `guru-upgrade-tools` 单写受管投影；shared current 由 RDT 与 Architecture 原 maintenance owners 串行单写。 |
| `compatibility-and-exit` | `applicable`：`target_native` 原位收敛 Markdown 控制面与静态清单模块，不引入 dual-read 或兼容开关；41 个 active Skill 的 `interface.json`、`commands.json`、闭合 JSON Schema、typed exits、CLI 参数、跨包锚点及 `MANAGED_ASSET_PATHS` AST 提取与模块属性重导出保持 100% 兼容。 |
| `gap-and-deviation` | `not_applicable`：本批不新增、恶化或关闭已登记的 `ARCH-GAP-*` 项，亦不引入临时架构偏移。 |
| `parallel-scope` | `applicable`：Planning 与实施阶段仅写本任务第 1 代隔离贡献、canonical 规范/Skill/安装器清单模块、配对测试及本工作树受管投影；shared current 仅在提交前由各自原 single-writer 整合，不触碰共享根 `README.md` 或第 0 代历史快照。 |
| `evidence-and-freshness` | `applicable`：Planning `final_plan` 绑定本 Delivery `design.md` 原文字节 SHA256 与本贡献文件字节 SHA256；提交前绑定 `guru-upgrade-tools`、`check-upstream-ownership.sh`、`check-dogfood-overlay-drift.sh`、安装器/分发回归、目标包单测及 `test_434_workflow_prose.py` 整套实测事实。 |
| `review-and-promotion` | `applicable`：本贡献在 `final_plan` 接受独立 Architecture 评估，于实现与工程自检后经 `delivery_promotion(stage=final_integration)` 写入并逐份读回（`integrated_pending_review`），随 `TaskCommit` 进入固定 `B..H` 一次独立 committed Review 后晋升为 `reviewed_promoted`。 |
