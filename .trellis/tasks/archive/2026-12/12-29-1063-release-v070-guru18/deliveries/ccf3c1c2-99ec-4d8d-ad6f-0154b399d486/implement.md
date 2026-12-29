# D2 实施与验证计划

## 1. 输入与引用

按整体需求第 5–7 节、本批 prd.md 的 S2、AC2 和 design.md 第 3 节执行。读取 #1064 实际交付和合入树。使用该树中 guru-upgrade-tools/references/contract.md 的 Forward behavior、AI Review Gate、Deterministic execution 与恢复章节，核对原生与 Guru 双方责任。

## 2. 有依赖顺序的步骤与文件责任

1. 对照合入源、来源锁与实际 Fork 构建，检查目标、现存维护操作、平台并集、配置和任务保留项。记录安装前可比对的事实，不写业务目录。
2. 在干净合入源用 guru-upgrade-tools 的 scripts/preview.sh、prepare.sh、invoke.sh，显式指定任务工作树。审查预览与冻结写集后由原工具同步原生 common、模板哈希、Guru 工具与四平台。用户配置按 design.md 第 5 节保留。
3. 验证完整实际差异，核对知识影响，经本地任务提交和独立完整审查后发布仅引用 PR。合入后交回整体完成审核。

## 3. 验证入口、输入与预期观察

- V1 核对 source_locked 返回 .18 且无未验证项。核验目标 extension.json 的干净合入来源和 trellis-source.json、安装资产及权限。以 verify_dogfood_upstream_projection.py --repo-root . --fork-source 指向匹配构建，核对四个模板及原生哈希。
- V2 从目标运行 .trellis/guru-team/scripts/bash/check-skill-packages.sh --root . --mode installed --json、python3 .trellis/scripts/get_context.py 和 task.py validate，核原任务及所选 D2。用 check-upstream-ownership.sh、check-dogfood-overlay-drift.sh、源包校验与三个发现根、原生 platforms --json 核投影。比较安装前后任务、归档、工作日志、配置、会话和共享指针，检查 sidecar、字节码及 git diff --check。CLI 保持 0.7.0-castbox.6。
- V3 核对分支完整差异、GitHub 目标与真实检查状态、合入结果和 Refs #1063。仅对实际触发的检查取证，D1 CI 不替代 D2 安装。

## 4. 停止条件与适用回退点

未决冲突、身份失配、必要验证失败或跳过时停止依赖步骤，区分执行环境与受管内容问题。按原操作恢复，必要回滚由工具核对原前像与后续工作后处理，不手改受管文件，不迁移旧任务。证据充分后停止，不重复无新依据的实验。范围变化回澄清，机制变化回规划。

## 5. Delivery Policy（唯一）

staged。D1 已合入，D2 是准备任务最后一批。入口要求可用干净 D1 与匹配构建，出口要求 AC2 完成并交付到 main。两批满足 R1–R3 和 AC1、AC2 后整体审核，Closure 仅引用。归档及后续精确候选验证、发布和关单仍按 #1063 处理。

## 6. Docs SSOT Plan（唯一）

no_docs_update_needed。D1 已同步公开说明。R687-02、D687-02、T687-03 和 ARCH-INT-014/015/023 的工具维护与投影合同保持，D2 只安装已有实现。提交前由原 RDT 和架构维护方复核实际差异，若有规范变化回规划并在提交前整合、读回。历史观察不改写，不生成发布记录。
