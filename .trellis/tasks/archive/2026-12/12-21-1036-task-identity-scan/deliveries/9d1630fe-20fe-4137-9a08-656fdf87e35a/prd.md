# D1 创建前的任务身份查重

## 1. 整体来源与术语

|来源|角色和用途|
|---|---|
|本任务根 prd.md §1–7，accepted_scope|整体术语和要求。本目录为 D1 planning_root，scope_ref 选中 AC1、AC2、AC3|
|[#1036](https://github.com/castbox/guru-trellis/issues/1036) 场景、范围、验收及职责|明确拒绝条件和分层。候选方案只供比较|

## 2. 整体与本批目标、非目标

D1 完整解决同份任务元数据在不同分支和干净工作树重复处理的问题，包括正式运行副本。排除上游 task_store.py、发布、持久缓存、新索引、写入器、锁、预算和开关。

## 3. 本批起点、前序结果、依赖与剩余责任

没有前序交付。main 的对象批读仍逐分支解析、逐工作树遍历。依赖可读 Git 仓库及受管安装。全部验收合入并复核后才满足整体完成条件，无计划延期项。

## 4. 本批调用方、场景与流程

S01 在本地及远程分支共享历史、注册工作树含 detached HEAD 的仓库，以空闲身份运行 record-task-plan 或 create_task。两者均通过创建前检查，只有创建动作进入原资源获取和官方写入流程。
S02 在任意上述位置存在冲突或异常时，检查在资源获取前停止，返回原原因和位置。

## 5. 完整行为、条件与约束

- R1 在 S01 复用相同任务树和 Blob。干净副本不再逐个读盘解析任务，脏副本按本地实际内容判断，复用限一次调用。
- R2 在 S02 保留工作树、分支、目标账本检查顺序。精确或大小写折叠 ID 冲突、相同 TaskRef（含未跟踪空目录）返回 invalid_task_state / task_identity_already_exists，指向首个占用位置。含已暂存、未暂存和未跟踪任务。
- R3 工作树缺失报 blocked / creation_checkout_stale。任务根、归档根、月份、任务目录和元数据链接报 invalid_task_ref。活动 JSON 损坏、非法 ID 分别报 invalid_task_metadata、invalid_task_id，归档跳过此类坏记录。历史仅在目标路径损坏或非对象时报 invalid_task_identity。
- R4 按 design.md §3 保留三层职责，不改变公共 Schema、出口、Git 对象读取语义或恢复流程。

## 6. 本批验收、验证方式与未决项

AC1 用真实 Git 覆盖 S01/S02 及 R2–R4，核对位置、错误码和已有对象读取结果。AC2 对照相同共享树和大量归档样本的准备函数耗时与剖析，验证 R1 消除重复处理。AC3 同步受管运行时、核对公共合同并通过漂移检查。无未决项。

## 7. Canonical 引用与本轮差额

docs/{requirements,design,test}/current/runtime-location.md 的 R718-09/10、创建准备与 T718-04 规定基线、隔离和恢复。docs/architecture/03-domains/ownership.md 的 ARCH-DOM-031 和 #503 后继保留写入分工。仅调整创建前内部读取成本，补充局部回归及规模证据。
