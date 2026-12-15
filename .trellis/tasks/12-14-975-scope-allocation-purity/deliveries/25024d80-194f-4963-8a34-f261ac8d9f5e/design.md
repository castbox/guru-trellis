# 补齐新增责任归属边界、独立交付建议与切片职责纯粹性（D1）设计

## 1. 设计目标、需求承接与内容基线

- **需求承接**：本设计完整承接 D1 `prd.md` 的 `REQ-01`、`REQ-02`、`REQ-03`、`REQ-04`、`SC-01..SC-05` 及 `AC-01..AC-02`，覆盖整体 Task `accepted_scope`（`.trellis/tasks/12-14-975-scope-allocation-purity/prd.md`，`sha256:394b081d63ed7f0c818e68e2b2cafd3f67fd953f59377784b9ded9eaae65889c`）。
- **开发基线与范围分离**：
  - 固定开发基线 `B`：`cec9945db1194a4453a6c8d672c972aced066658`（来源：`guru-sync-base` `operation=read` 对 `origin/main` 的固定 Git 对象读取结果）。
  - Planning 观察头 `H0`：`cec9945db1194a4453a6c8d672c972aced066658`（仅作规划期基线观察，不是最终实施提交）。
  - 内容范围：本次变更的 canonical step-local 合同文件、同步后的 dogfood 安装副本及 4 个默认平台投影文件、受影响扩展清单（`extension.json`）及本 Task/D1 规划文件。
  - PR 目标：`castbox/guru-trellis` 的 `main` 分支。
- **阶段适用 Architecture 结论**：独立 `candidate_assessment` 已返回 `baseline_current`（`impact_kind=no_architecture_impact`，基线 `guru-trellis-architecture`，设计宪法 `guru-trellis-design-constitution-v1` `current`，变更合同 `guru-trellis-architecture-change-contract-v1`，`freshness_identity=sha256:a85b74bb767d30035042052d2c024dc6160106fc73fc529872d594e8405c6a1b`）。本批无 Architecture contribution 或 ADR 需求。

## 2. 当前系统、边界与目标差额

- **前序交付**：无前序 Delivery（本批为全量 D1）。
- **当前文件与缺口**：
  1. `trellis/skills/guru-team/packages/guru-clarify-requirements/references/contract.md`（`## Delivery scope revision`，当前第 709–772 行）：已包含 `#778` 区分原合同修复、立即替换与独立后置能力的段落，但缺少：
     - 以当前已接受需求/行为/验收合同为基准区分“原合同缺陷修复/等义措辞修正”与“超出原合同的新能力”，并明确禁止仅因可观察行为变化认定新增需求或改写旧锚点逃避归属判断；
     - 确认为本 Task 新增责任时交需求方在“当前 Delivery / 后继 Delivery”间选择且**不设默认**，并明确此前笼统“不要问我 / 按首选方案”不覆盖真实新需求歧义与范围选择（具体既有委托仍按 `workflow-contract.md#interaction-budget` 承接）；
     - 当前片处于 `checking`/`blocked` 或带有已知缺口时，对不依赖旧缺口修复且具备独立验收的新改动主动提出单独交付建议（确认后沿 `#778` 路径处理，不静默扩大为旧缺口修复）；
     - 实施中发现既有缺口时，先说明影响、投入与是否阻断本次交付再交需求方三选（“现在处理 / 后继片 / 后续 Issue”），且真正阻断必需验收的缺口不得靠延期措辞放行。
  2. `trellis/skills/guru-team/packages/guru-author-task-plan/references/authoring.md`（Delivery Policy 与 `### Public implementation operations`，当前第 206–216 行、第 376–388 行）：已消费 Clarify 归属结论与 `clarify_scope` 出口，但缺少：
     - 在带旧缺口/`checking`/`blocked` 切片上对独立新改动承接单独交付建议、在实施/规划返工中承接既有缺口三选与阻断不可延期规则（通过引用 Clarify 合同单点规则，避免正文重复）；
     - 同片范围返工时按独立用户旅程、依赖关系、兼容性与验收边界评估切片纯粹性，多旅程或明显过宽时给出拆分建议（每片职责、顺序、理由）或强耦合保留理由，独立参数扫描矩阵/专项 QA 巡检归为独立 QA Delivery 且功能必需验收留在功能片，需重订范围时复用既有 `clarify_scope` 返回原 Clarify。
  3. `trellis/skills/guru-team/packages/guru-create-delivery/references/contract.md`（`## 正向行为与判断` 与 `## 公共出口与唯一 consumer`）：已定义切片独立性/必要性判断和 4 个公开出口（`created`、`scope_revision_required`、`selection_required`、`blocked`），但缺少：
     - 按独立用户旅程、依赖关系、兼容性与验收边界判断切片是否纯粹；
     - 包含多个可独立验收交付的业务旅程或预计范围明显过宽时先给拆分建议（列明每片职责、顺序与理由）再询问需求方，确因强耦合无法独立交付时说明保留理由；
     - 独立参数扫描矩阵或专项 QA 巡检归为独立 QA Delivery、不与功能交付混在同一切片，同时功能自身必需验收留在功能片、不用切 QA 片规避功能完成条件；
     - 职责混杂需要重订范围时通过既有 `scope_revision_required` 返回原 Clarify，不新增公开出口、schema 或台账。
- **不改边界**：
  - 不修改三包的 `interface.json`、`commands.json`、`schemas/*.json`、`runtime/*.py`、`scripts/*`；
  - 不修改 `.trellis/workflow.md`、`trellis/workflows/guru-team/workflow.md`、`trellis/workflows/guru-team/references/routing.md`（两者均已完整映射 `scope_revision_required` 与 `clarify_scope`）；
  - 不修改 `docs/requirements/`、`docs/design/`、`docs/test/`、`docs/architecture/`。

## 3. 来源设计处置（唯一）

| 来源 locator / 条款 | 原承诺 | 处置 | 具体正文落点 | 理由 | 影响 | 上游处置 |
| --- | --- | --- | --- | --- | --- | --- |
| `SRC-03`：`.trellis/spec/workflow/workflow-contract.md#interaction-budget` | 仅对未决需求意图、实质范围/方案选择、新外部权威或完整展示的副作用集合询问用户；明确具体的既有委托在有效范围内承接，不制造无必要问题或额外授权记录 | `retain` | `trellis/skills/guru-team/packages/guru-clarify-requirements/references/contract.md#delivery-scope-revision`；`trellis/skills/guru-team/packages/guru-author-task-plan/references/authoring.md`；`trellis/skills/guru-team/packages/guru-create-delivery/references/contract.md` | 与 REQ-01/02/03 完全一致：Clarify 明确区分笼统免问（不覆盖真实新需求歧义与归属选择）与具体既有委托（仍按 `workflow-contract.md#interaction-budget` 承接），Author/Creation 仅在真实拆分/缺口选择处询问需求方 | 保持单一交互规范来源，无重复定义或冲突 | 无需上游修订 |
| `SRC-02`：`https://github.com/castbox/guru-trellis/issues/975#issuecomment-7700732355` | 移除 `scope_too_large`、`QA-` 前缀硬拦截与固定数字硬阈值；复用 `scope_revision_required` / `clarify_scope` 与 `#778` 归属流转，零公共 API 膨胀 | `retain` | `trellis/skills/guru-team/packages/guru-create-delivery/references/contract.md` 与 `trellis/skills/guru-team/packages/guru-author-task-plan/references/authoring.md` | 符合 `minimum-necessary-complexity` 与 `cohesion-change-isolation`，避免冗余出口与防御性硬拦截 | 零 Schema/Interface/runtime 变更，向后完全兼容 | 无需上游修订 |

## 4. 模块、职责与设计取舍

| 模块 / Owner | 输入 | 变更后行为 | 输出与边界 | 改动文件（canonical） |
| --- | --- | --- | --- | --- |
| `guru-clarify-requirements` | 实施期间新输入、当前已接受合同、当前切片状态与既有缺口事实 | 独占 `REQ-01`（原合同修复 vs 新能力基准、禁止按可观察变化误判与改写旧锚点、本 Task 新增责任交需求方二选且不设默认、区分笼统免问与具体委托）与 `REQ-02` 完整判据（带旧缺口/`checking`/`blocked` 切片主动建议独立交付且不静默扩大为修旧缺口；既有缺口先报影响/投入/阻断性再交三选且阻断必需验收不可延期放行） | 沿既有 `scope_ready` / `source_selection` / `revision_refs` / `scope_action` 交原 Author 与 stage owner；无新字段 | `trellis/skills/guru-team/packages/guru-clarify-requirements/references/contract.md` |
| `guru-author-task-plan` | Clarify 归属结论、当前 Delivery 规划与同片范围返工请求 | 引用 Clarify `#delivery-scope-revision` 承接 `REQ-02`（不复制规则正文），在 Delivery Policy/实施返工段落写明独立交付建议与既有缺口处置边界；承接 `REQ-03` 同片范围返工时的切片纯粹性评估、拆分建议/强耦合保留理由、独立 QA Delivery 边界，需重订范围时复用 `clarify_scope` | 写回 Delivery PRD/Policy 或通过既有 `clarify_scope` 返回原 Clarify；无新 profile 或出口 | `trellis/skills/guru-team/packages/guru-author-task-plan/references/authoring.md` |
| `guru-create-delivery` | Whole-Task `accepted_scope`、未分配范围、历史 Delivery 与候选切片范围 | 承接 `REQ-03` 创建期切片纯粹性评估（独立用户旅程、依赖关系、兼容性与验收边界）、多旅程/过宽拆分建议（每片职责、顺序、理由）与强耦合保留理由、独立 QA Delivery 边界（功能必需验收留在功能片），职责混杂需重订范围时复用 `scope_revision_required` 返回原 Clarify | 保持既有 4 个公开出口（`created`、`scope_revision_required`、`selection_required`、`blocked`）；无新出口、前缀拦截或数字阈值 | `trellis/skills/guru-team/packages/guru-create-delivery/references/contract.md` |
| `guru-upgrade-tools`（同步执行，非源码修改） | 本工作树已修改的 canonical 源 | 按 `AGENTS.md` §7 与 `ADR-CODEX-SHARED-SKILLS` / `ARCH-DOM-020`，在保留当前活动 Task/session 的前提下将三份 canonical 合同同步到 `.trellis/guru-team/skills/packages/...` 及 4 个默认平台（`antigravity`、`claude`、`codex`、`cursor`）对应的 3 个去重公共 `skill_root`（`.agents/skills/` 由 `antigravity` 与 `codex` 共用、`.claude/skills/`、`.cursor/skills/`），不向已退役的 `.codex/skills/guru-*` 写入公共投影 | 受管投影字节一致、无漂移、无残留 `.new`/`.bak` sidecar | `.trellis/guru-team/skills/packages/...`、`.agents/skills/...`、`.claude/skills/...`、`.cursor/skills/...`、`.trellis/guru-team/extension.json` |

**设计取舍**：
- 选择将 `REQ-02` 的完整语义规则单写在 `guru-clarify-requirements/references/contract.md#delivery-scope-revision`，在 `guru-author-task-plan/references/authoring.md` 写明 Author 侧承接职责并引用同一锚点；备选方案是在两份文件重复完整规则，因易造成日后规则漂移且违反 Issue #975 “无重复规则”要求而排除。
- 切片纯粹性规则（`REQ-03`）的核心判据放在 `guru-create-delivery/references/contract.md`，并在 `guru-author-task-plan/references/authoring.md` 明确同片范围返工适用同一判据并通过 `clarify_scope` 回 Clarify，避免把 Creation 出口职责混入 Author。
- 语言分工遵循 GTW-012 与各文件既有语言：`guru-clarify-requirements/references/contract.md` 与 `guru-author-task-plan/references/authoring.md` 全文为英文，新增段落保持精确清晰的英文（符合 GTW-001..012）；`guru-create-delivery/references/contract.md` 全文为中文（含少量固定英文小节），新增段落使用精确清晰的中文，保留所有公共字面标识符原样。

## 5. 接口与数据

- **无新增或修改公共接口、Schema、DTO 字段、typed exit 或持久化数据**。
- 复用既有调用路径：
  - Clarify `delivery_active_task_scope_change` / `delivery_task_scope_revision` → 既有 `scope_ready` → Author `task_scope_requirements` → Clarify `task_scope_requirements_acceptance` → 既有 stage rework/stop 或 Creation。
  - Creation `delivery_creation` 发现切片职责混杂需重订范围 → 既有 `scope_revision_required` → 原 Clarify。
  - Author 同片范围返工发现切片职责混杂需重订范围 → 既有 `clarify_scope` → 原 Clarify。

## 6. 状态、顺序、正常与失败流程

本批不引入新状态或状态转换；执行顺序保持既有闭环：

1. **实施期新输入判断顺序（Clarify）**：读取完整新输入与当前已接受合同 → 区分“原合同缺陷修复/等义措辞修正（同片返工）”与“超出原合同的新能力” → 核对是否因旧缺口/`checking`/`blocked` 应主动建议单独交付 → 若确认为本 Task 新增责任，向需求方展示归属选择（当前 Delivery / 后继 Delivery，不设默认）→ 沿 `#778` 原路径产出 `scope_ready` 并由 Author 更新当前片边界/Policy 或由 Creation 创建后继片。
2. **既有缺口发现处置顺序（Clarify / Author）**：实施中发现既有缺口 → 说明影响、投入与是否阻断当前必需验收 → 若阻断必需验收，禁止延期措辞放行；否则交需求方在“现在处理 / 后继片 / 后续 Issue”中明确选择并走对应原路径。
3. **切片纯粹性评估顺序（Creation / Author）**：读取已接受范围与候选切片 → 按独立用户旅程、依赖关系、兼容性与验收边界判断是否纯粹（含区分独立参数扫描矩阵/专项 QA 巡检与功能必需验收）→ 若需拆分，列出每片职责、顺序与理由后询问需求方；强耦合则说明保留理由 → 确认需重订范围时 Creation 返回 `scope_revision_required`、Author 返回 `clarify_scope`。

## 7. 恢复、兼容、迁移与集成

- **向后兼容**：零 Schema/Interface/exit/runtime 变化，既有所有调用方、测试用例、在途 Task 和旧恢复路径 100% 兼容。
- **迁移与安装同步**：源码修改不自动更新已安装副本；本工作树通过 `guru-upgrade-tools`（`local_candidate` 模式）同步 dogfood 与 4 个默认平台投影，保留本工作树所有活动 Task、session 与其他并行工作树；`local_candidate` 明确保留 `unverified=[formal_fork_source_lock]` 边界。
- **回滚与恢复**：本批无数据库/配置/远端发布迁移，仅修改仓库内 Markdown 合同与受管投影，异常时可直接在当前隔离 worktree 恢复文件或重跑 `guru-upgrade-tools` 恢复点。

## 8. 验证设计

遵循 `.trellis/spec/workflow/quality-guidelines.md#test-and-validation-value` 与 `AGENTS.md` §6（普通 Issue 执行定向验证，不扩张为完整多平台 throwaway 升级/Release 矩阵）：

| 验证 ID | 对应要求 / AC | 测试层 | 入口与输入 | 预期观察 | 证据边界 |
| --- | --- | --- | --- | --- | --- |
| VAL-01 | REQ-01..03 / AC-01 | 静态合同与 diff 语义审查 | 审阅三份 canonical 合同修改及 `git diff` 确认 `interface.json`/`schemas/`/`runtime/` 零变更 | 三组判据全部准确覆盖且无重复规则、无防御性硬阈值、与 `#778` 及 `Interaction Budget` 衔接一致，符合 `clear-technical-writing.md` | 静态合同证明，不宣称替代真实在线多轮 Agent 行为实验 |
| VAL-02 | REQ-04 / AC-02 | Package / Runtime 单元测试 | 在本 worktree 使用受管 Python 运行 `guru-clarify-requirements/tests`、`guru-author-task-plan/tests`、`guru-create-delivery/tests`（含 source 与 installed 视图检查） | 全部既有单元测试通过，确认未破坏既有 schema/runtime/contract 断言 | 覆盖三包现有自动化测试，不新增仅锁文案字面值的自证断言 |
| VAL-03 | REQ-04 / AC-02 | 投影同步、drift 与 sidecar 检查 | 运行 `guru-upgrade-tools`（`local_candidate`）同步本 worktree；随后运行 `trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh --repo .`，校验 canonical 与 `.trellis/guru-team/skills/packages/...` 及 4 个默认平台（`antigravity`、`claude`、`codex`、`cursor`）对应的 3 个去重公共 `skill_root`（`.agents/skills/` 由 `antigravity` 与 `codex` 共用、`.claude/skills/`、`.cursor/skills/`）共 5 处路径字节一致，确认 `.codex/skills/` 未写入已退役的 `guru-*` 公共投影，并扫描 `.trellis`、`.agents`、`.claude`、`.codex`、`.cursor` 下的 `.new`/`.bak` sidecar | `check-dogfood-overlay-drift.sh` 返回 0；4 个默认平台声明与 3 个公共 `skill_root` 及安装副本（每份合同共 5 处路径）与 canonical 逐字节一致；`.codex/skills/` 保持不含 `guru-*` 投影；零未处理 `.new`/`.bak` sidecar | `local_candidate` 保留 `formal_fork_source_lock` 未验证声明；完整多平台 throwaway 升级/Release 矩阵留归专门矩阵 Issue |

**测试价值说明**：按 `quality-guidelines.md#test-and-validation-value` 第 1 条“不得通过把固定声明与自身比较来自证”，本次变更全为 step-local Markdown 语义规则且无新脚本/schema 逻辑，因此不新增锁定中文/英文散文字面值的脆弱字符串匹配测试；改由既有三包完整回归测试 + 投影同步/drift/sidecar 机械检查 + 独立完整 Branch Review 语义审核共同提供充分证据。

## 9. Canonical 引用、本轮差额与实际未决项

- **命中权威**：`docs/architecture/README.md`、`docs/architecture/00-foundation/design-constitution.md`、`docs/architecture/06-governance/change-contract.md`、`docs/requirements/current/task-delivery-lifecycle.md`、`docs/design/current/task-delivery-lifecycle.md`、`docs/test/current/task-delivery-lifecycle.md`。
- **本轮差额**：全部为无差额（`no_architecture_impact`、`no_docs_update_needed`），不创建 Architecture contribution、ADR 或 RDT delta。
- **实际未决项**：无。
