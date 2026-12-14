# 业务样本与同条件批次候选关系

适用起点为 main@400d3d00fe147195aa8b83a798046000d66bf07e；来源是 [#945 正文与审核评论](https://github.com/castbox/guru-trellis/issues/945)、Task 根 PRD R1–R4 和 D1 完整规划。原 RDT owner 已完成三层 shared-current final_integration；状态 integrated_pending_review；原报告记载了实际 Agent 观察和匿名评价（2026-12-14 已在 `main@3111b6d74` 隔离 worktree 补齐可复核轨迹与独立盲评）。已知结果和未验范围见 test.md 的“#945 实际观察与未验边界”。

## 完整拟写与关系

| Requirement / behavior | Design / contract | Test / scenario |
| --- | --- | --- |
| R945-01 / BEH945-SAMPLE | D945-01 / CON945-SAMPLE-BATCH | T945-01 / SC945-SAMPLE；T945-03 / SC945-ADOPTION |
| R945-02 / BEH945-BATCH | D945-01 / CON945-SAMPLE-BATCH | T945-02 / SC945-BATCH；T945-03 / SC945-ADOPTION |

`manifest.yaml` 将本目录 requirements.md、design.md、test.md 分别映射至三层 current/behavior-validation-method.md。这三份文件保留本次整合后的完整目标内容，正文内部的跨层链接按最终目标路径解释；有效 authority 仍是三层 current 正文。没有第二份增量正文需要读者拼接。

本项为原能力内的追加，不删除、替换或重定义 R735/D735/T735、R747/D747/T747、R826/D826/T826 及 R868/R880 等仍有效条款、稳定身份、关系与历史观察。新增关系继承 R747 旅程顺序／证据边界及 R826 项目方法／真实 Agent 比较，不承接 #734 的设备预算平台，不修改其他 Task 贡献。

## 集成依赖

原 promotion owner 在批准规划、完整实现及真实工程结果齐备后，重读实际 current 与本候选，确认三个目标无 intervening changes，将原有完整定义和 #945 增量整合写入，并完整读回三个实际目标。原验证报告记录了两侧对样本提前识别、Mock 采用和本地同条件批次的观察（该批 `/tmp` 原始记录后续不可读）。2026-12-14 已在 `main@3111b6d74` 隔离 worktree 中补齐可复核双侧 `codex exec --json` 实际执行与独立盲评（双方 C1–C5 均 5/5 通过，留存于 Task gitignored runtime），并复核 `check-dogfood-overlay-drift.sh`、5 处投影一致与 `test_planning_body_distribution.py`（`Ran 1 test in 101.914s`，`OK`）；App 真机行为、`formal_fork_source_lock` 与完整多平台矩阵保持未验。正式 Check、独立 committed Review 与后续交付保持原职责。

体系身份、范围和发现合同未变；不新增全局版本或根/current README 登记。本次三层 shared-current 已加入 #945 定义与实际观察，原有完整条件和历史意义保持；整合不产生独立质量通过。
