# D1 标准流程首次调用

## 1. 整体来源与术语

|来源|角色与适用范围|
|---|---|
|[整体 PRD](../../prd.md) §1–7|accepted_scope 原始字节对应本目录的 scope_ref，选择 AC-A、AC-B、AC-C、AC-D 全部。B/H 和首次按 §1。|
|[#1074](https://github.com/castbox/guru-trellis/issues/1074) 背景、范围、实施方案与验收|行为及设计约束，保留现场证据。文件名和历史分组为建议，处置见 design.md §3。|

## 2. 整体与本批目标、非目标

D1 在一个 PR 内交付四包、工作流与基线的可独立使用指引。解决相邻参数、返回层级及退役规则的混读。排除运行时代偿、校验放宽、额外状态和全平台安装矩阵，其他非目标同整体 §3。

## 3. 本批起点、前序结果、依赖与剩余责任

首次交付，无前序。从 main@89ab2408a 的匹配安装出发。复用当前公开脚本和引用投影。需完整四平台受管安装与真实 Agent。无计划后继，整体完成仍由原 Completion 在交付后核验。

## 4. 本批调用方、场景与流程

|场景|入口和观察|
|---|---|
|C1/C2|就绪 owner 取得 Sync 和真实 Issue，按局部方法审十维，分两步提取回执，再取得正式出口。|
|A|写作前判断交 Author。根需求就绪后由 Clarify 绑定同一文件并读回接受结果。|
|B|本地提交后由实施者以完整内容路径构造候选，封装操作，检查状态。|
|D|调用者从相应入口进入现行规则。维护者按历史 ID 定位退役条款与后继。|

## 5. 完整行为、条件与约束

- R-C 使用同仓同号 kind=issue。不得复制 existing_issue 目标或全链字段。已有单和补充返回不预载全链。record.result 交 check，只有 invoke 接收 check.result.validation_receipt，独立就绪仍直读。
- R-A 三种范围及两种独立直读省 record/check。invoke 在正确根目录只用 --invocation 和可选 --json。保留 source_selection、revision_refs 和相等的 public_input。仅成功验收必需 authority，blocked 可省，写作前禁传。
- R-B 干净树仍传 H 和至少一个经审的文件，按整体 §5 选 B，含删除，排除目录和元数据。原 Candidate 进入 begin_check 完整操作，用内联或树外文件，禁手填摘要、stdin 或残留文件。
- R-D 路由薄投影，保留有效条件、例外和所有直达路径。稳定标识、历史截止与原审核确认边界不变。AI 选择、工具执行。保留首错，缺证据停止相应交接。

## 6. 本批验收、验证方式与未决项

按整体 §7 目录与信封对照实际工具记录。AC-C 观察两张中间回执至正式出口，无全链合同读取。AC-A 核对 scope_ready、task_key 和根 PRD。AC-B 观察非空完整候选和 checking。各步首次退出 0，原四种错误照旧拒绝。AC-D 验证语义、引用、四平台、安装漂移、单测与 CI。无待决问题。

## 7. Canonical 引用与本轮差额

docs/requirements、docs/design、docs/test 下 current/required-contract-reading.md 的 R848、D848、T848 保持完整读取与真实证据边界，补本批入口及首调观察。docs/architecture/README.md 的 CURRENT、DOMAIN、INTEGRATION、GOVERNANCE 四处重排当前与历史。晋升按 06-governance/change-contract.md 的九项职责执行。
