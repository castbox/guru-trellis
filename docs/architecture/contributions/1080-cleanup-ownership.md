# 交付分支责任与退役判断

Task 1080-cleanup-ownership，代次 0，D1 e42649d9-087b-4757-ac0c-de6f874eca94。状态 proposed。依据 [#1080](https://github.com/castbox/guru-trellis/issues/1080) 的实施方案和 59148972329ad1cb6016cc3ac91dba0dcca9284e。仅替换 docs/architecture/03-domains/ownership.md 的 ARCH-DOM-028，拟写如下。

`ARCH-DOM-028`（#454 D436）　Publication 和 Finish 在推送收敛后，将同代、同修订且同名绑定的 origin 分支及 HEAD 交给 C5。首次新建归 Guru，预有分支归调用方。已有责任只向后代推进。共享 PR 恢复不产生自动清理权。Finish 封存本代资源并退休绑定，删除由 Cleanup 独占。

普通清理只处理清单一致的 Guru 资源。调用方保留项或缺账本但已核实终态的资源须显式核实、选择和确认。保留活动绑定和实际占用。有异单时，只有非目标分支的首亲包含退役锚点、分叉可证、自有区间没有改动异单且同步和末端子树与基线一致，才能按继承放行。按提交批量读取，删除后用实时引用和工作树核实结果。

Reactivate 独占归档 TaskId 的下一 generation。C3/C4/C5 与 Fixed Fork 分别持有 checkout、binding、ledger 和 task/session persistence。五个 package 只消费这些单写事实。共享 Finish 的 archive/bookkeeping 结果与本机封存、绑定退役分别核验。本机未完责任不撤销已成立的共享结果。旧代资源结果只归原 common-dir/generation，Reactivate 核准确共享历史并优先复用实际后继，Cleanup 继续核当前资源责任。

## 项目检查与整合

以下九项均 applicable。按 guru-trellis-architecture-convergence:repository:1 执行。

- authority-binding 和 constitution-binding 采用 guru-trellis-architecture、guru-trellis-architecture-change-contract-v1、guru-trellis-architecture-change-concerns-v1 与 guru-trellis-design-constitution-v1。规划 3.0，整合与复审 6.0 / Delivery 4.0。
- boundary-and-decision 与 owner-and-single-writer 采用 target_native。遵守 ARCH-DOM-025、028、030、060 与 ADR-PORTABLE-SHARED-LIFECYCLE。保留现行分工，补齐生产调用，无新 ADR。用已有登记避免从 PR 推断所有权。付出按提交和区间查询的成本，以识别改后还原。绑定规则或基线同步形态改变时重新判断。
- compatibility-and-exit 与 gap-and-deviation 保留 schema、共享恢复和历史未知归属。原位替换全量误拒，消除推送漏记，不引入双轨，不改变 ARCH-GAP-006、008 的退出条件。
- parallel-scope 限本贡献，原 Architecture 维护者在工程验证后核对实际版本、写回并复读。RDT 维护者同步 completion-closure。
- evidence-and-freshness 与 review-and-promotion 根据 Git 实际推送、归属、继承对照和删除后引用比较前后行为。整合后为 integrated_pending_review，提交后在固定 B..H 独立审查。
