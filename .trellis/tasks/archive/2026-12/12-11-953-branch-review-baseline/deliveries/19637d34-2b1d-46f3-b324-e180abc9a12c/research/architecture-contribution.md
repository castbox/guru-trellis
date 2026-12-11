# #953 架构贡献

Task 953-branch-review-baseline，generation 0，Delivery 19637d34-2b1d-46f3-b324-e180abc9a12c。基线 main@3275a3419fd0601bd2b636678e79b0405fdc9403。状态为 proposed。采用 target_native。

ADR-POSTCOMMIT-INDEPENDENT-REVIEW 保持固定 B..H、独立审核和 Architecture 先行。限定修改固定 B 的阅读方法。审核者先加载共享长文读法，从同一 Git 对象补齐实际缺失的 required prose。项目在固定 B 已验证现行架构入口与适用单元完整性时，审核者读完该入口、constitution、change contract 和完整相关 authority。迁移依据不足时保留旧完整基线要求。迁移仍沿 ADR-KNOWLEDGE-NAVIGATION-ISOLATION 的原项目 owner 与验证要求。审核者以完整 diff 和必要调用链判断适用；疑义扩读。本贡献不改变 public I/O 或状态。

验证需要 #3337 固定样本的真实截断恢复及现行入口读取证据。成熟后在原长期 ADR 整合采用条件，不添加另一份长期规则。
