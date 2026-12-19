# Issue #1013 追踪说明（`RDT-REQ-LOCAL-FIX-INTAKE` 对齐）

- **来源**：live [Issue #1013](https://github.com/castbox/guru-trellis/issues/1013)（P3-01 / AC-03，Refs #1010）
- **固定前驱基线**：`292b8fce3b7d96c2f11c11b638066c33d57df1ec`
- **变更分类**：`modification`（局部收窄现行需求单元 `docs/requirements/current/local-fix-intake.md` 中 `R819-04 / BEH819-BOUNDARY` 一句边界表述，保留原有全部稳定 ID）
- **受影响当前单元**：`docs/requirements/current/local-fix-intake.md`（`Identity: RDT-REQ-LOCAL-FIX-INTAKE`，`R819-04 / BEH819-BOUNDARY`）
  - **收窄前**：`无Issue讨论仍经原标准调查/Clarify；只讨论或草稿在对应结果结束。`
  - **收窄后**：`已明确进入完整 Intake 的无 Issue 需求讨论与草稿编写仍经原标准调查/Clarify；只讨论或草稿在对应结果结束；未决定变更的探索、排障、全仓盘点、方案对比与普通问答直接走 Gate 路径 ① 只读执行。`
  - **完整保留**：`standalone_request` / `no_issue` 合法正式交付、`created -> Sync -> 先行复核`、`Task` 身份/checkout/分支资源/副作用及后续规划与交付门禁。
- **配对层核查**：`docs/design/current/local-fix-intake.md` 与 `docs/test/current/local-fix-intake.md` 已核实不含冲突旧句，保持未改（不制造空改动）。
- **Architecture 继承**：`docs/architecture/README.md`（`guru-trellis-architecture`、`no_architecture_impact`）。
- **验证关系**：随 `#1013` 固定候选提交进入独立 committed Branch Review（`V-04`），不以本文件存在替代实现或验收通过。
