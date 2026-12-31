# 跨栈准入与公开原则投影

1077-design-guardrails，generation 0，D1 fa75596a-04a2-44a3-9749-71af6a125e04。状态 proposed。按 [#1077](https://github.com/castbox/guru-trellis/issues/1077) 方案 1–4 修改。固定前驱 59148972329ad1cb6016cc3ac91dba0dcca9284e，以下路径相对仓库根。

## ADR-1077-CANDIDATE

由 Architecture owner 将此决定整合到 docs/architecture/adr/independent-evolution.md。当前职责按演进轴隔离，按消费者、必要性和可复查的工具结果选机制。保留原反投机约束，不以文件、接口、Issue 数量裁定。清退须先核实存量及兼容责任。仅删旧措辞无法指导边界形成，直接改常量会拒绝旧项目。选择在原五项结构中只替换第四项，示例默认新对，既有输入允许完整旧对。不拆出第二套处理或状态。代价是原校验需维护两个合法值，交叉组合仍无效。旧版适用项目和在途 Task 完成、重选或迁移且公开支持期结束时，原 owner 验证调用方退出后按迁移合同移除旧对。历史只读。若新增原则或改变投影结构，重审公开版本。

## 拟写范围

docs/architecture/00-foundation/design-constitution.md 升为 guru-trellis-design-constitution-v2，第四项 non-speculative-low-coupling / 无投机机制与低耦合。保留其余四项、真实兼容、六个 C466 场景与原修订路由。同步 00-foundation/baseline.md、01-current/system.md 的首部和 ARCH-CUR-012/050、06-governance/change-contract.md 与 .trellis/spec/architecture/baseline-usage.md。保留原生审批、九项关注点和九维审查。跨栈清单由 preset 唯一规范维护。旧版只在历史说明定位，不追改历史记录。

## 项目检查

| 关注点 | 适用性与依据 |
| --- | --- |
| authority-binding | applicable，guru-trellis-architecture、guru-trellis-architecture-change-contract-v1、guru-trellis-architecture-change-concerns-v1。规划 3.0，整合与提交后 6.0 / Delivery 4.0 |
| constitution-binding | applicable，以 v1 五原则审查 v2，聚焦职责隔离、反投机和单向收敛 |
| boundary-and-decision | applicable，legacy_boundary_convergence。承接 ARCH-FND-004/006、ARCH-CUR-012/050、ADR-005、ADR-009 与本页决定。需求与行为由本批 PRD 和 guru-trellis-rdt 关联单元承接 |
| owner-and-single-writer | applicable，Author 写隔离候选。Architecture 与 RDT 分别是各自当前正文的唯一写入方 |
| compatibility-and-exit | applicable，新旧整对、支持范围及移除条件见本页决定 |
| gap-and-deviation | applicable，ARCH-GAP-006、ARCH-GAP-008 保持关闭，无新增状态权威或无退出双写 |
| parallel-scope | applicable，限本批独立候选和必要关系。不得并行改同一当前目标、既有 ADR 或历史贡献 |
| evidence-and-freshness | applicable，按 guru-trellis-architecture-convergence:repository:1 核实各阶段实际对象、前驱与新旧输入、投影、链接和包测试。超出实测层的行为与发布不推断 |
| review-and-promotion | applicable，按实际目标前像和完整拟写在工程验证后整合并读回。仅到 integrated_pending_review。独立提交后审查按 B..H 比较全部改动 |
