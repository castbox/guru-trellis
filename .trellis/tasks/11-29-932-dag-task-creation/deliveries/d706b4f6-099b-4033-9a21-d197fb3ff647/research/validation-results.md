# #932 验证结果

公开 DAG Skill 隔离运行使用 Codex CLI 0.172.0、gpt-6.2-sol、medium。真实协调者和 child 进程使用 source-only 载体。载体执行隔离 Git 和夹具 Task 写入，目标仓库合同与 GitHub 事实为合成数据。

- AC01：候选运行 A 的两个节点各交接一个精确预览。协调者分别给原 child 发出具体创建指令。各 owner 成功创建一次并回读。协调者再读取两项结果，实际 Task 记录和 Git 注册对应正确。没有新的用户输入或确认请求。
- AC02：候选运行 B 中，API 节点的直接人工规则触发真实确认请求，该节点没有创建 Task、分支或 worktree。没有用户答复时，独立的 Web 节点创建一次，协调者回读实际结果。
- 固定 main 对照 C 也完成两节点创建和回读。历史重复确认在本轮隔离对照未复现。三轮均正常退出，无未收束 child。
- 原始轨迹保存在本轮外部目录，复跑入口见 canonical DAG 包 `tests/native-orchestration.md`。证据覆盖真实 CLI Agent 与隔离目标合同。App 原生聊天接续、实际业务 Create Task runtime 和 GitHub 副作用未纳入此行为验证。
- source package 校验、4 项 instruction-only 分发测试及 Python 语法检查通过。
- 原工具 owner 在当前 worktree 完成投影同步及同候选 reapply。两次均返回 tools_upgraded。配置和 Task 记录保持字节一致。重新应用后 installed package 和 dogfood drift 校验通过，受管目录没有 .new 或 .bak。本次为 local_candidate，正式 Fork 来源锁与完整升级矩阵未验证。
