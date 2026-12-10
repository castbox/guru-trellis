# #942 来源、关系与整合边界

来源为 [Issue #942](https://github.com/castbox/guru-trellis/issues/942)全文和[审核评论](https://github.com/castbox/guru-trellis/issues/942#issuecomment-7512818569)，Task `942-pr-rework-identity` generation 0，D1 `60db224c-2c8c-4eb4-8fdc-66156d14e46f` 的 accepted R1—R5/AC1—AC3。适用源为 Git `400d3d00fe147195aa8b83a798046000d66bf07e` 的 `docs/{requirements,design,test}/current/task-delivery-lifecycle.md`。authority identity `guru-trellis-rdt`；原 owner 为 `guru-maintain-requirements-design-test-ssot`。

| Accepted scope | Requirement / behavior | Design responsibility / contract | Scenario |
| --- | --- | --- | --- |
| R1/R2，AC1 | R942-01 / BEH942-IDENTITY | D942-01 / CON942-RELATION | T942-01 |
| R2/R3，AC1/AC2 | R942-02 / BEH942-REWORK | D942-02 / CON942-TRANSACTION | T942-01/02 |
| R2/R3，AC1 | R942-03 / BEH942-SUCCESSOR | D942-03 / CON942-SUCCESSOR | T942-01 |
| R4，AC2 | R942-04 / BEH942-DIAGNOSTIC | D942-01..03 | T942-03 |
| R5，AC2/AC3 | R942-01..04，原公共兼容条件 | D942-01..03，原 tools owner | T942-02/04 |

增加同一 PR 身份连续承接的完整三层定义，保留 R635/D635/T635 的共享恢复、R531/D531 的同切片身份与返工、R815/D815/T815 的已完成事务退役，以及原 R794/D794/T794 的当前独立质量门禁。无删除、替换、拆分、公共字段/schema/owner 变化；不修改 Architecture、全局导航、其他任务或 Reconcile。

贡献三层正文只携带新增完整条款，不重复全部未变生命周期。原 owner 在工程验证后固定集成目标为 `main`，实际写入位置为 `codex/942-pr-rework-identity`、HEAD `400d3d00fe147195aa8b83a798046000d66bf07e` 的未提交工作树。重读真实完整三层目标及必要关系后，保留全部原有效条件，追加 R942/D942/T942 并读回；本次三层 current 没有介入变更需合并。状态为 `integrated_pending_review`，下一步由原 TaskCommit 纳入全部正文与关系，后由固定 committed before/after 独立 Review 判断；本整合不产生独立通过或发布资格。实际工程和定向安装结果及 `formal_fork_source_lock` 未验证边界见 test.md。
