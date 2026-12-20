# Finish 缺件诊断顺序

## 1. 设计目标、需求承接与内容基线
AC02 对应 S1、S2。B 和 H0 为重新激活时 main 的 ef05a69f13890de779de47a6f09b5bcf545fce47，审查 B 到本批提交，目标 main。docs/architecture/00-foundation 的 baseline.md、design-constitution.md 与 06-governance/change-contract.md 要求原职责直接修订。独立候选评估为 no_architecture_impact。

## 2. 当前系统、边界与目标差额
首轮实现仅凭目录存在抢先诊断，临时仓库中三种 S1 输入都误报双缺。只移动检查又会丢失 task.json 缺件提示。

## 3. 来源设计处置
|来源|承诺|处置与落点|理由、影响及上游处置|
|---|---|---|---|
|[#1027](https://github.com/castbox/guru-trellis/issues/1027) 行为 3|发布前阻断缺件|retain，第6节|保留原阶段错误，不改发布接口|
|同单职责边界|Finish 单写，无新状态与补写|retain，第4、7节|不改变调用方或上游|
|本批 P2 建议|身份优先，受限补诊断，常规文件口径|retain，第5、6节|覆盖未解析和已解析路径，不扩大身份权限|

## 4. 模块、职责与设计取舍
仅在 guru-finish-task/runtime/invoke.py 复用一个两文件检查。两分支互斥，不增加正常路径重读，不改共享身份解析器。

## 5. 接口与数据
沿用 CommandError、bookkeeping.archive_ref 及原缺件提示。task.json 和 finish-summary.json 都须 is_file() 且非符号链接。身份解析器自己的 invalid_task_ref 等错误不覆盖。

## 6. 执行顺序、正常分支与结构化错误返回
先 resolve_finish_identity。只有 task_not_found 且路由 success 时，检查 archive_ref 层级、allowlist 和实际目录，再补缺件诊断。不能据此恢复身份，条件不足保留原异常。
身份可解析时先核事务与 Closure，漂移返回 closure_refresh_required。通过 verify_payload 和 lifecycle_roots 后，活动目录走原投影及冲突检查。活动目录不存在且归档目录存在时，在 lifecycle_generation 前核两文件。缺件列出实际名称并停止，不提交、推送或建 PR。

## 7. 真实兼容、事务衔接与切片集成
恢复仍使用原 Closure 和 Finish 事务。无持久化变化、迁移或新兼容层。

## 8. 验证设计
V1 对照 S1 三种原误报与预期优先级。V2 在 S2 观察非普通文件、各单缺、双缺、无发布及正常回读。以实际调用结果验证，受控 GitHub 不代表生产。

## 9. Canonical 引用、本轮差额与实际未决项
本批 PRD 第7节既有 R1027、D1027、T1027 的发布前约束及 ARCH-DOM-028 不变。无新架构决定或未决问题。
