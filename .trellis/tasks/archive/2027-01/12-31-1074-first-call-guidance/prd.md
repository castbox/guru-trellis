# 标准流程首次调用与按需阅读

## 1. 来源与术语

|来源|章节、角色和用途|
|---|---|
|[castbox/guru-trellis#1074](https://github.com/castbox/guru-trellis/issues/1074)（唯一 Direct Source）|背景、范围和验收为要求，根因诊断为现场证据。实施方案 1–3 为设计约束，短参考名和历史分组为建议。|
|[复审说明](https://github.com/castbox/guru-trellis/issues/1074#issuecomment-8248504329)|证据，解释操作信封、直读范围和分发要求。|

首次指每个公开命令在给定场景的第一次实际执行。B 是固定开发基线，H 是本次任务提交。中间回执只供同一步骤消费。

## 2. 背景与问题

在 main 的 89ab2408a 上，Clarify 的 invoke 与相邻命令参数不同。TaskCommit 的交接没有提示干净树仍要给出文件。Readiness 将来源与全链目标、不同回执层级并列展示。历史记录中前两种误用分别为同批 9/15 和 2/15，后两种见外仓 #5110，均不推算总体概率。架构主文件还穿插已退役路径，增加定位当前要求的难度。

## 3. 目标与非目标

在一个本仓 PR 中让 Agent 从适用入口生成准确调用，按公开结果继续。同步现行架构和四平台。保留既有 CLI、Schema、退出、脱敏、确认和恢复边界。不改上游、解析器或权限，不增加扫描、兼容分支、开关、重试、台账、字数或预算门禁。不含发布、跨仓操作和完整安装矩阵。

## 4. 真实调用方、场景与流程

- A　Author 交出整体 PRD 后，Clarify 核对来源和原始字节，从 Task 工作树调用验收，读回接受范围。
- B　TaskCommit 后，实施者在干净工作树用真实提交和已审路径构造 Candidate，再由公共 Delivery 操作进入 checking。
- C1、C2　已有 Issue 就绪审核者完成十维判断后，用同一来源依次记录、校验并调用，只有最终出口转交下游。
- D　维护者和平台 Agent 通过当前入口读有效合同，按需追溯历史，旧引用仍可定位。

## 5. 行为要求

- R-A　Schema2 三种范围入口、独立需求和措辞直读均跳过 record/check。其余按原链路处理。invoke 全部只用 --invocation 文件或标准输入和可选 --json。工作目录决定检出。两种写作前入口省略 authority，验收成功以根 PRD 路径和原始 sha256 修订绑定，blocked 可省。保持内外 public_input 和原来源、修订引用一致。
- R-B　使用实际 TaskRef、DeliveryKey、H 和至少一个已审内容文件，含删除。按同批固定 B、前序已交付 head、显式开发基线或观察目标的顺序选基线。即使干净也传 head 和 paths，排除目录和 Task、会话、私有态。将完整构造结果交 begin_check 操作，使用内联 JSON 或树外临时文件，用后删除。禁止手填摘要、stdin 代替操作参数或遗留脏文件。
- R-C　已有 Issue 与补充返回只读局部方法和共用规则。来源 kind 为 issue，仓库和编号匹配，保留标题、正文、时间。使用 2.0 字段，无全链目标、transition、findings、scope_conclusion 或 reviewer。2.0 和全链 4.0 都取 record.result 替换 owner_result，只在 invoke 加 check.result.validation_receipt。独立就绪直调，保持完整十维。
- R-D　四包入口聚焦动作、边界、信号。路由只投影和定位。保留完整安装字面路径、Issue 内容引用及原锚点。四份架构主文前置不变量、41 包拓扑、单写职责、白名单和门禁。下沉退役记录，保留稳定 ID、别名、状态、后继、定位及观察截止。

## 6. 约束与依赖

AI 判断意图、计划和证据充分性，原工具计算和转换状态。受管更新保持 Task 和会话。依赖匹配安装、公开 Git 事实和隔离的真实 Agent。命令失败保留首错，停止对应交接，不以重试替代首调。

## 7. 可观察验收与验证方式

- AC-A　首次退出 0，scope_ready 2.0 带 task_key，accepted_scope 匹配根 PRD。多传 --root 仍报 invalid_arguments。
- AC-B　首次构造退出 0，base_ref、head_ref、非空 paths 和 content_ref 正确，begin-check 首次退出 0 转 checking。漏路径仍拒绝。
- AC-C　不加载全链合同，首次 record/check 均退出 0 且 formal_exit=false，分别得到原结果和嵌套回执，首次 invoke 退出 0 并给出正式出口。错 kind 和多余 status 仍拒绝。
- AC-D　同样例隔离比较新旧方法，盲读首次命令、目录、信封、提取和输出。逐项核对拆分语义、链接、标识与四平台投影。运行 source/installed 包校验、上游归属、漂移、相关单测和 PR CI，分层报告结果。

## 8. 实际未决项

无未决需求。执行效果由真实样例和工程验证确定。
