# D1 单次查重设计

## 1. 设计目标、需求承接与内容基线

全量覆盖本批 PRD 的 S01–S03、R1–R3 和 AC01–03。显式选择 main 创建时的 0539aa043d7f6f4750edbd6bc9da87f1f5082549 为开发基线 B，也是规划 H0。审查 B..提交 HEAD，PR 目标 main。依据 docs/architecture/README.md、00-foundation/design-constitution.md 和 06-governance/change-contract.md，candidate_assessment 认定 architecture_impact，采用 target_native，命中 ARCH-DOM-030 至 033。

## 2. 当前系统、边界与目标差额

无前序交付。trellis/skills/guru-team 下 packages/guru-create-task/runtime/invoke.py 将 runtime/task_lifecycle/composition.py 的预检和 task.py 子进程分开，写后还改 scope。改为调用目标 common 的公共接口。保留 checkout_acquisition.py 的 post_acquire 事务、C4/C5 和恢复入口。

## 3. 来源设计处置（唯一）

[来源 S1](https://github.com/castbox/guru-trellis/issues/1067) 的实施方案与架构约束均直接采用，无外仓改动。

|条款与承诺|处置|落点、理由及影响|
|---|---|---|
|1.1 目标安装隔离|retain|§4 缺 API 明确拒绝，消除环境误用|
|1.2 轻量前置与完整查重|retain|§6 保持缺树诊断和单次扫描|
|1.2 资源与获取顺序|retain|§6 保留占用优先级和原回滚|
|1.2 定向创建与控制态|retain|§5–7 单次写入，失败只撤销本次资源|
|1.2 退出后绑定|retain|§7 保持同结果恢复|
|1.3 结构化错误|retain|§6 由定位字段恢复原诊断|
|1.4 纯读与减法|retain|§4–6 计划不产生跨调用状态|
|2 Skill 及架构精炼|retain|§9 单写职责，保留确认和原合同|
|架构与反防御约束|retain|§4 无额外协调或预算，验证不裁剪受支持样本|

## 4. 模块、职责与设计取舍

runtime/delivery_projection/adapter.py 复用 _installed_modules 隔离加载目标 common 的 preflight_task_creation、task_creation 与 TaskCreationError。缺失时报 LifecycleContractError 并提示升级。composition 共享轻量校验、资源检查与错误投影。仅优化旧扫描仍会重复读取，直接删除重复循环及确认无生产消费者的 ordinary_clean_checkout、TaskTreeIdentities 和关联专用辅助。保留其他调用方需要的历史与恢复能力。不保留子进程、跳检、开关、缓存、索引、锁、租约、CAS、防变重读或调用预算。

## 5. 接口与数据

原 delivery_task_creation 输入 2.0 与 task-creation-input 3.0 不变。用 repo_root、task_id、task_ref 打开上下文。唯一 create 调用接收实际目标 checkout、标题、描述、去日期 slug、task_id、reviewed_source、去 refs/heads/ 的 base_branch、schema_version 2.0、no_start=True、上海 date_prefix 和 scope。上游写 task.json 和 prd.md，Guru 不设置 TZ、不再改写元数据。保留两种来源和 disposition，输出 schema 不变。

## 6. 执行顺序、正常分支与结构化错误返回

1. 新建输入规范化、主树隔离、上海日期与同步分支检查后，对登记非裸路径逐个 is_dir，缺失报 creation_checkout_stale。固定对象不追最新分支。
2. record-task-plan 调只读接口后查未解决资源，停止于纯读。create_task 独立进入 task_creation，在工作树和分支查重后查 ResourceLedgerStore，再调用 acquire_checkout。一次尝试仅由原生 writer 定向复核目标。
3. 依 code、source、workspace/ref 和 path 映射 task_identity_already_exists、invalid_task_ref、invalid_task_metadata、invalid_task_id、invalid_task_identity、task_not_found、git_fact_unavailable 和 official_task_create_failed。对粗粒度错误仅检查所报记录的文件类型、ID 或对应历史对象，保持首错绝对路径或 ref:path、原 remediation 和出口，不解析消息。日期或基线过期返回 refresh_review，原 blocked/invalid_task_state 分流保持。

## 7. 真实兼容、事务衔接与切片集成

materialize 保存 branches/resources 快照，复核上海日期，执行 §5 后立即建立控制态。异常恢复两快照，清除本次写入目录，保留目标新发现的已有占位。异常上抛由获取方撤销本次新树、分支和 provenance marker。上下文退出即释放句柄，再 bind_created_session。缺键支持 explicit_task_mode，失败不删已提交任务。恢复只核原任务与控制态，按同一会话、不存在或冲突分别复用、补绑或阻塞。无迁移或双读。

## 8. 验证设计

V1 对 AC02 先观察旧正式入口再比较同构样本，用进程和对象解析区分全量与局部工作。V2 对 AC01 先走计划和正式新建、采用、恢复，再复用现有组合测试，补足整体 PRD §7 每类定位及失败后实际资源断言。V3 对 AC03 核实受管安装、原生入口、静态、投影和 PR CI。仅证明对应安装与运行时，不推断生产或发布。充分后停止。

## 9. Canonical 引用、本轮差额与实际未决项

本批 PRD §7 的 R657/D657/T657 资格不变。docs/design/current/runtime-location.md 的 D718 基线传参与执行描述同步更正。Architecture 隔离贡献 docs/architecture/contributions/1067-single-preflight.md 含窄 ADR 提案，提交前由原 owner 整合。无待定选择。
