# #986 RDT 双向追溯与替代边界

- **Task / Delivery**：`986-design-iron-laws`（`lifecycle_generation=0`） / `ef1540a9-9912-4fb6-85b7-65e0e8f978d0`
- **Source Issue**：[castbox/guru-trellis#986](https://github.com/castbox/guru-trellis/issues/986)（含[审核评论](https://github.com/castbox/guru-trellis/issues/986#issuecomment-7723301971)）
- **固定前驱基线**：`main@b87c24257461109d611225a2159049a0890bf759`
- **Architecture 继承**：`docs/architecture/README.md`（`guru-trellis-architecture`, `active`），配对隔离贡献 `docs/architecture/contributions/986-design-iron-laws.md`（`target_native`, `adr.required=false`）

## 双向追溯矩阵

| 需求身份 | 设计责任 | 测试策略与观察 | 整合的 `current` 单元（R / D / T） |
| --- | --- | --- | --- |
| `R986-01 / BEH986-CLEAN-ISSUE` | `D986-01 / CON986-CLEAN-ISSUE` | `T986-01 / SC986-CLEAN-ISSUE` | `docs/{requirements,design,test}/current/issue-content.md` |
| `R986-02 / BEH986-CLEAN-POLICY-AND-WRITING` | `D986-02 / CON986-CLEAN-POLICY-AND-WRITING` | `T986-02 / SC986-CLEAN-POLICY-AND-WRITING` | `docs/{requirements,design,test}/current/behavior-validation-method.md` |
| `R986-03 / BEH986-PLANNING-ARCH-TASKFREE` | `D986-03 / CON986-PLANNING-ARCH-TASKFREE` | `T986-03 / SC986-PLANNING-ARCH-TASKFREE` | `docs/{requirements,design,test}/current/qualifier-applicability.md` |
| `R986-04 / BEH986-ATTENTION-COMPAT` | `D986-04 / CON986-QUALIFIER-AND-ADOPTED-REF` | `T986-04 / SC986-ATTENTION-ADOPTION` | `docs/{requirements,design,test}/current/qualifier-applicability.md` |

## 增量与窄替代说明

1. **既有能力完整保留**：`R153`、`R818`、`R819`、`R850`、`R868`、`R880`、`R887`（`issue-content.md`），`R735`、`R747`、`R826`、`R945`、`R976`（`behavior-validation-method.md`），以及 `REQ-793`、`REQ-812`、`REQ-811`（`qualifier-applicability.md`）的全部有效行为承诺、责任归属与历史观察截止点保持不变。
2. **窄演进边界**：
   - 在 `issue-content.md` 链路上增加 `clean-design-and-anti-defensive-policy.md` 跨技术栈正负向工程铁律锚定与首尾注意力布局；
   - 在 `behavior-validation-method.md` 关联工作流规范上记录新增跨技术栈受管规范、`quality-guidelines.md#test-and-validation-value` 有界读取 + 历史夹具剥离（`quality-guidelines-historical.md`），以及 `clear-technical-writing.md` 单语保义瘦身；
   - 在 `qualifier-applicability.md` 关联调用方上记录 `Qualification Applicability` 三段重复样板合并为单段（触发条件与按需读取语义零改变）、`adopted-mechanism-review.md` 独立短参考提取、历史墓碑按需剥离及 Phase 1/Architecture/Approval/Task-free 四热区铁律内聚。
3. **隔离导航遵守**：不修改 `docs/requirements/README.md`、`docs/design/README.md`、`docs/test/README.md` 或任何 `current/README.md`。
