# D2 本仓工具采用设计

## 1. 设计目标、需求承接与内容基线

本批落实 S2、R2、R3 和 AC2a–c。B 为 D1 实际交付的 reviewed_head e35e4c06ee6e14fe3163c7b51eec5acb262acc5b，也是规划 H0。审查范围从 B 至本批实际提交，PR 目标 main。安装源另取 D1 合入提交 42a504c000686f01e64eafe316a5da9f247a86a8，二者同树。
依据 docs/architecture/README.md、00-foundation/design-constitution.md 的 guru-trellis-design-constitution-v1 与 06-governance/change-contract.md，独立候选评估为 no_architecture_impact。

## 2. 当前系统、边界与目标差额

D1 已交付 .18 分发源。本仓安装的 .17 使用旧来源锁。目标在任务工作树，来源为干净的合入主仓。安装结果应与来源清单、升级包及其输出消费方、四平台和原生模板一致。无需重写已经一致的投影，不修改分发源。

## 3. 来源设计处置（唯一）

| 条款 | 承诺与处置 | 落点、理由、影响与上游处理 |
| --- | --- | --- |
| #1063 第 1 项 D2 | retain，干净 D1 与 5bac960a 构建 | 第 4 节，同版本旧构建缺少新的建单模板，复用已合入源 |
| 整体 R2 与工具合同 Forward behavior | retain，使用 source_locked 和原工作树 | 第 5–6 节，原生与 Guru 各自写入，避免手工投影失配，无上游改动 |
| #1063 保留要求、R3 | retain，保护历史与配置，仅引用 | 第 7–8 节，原任务继续持有交付记录，升级不取得业务写权，无偏离 |

## 4. 模块、职责与设计取舍

使用合入源的 trellis/skills/guru-team/packages/guru-upgrade-tools。Fork CLI/Core 公共 maintenance API 1.0 处理原生模板和哈希。原 preset 维护 .trellis/guru-team/ 的 extension.json、trellis-source.json、升级包及 stop 消费投影。共用现有安装责任，普通 apply 需要当前格式任务且不能承担原生模板升级，手工拷贝无法建立来源和恢复关系。

## 5. 接口与数据

install 以明确目标 checkout、完整 source_ref 和 dependency_mode=source_locked 调用。upstream_source 绑定实际包字节与两仓根。四平台取已装和原生清单并集，包含 Antigravity、Claude、Codex、Cursor。workflow 使用原 guru-team 自定义模板和指向合入提交的 gh provider，AGENTS.md 用 custom 及目标原文。.trellis/config.yaml 为用户自定义，按公开 preserve 规则保留。工具指针仅限目标本地。无新增接口或存储格式。

## 6. 执行顺序、正常分支与结构化错误返回

检查未完维护、来源、配置及目标隔离后，preview 核目录与冲突，prepare 一次，审查实际动作后 invoke 原计划。确认 .trellis/scripts/common/ 下 git_objects.py、session_storage.py、task_store.py、task_utils.py 及 .trellis/.template-hashes.json 正确同步。来源不符或未解冲突停止；resume_required 使用同一 recovery_ref 恢复，blocked 诊断原障碍，不扩大写集。只接受 tools_upgraded 且 unverified 为空。

## 7. 真实兼容、事务衔接与切片集成

保留 D1 完整干净来源和 Fork 构建直至升级完成，未完操作继续由原工具持有备份和恢复责任。保留既有 Task、归档、工作日志、会话和用户配置，其他工作树工具与共享指针不变。上游写回后由目标验证实际入口。通过后交付全部受管差异，D2 合入方可审核准备完成，不在本批执行正式发布。

## 8. 验证设计

V1 对应 AC2a，用精确构建和真实目标验证原工具结果、来源、受管字节与执行位。V2 对应 AC2b，目标自行解析 Python 并加载已安装包和原生任务入口，核平台、漂移、模板哈希与保留项。漏装旧模板可由逐项比对发现，单看 CLI 版本无法发现。V3 对应 AC2c，回读两批 PR 与交付记录，不推定标签安装或真实 IDE 会话。沿用已有验证入口，不另加固定配置断言。

## 9. Canonical 引用、本轮差额与实际未决项

本批 prd.md 第 7 节所列 native-compatibility 与 ARCH-INT-014/015、023 继续规定工具使用和四平台投影。仅执行已有流程，不修订架构、不新增 ADR 或贡献。无未决项。
