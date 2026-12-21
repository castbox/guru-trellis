# 父仓 Git 内容测试策略

Identity：RDT-TEST-PARENT-GIT-CONTENT；aliases：gitlink regression、自然resolved metadata。Owner：RDT。Status：current。来源：R739-01..03及D739-01..03；晋升依据为原Check对291ae210完整候选的candidate_checked及原RDT owner本Delivery final_integration整合/readback。本文定义必要观察；实际测试结果由原Check/Review持有，不由本文自证通过。

T739-01（R739-02→D739-03）：一个真实Git resolved fixture保留公共begin_check自然task.json状态，经生产record/check/invoke/projection/Reconcile wrappers；独立核实际tree/parents/message和Taskbytes/index。fixture不得额外stage metadata修补被测producer输出，后继consumer只补命中回归。

T739-02（R739-01→D739-01/02）：代表性真实父index fixture证明child未初始化/dirty/不同HEAD或无对象不影响父身份；父新增/更新/删除/类型变化进入原子捕获与isolated index，删除保留child目录也成立，父index drift仍stale。普通文件和hook兼容复用现有回归；按逻辑分支选用例，不做child状态×Skill×平台矩阵。

T739-03（R739-03→D739-03）：直接受影响package/runtime与canonical/dogfood/声明平台投影一致性检查；只有安装行为实际改变时补必要定向安装。保留17015时上游regular-only阻断的历史观察；采用#62固定3c37后，原adapter回归须经真实provider核父路径进入candidate、verify接受及父tree OID，不再断言旧拒绝。工具采用与未验证业务现场分开报告，不mock为完整成功，不以业务复跑、Release矩阵或独立证明artifact增加本Issue门槛。

真实结果归原Check/Review及Git交付事实，本文不建立第二通过台账。关系：../../requirements/current/parent-git-content.md、../../design/current/parent-git-content.md；payload和算法由原canonical spec单写。

## 已跟踪文件的本地保留

T765-1：用真实提交入口核对仅未暂存、仅暂存和双份不同内容的索引、工作树及提交树。误选保留路径或改名源须拒绝。运行重入及历史同路径审核，对照镜像、版本、sha256 和来源变化判断测试是否适用。

T765-2：以真实 Git 快进和合并验证清洁度结果、提交父序、保留字节、无 stash、暂存及混合拒绝。上游改写同一路径时，检查原内容或删除状态与诊断。保留普通 stash 和 resolved 约束。

T765-3：分别运行原树新引用和已有目标重绑，检查两端文件与暂存阻断。含本地差异的工作树不得被清理。验证清单外及默认行为、平台投影、重复应用及项目配置保留。

来源为 #765。R765、D765、T765 按同尾号关联，架构边界见 guru-parent-git-content。提案见 docs/requirements-design-test-contributions/765-preserved-paths。
