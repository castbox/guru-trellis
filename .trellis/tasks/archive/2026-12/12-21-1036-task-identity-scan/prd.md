# 创建任务时复用相同的身份记录

## 1. 来源与术语

|标识与来源|章节与角色|用途|
|---|---|---|
|S1 [#1036](https://github.com/castbox/guru-trellis/issues/1036)（直接来源）|目标与范围、真实场景与行为要求、验收与验证，要求|确定性能问题和兼容边界|
|S2 同一 Issue|职责归属与架构基线对齐，设计约束|保留三层职责|
|S3 同一 Issue|背景与问题、候选方案及两条复审评论，现场证据与建议|定位瓶颈，比较方案|
|S4 docs/architecture/03-domains/ownership.md|ARCH-DOM-031、#503 身份职责后继，现行约束|区分身份占用读取和任务写入|

TaskId 是元数据中的任务标识，TaskRef 是仓库内任务目录路径。OID 标识 Git 对象。

## 2. 背景与问题

S3 报告 350 个工作树、2461 个分支引用和 493 条任务记录下，创建前检查约需 11 分钟。runtime/task_lifecycle/composition.py 逐工作树读盘，再逐分支解码历史。不同提交共享任务树时仍重复展开，已有字节批读没有消除解析成本。

## 3. 目标与非目标

在 Guru 的创建前检查中消除上述重复工作，交付回归、规模实测和受管副本。上游 castbox/trellis 的 task.py create 再次检查由其独立负责。排除 #1008 路线图、持久缓存、第二索引或写入器、开关、锁、调用预算和跳过真实冲突的降级路径。

## 4. 真实调用方、场景与流程

- S01 多个工作树和本地、远程分支共享大量归档。record-task-plan 与 create_task 用未占用身份调用 prepare_creation_inputs，前者完成预检，后者继续获取工作树并调用官方创建。
- S02 身份已占用、工作树缺失或记录异常时，同一入口在资源变更前按下列规则定位并返回错误。修复记录或选择空闲身份后可重新检查。

## 5. 行为要求

- R1（S1，S01）在单次调用内按唯一任务树、元数据对象及脏工作区变化处理。避免分支数或干净工作树数乘以任务数的重复展开、文件读取和 JSON 解析。
- R2（S1，S02）先检查所有已注册非裸工作树，包括干净、detached HEAD、未提交和未跟踪内容及空目标目录，再检查本地和远程跟踪分支，最后保留目标资源账本检查。TaskId 精确或大小写折叠相同、TaskRef 相同均拒绝，返回 invalid_task_state / task_identity_already_exists 和首个精确路径。
- R3（S1，S02）缺失工作树返回 blocked / creation_checkout_stale。任务根、archive、月份、任务目录或 task.json 为符号链接时拒绝并定位 invalid_task_ref。活动记录损坏或 id 非法分别报 invalid_task_metadata 或 invalid_task_id，归档跳过相应坏记录。分支历史目标路径 JSON 损坏或非对象报 invalid_task_identity，其他损坏记录不阻塞。
- R4（S2/S4，S01/S02）git_facts.py 只读取 Git 事实。identity.py 负责元数据、规范化、路径和冲突规则。composition.py 编排并仅在本次调用复用结果。官方写入、恢复和现有账本职责不变。

## 6. 约束与依赖

保留 guru-create-task 公共接口、输入输出 Schema、typed exits 及 TaskObjectReader 对 blob、symlink、gitlink 的读取合同。依赖实际 Git 对象和工作树，不能用跨调用旧结果代替。无数据迁移。

## 7. 可观察验收与验证方式

- AC1（R2–R4）通过 task_lifecycle/tests 真实 Git 用例复核 S01、S02 的结果、错误码和位置，包含 test_git_object_reader.py。
- AC2（R1）固定合成仓样本，对照前后 prepare_creation_inputs 耗时及剖析结果。改变共享分支和干净工作树数量，验证重复处理消失。结论限于该入口和样本。
- AC3（R4）通过受管安装同步并运行 check-dogfood-overlay-drift.sh，核对源和安装内容一致，公共合同无变化。

## 8. 实际未决项

无。现场仓库的生产耗时不作为合成实验结论。
