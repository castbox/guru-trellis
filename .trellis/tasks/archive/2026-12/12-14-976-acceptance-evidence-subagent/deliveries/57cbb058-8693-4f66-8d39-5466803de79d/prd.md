# D2 #976 验收后三项 P2 修复（证据路径命名空间、#734 R3 条款补齐与四平台措辞同步）需求

## 1. 整体来源与术语

- **公共 `accepted_scope`**：`.trellis/tasks/12-14-976-acceptance-evidence-subagent/prd.md`（`sha256:1cb5259142eb9f93a424e73eafa7592f05a7e0ecca05d4187e09c74b88ff3e1a`），本批 `scope_ref.anchors` 为 `REQ-06`、`REQ-07`、`REQ-08`、`REQ-05`、`AC-05`、`AC-06`、`AC-07`、`AC-04`。
- **DeliveryKey**：`{"task_id":"976-acceptance-evidence-subagent","lifecycle_generation":1,"delivery_id":"57cbb058-8693-4f66-8d39-5466803de79d"}`。
- **planning_root**：`deliveries/57cbb058-8693-4f66-8d39-5466803de79d`（相对 Task 根目录）。

| 标识 | Locator | 章节 / 条款 | 角色 | 本批用途 |
| --- | --- | --- | --- | --- |
| SRC-01 | `https://github.com/castbox/guru-trellis/issues/976` | 全文与复审评论 `#issuecomment-7700747912` | 要求（Direct Source） | 承接 `#976` 原有边界与严格非防御排除项 |
| SRC-02 | `https://github.com/castbox/guru-trellis/issues/734` | `### R3 失败分类、长命令与设备` 及 `#734` 验收复核三项 P2 发现 | 要求（Post-acceptance 来源） | 定义本批 `REQ-06`、`REQ-07`、`REQ-08` 与 `AC-05`–`AC-07` |
| SRC-03 | `.trellis/tasks/12-14-976-acceptance-evidence-subagent/prd.md` | 第 1–8 节（gen-1 更新版） | 已接受整体范围 | 唯一整体需求基线 |
| SRC-04 | `trellis/presets/guru-team/spec/workflow/workflow-contract.md` | L579–582、L935–937、L954 | 约定设计约束 | 承载运行态证据路径纠偏与 4 平台 dogfood 措辞更新 |
| SRC-05 | `trellis/workflows/guru-team/workflow.md` | L553（`#### 2.1 Implementation`） | 约定设计约束 | 承载运行态证据路径引用同步 |
| SRC-06 | `trellis/presets/guru-team/spec/workflow/quality-guidelines.md` | L88、L546–568（`### Failure attribution and infrastructure limits`）、L1858 | 约定设计约束 | 承载两条 `#734` R3 正常非防御条款与 4 平台 dogfood 措辞更新 |
| SRC-07 | `docs/{requirements,design,test}/current/{task-delivery-lifecycle,behavior-validation-method}.md` | `R976`/`D976`/`T976` 章节 | Canonical RDT authority | 同步更新本批三项 P2 修复对应的 RDT current SSOT |

核心术语沿用整体 PRD 第 1 节（运行态原始证据路径更新为 `.trellis/.runtime/guru-team/evidence/<task-id>/`）。

## 2. 整体与本批目标、非目标

- **背景与前序事实**：generation 0 Delivery D1（`462672ec-3e81-4457-b9a2-b3758a0a7002`，PR `#980`，合并提交 `cec3a54dba33965256d3bae07655d347e5aa3df3`，簿记 PR `#982` 合并提交 `fe7abe5087ae30fde04fdcef4ecfb0b58ed44f1e`）已交付 `REQ-01..REQ-05` 与 `AC-01..AC-04`。`#734` 验收复核在 `origin/main@b87c24257461109d611225a2159049a0890bf759` 发现三项归属 `#976` 的具体 P2 缺陷。
- **本批（D2）独立交付目标**：作为 generation 1 唯一全量修复切片，一次性交付 `REQ-06`、`REQ-07`、`REQ-08` 及对应 `REQ-05` 同步与验证，包括三份 canonical 文件修订、dogfood 与 4 个默认平台投影同步、RDT current SSOT 更新与定向校验。
- **本批排除项**：严格维持 `#976` 与 `AGENTS.md §2.1` 边界——不引入重跑次数预算、轮询时间阶梯、设备/写路径并发锁、具体技术栈预检兜底；不修改未直接涉及的其他历史文档中的平台措辞；不修改上游 `castbox/Trellis`；不新增 Skill、public DTO、schema 或生命周期阶段；不扩为完整多平台 Throwaway installer 矩阵；不重开 Issue `#976`。

## 3. 本批起点、前序结果、依赖与剩余责任

- **前序交付事实**：generation 0 D1（PR `#980`，合并提交 `cec3a54dba33965256d3bae07655d347e5aa3df3`）已合并至 `main`，其 `delivery_result` 与 `completion_results`/`closure_results` 均保留在 `task.json` 中。
- **本批起点**：发展基线 `B = b87c24257461109d611225a2159049a0890bf759`（`origin/main`），独立隔离 worktree `/Users/wumengye/Documents/GoProjects/guru-trellis-worktrees/976-acceptance-evidence-subagent-gen1`，分支 `feat/976-acceptance-evidence-subagent-gen1`。
- **输入与依赖**：无外部上游或前置 Issue 依赖；`.trellis/.runtime/` 已由 `.gitignore`、`reviewed_content.py` 及 preset installer 排除。
- **剩余责任与整体 Completion 条件**：D2 覆盖 generation 1 全部新增 P2 修复要求（无预留后继切片）；D2 合并后仍须由 `guru-review-task-completion` 对整任务完成度完成独立判断。

## 4. 本批调用方、场景与流程

- **SC-D2-01（对应 REQ-06）**：Phase 2 执行者与检查者在任意合法 `TaskId`（包括与 `python`、`evals` 等同名或近似的合法 `TaskId`，按 `ARCH-CUR-045`）下写入长命令输出、原始日志、截图与临时采集结果 → 统一落盘 `.trellis/.runtime/guru-team/evidence/<task-id>/`，结构上与 `.trellis/.runtime/guru-team/` 下控制子目录完全隔离，无需依赖不可强制执行的文字防碰撞警告。
- **SC-D2-02（对应 REQ-07）**：Phase 2 执行者或评审者遇到查看既有日志与观察后仍无法归类的验收失败，或需要真正修复测试设施机制本身 → 前者作为可能产品故障交回原 owner 有界诊断并说明预计投入；后者保留其适用正确性与根因判断，不得按文件路径一律豁免。
- **SC-D2-03（对应 REQ-08、REQ-05）**：读者与维护者查阅 `workflow-contract.md` 与 `quality-guidelines.md` 中的 dogfood 平台说明，以及安装/校验脚本核对 dogfood 投影 → 四处陈旧 3 平台表述全部一致反映当前 4 平台 dogfood 集合（`Antigravity, Claude, Codex, and Cursor` / `four-platform dogfood`），canonical/dogfood/4 平台投影零漂移、零 sidecar。

## 5. 完整行为、条件与约束

1. **REQ-06（运行态证据路径命名空间）**：
   - 将 `workflow-contract.md`（L579–582）与 `workflow.md`（L553）中的 `.trellis/.runtime/guru-team/<task-id>/evidence/` 改为 `.trellis/.runtime/guru-team/evidence/<task-id>/`。
   - 移除 `workflow-contract.md` 中“without colliding with existing runtime control subdirectories”这类依赖文字自觉的不可强制执行警告，仅保留单一安全 `<task-id>` 路径段与既有的规划正文分离、脱敏、只读 reviewer 写集边界。
   - 同步更新 RDT `docs/{requirements,design,test}/current/task-delivery-lifecycle.md` 中的 `R976-02` / `D976-02` / `T976`。
2. **REQ-07（`#734` R3 两条正常非防御条款）**：
   - 在 `quality-guidelines.md#failure-attribution-and-infrastructure-limits` 中简洁准确补齐：
     - 当查看既有日志与观察后验收失败仍无法分类时，作为可能产品故障交回原 owner 进行有界诊断，并说明预计投入；
     - 真正修复测试设施机制本身的改动保留其适用正确性与根因判断，不能按文件路径一律豁免。
   - 严禁加入固定重跑预算、轮询时间阶梯或并发排他锁。
   - 同步更新 RDT `docs/{requirements,design,test}/current/behavior-validation-method.md` 中的 `R976-01` / `D976-01` / `T976`。
3. **REQ-08 & REQ-05（4 平台 dogfood 措辞更新与投影同步）**：
   - 精确更新直接编辑的两份文件中 4 处陈旧 3 平台 dogfood 措辞：`workflow-contract.md` L935–937、L954 与 `quality-guidelines.md` L88、L1858。
   - 通过 `guru-upgrade-tools` 同步 dogfood 副本、`.trellis/guru-team/extension.json` 与 4 个默认平台投影，通过全部包、归属、漂移、零 sidecar 与定向 Python 单测。
4. **来源设计处置引用**：本批约定设计约束的唯一处置矩阵见本批 `design.md` 第 3 节。

## 6. 本批验收、验证方式与未决项

| AC ID | 对应要求 / 场景 | 验证入口与输入 | 预期可观察结果 |
| --- | --- | --- | --- |
| AC-05 | REQ-06 / SC-D2-01 | 读取 `workflow-contract.md`、`workflow.md`（canonical + dogfood）及 RDT `task-delivery-lifecycle.md` 完整 diff | 运行态原始证据路径统一为 `.trellis/.runtime/guru-team/evidence/<task-id>/`，不可强制执行的碰撞警告已移除，既有脱敏/只读边界保留 |
| AC-06 | REQ-07 / SC-D2-02 | 读取 `quality-guidelines.md`（canonical + dogfood）及 RDT `behavior-validation-method.md` 完整 diff | 两条 `#734` R3 正常非防御条款准确落地，零预算/阶梯/锁扩张 |
| AC-07 & AC-04 | REQ-08、REQ-05 / SC-D2-03 | 读取 4 处更新位置，运行 `guru-upgrade-tools`、`cmp`、`check-skill-packages.sh --mode source/installed`、`check-upstream-ownership.sh`、`check-dogfood-overlay-drift.sh`、递归 `.new`/`.bak` 扫描及受管 Python 定向单测 | 4 处均一致表述为 4 平台 dogfood 集合，全部确定性校验与单测通过，零漂移、零 sidecar |

未决项：无。

## 7. Canonical 引用与本轮差额

| Authority | Locator 与章节 | 本轮实际差额 / 影响 |
| --- | --- | --- |
| Requirements / Design / Test SSOT | `docs/{requirements,design,test}/current/{task-delivery-lifecycle,behavior-validation-method}.md`（`R976`/`D976`/`T976` 节） | 有增量差额：更新 `R976-02`/`D976-02` 证据路径命名空间与 `R976-01`/`D976-01` 两条 `#734` R3 条款及 `T976` 验证记录，经原 RDT owner 按 `delta_first` 在提交前整合回读 |
| Architecture Baseline | `docs/architecture/README.md`、`00-foundation/design-constitution.md`、`06-governance/change-contract.md`、`01-current/system.md`（`ARCH-CUR-045`）、`03-domains/ownership.md`（`ARCH-DOM-020`）、`ADR-ANTIGRAVITY-DEFAULT-PLATFORM` | 初步评估无架构边界变化（本批修正使运行态证据路径与 `ARCH-CUR-045` 命名空间一致、使两份 spec 措辞与已生效的 `ADR-ANTIGRAVITY-DEFAULT-PLATFORM` / `ARCH-DOM-020` 一致，不改 Architecture Baseline、Skill/DTO/schema/runtime）；交由独立 Architecture subagent 执行 `candidate_assessment` 与 `final_plan` 确认 |
