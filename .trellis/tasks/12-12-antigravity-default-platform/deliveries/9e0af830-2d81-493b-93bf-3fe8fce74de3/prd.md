# 默认安装和补装 Antigravity

## 1. 整体来源与术语

| 来源 | 角色 | 用途 |
| --- | --- | --- |
| [Task PRD](../../prd.md) 的 R1–R4 和 AC1–AC3 | 已接受要求 | 约束本 Delivery 的完整验收 |
| [Trellis #70](https://github.com/castbox/Trellis/pull/70) | 上游交付 | 提供会话续接的 Trellis 版本 |
| [Trellis #71](https://github.com/castbox/Trellis/pull/71) | 上游交付 | 为已有仓提供独立平台补装入口 |

本 Delivery 的范围由公共 `scope_ref` 选择以上要求和验收项。平台投影分为 Trellis 原生文件和 Guru 受管文件。

## 2. 整体与本批目标、非目标

本批让用户在 Guru Trellis 本仓和业务仓得到一致的 Antigravity 安装。新业务仓默认安装四个平台。已有业务仓升级时需要补齐或更新 Antigravity。本批覆盖 R1–R4。历史 Task 迁移策略及发布归档规则沿用既有合同。

## 3. 本批起点、前序结果、依赖与剩余责任

本 Task 尚无前序 Delivery。Trellis #70 已合并，合并提交的 CI 通过。Guru Trellis 已有 Antigravity 描述符及 Guru 收尾入口。默认平台选择和现有仓升级还缺少 Antigravity。交付验收包含两层平台投影和用户状态保留。

## 4. 本批调用方、场景与流程

- D1-S1。源码维护者从匹配版本安装本仓。安装后读取 Antigravity 原生入口、Guru 收尾入口和受管清单。
- D1-S2。业务仓初始化者使用默认选项。初始化安装原生文件，preset 安装对应 Guru 文件。用户提供显式平台选择时，按该选择安装。
- D1-S3。维护者升级已有业务仓。缺少 Antigravity 时先核查已配置平台和目标文件。补齐原生平台后，再刷新升级计划并安装 Guru 投影。已有 Antigravity 时直接由原升级流程维护。升级后比较已配置平台、用户文件和 Task/session。

## 5. 完整行为、条件与约束

1. R1。无显式平台的新装包含四个平台。显式平台保持原合同。
2. R2。Trellis 版本固定到含 #70 的合并提交。Trellis 管理原生文件和模板哈希。Guru installer 管理 Guru 文件及其安装清单。
3. R3。现有仓升级保留已配置平台，默认加入 Antigravity。出现用户文件冲突时先按既有 owner 合同处理。原生纳管没有得到验证时暂停后续写入，记录目标实际状态后再进入原 owner。
4. R4。升级保留现有 Task/session 和业务配置。重复运行应读回一致的投影和平台集合。

## 6. 本批验收、验证方式与未决项

- AC1。对本仓执行来源锁、原生模板、Guru 漂移、权限和 sidecar 检查。
- AC2。用干净业务样本运行默认初始化与 preset apply，验证两层投影和清单。定向验证显式选择。
- AC3。用缺少 Antigravity 的现有业务样本运行升级，验证补装、用户文件、其他平台和会话状态。覆盖有活跃 Task 和空 Task 目录。再从已安装状态验证刷新与重复应用。

需求层没有待确认事项。升级先核对源版本和独立补装能力，再按已审查的顺序执行。

## 7. Canonical 引用与本轮差额

- `trellis/guru-team-extension.json` 的平台声明补齐默认集合。
- `trellis/presets/guru-team/ownership/upstream-ownership.json` 的狗粮选择及对应 schema 需要同批同步。
- 两个 Guru 升级 owner 的维护合同说明已配置平台与受管选择的关系。本批明确缺少 Antigravity 时的添加和重新预览行为。
- `test_guru_platform_inventory.py` 的默认与显式选择测试保留其原有职责，并核对新的默认集合。
