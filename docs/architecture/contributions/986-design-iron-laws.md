# 跨技术栈正负向设计铁律受管规范与需求规划链路注意力重构候选贡献

Identity：`architecture-contribution-986-design-iron-laws`。状态：`proposed`。归属 Task `986-design-iron-laws`（`lifecycle_generation=0`）与 Delivery `ef1540a9-9912-4fb6-85b7-65e0e8f978d0`。

固定 before 为 `b87c24257461109d611225a2159049a0890bf759` 的 `docs/architecture/`（`guru-trellis-architecture`、`guru-trellis-design-constitution-v1`、`guru-trellis-architecture-change-contract-v1`）。独立 `candidate_assessment` 结论为 `architecture_impact`、`change_path=target_native`、`adr.required=false`，适用 `ADR-005`、`ADR-009`、`ADR-022`、`ADR-024`、`ADR-CONDITIONAL-QUALIFICATION`、`ADR-EXPLICIT-TASK-QUALIFICATION`、`ADR-REVIEW-SUFFICIENCY`、`ADR-KNOWLEDGE-NAVIGATION-ISOLATION` 与 `ADR-POSTCOMMIT-INDEPENDENT-REVIEW`。

## 完整拟写目标（Proposed Targets）

在规划批准、完整实现与定向工程验证完成后，由原 Architecture 维护 owner 通过 `delivery_promotion(stage=final_integration)` 窄更新以下四处当前单元，不修改共享根索引 `docs/architecture/README.md`，不新增 ADR：

1. **`docs/architecture/01-current/system.md`（`ARCH-CUR-068`、`ARCH-CUR-072`、`ARCH-CUR-073` 关联当前能力）**：
   - 记录新增跨技术栈工程设计与反防御受管规范 `trellis/presets/guru-team/spec/workflow/clean-design-and-anti-defensive-policy.md`（与历史验证参考 `quality-guidelines-historical.md`）通过 `MANAGED_SPEC_PATHS` 分发至 `.trellis/spec/workflow/`，在不复制本仓 `design-constitution.md` 五原则正文的前提下为目标仓库提供 6 项正向要求、9 类负向信号与核心业务目标例外边界；
   - 记录 `clear-technical-writing.md` 收敛为中文主正文加必要的 ASD-STE100 Issue 9 英文专有来源术语与采用边界（`GTW-001`–`GTW-012` 语义完整保留），`Adopted-mechanism review` 提取为独立短参考 `adopted-mechanism-review.md`，以及 7 个需求/规划/架构/Task-free Skill 的首尾注意力布局收敛与常规必读历史墓碑剥离。
2. **`docs/architecture/03-domains/ownership.md`（`ARCH-DOM-008`、`ARCH-DOM-051`、`ARCH-DOM-055`、`ARCH-DOM-056` 关联职责边界）**：
   - 明确 `clean-design-and-anti-defensive-policy.md` 由 canonical preset 单写跨技术栈通用正负向工程规范，与 `subtraction-first-compatibility.md`（减法兼容对话与大文件拆分触发）和 `quality-guidelines.md#test-and-validation-value`（测试分层、替身语义与证据去重复用）职责正交；
   - 明确 Issue 创建/澄清/就绪审核、Phase 1 规划与 `delivery-design.md` 模板、独立架构评估/规划审批及 Task-free 执行四个控制面热区各自在原单一语义 owner 职责内应用该规范，当轮直接剔除或退回无依据防御性机制，不新增机械关键词扫描器、评分器或额外审批阶段，全部 Public Skill API、JSON Schema 与路由图保持不变。
3. **`docs/architecture/04-integrations/distribution.md`（`ARCH-INT-039`、`ARCH-INT-054`、`ARCH-INT-058`、`ARCH-INT-059` 关联分发一致性）**：
   - 记录 `clean-design-and-anti-defensive-policy.md` 与 `quality-guidelines-historical.md` 追加在 `MANAGED_SPEC_PATHS[0]` 之后纳入受管资产哈希与漂移检查，Skill 包内新增的 `references/adopted-mechanism-review.md` 与 `references/historical-migrations.md` 经 `skill_file_projection.py` 递归投影至 `.trellis/guru-team/skills/packages/` 及所选平台发现根，跨包相对链接与锚点（`#qualification-applicability`、`#adopted-mechanism-review`、`#test-and-validation-value`）在全部投影中保持一致可达。
4. **`docs/architecture/06-governance/change-contract.md`（当前知识与架构基线文档结构约束）**：
   - 在架构知识组织与维护规则中明确：架构基线与领域权威文档必须保持通用原则与绝对职责边界永远置顶，历史批次演进说明与具名过渡/例外限定置底或置于独立历史/索引文件，不在文档首部堆叠历史补丁稀释首部注意力；同时同步 `Adopted-mechanism review` 的独立短文件定位说明。

本 Delivery 的完整设计见 [D1 design.md](../../../.trellis/tasks/12-15-986-design-iron-laws/deliveries/ef1540a9-9912-4fb6-85b7-65e0e8f978d0/design.md)。原 Architecture owner 在实现与工程自检完成后于提交前整合上述四处目标并逐份读回（`integrated_pending_review`），再经 `TaskCommit` 与固定 `B..H` 一次独立提交后 Review 判定 `reviewed_promoted`。

## 项目检查九关注点（Required Concerns）

| 关注点 | 本批判断（`applicable` / `not_applicable` 与依据） |
| --- | --- |
| `authority-binding` | `applicable`：Planning 绑定 `guru-maintain-architecture-baseline:planning:3.0`（`candidate_assessment` 与 `final_plan`），绑定固定基线 `guru-trellis-architecture`（`b87c24257461109d611225a2159049a0890bf759`）与 `guru-trellis-architecture-change-contract-v1`。 |
| `constitution-binding` | `applicable`：绑定 `guru-trellis-design-constitution-v1`（`current`）；新增跨栈规范作为分发到业务仓的工作流规范，不复制本仓宪法正文或制造评分表（`ARCH-FND-006`），通过剥离历史墓碑、合并重复 Qualifier 样板与单语保义瘦身直接践行职责内聚、最小必要复杂度与单向收敛。 |
| `boundary-and-decision` | `applicable`：采用 `target_native`；遵循 `ADR-005`、`ADR-009`、`ADR-022`、`ADR-024`、`ADR-CONDITIONAL-QUALIFICATION`、`ADR-EXPLICIT-TASK-QUALIFICATION`、`ADR-REVIEW-SUFFICIENCY`、`ADR-KNOWLEDGE-NAVIGATION-ISOLATION` 与 `ADR-POSTCOMMIT-INDEPENDENT-REVIEW`，不推翻既有架构决策，无需新增 ADR（`adr.required=false`）。 |
| `owner-and-single-writer` | `applicable`：各语义 Skill 单一 owner 保持不变；`clean-design-and-anti-defensive-policy.md` 单写跨栈正负向准则；`apply_guru_team_trellis_preset.py` / `guru-upgrade-tools` 单写受管分发投影；shared current 仍由 RDT 与 Architecture 原 maintenance owners 分别串行单写。 |
| `compatibility-and-exit` | `applicable`：`target_native` 原位更新 canonical Markdown 控制面与受控测试断言，不引入 dual-read 或兼容开关；38 个 active Skill 的 `interface.json`、JSON Schema、typed exits、CLI 参数及跨包锚点（`#qualification-applicability`、`#adopted-mechanism-review`、`#test-and-validation-value`）保持 100% 兼容，旧版 schema 与测试夹具保留历史验证职责。 |
| `gap-and-deviation` | `not_applicable`：本批不新增、恶化或关闭已登记的 `ARCH-GAP-*` 项，亦不引入临时架构偏移。 |
| `parallel-scope` | `applicable`：Planning 与实施阶段仅写本任务隔离贡献、canonical 规范/Skill 资产、配对测试及工作树受管投影；shared current（`docs/architecture/` 与 `docs/{requirements,design,test}/current/`）仅在提交前由各自原 single-writer 整合，不触碰共享根 `README.md`。 |
| `evidence-and-freshness` | `applicable`：绑定本 Delivery `design.md` 原文字节 SHA256 与本贡献文件字节 SHA256；提交前绑定 `guru-upgrade-tools` 受管同步、`check-dogfood-overlay-drift.sh`、预设分发测试及 7 个目标包/runtime 单元测试执行事实。 |
| `review-and-promotion` | `applicable`：本贡献在 `final_plan` 接受独立 Architecture 评估，于实现与工程自检后经 `delivery_promotion(stage=final_integration)` 写入并逐份读回（`integrated_pending_review`），随 `TaskCommit` 进入固定 `B..H` 一次独立 committed Review 后方可晋升为 `reviewed_promoted`。 |
