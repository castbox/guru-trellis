# 交付分支责任与退役判断

Task 1080-cleanup-ownership，代次 0，D1 e42649d9-087b-4757-ac0c-de6f874eca94。状态 proposed。依据 [#1080](https://github.com/castbox/guru-trellis/issues/1080) 的实施方案和 59148972329ad1cb6016cc3ac91dba0dcca9284e。仅替换 docs/architecture/03-domains/ownership.md 的 ARCH-DOM-028，拟写如下。

`ARCH-DOM-028`（#454 D436）　C3、C4、C5 和 Fixed Fork 分别独占检出、分支绑定、资源账本和 Task／会话持久化。Publication 和 Finish 将匹配绑定且推送已收敛的 origin 分支交给 C5。新建归 Guru，预有归调用方，已有归属不变。共享 PR 恢复不授予自动清理权。

Finish 封存本代资源并退休绑定。Cleanup 独占删除，普通清理只处理清单一致的 Guru 资源。调用方保留项或缺账本的已核实终态资源须另行核实归属、选择并确认。活动绑定或实际占用阻止删除。有异单时，仅当候选不是目标分支、可证异单目录从基线原样继承且本单自有历史未触碰这些目录时才放行。

本机未完责任不撤销已核实的共享归档与记账结果。旧代资源责任留在原 common-dir 和代次。Reactivate 核实共享历史，优先复用实际后继，独占归档 TaskId 的下一代。

## 项目检查与整合

以下九项均 applicable。按 guru-trellis-architecture-convergence:repository:1 执行。

- authority-binding 和 constitution-binding 采用 guru-trellis-architecture、guru-trellis-architecture-change-contract-v1、guru-trellis-architecture-change-concerns-v1。原规划依据 guru-trellis-design-constitution-v1，本次整合与复审采用 v2，兼容边界见 ADR-1077。规划 3.0，整合与复审 6.0 / Delivery 4.0。
- boundary-and-decision 与 owner-and-single-writer 采用 target_native。遵守 ARCH-DOM-025、028、030、060 与 ADR-PORTABLE-SHARED-LIFECYCLE。保留现行分工，补齐生产调用，无新 ADR。用已有登记避免从 PR 推断所有权。付出按提交和区间查询的成本，以识别改后还原。绑定规则或基线同步形态改变时重新判断。
- compatibility-and-exit 与 gap-and-deviation 保留 schema、共享恢复和历史未知归属。原位替换全量误拒，消除推送漏记，不引入双轨，不改变 ARCH-GAP-006、008 的退出条件。
- parallel-scope 限本贡献，原 Architecture 维护者在工程验证后核对实际版本、写回并复读。RDT 维护者同步 completion-closure。
- evidence-and-freshness 与 review-and-promotion 根据 Git 实际推送、归属、继承对照和删除后引用比较前后行为。整合后为 integrated_pending_review，提交后在固定 B..H 独立审查。
