# Antigravity 默认安装与补装设计

## 1. 设计目标、需求承接与内容基线

本批实现 R1–R4、AC1–AC3。开发基线 B 与规划时 HEAD 均为 `e265e915a8af578da071ce1bdc5a7ee0bcccf941`。交付目标为 `castbox/guru-trellis:main`。实际候选由实现完成后的提交确定。

独立 Architecture 候选审查选择 `target_native`。适用权威为 Architecture Baseline `guru-trellis-architecture`、设计宪章 `guru-trellis-design-constitution-v1` 和当前 change contract。采用 ARCH-INT-014、ARCH-INT-023、ADR-CODEX-SHARED-SKILLS 和 ADR-027。

## 2. 当前系统、边界与目标差额

现有 22 平台清单已经包含 Antigravity。默认选择与狗粮清单只有 Claude、Codex、Cursor。升级时，Trellis 按目标安装中的官方哈希选择原生模板。Guru 按维护计划里的平台选择安装 Guru 文件。缺失原生平台需要先正式纳管。

## 3. 来源设计处置（唯一）

当前需求来源为对话和整体 PRD。Trellis #70、#71 是已交付的上游能力。来源没有指定 Guru 内部设计。当前方案沿用现有两层平台归属和维护事务。

## 4. 模块、职责与设计取舍

- 来源锁记录含 #70、#71 的合并提交、父提交、树和对应主分支 CI。使用该对象实际构建的 CLI/Core。
- Canonical 清单、所有权 schema、默认平台常量和运行时校验采用同一平台集合。默认集合增加 Antigravity。显式新装选择继续使用原有语义。
- Trellis 官方 CLI 纳管原生文件。Guru installer 专管 Guru Skills 和收尾入口。已有仓继续使用当前 `guru-upgrade-tools` 或 `guru-upgrade-installation` owner 的适用配置。
- 使用 Trellis 的显式独立平台补装入口。该入口适用于空 Task 目录，且避免原有重复 init 触发 bootstrap 创建。平台补装结果进入下一次实际预览。

## 5. 接口与数据

新装仍走 marketplace workflow 和 preset apply。平台集合使用已有的 `default_platforms`、`dogfood_platforms`、`selected_platforms`。升级 owner 从 `trellis platforms --json` 和现有 Guru 安装清单取得平台事实，将 native ID 转成相应 CLI flag，再把两者与默认需要的 Antigravity 一起交给既有维护计划。新装的显式平台参数保持精确选择。旧安装清单缺少 Antigravity 时按本次升级的默认集合补装。只有本次升级明确排除 Antigravity 时才跳过补装。能力检查使用当前工具源和公开 CLI 参数。

## 6. 状态、顺序、正常与失败流程

1. 全新仓通过官方 init 配置四个平台，然后应用 Guru preset。保持指令和安装说明中的默认集合一致。
2. 已有仓先查未完成维护、实际版本、已配置平台及待写文件。若 Antigravity 已纳管，刷新既有投影。若尚未纳管，且确切构建提供 `--add-platforms` 且匹配已安装版本，执行经审核的 `trellis init --add-platforms --antigravity -y`。
3. 若已安装版本不匹配目标 CLI，或原工具不具备可用的补装能力，先按原 owner 完成版本收敛，再从实际安装结果进入补装。版本号相同也要核对真实工具能力。收敛和补装分别重新观察状态。
4. 核对 CLI 报告的平台和待纳管模板。若普通文件冲突导致缺失模板，按原 owner 确定处置。补装后重新预览并冻结 Guru 投影计划。比较用户文件、Task/session 和已安装平台，再给出可用结果。

## 7. 恢复、兼容、迁移与集成

原生补装完成后，后续独立维护事务按补装后的实况记录原始状态。后续失败由原事务的恢复或回滚入口处理。若版本收敛后补装失败，可在同一目标版本的真实安装上重试补装。已有进行中的冻结事务先由其原 owner 处理。空 Task 目录保持为空，已存在的 Task 和会话指针保留。历史安装继续由其完整版本提供者读取。

## 8. 验证设计

- V1（AC1）核对合并对象与主分支 CI，构建锁定 Fork。在本仓同步 Antigravity 原生与 Guru 投影，运行漂移、权限和 sidecar 检查。
- V2（AC2）在一个干净业务样本使用 marketplace 初始化并运行无平台参数的 preset，断言两层入口和平台清单。保留既有显式子集回归。
- V3（AC3）在已有仓使用真实维护 wrapper。以含活跃 Task 和空目录的样本分别核对补装，比较平台、Task/session、用户文件和原始配置。用已纳管状态覆盖正常更新与重复应用。若跨版本样本使用先收敛再补装，还要核对两次维护的观察点与最终结果。
- V4（AC1–AC3）单独核对桌面会话续接证据。完整发布、归档及全平台矩阵由对应门禁验证。

## 9. Canonical 引用、本轮差额与实际未决项

`trellis/guru-team-extension.json` 和 preset ownership 负责准确默认集合。`docs/architecture/03-domains/ownership.md` 和 `04-integrations/distribution.md` 说明两层平台归属。候选变更保留原生和 Guru 既有 writer，并由原 Architecture owner 整合真实结果。见本批 Architecture 贡献。实施前核对上游精确合并提交的主分支 CI。
