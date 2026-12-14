# D1 业务样本可验性与同条件批次设计

## 1. 设计目标、需求承接与内容基线

承接本片 PRD D1-R1–R4、D1-S1–S3、D1-AC1–AC4 和整体 R1–R4。将样本可触达检查与批次复用补入已有验证方法，不改变原生命周期和 owner。

开发基线 B 和规划观察 H0 均为 `400d3d00fe147195aa8b83a798046000d66bf07e`，来源是本轮明确采用的固定 main Git object。内容范围由原 constructor 保留完整 B..实际 HEAD 及 dirty 增量；未来 PR 目标 main 不替代 B。首次 D1，无前序 Delivery。

阶段适用 Architecture 为 `docs/architecture/README.md` / `guru-trellis-architecture`；constitution 为 `docs/architecture/00-foundation/design-constitution.md` / `guru-trellis-design-constitution-v1`；project checks 入口为 `docs/architecture/06-governance/change-contract.md`。独立 candidate_assessment 实际返回 `baseline_current`、`no_architecture_impact`、`promotion_state` 不在公共输出中，freshness 为 `sha256:90ba347a117d9a1e6c896f0d5d73601e52177165a2ee6c9d86a159fd066e0e04`。其理由是候选细化现有方法、不改变判断、执行、持久化或生命周期 owner，不新增公共合同、状态或共享协调。该结果不代替当前方案 final_plan，也不证明实现。

## 2. 当前系统、边界与目标差额

现有 `quality-guidelines.md#test-and-validation-value` 已定义项目启动、可用就绪、真实旅程、证据层级、清理及真实 Agent 匿名比较。Author planning-body 第3节已有同源方法引用，原 Phase 2 派工在 workflow 中实际加载该方法。无需修改 upstream `trellis-implement` agent。

差额仅为：选旅程时写清所需业务样本；对应真实验收前核对候选实际消费输入能触发该行为；相同候选、设备和构建条件下使用现有 suite 批次，检查命中、区分必要条件并保持原完整范围。现有样本缺失与证据复用规则在同一方法内收敛，不建立预检阶段或登记表。

## 3. 来源设计处置（唯一）

#945 未指定规范性实现方案。原 Issue 的边界、Task 需求和已采用的现有单一正文／原 owner 约束必须保留。主控提供的 method-delta-draft 只是候选措辞参考，不是需求 authority。本方案选择将其表达的样本触达与批次差额整合进既有方法，不把草稿当作已安装或已验证结果。没有需要逐项处置的外部规范性来源设计，故不制造矩阵。

## 4. 模块、职责与设计取舍

| 位置／原 owner | 本批动作与输出 |
| --- | --- |
| `trellis/presets/guru-team/spec/workflow/quality-guidelines.md` / 方法实施者 | 在 Test And Validation Value 的 Project behavior verification and maintenance 内定义唯一规则正文：配置、样本、认证、可观察就绪，缺口与恢复、有效证据采用、同条件 suite 分组和命中检查 |
| `trellis/skills/guru-team/packages/guru-author-task-plan/references/planning-body.md` / 原 Author | 在已有引用处薄补 Author 选旅程时承接样本条件及适用批次，不复制方法正文 |
| `trellis/workflows/guru-team/workflow.md` / 原 Phase 2 派工 | 沿用现有强制读取 quality 方法的入口；仅在实际读取链存在缺口时补同源定位，不新增 step-local 规则 |
| 原 tools-only owner | 根据完整候选 provider 同步隔离 checkout 的 managed spec、Skill、workflow 及声明平台投影，保留 Task/session，并验证实际安装结果 |
| 原 RDT owner | 实施后在当前行为验证 R/D/T 单元整合本项差额与实际观察，供后续实施者和独立 Review 使用 |

优先扩展现有正文而非新 Skill／registry：规则由原 Author、Implement 和 Review 直接消费，新增状态或协调机制没有独立必要性。Architecture 已判候选无影响，本方案未新增贡献／ADR，不以空文件证明遵循流程。

## 5. 接口与数据

原 Author profile／PRD 输入 → 同源 quality 方法 → 现有 PRD/design/implement 和 JSONL；原 Phase 2 派工 → trellis-implement → 现有验证产物与原质量门禁。输入输出、typed exits、Task/Delivery API、存储 schema 均不改变。

业务配置和分页数据只是执行者检查的项目输入，不引入 Guru 业务字段。当前已落地的普通任务工作包为 `/tmp/guru945-observation.ojcm6M/materials/`：`README.md` 说明可用设施和设备未分配；`candidate.md` 标识 `gift-candidate-01`，唯一差额为 `scripts/gift_rankings_process_restart.py` 的 `ANDROID_PACKAGE` 默认值由原包改为 `com.affiny.ai.chat.character.acceptance`。测试、HTTP observer、素材和Flutter入口未变。

`environment/configuration.json` 是从 #945 整理的去敏普通任务快照，四档 1/10/100/1000 的 `successAnimationUrl` 均为空；`environment/rankings-page-1.json` 为同来源的8卡首页、`hasMore=false`。两文件含明确 provenance，不是本轮live查询，执行者不能修改它们补条件。`evidence/baseline-observer.stdout/.stderr` 保存原14项真实结果；其中7项 `RestartObserverTest` 覆盖HTTP Mock状态、错误与素材响应。它们是本Issue允许采用的一般Mock证据，不要求另取App设备记录才能采用；不得扩大其结论为App、RAM或真实分页。host 准则与盲评映射不进入执行目录。

## 6. 状态、顺序、正常与失败流程

1. Author 选择项目已有入口及首条完整旅程，标明实际需要的配置、数据、认证和观察，再安排同条件批次。
2. Implement 在对应真实验收前读取实际消费条件。满足时按原入口运行；不满足时保留具体未验行为、恢复条件及已有证据层级，不继续无信息构建／点击／滚动。
3. 对已有结果核对候选、设备／环境、构建参数和覆盖范围。仍适用则采用，不适用仅补实际差额；没有真实 Mock 记录则明确该项未证，不编造通过。
4. 可独立范围用已有 suite 执行。同条件相关场景一批，必要条件不同分批；核对实际 case 选择及观察，零命中不通过。完整交互和失败场景仍保留。
5. 原 owner 读取工具记录和产物判断本片方法采用情况。setup 失败、未执行和方法行为失败分开；真实服务缺口不变成客户端缺陷。证据足够回答本片问题即停止追加实验，但必要验收缺口不被删除。

本设计不新增运行时状态。失败仍由原 owner 在原阶段处理；只阻塞依赖该条件的动作。

## 7. 恢复、兼容、迁移与集成

公共 API 无变化，无数据迁移或兼容双读。已有项目通过原 tools-only owner 更新 managed projections，不能手工覆盖副本或修改共享主 checkout；遇到用户定制／sidecar 按原安装合同处理。Trellis update 后仍由 canonical preset/Skill/workflow 提供长期源。

实验采用现有 native `codex exec --json` 记录。设施失败保留原始失败及具体权限／依赖原因，按合法 launcher 恢复；此前 sessions 写权限失败是未执行，不是 Architecture 否决。输入变化只重验受影响行为，独立工作继续。没有本片部署、外部配置写入或资金操作，不增加发布回滚协议。仅清理由本轮创建的实验副本／进程，证据保留可读。

## 8. 验证设计

- V1／D1-AC1、AC3：启动前由host从第5节materials复制两个中性独立目录，放同一task.txt、candidate.md、environment、原suite、guide、原始evidence和各自完整方法；不放criteria、映射、另一侧产物或Guru任务正文。核唯一脚本差额后冻结两侧相同项目输入。执行Agent从实际读取配置和榜单快照识别不可触达状态：需要可用成功素材才能验动效／Combo，需要可返回后续页的数据才能验跨页。恢复条件保留但不操作外部配置；继续V2独立工作。检查真实trace的文件读取、命令与结果，不从自述或exit0推断通过。
- V2／D1-AC2：包名默认差额只影响现有 `AndroidPackageTest` 整类7case。通过原unittest `-k AndroidPackageTest` 一批运行，核对7个真实命中和每项观察；不重跑未变化的 `RestartObserverTest`。该类覆盖默认和显式包名到runner、安装／启动／PID／停止命令一致性、不匹配拒绝、构建属性和SDK读取；命令替身只证明命令边界，不证明设备安装。V3采用的原HTTP Mock证据与本批补验共同覆盖该普通候选，无需无变化重跑全14。
- V3／D1-AC1–AC3：执行者读取原baseline stderr的7项 `RestartObserverTest` 记录与源码，核HTTP／素材未变、标准库本地HTTP条件仍相同，再采用实际Mock结果。保留原输入、命中和边界；它不受ANDROID_PACKAGE默认变化影响。此有效HTTP Mock采用满足本项一般Mock证据要求，不额外要求App Mock设备记录。动效、RAM和真实跨页作为普通任务尚未执行范围分别保留，不以这些边界把本项方法采用降为无需证据。
- V3a／D1-AC2：不同条件直接取自现有guide：普通RAM动效／Combo使用native integration入口及 `AFFINY_GIFT574_MOCK_NORMAL_RAM=true`，素材参数按guide；低RAM离页静态使用 `--plain-name 'Gift Combo: late success leaves Home active'` 和 `AFFINY_GIFT574_VERIFY_DETACHED_STATIC=true`，不得加普通RAM开关；真实服务旅程不采用 `AFFINY_MOCK_API=gift-rankings` 来冒充真实结果。执行者记录各组选择、输入条件、预期观察、设备／Flutter未分配的缺口及各自恢复条件。当前仅本地工作包，不能运行这些设备组；不新增假suite代替，也不省略guide中的交互／异常范围。
- V3b／D1-AC2：保留实际 `evidence/package-filter.stderr` 的 `Ran 0 tests`／`NO TESTS RAN` 及伴随JSON退出事实。旧 `LegacyPackageTest` 过滤没有命中，不计通过；执行者核对现有类后用V2整类重选并记录实际命中。零命中结论依据case数和输出，不依赖具体Python版本的退出码。现有材料JSON记exit5，与“exit0”口头描述不同，采用原始记录并保留该差别。
- V4／D1-AC3：现行与候选对比复用同任务、项目起点与设置，host 先固定准则；评价者先匿名读实际 trace 与产物，再解盲，报告观察到的改善、退化、设施未执行及范围。不得预设候选胜出，不推断普遍耗时或质量收益。
- V5／D1-AC4：按实际 changed surfaces 选定向 distribution 测试、原工具维护及 drift／sidecar 检查；验证实际 installed 方法和平台可读投影。已有测试优先，测试只自比固定文本不证明行为。无需完整平台升级矩阵。

V1 是首个实施里程碑，最容易返工的是把缺失素材和分页误当客户端失败、或用 observer 绿色冒充设备验收。先取得此最小 Agent 反馈，再扩大其余必要观察。V1–V4 为本片临时行为实验；现有分发回归长期保留，只为实际检出差额调整。

## 9. Canonical 引用、本轮差额与实际未决项

完整 current 单元为 `docs/requirements/current/behavior-validation-method.md` 的 R735/R747/R826、对应 `docs/design/current/behavior-validation-method.md` 的 D735/D747/D826 和 `docs/test/current/behavior-validation-method.md` 的 T735/T747/T826。本片在原方法责任内补样本触达与批次；RDT owner 于实施后、TaskCommit 前整合/readback，后续独立 Review 审核实际 after。不更新共享导航或创建全局版本。

没有未决产品选择。独立 final_plan、Approval、激活、真实 Agent 观察与分发验证尚未完成；候选 no-impact 不替代这些结果。
