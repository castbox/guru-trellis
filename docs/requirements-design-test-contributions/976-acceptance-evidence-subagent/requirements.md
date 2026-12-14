# Issue #976 需求增量：验收失败归口、运行态证据分离与单一职责子代理协作

来源：[Issue #976](https://github.com/castbox/guru-trellis/issues/976) 及其[复审收敛评论](https://github.com/castbox/guru-trellis/issues/976#issuecomment-7700747912)，适用起点 `origin/main@cec9945db1194a4453a6c8d672c972aced066658`。本增量复用 `#735`、`#747`、`#779`、`#826`、`#945` 既有合同，不引入重跑次数预算、轮询时间阶梯、设备/写路径并发排他锁、具体技术栈预检兜底，也不新增 Skill、public DTO、schema 或生命周期阶段。

## 归属 `docs/requirements/current/behavior-validation-method.md`

### R976-01 / BEH976-FAILURE-ATTRIBUTION：验收失败三类职责归口与因果驱动验证

- 明确三类验收失败的职责归口：
  - **必需验收失败**：当前 Delivery 未完成，退回原修复 owner 修复并在新构建上回归验证。
  - **可独立延期项**：经原 `guru-clarify-requirements` 归入后继 Delivery 或后续 Issue，保留整体责任。
  - **环境或前置条件缺失**：记为“未验证”并说明缺失条件，依赖该条件的验收不得通过。
- 坚持因果驱动，避免无新信息空跑：当构建、输入与环境均未变化且没有新的诊断假设或观察目标时，不重复运行同一次失败用例；先基于已有日志与观察定位归因，不因单次环境或超时现象草率向产品代码注入诊断改动。不新增固定重跑预算、轮询阶梯或栈特定预检兜底。

对应 [D976-01](design.md#d976-01--con976-failure-attribution验收失败归口与因果纪律落点) 与 [T976-01](test.md#t976-01--sc976-guidelines规范完整性与去重审核)。

## 归属 `docs/requirements/current/task-delivery-lifecycle.md`

### R976-02 / BEH976-RUNTIME-EVIDENCE：运行态原始证据与规划正文分离

- 长命令输出、原始日志、截图和临时采集结果统一写入 gitignored 的 `.trellis/.runtime/guru-team/<task-id>/evidence/`（使用单一安全 `<task-id>` 路径段，不与既有 runtime 控制子目录冲突）。
- `prd.md`、`design.md`、`implement.md` 等规划正文只承载规范性需求、设计合同、必要结论与证据定位索引，不把原始大日志混入规划正文，也不以索引冒充长期验收证据或 gate pass；原 gate 有直接 consumer 的最小结果仍按原 owner 保存。保持脱敏与权限边界，不扩大只读 reviewer 的最小写集。

### R976-03 / BEH976-SUBAGENT-COLLAB：跨平台单一职责与独立上下文子代理协作

- **单一职责解耦**：每个子代理只承担一个明确职责（实现、只读调查、独立审核彼此分离；实现者不审核自己写的候选）。计划内工作在委派边界内自主完成，计划外发现按既有规则交回候选后结束。
- **显式独立派工**：派工时显式给出目标交付物、输入位置、改动范围、必要检查与退出条件；使用独立上下文（不隐式继承主会话历史，如 Codex `fork_turns=none`、Antigravity 原生独立子会话）；按任务复杂度显式选择平台受支持模型，角色定义文件不硬编码模型；保留既有独立审核首读隔离。
- **顺序独占与事件驱动**：同一 checkout/可变目标的写操作与独占外部资源（如测试设备）按单一执行者顺序持有，不设计多写代理并发写或抢锁调度；只读调查、独立审核及无冲突隔离工作自然并行；主协调者需写入执行者活跃目标时沿 `#779` 暂停/恢复交接。等待命令或子代理时优先异步完成通知或平台有界等待，不进行高频空轮询；只围绕真实阻塞、共同决策或结果交接通信。
- 规则保持平台中性，同时适用于原生子代理（含 Antigravity `invoke_subagent`/`send_message`、Claude Code、Codex）与 `trellis channel`。

对应 [D976-02](design.md#d976-02--con976-evidence-subagent运行态证据与子代理协作落点) 与 [T976-01/T976-02](test.md)。
