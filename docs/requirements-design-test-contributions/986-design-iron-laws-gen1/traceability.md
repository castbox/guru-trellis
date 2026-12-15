# #986 第 1 代（Delivery D2）RDT 双向追溯与窄替代边界

- **Task / Delivery**：`986-design-iron-laws`（`lifecycle_generation=1`） / Delivery D2 `3db9a302-730f-43e3-b363-56817cd67b8b`
- **前驱历史记录**：第 0 代（Delivery D1 `ef1540a9-9912-4fb6-85b7-65e0e8f978d0`）原始贡献完整保留于 [986-design-iron-laws/](../986-design-iron-laws/traceability.md)，不回写历史观察。
- **Source Issue / PR**：[castbox/guru-trellis#986](https://github.com/castbox/guru-trellis/issues/986) / [castbox/guru-trellis#990](https://github.com/castbox/guru-trellis/pull/990)
- **固定前驱基线**：`main@4dcaa4503e0f5c84ff35509ba4c00185c56a34ed`
- **Architecture 继承**：`docs/architecture/README.md`（`guru-trellis-architecture`, `active`），配对第 1 代隔离贡献 `docs/architecture/contributions/986-design-iron-laws-gen1.md`（`target_native`, `adr.required=false`）

## 双向追溯矩阵

| 需求身份 | 设计责任 | 测试策略与观察 | 整合的 `current` 单元（R / D / T） |
| --- | --- | --- | --- |
| `R986-01`（第 1 代窄修订） | `D986-01`（第 1 代窄修订） | `T986-01`（第 1 代后继核验 + `SC05`/`SC06`/`SC09`/`SC10`/`SC12`/`SC13`） | `docs/{requirements,design,test}/current/issue-content.md` |
| `R986-02`（第 1 代窄修订） | `D986-02`（第 1 代窄修订） | `T986-02`（第 1 代后继核验：3 平台+共享规范准确证据与 18 项 `test_434_workflow_prose.py` 全量归因） | `docs/{requirements,design,test}/current/behavior-validation-method.md` |
| `R986-03`（第 1 代窄修订） | `D986-03`（第 1 代窄修订） | `T986-03`（第 1 代后继核验 + `SC01`–`SC04`/`SC07`–`SC11`） | `docs/{requirements,design,test}/current/qualifier-applicability.md` |
| `R986-04`（第 1 代窄修订） | `D986-02`、`D986-04`（第 1 代窄修订） | `T986-04`（第 1 代后继核验：`preset_managed_inventory.py` 拆分、受管同步与 7 阶段必读窗口实测） | `docs/{requirements,design,test}/current/qualifier-applicability.md` |

## 窄替代与历史保留边界

1. **历史原始证据不篡改**：第 0 代 `docs/requirements-design-test-contributions/986-design-iron-laws/` 及已归档 `2026-12/12-15-986-design-iron-laws` 的历史产物保持原样；当前有效 `docs/{requirements,design,test}/current/` 单元在 `R986-* / D986-* / T986-*` 中如实修正第 0 代陈述偏差（如 `test_review_sufficiency_distribution.py` 的实际 `claude`/`codex`/`cursor` + 项目共享规范覆盖范围、`test_434_workflow_prose.py` 全量 18 项运行结果与逐项归因、`Pre-Invoke Semantic Self-Check` 统一标题、跨包有界读取止于 `## Validation Scope Ownership` 前及分阶段必读窗口净减数据）。
2. **既有其他单元完整保留**：`R153`、`R818`、`R819`、`R850`、`R868`、`R880`、`R887`、`R735`、`R747`、`R826`、`R945`、`R976`、`REQ-793`、`REQ-812`、`REQ-811` 的有效条款与截止点保持不变；不触碰任何根/current `README.md`。
