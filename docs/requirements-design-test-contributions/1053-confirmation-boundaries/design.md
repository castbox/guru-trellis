## D1053-01 提交前的路径判断

对 R1053-01，guru-create-task-commit 结合 check-task-checkout-boundary.sh、分支和全部脏路径分类决定是否直接 prepare 和 invoke。仅 task-reviewed 进入隔离索引，unrelated-preserved 保持原状。两类阻断路径和不满足隔离条件的提交均不能自动执行。保留原 hook 和固定候选交接。验证见 T1053-01。

## D1053-02 确认与执行阶段

对 R1053-02，Agent 对照 common-dir 登记与实时 Git 预览受管资源。Finish 在投影、发布、合并前用同一 --confirmed-finish 判断能否执行。缺参数时以 confirmation_required 为内部原因返回 resume_finish，公开结果只传续接身份。移除发布和合并子参数及额外等待。投影后可直接发布，尚无事务文件也是合法起点。finish_reentry 沿原事务续接，success 只恢复结果时仍核验远端。

Finish 按记账提交封存并退出绑定。Cleanup 在保留检出核对 ResourceSealRefDTO 对应集合、权属和实时状态。仅在原计划仍适用时对 normal 传 --confirmed-cleanup。对话依据缺失或目标变化须重新预览确认。封存信息不能代替确认，两个技能均不存储授权。验证见 T1053-02。
