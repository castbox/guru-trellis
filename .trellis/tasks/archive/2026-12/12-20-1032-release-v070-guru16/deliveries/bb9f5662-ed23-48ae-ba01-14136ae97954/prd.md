# D2 仓库实际安装需求

## 1. 整体来源与术语

|来源|角色和用途|
|---|---|
|[整体需求](../../prd.md) §4–7|当前 planning_root 的 scope_ref 选中 accepted_scope 的 R2、R3、AC2|
|[#1032](https://github.com/castbox/guru-trellis/issues/1032) 交付与验收第 1 项|要求，更新仓库实际安装|
|.agents/skills/release-guru-trellis-version/references/contract.md Stage 1|约定设计，必须从已交付的干净来源采用|

## 2. 整体与本批目标、非目标

D1 提供 .16 来源，本批解除本仓受管安装仍为 .15 的限制。不改分发源码、不转换历史任务、不执行正式发布。

## 3. 本批起点、前序结果、依赖与剩余责任

[PR #1033](https://github.com/castbox/guru-trellis/pull/1033) 已合入 main，合并提交 396aec125a057c083eb09bcba67d8e9d5cf390f2 与已审源码树一致。使用该来源与其锁定构建。D2 合入后复核 AC1 和 AC2，再归档。远端候选及本地主工作区发布核验仍由发版流程承担。

## 4. 本批调用方、场景与流程

S-B 维护者在任务工作区选择工具升级。读取原安装、平台与受管差异，安装后从目标自身启动工具并继续使用当前任务和会话。冲突未解决时保留原状态并按原操作恢复。

## 5. 完整行为、条件与约束

R2 从匹配的干净来源通过 guru-upgrade-tools 以 source_locked 刷新实际安装。R3 保留 CLI 0.7.0-castbox.6、Fork 313ff7a0、四个已选平台、任务及归档、会话、用户配置、其他工作区和公共运行指针。不能以临时安装代替实际采用。来源设计处置见 design.md §3。

## 6. 本批验收、验证方式与未决项

AC2 从目标回读来源、版本、受管内容与权限。运行目标原生入口、安装包校验、漂移检查，核对保留对象和冲突文件。必要验证缺失则停止。无未决需求。

## 7. Canonical 引用与本轮差额

docs/{requirements,design,test}/current/codex-skill-distribution.md 的 R724-01、D724-03、T724-01/02 及 docs/architecture/04-integrations/distribution.md 的 ARCH-INT-015、023 约束安装、维护和平台隔离。本批只更新实例。
