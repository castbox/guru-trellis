# 补齐新增责任归属边界、独立交付建议与切片职责纯粹性（D1）实施与验证计划

## 1. 输入与引用

| 引用 | 章节 / 位置 | 用途 |
| --- | --- | --- |
| 整体 `accepted_scope` | `.trellis/tasks/12-14-975-scope-allocation-purity/prd.md`（`sha256:394b081d63ed7f0c818e68e2b2cafd3f67fd953f59377784b9ded9eaae65889c`） | 整体范围与 AC 基准 |
| D1 需求 | `.trellis/tasks/12-14-975-scope-allocation-purity/deliveries/25024d80-194f-4963-8a34-f261ac8d9f5e/prd.md` | 本批需求、场景与验收 |
| D1 设计与唯一来源设计处置 | `.trellis/tasks/12-14-975-scope-allocation-purity/deliveries/25024d80-194f-4963-8a34-f261ac8d9f5e/design.md`（§3 唯一来源设计处置、§4–§8） | 模块落点、取舍与验证设计 |
| 清晰写作规范 | `.trellis/spec/workflow/clear-technical-writing.md` | 所有新写/修改合同文本与提交/PR 说明的清晰度自检标准 |
| 交互预算规范 | `.trellis/spec/workflow/workflow-contract.md#interaction-budget` | 核对 Clarify/Author/Creation 询问与委托承接表述一致 |
| 测试与验证价值 | `.trellis/spec/workflow/quality-guidelines.md#test-and-validation-value` | 约束测试边界，避免锁文案自证断言并覆盖真实回归 |
| 独立候选评估 | `candidate_assessment`（`freshness_identity=sha256:a85b74bb767d30035042052d2c024dc6160106fc73fc529872d594e8405c6a1b`） | 确认 `no_architecture_impact` 与 `guru-upgrade-tools` 投影同步要求 |

- **起点与前序**：起点为隔离 worktree `/Users/wumengye/Documents/GoProjects/guru-trellis-worktrees/975-scope-allocation-purity` 分支 `guru/975-scope-allocation-purity` 位于 `origin/main@cec9945db1194a4453a6c8d672c972aced066658`；无前序 Delivery。

## 2. 有依赖顺序的步骤与文件责任

| 步骤 ID | 前置依赖 | 责任 Owner | 目标文件 | 改动行为 | 可审核产物与完成观察 |
| --- | --- | --- | --- | --- | --- |
| STEP-01 | Planning 批准与 Delivery 激活 | `guru-clarify-requirements` 合同维护 | `trellis/skills/guru-team/packages/guru-clarify-requirements/references/contract.md` | 在 `## Delivery scope revision` 补齐 REQ-01（原合同修复/等义措辞修正 vs 超出原合同新能力基准、禁止仅因可观察变化判为新增或改写旧锚点规避归属、本 Task 新增责任交需求方在当前/后继 Delivery 间选择且不设默认、区分笼统免问与具体委托）与 REQ-02（`checking`/`blocked`/已知缺口切片上主动提出独立交付建议且不静默扩大为修旧缺口；实施中发现既有缺口先说明影响/投入/是否阻断后交三选且阻断必需验收不可延期放行） | 英文合同段落清晰准确、与 `#778` 及 `Interaction Budget` 衔接一致，无重复规则或新接口字段 |
| STEP-02 | STEP-01 | `guru-author-task-plan` 合同维护 | `trellis/skills/guru-team/packages/guru-author-task-plan/references/authoring.md` | 在 Delivery Policy 与实施/同片返工段落承接 REQ-02（引用 Clarify `#delivery-scope-revision`，明确不静默扩大为旧缺口修复及阻断缺口不可延期）与 REQ-03（同片范围返工按独立用户旅程/依赖/兼容性/验收边界评估纯粹性、拆分建议含职责/顺序/理由或强耦合保留理由、独立 QA Delivery 边界且功能必需验收留在功能片、需重订范围时复用 `clarify_scope` 回原 Clarify） | 英文合同段落与 Clarify、Creation 职责清晰解耦，无规则正文复制、无新 profile 或出口 |
| STEP-03 | STEP-01 | `guru-create-delivery` 合同维护 | `trellis/skills/guru-team/packages/guru-create-delivery/references/contract.md` | 在 `## 正向行为与判断` 与 `## 公共出口与唯一 consumer` 补齐 REQ-03（按独立用户旅程、依赖关系、兼容性与验收边界判断切片纯粹性；多独立交付旅程或明显过宽时先给含每片职责/顺序/理由的拆分建议再询问需求方，强耦合无法独立交付时说明保留理由；独立参数扫描矩阵/专项 QA 巡检归为独立 QA Delivery 且功能必需验收留在功能片；职责混杂需重订范围时复用既有 `scope_revision_required` 返回原 Clarify，不新增公开出口、schema 或台账） | 中文合同段落清晰完整，既有 4 个公开出口不变，无 `scope_too_large` / `QA-` 前缀拦截 / 固定数量硬阈值 |
| STEP-04 | STEP-01..03 | `guru-upgrade-tools`（本 worktree 同步） | `.trellis/guru-team/skills/packages/...`、`.agents/skills/...`、`.claude/skills/...`、`.cursor/skills/...`、`.trellis/guru-team/extension.json` | 从本 worktree canonical 源通过 `guru-upgrade-tools`（`local_candidate`）按 `ADR-CODEX-SHARED-SKILLS` / `ARCH-DOM-020` 同步 dogfood 与 4 个默认平台（`antigravity`、`claude`、`codex`、`cursor`）对应的 3 个去重公共 `skill_root`（`.agents/skills/` 由 `antigravity` 与 `codex` 共用、`.claude/skills/`、`.cursor/skills/`），不向 `.codex/skills/` 写入已退役 `guru-*` 投影，并保留本 worktree 所有活动 Task、session 与主仓/其他并行 worktree 状态 | 4 个默认平台声明（3 个去重公共 `skill_root`）及 dogfood 受管文件与 canonical 字节一致，`.codex/skills/` 无 `guru-*` 公共投影，无遗留 `.new`/`.bak` sidecar |
| STEP-05 | STEP-04 | 工程自检与验证 | 见 §3 | 执行三包测试、`check-dogfood-overlay-drift.sh`、四平台逐文件比对、sidecar 扫描与 diff 核查；检查主仓 `/Users/wumengye/Documents/GoProjects/guru-trellis` 未被改动 | 全部定向检查通过，形成完整事实记录供本地 TaskCommit 与独立 Branch Review 消费 |

本批无真实临时限制，无需解除条件维护步骤。

## 3. 验证入口、输入与预期观察

按依赖顺序执行以下定向验证（遵循 `quality-guidelines.md#test-and-validation-value` 与 `AGENTS.md` §6）：

| 验证 ID | 实际命令 / 入口 | 环境与输入 | 预期结果 | 对应设计与 AC | 未验证边界 |
| --- | --- | --- | --- | --- | --- |
| VAL-01 | `git diff --stat` 与逐行审阅三份 canonical 合同及受影响包 `interface.json`/`schemas/`/`runtime/` | 本隔离 worktree | 三组语义判据完整覆盖且无重复；`interface.json`/`schemas/`/`runtime/` 零变更；无防御性硬阈值或新出口 | design §2–§6 / AC-01 | 静态合同审核，不替代真实多轮 Agent 在线行为实验 |
| VAL-02 | 使用受管 Python 运行 `pytest` / `unittest` 覆盖 `trellis/skills/guru-team/packages/{guru-clarify-requirements,guru-author-task-plan,guru-create-delivery}/tests` | 本隔离 worktree（通过 `resolve-python.sh` 解析受管 Python） | 三个包全部测试通过（0 failed / 0 error） | design §8 / AC-02 | 验证既有确定性运行时、schema 与契约回归 |
| VAL-03 | `bash trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh --repo .` + 4 默认平台（`antigravity`、`claude`、`codex`、`cursor`）对应的 3 个去重公共 `skill_root`（`.agents/skills` 由 `antigravity` 与 `codex` 共用、`.claude/skills`、`.cursor/skills`）及 `.trellis/guru-team/skills/packages` 相对 canonical 的逐文件 `cmp` 比对 + 验证 `.codex/skills/` 无 `guru-*` 公共投影 + `find .trellis .agents .claude .codex .cursor -name '*.new' -o -name '*.bak'` | 本隔离 worktree（完成 STEP-04 后） | `check-dogfood-overlay-drift.sh` 退出 0；受影响三份合同在 canonical、安装副本及 3 个去重公共 `skill_root` 共 5 处路径全部字节一致；`.codex/skills/` 不含 `guru-*` 公共投影；无未处理 `.new`/`.bak` sidecar；主仓 `git status --short` 保持干净 | design §8 / AC-02 | `guru-upgrade-tools` `local_candidate` 保留 `unverified=[formal_fork_source_lock]`；完整多平台 throwaway 升级/Release 矩阵按 `AGENTS.md` §6 不属于本普通 Issue 范围 |

## 4. 停止条件与适用回退点

- **停止条件**：
  - 同步投影时若 `guru-upgrade-tools` 发现未完成旧事务、受管文件意外冲突、或产生 `.new`/`.bak` sidecar，立即停止并按原 owner 规则处理，不得手工静默覆盖。
  - 若三包测试或 `check-dogfood-overlay-drift.sh` 失败，查明具体根因并修复后复验，不预填通过。
  - 若发现超出 Issue `#975` 范围的需求歧义或公共 API 变更压力，立即停止实施并返回原 Clarify。
  - 当 VAL-01..VAL-03 全部通过且无新发现/缺口时停止工程自检，进入本地 `guru-create-task-commit`、固定 Candidate `begin_check`、独立完整 Branch Review 与 Publication 流程，最终在 PR merge 前停止并向 Coordinator 报告。
- **回退点**：本批无数据迁移、外部配置或生产发布副作用；本地异常可回退当前 worktree 改动或通过 `guru-upgrade-tools` 原恢复路径回滚，不影响主仓或其他并行 worktree。

## 5. Delivery Policy（唯一）

- **Policy 类型**：`full`
- **本批整体覆盖**：完整覆盖整体 `accepted_scope` 的全部要求（`REQ-01`、`REQ-02`、`REQ-03`、`REQ-04`）与全部验收条件（`AC-01`、`AC-02`），无延后到后继切片的业务范围。
- **本批完成条件**：STEP-01..STEP-05 全部完成，VAL-01..VAL-03 全部通过，本地提交后通过独立完整 Branch Review（含 committed Architecture `branch_review` 判断）与 Publication 就绪校验并发布指向 `main` 的 PR（按本次执行边界停在 merge 前）。
- **与整体 Task Completion 关系**：无剩余切片计划不代表已通过验收；本批 Delivery 合并后仍须由 `guru-review-task-completion` 审核整体交付事实与证据后方成立 Task Completion。

## 6. Docs SSOT Plan（唯一）

- **策略**：`no_docs_update_needed`
- **依据**：核对 `docs/requirements/current/task-delivery-lifecycle.md`、`docs/design/current/task-delivery-lifecycle.md`、`docs/test/current/task-delivery-lifecycle.md` 及 `docs/architecture/{README.md,00-foundation/design-constitution.md,06-governance/change-contract.md}`，上述仓库级 SSOT 承载公共 Task/Delivery 生命周期、公开 API、治理与测试架构；本批与 `#778` 一致，仅在三个 Skill package 的 step-local Markdown 合同内补齐语义判断边界，零公共 API/状态/生命周期/架构改动，因此不需要新增或更新 RDT delta、Architecture contribution 或 ADR。
- **直接 consumer**：无 RDT/Architecture 共享晋升 consumer；本地 TaskCommit 后直接进入独立完整 Branch Review 与 Publication 资格检查（`no_change`）。
