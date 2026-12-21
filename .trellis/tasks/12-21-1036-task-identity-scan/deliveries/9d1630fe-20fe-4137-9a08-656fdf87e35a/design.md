# D1 复用不可变任务对象

## 1. 设计目标、需求承接与内容基线

S01/R1 降低创建前扫描成本，S02/R2–R4 保留原拒绝语义，覆盖 AC1、AC2、AC3。开发基线 B 取开工时 main 的 e3ac7f463119518e52f45ed8015347420b5b035a，规划 H0 与 B 相同，审查范围为 B 到最终提交，PR 目标为 castbox/guru-trellis 的 main。
独立 candidate_assessment 按 docs/architecture/README.md、00-foundation/design-constitution.md 和 06-governance/change-contract.md 评估为 no_architecture_impact。既有身份读取职责和写入者不变。

## 2. 当前系统、边界与目标差额

这是首批交付。trellis/skills/guru-team/runtime/task_lifecycle 已有对象批读和磁盘身份读取。当前按提交展开、逐分支解析，每个工作树还遍历所有记录。替换创建预检中的重复循环，不改选定任务的严格读取、资源获取、官方写入和结果恢复。

## 3. 来源设计处置（唯一）

下表逐项承接 [#1036](https://github.com/castbox/guru-trellis/issues/1036) 的“职责归属与架构基线对齐”。均保留，无上游变更。

|原承诺|处置与落点|理由与影响|
|---|---|---|
|Git 层只供事实，保留对象读取合同|retain，§4 git_facts.py|树和 Blob 可共享，技术层不解释 ID|
|身份层独占读取、规范化、链接与异常|retain，§4–6 identity.py|同一内容因路径与来源不同而有不同处理|
|创建层只编排，复用限单次调用|retain，§4–6 composition.py|保留账本及资源顺序，无新持久状态|

## 4. 模块、职责与设计取舍

- git_facts.py 用 git cat-file --batch-check 批量查询去重后的提交和任务前缀，区分无子树和读取错误。用 TaskObjectReader 对每棵唯一树展开一次，沿用 GitObjectBatch。仅按提交去重不能识别其他文件变化后的相同任务树。
- identity.py 从元数据提取 ID 或损坏状态。仅对不可变 Blob 按 OID 记忆解析结果。按调用来源应用工作树或历史规则，不能按 Blob 缓存冲突结论。直接复用现有工作树规范化和异常处理。
- composition.py 在一次准备期间共享读取器。分别记录已核过的干净工作树和历史树，底层共享展开和解码。脏工作树继续使用磁盘读取，避免把已删除或修改的 detached 记录当成当前事实。扫描成本随脏工作树数量增长，避免另建差量合并索引。

## 5. 接口与数据

Git 层向身份层提供路径、模式、类型、OID 与按需读取的内容。工作区差异检测限制在任务路径，禁用可选索引写入，包含暂存、未暂存、未跟踪和忽略内容。无法以普通检出证明磁盘等于 HEAD 时按真实磁盘检查。查询错误不可视作干净。record-task-plan 和 create_task 仍接收原输入，返回原准备结果或 LifecycleContractError，公共包装器映射保持不变。

## 6. 执行顺序、正常分支与结构化错误返回

1. 完成原输入和基线校验。按注册顺序跳过 bare，目录缺失报 creation_checkout_stale。每次检查任务根及目标路径，空目录也占用。任务根、archive、月份、任务目录和 task.json 链接报 invalid_task_ref。
2. 干净工作树含 detached 按 HEAD 检查，活动先于归档，保留磁盘排序和规范月份限制。活动损坏或非对象报 invalid_task_metadata，非法 ID 报 invalid_task_id。归档忽略这些坏记录。脏工作树检查实际内容。
3. 按原本地及远程引用顺序检查历史，保持历史路径匹配范围。目标路径坏 JSON 或非对象报 invalid_task_identity，非目标坏记录跳过。两种来源均保留大小写折叠 ID 与精确路径冲突，首个占用报 task_identity_already_exists，定位工作树绝对路径或引用及路径。
4. 检查原目标资源账本，结束时释放调用期对象。失败不获取新资源。成功后仅创建动作继续原写入流程。

## 7. 真实兼容、事务衔接与切片集成

仅改变只读准备过程，无新事务、迁移和恢复层。保留现有对象读取器对链接、缺失对象和 gitlink 的约定。同步受管副本后两入口使用同一实现。

## 8. 验证设计

V1（AC1）在真实 Git 仓观察准备结果、具体错误和路径，覆盖共享树、跨树共享内容和本地差异。复用对象读取及创建包装器测试。V2（AC2）固定归档和树数量，对照不同引用和工作树规模的耗时及解码量，隔离上游写入开销。V3（AC3）验证受管投影和接口。细节见 implement.md §3。

## 9. Canonical 引用、本轮差额与实际未决项

本批 PRD §7 所列 R718、创建准备、T718 和 ARCH-DOM-031/#503 的边界不变。性能证据归本任务，未改变共享知识定义，无架构贡献、ADR 或未决项。
