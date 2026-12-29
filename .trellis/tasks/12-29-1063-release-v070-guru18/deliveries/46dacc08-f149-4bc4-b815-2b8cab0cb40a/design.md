# D1 分发源码设计

## 1. 设计目标、需求承接与内容基线

本批承接 prd.md 的 S1a–S1c 与 AC1a–AC1c。B 取开工时固定的 main 提交 a5ac1f8de716d3c8eac29923c9f93777fd8c067e，规划起点 H0 与 B 相同。实现后以 B 到实际提交的完整差异审查，PR 目标为 main。
依 docs/architecture/README.md 的 guru-trellis-architecture、00-foundation/design-constitution.md 的 guru-trellis-design-constitution-v1 及 06-governance/change-contract.md，候选评估为 no_architecture_impact。沿用分发和升级职责。

## 2. 当前系统、边界与目标差额

无前序 Delivery。trellis/guru-team-extension.json 的 version 与升级结果当前为 0.7.0-guru.17。将二者同步到 0.7.0-guru.18，并让安装者取得含 Fork PR #81 的任务查重优化。官方 CLI 仍为 0.7.0-castbox.6，构建版本字符串无法区分这两份源码。

## 3. 来源设计处置（唯一）

| 来源及承诺 | 处置 | 落点、理由及影响 | 上游处置 |
| --- | --- | --- | --- |
| #1063 交付与验收 1 D1 的清单、升级目标、输出、示例与两处消费 | retain | 第 4、5 节成套替换，避免生产者与消费方不一致 | 无偏离 |
| #1063 发布目标与版本来源的 Fork、CLI、包管理器和平台约束 | retain | 第 4、8 节使用原锁验证实际构建，同版本旧构建不足以识别依赖 | 消费已合入的 #81 |
| #1063 第 1 项三份说明与验证 | retain | 第 6、8 节同步发布条件，覆盖临时安装及真实 PR CI | 不改公开入口 |
| 发布合同 Complete Source Before Actual Adoption 与 #1063 第 1 项 D2、约束边界 | retain | 第 7 节保留干净来源交接和仅引用语义，避免提前升级 | D2 另行规划 |

## 4. 模块、职责与设计取舍

清单给 installer 提供扩展版本。trellis/presets/guru-team/source/trellis-source.json 独占 Fork 选择，按整体需求第 6 节替换 commit、parents、tree 和 ci_run_id，保留 repository、package_manager、cli_version 及 schema。Fork 的 ai-tools.ts 未变，保持 22 平台清单。
trellis/skills/guru-team/packages/guru-upgrade-installation/runtime/owner.py 的 TARGET_GURU 供正式来源核对和 delivery_upgrade.upgraded 使用。只改清单会使前者拒绝，单改输出会使旧消费者拒绝。原位同步，无新增查表、分支、状态或每次调用的额外 I/O。

## 5. 接口与数据

成功结果的 installed_version 为 0.7.0-guru.18，维持 upgraded、recovery_ref 和 unverified 语义。包内 schemas/public-upgraded-output.schema.json 及包内与 trellis/skills/guru-team 下的 consumers/stop/production/upgrade-installation-upgraded.schema.json 同步约束该值。examples/public-upgraded-output.json 保留 local_candidate 的 formal_fork_source_lock 未验证项。无字段、工作流、任务数据或 marketplace index 迁移。

## 6. 执行顺序、正常分支与结构化错误返回

先使生产和消费成套，再按新锁验证构建并从同源安装。source_locked 保留干净来源检查，版本或构建不匹配沿原 MigrationError 或验证失败路径停止。原安装升级入口按 profile 保留同版本迁移等既有边界，不把历史 Plan1 的版本判断转成 Plan2 新规则，不执行降级。来源或目标不适用时不切换工具绕行。
根 README 的命令与两份指南中英文当前段落统一使用 .18，正式前驱为 .17。正式 Release 出现前选用已发布标签，workflow 和 preset 必须同源。旧版本的历史事实保持。

## 7. 真实兼容、事务衔接与切片集成

旧版本仍由对应完整包解释，未完操作由原版本恢复。D1 仅发布引用 #1063 的源码 PR，CI 未通过不能合并。合入后由 Completion 核定剩余责任，D2 读取实际交付提交及匹配构建，通过 guru-upgrade-tools 更新受管内容并验证保留项。其间本仓安装仍是旧版，不能混用新旧包或视为正式采用。升级失败由原工具恢复，维持来源可用。两批交付后才可整体审核，归档后另行冻结候选。

## 8. 验证设计

- V1 对应 S1a、AC1a。锁验证器比对 Git、CI、构建来源和模板，源检查覆盖共享根与 Claude、Cursor。四平台本地样本用真实 CLI 和 preset 检查可用安装，不推定线上 marketplace 或真实 IDE 会话。
- V2 对应 S1b、S1c、AC1b。执行 test_contract.py 的升级结果测试，观察实际 upgraded 返回值能否通过清单及三处 schema，再校验示例、命令和锚点。结合公开入口分派及正式来源校验检查调用关系，不将模块验证表述为迁移实测。
- V3 对应 AC1c。读取本批 PR 的三系统检查，区分本地工程验证与远端 CI。达到约定观察即止，无新增功能分支，不添加固定版本断言。

## 9. Canonical 引用、本轮差额与实际未决项

本批 prd.md 第 7 节的 R734-05、D734-05、T734-05 仍记录当时 Hook 采用。docs/architecture/04-integrations/distribution.md 的 ARCH-INT-014、015 规定来源单写及分批交付。此次更新发布参数，不改变这些职责，无需架构贡献或 ADR。无未决项。
