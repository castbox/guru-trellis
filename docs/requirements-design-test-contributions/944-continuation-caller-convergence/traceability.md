# 标准续跑调用方收敛与同会话共享合同复用

来源：[Issue #944](https://github.com/castbox/guru-trellis/issues/944) 完整正文及审核评论，D1 AC-01–AC-03 与实施计划 §6。原维护者为 `guru-maintain-requirements-design-test-ssot`。本目录按 `manifest.yaml` 映射三层目标；起点为 `main@d239bc2094e668d577930b30a72ba64fbe3942f1`，对应原文原样保留并在末尾追加 `R944` / `D944` / `T944`。

[需求 R944](requirements.md) → [设计 D944](design.md) → [验证 T944](test.md)。在保留 R899、R912、R929 与 `ARCH-CUR-068` 单一读取规范前提下，收敛活动态 `[workflow-state:*]`、全局共享合同复用提示、Bind/carrier-recovery 与 `Explicit receiving-session continuation` 调用顺序；经独立 Architecture 评估判定 `no_architecture_impact`，不修改 Architecture Baseline 或共享根导航。
