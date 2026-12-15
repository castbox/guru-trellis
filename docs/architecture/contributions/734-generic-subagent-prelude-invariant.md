# 跨仓通用子代理 Hook `actual prelude` 边界不变量：Architecture 候选贡献

Identity：`architecture-contribution-734-generic-subagent-prelude-invariant`；状态：`proposed`。归属 Task `734-adopt-upstream-hooks-traceability/g1`、Delivery `4a3f544d-c413-4aed-b33b-2becfa18d4c2`。用于当前 `final_plan`、工程验证后原 Architecture owner 的 `final_integration` / 回读与提交后独立 committed Review；不是 shared-current，也不构成实现通过或发布资格证明。

## 固定 Authority 与评估依据

- **固定 Before Authority**：Git `01585d86b3b0a11fecee96f7f13e857b40bebbcd` 下的 `docs/architecture/`；`baseline=guru-trellis-architecture`、`constitution=guru-trellis-design-constitution-v1`、`change_contract=guru-trellis-architecture-change-contract-v1`。
- **独立 `candidate_assessment` 结论**（`f1480676-6bba-4929-a80c-b8d37134c9e7`）：`exit_id=baseline_current`、`impact_kind=architecture_impact`、`change_path=target_native`、`adr.required=false`、`freshness_identity=sha256:eea298489c0e58cf4e3d8e75305ea023e23d2d3fd7d694b00dd6a11abe1c8c15`。
- **沿用决策（不新增 ADR）**：`ADR-POSTCOMMIT-INDEPENDENT-REVIEW`、`ADR-KNOWLEDGE-NAVIGATION-ISOLATION`、`ADR-EXPLICIT-REVIEW-OBJECT`、`ARCH-INT-014`、`ARCH-INT-016`、`ARCH-INT-023`、`guru-review-execution-boundary`。
- **完整 proposed leaf**：[review-execution.md](734-generic-subagent-prelude-invariant/proposed/docs/architecture/04-integrations/review-execution.md)，对应整合目标 `docs/architecture/04-integrations/review-execution.md`。本变更严守 leaf-only 规则，不修改 `docs/architecture/README.md`、`docs/architecture/04-integrations/distribution.md`、`docs/architecture/05-gaps/current-to-target.md` 或 `docs/architecture/adr/README.md`。

## 目标演进、方案比较与重评条件

本贡献在既有 `guru-review-execution-boundary`（`docs/architecture/04-integrations/review-execution.md`）与唯一可复用公共合同 `trellis/skills/guru-team/packages/guru-maintain-architecture-baseline/references/contract.md`（~L308–315）中显式固化跨仓通用子代理 Hook `actual prelude` 边界不变量：
1. **允许内容**：上游 `castbox/Trellis` 通用子代理 Hook `actual prelude` 仅允许提供简洁的工作区、调用方/任务指针、`.trellis/spec/` 目录与 `.trellis/workflow.md` 入口定位。
2. **禁止内容与跨会话隔离**：禁止内联任务 PRD、验收标准、实现总结、先前 pass 或 scope defense；通用 Hook 必须绑定当前会话自身上下文，禁止经由环境 `TRELLIS_CONTEXT_ID` 跨会话借用其他会话的活动 Task。
3. **显式目标优先**：Hook 注入的工作区或任务指针仅作定位提示，永不覆盖调用方或用户显式指定的独立审查目标、仓库根目录或活动 Task/Delivery 定位（同时覆盖正式审查与无 Task 的 `guru-review-change`）。
4. **平台边界与非工作区透传**：上游 `castbox/Trellis` 独占 Hook 模板所有权，Guru 不 patch 上游 Hook 或 agent 定义；Antigravity 非工作区内置子代理（`browser`、`image-generator`）保持纯透传（`{"decision":"allow"}` 且零 `Prompt` 改写），Cursor 通用子代理保持静默（`trellis-research` 等专用角色保留原上游行为）；遇不合规 prelude 仍沿既有 blocked/re-entry 或干净载体处理，不得假装遗忘。
5. **消费边界**：`guru-maintain-architecture-baseline/references/contract.md` 独占该可复用公共合同正文，`guru-review-branch` 与 `guru-review-change` 按既有引用消费而不复制正文。

**方案取舍**：
- 否决仅写 RDT 而不更新 Architecture Baseline / Architecture Skill 合同：独立审查者按 authority-first 顺序先读 Architecture 合同与 `review-execution.md`，必须在该层明确合法指针与上下文污染的边界。
- 否决将同一条款复制到 `guru-review-branch`、`guru-review-change`、`workflow-contract.md` 或新增 prelude 静态扫描器：避免多处漂移与机械检查替代 AI 语义判断。

**重评条件**：若上游 `castbox/Trellis` 修改通用子代理 Hook 注入内容结构、新增或变更受支持平台的 Hook 触发机制/非工作区内置子代理集合，或 Guru 改变独立审查首读隔离边界，原 Author 与 Architecture owner 须重新评估本不变量。

## 项目检查九关注点（`guru-trellis-architecture-change-concerns-v1`）

| 关注点 | 本批判断（`applicable` / `not_applicable` 与依据） |
| --- | --- |
| `authority-binding` | `applicable`：Planning 绑定 `guru-maintain-architecture-baseline:planning:3.0`（`candidate_assessment` 与 `final_plan`），非 Planning impact/promotion 绑定 `guru-maintain-architecture-baseline:6.0`（Delivery4.0）；同时绑定固定 before authority Git `01585d86b3b0a11fecee96f7f13e857b40bebbcd` 下的 `guru-trellis-architecture` 与 `guru-trellis-architecture-change-contract-v1`。 |
| `constitution-binding` | `applicable`：绑定 `docs/architecture/00-foundation/design-constitution.md`（`guru-trellis-design-constitution-v1`、`current`）；实际命中原则为 `mature-practice-applicability`、`concept-semantic-completeness`、`cohesion-change-isolation`、`minimum-necessary-complexity` 与 `debt-one-way-convergence`（通过上游公有 Hook 模板 + 单一公共合同正文 + 单一基线集成单元直接固化边界，不复制条款、不引入扫描器或防御性堆叠）。 |
| `boundary-and-decision` | `applicable`：需求权威为 `issue:castbox/guru-trellis#734`（gen-1）与 `pr:castbox/Trellis#78@313ff7a0f3a3f900d30e417d13d6675225c72c14`；目标边界为 `guru-review-execution-boundary`（`docs/architecture/04-integrations/review-execution.md`）与 `guru-maintain-architecture-baseline/references/contract.md`；唯一变更路径为 `target_native`；沿用 `ADR-POSTCOMMIT-INDEPENDENT-REVIEW`、`ADR-KNOWLEDGE-NAVIGATION-ISOLATION`、`ADR-EXPLICIT-REVIEW-OBJECT` 与 `ARCH-INT-014/016/023`，无决策冲突，无需新增 ADR。 |
| `owner-and-single-writer` | `applicable`：上游 `castbox/Trellis` 独占跨平台 Hook 模板；`guru-maintain-architecture-baseline` 独占可复用 `actual prelude` 公共合同正文及 `docs/architecture/04-integrations/review-execution.md` shared-current 晋升单写；原 RDT owner 独占 `docs/{requirements,design,test}/current/native-compatibility.md`；原 Bind/Review/Task 写集不变。 |
| `compatibility-and-exit` | `applicable`：`target_native` 不引入 legacy/adapter、dual-read 或兼容层；无公共 Skill Interface、typed exit、JSON schema 或 Task/Delivery 模型变更；`ai-tools.ts` 未在 PR `#78` 变动，保持既有 `51c4adcf` 22 平台 pinned inventory；`trellis-source.json` 与 `contract.md` 先行修改再由 `guru-upgrade-tools` 一次性同步四默认平台投影。 |
| `gap-and-deviation` | `not_applicable`：本批不新增、不恶化也不关闭任何已登记架构 GAP（保留 `docs/architecture/05-gaps/current-to-target.md` 现状与原 owner/closure condition），不引入临时偏移。 |
| `parallel-scope` | `applicable`：允许的 task-isolated 范围为本任务 `.trellis/tasks/12-15-734-adopt-upstream-hooks-traceability/`、`docs/architecture/contributions/734-generic-subagent-prelude-invariant*`、`docs/requirements-design-test-contributions/734-adopt-upstream-hooks-traceability-gen1/`、canonical `trellis-source.json` 与 `contract.md` 及本 worktree dogfood 同步副本；禁止竞争的 shared current（`docs/architecture/04-integrations/review-execution.md`、`docs/{requirements,design,test}/current/native-compatibility.md`）仅在工程验证后、提交前由原 single-writer 整合；严禁修改共享 `README.md`、`distribution.md`、`current-to-target.md`、`adr/README.md`、第 0 代历史 RDT 贡献或共享主 checkout。 |
| `evidence-and-freshness` | `applicable`：绑定本 Delivery `design.md`、本隔离贡献与完整 proposed leaf 的当前字节身份，以及工程验证（`validate_fork_source`、`check-skill-packages.sh` source+installed、`check-upstream-ownership.sh`、`check-dogfood-overlay-drift.sh`、`verify_dogfood_upstream_projection.py`、四平台真实事件 Hook 冒烟与受影响单元测试）及 `formal_fork_source_lock` / 完整 Release 矩阵等未验证边界。 |
| `review-and-promotion` | `applicable`：绑定本隔离贡献与完整 proposed leaf（无新增 ADR）、固定 `before_authority`（Git `01585d86b3b0a11fecee96f7f13e857b40bebbcd`）与 `expected_current_identity=guru-trellis-architecture`；生命周期严格按 `proposed`（`final_plan` 独立评估，本贡献文件保持 `proposed` 不可变）→ `integrated_pending_review`（工程验证后提交前由原 Architecture owner 写入 `docs/architecture/04-integrations/review-execution.md` 并完整回读）→ `reviewed_promoted`（`TaskCommit` 后经全新独立 reviewer 审查固定 committed range `B..H` 通过）。 |

本贡献当前仅为候选提案；实际同步、四平台 Hook 冒烟与提交后独立 Review 均未由本文件宣称完成。
