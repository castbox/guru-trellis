# 保留路径的操作边界

Task 765-preserved-paths，第 0 代，Delivery 1b15e965-6422-428c-86c9-d000a772546e。来源为 [#765](https://github.com/castbox/guru-trellis/issues/765) 和本批设计。以 main 850e92789deb4bf2a4580d172f11607aa4a122f0 为前驱，采用 target_native。本文是隔离提案，当前定义由原维护者整合至目标后提供。

- [领域拟写](765-preserved-paths/proposed/03-domains/parent-git-content.md) 对应 docs/architecture/03-domains/parent-git-content.md，限定引用 clean 的各业务入口，保留清理和原始事实。
- [决策拟写](765-preserved-paths/proposed/adr/parent-git-content.md) 对应 docs/architecture/adr/parent-git-content.md，增加操作政策的理由与退出条件。原 gitlink 决策不变。

适用 guru-trellis-architecture、guru-trellis-design-constitution-v1、guru-trellis-architecture-change-contract-v1。策略由项目设置，原 Git 操作各自消费。直接演进，无兼容层或新增 GAP。任务仅写隔离提案，工程验证 V1–V6 后架构维护者在 final_integration 比较真实目标与前驱，整合、读回。独立审核固定 B..H。目标环境和正式发行不在本次证据范围。
