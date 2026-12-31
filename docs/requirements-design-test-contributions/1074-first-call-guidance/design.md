## D1074 / CON1074 按场景选择执行参考

承接 [R1074](../../requirements/current/required-contract-reading.md)。工作流按身份、出口定位方法，四包保留各自语义职责。专业工具只计算、校验和写入原有事实。

- [Readiness 局部入口](../../../trellis/skills/guru-team/packages/guru-review-change-request/references/issue-intake.md) 以 kind=issue 绑定来源。record 结果替换 owner_result，仅 check 结果内的 validation_receipt 交 invoke。全链同样提取，保留其真实前序。独立就绪直接调用。
- [Clarify 范围续接](../../../trellis/skills/guru-team/packages/guru-clarify-requirements/references/scope-continuation.md) 从当前目录解析工作树，直接调用 invoke。输入内外一致。写作前不传 authority，成功验收以实际 PRD 路径和原始字节绑定。
- TaskCommit 交出定位和 H，实施者依 [候选操作](../../../trellis/skills/guru-team/packages/guru-author-task-plan/references/delivery-candidate-operations.md) 核定非空文件集，保留完整候选并组装 begin_check。调用者清理临时文件。

原 references 投影承载短方法，旧锚点保持可达。拆分使常用入口免读不适用的参数，同时要求签名调整时同步更新调用点和 [T1074](../../test/current/required-contract-reading.md) 的验证路径。
