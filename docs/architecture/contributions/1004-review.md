# 正式审核的证据分工

1004-review，generation 0，Delivery cd558b53-8278-4d74-8943-cdee09a7ce39。拟议变更以 9a209649bb9eb08808a4a3eca4c7330662f38010 的 guru-trellis-architecture 为基线，按 guru-trellis-design-constitution-v1 和变更合同走 target_native。

[设计](../../../.trellis/tasks/12-18-1004-review/deliveries/cd558b53-8278-4d74-8943-cdee09a7ce39/design.md) 第 4–8 节给出执行、失败、采用与验证边界。拟在 ADR-POSTCOMMIT-INDEPENDENT-REVIEW 的决定 1 下明确主审独占架构判断和两槽写入。业务与测试工作者仅在隔离判断后分别提供只读证据，保留 ADR-REVIEW-SUFFICIENCY、ADR-034 的完整覆盖与增量复用。对应更新 04-integrations/review-execution.md 的执行条件及 03-domains/review-sufficiency.md 的覆盖责任。

保留同一正式入口，避免新增阶段、状态或竞争写入者。独立派发增加上下文成本，适用轻量例外或受限时按正式合同处理。由原维护方在工程验证后整合并回读，提交后独立判断。当前未证明实际执行或外部采用。
