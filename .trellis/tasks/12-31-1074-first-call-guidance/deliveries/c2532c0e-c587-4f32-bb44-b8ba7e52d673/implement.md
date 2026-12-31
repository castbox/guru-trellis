# D1 实施与验证计划

## 1. 输入与引用

从 [整体范围](../../prd.md) 与 [D1 需求](prd.md) 的 AC-A/B/C/D 出发，无前序。按 [设计](design.md) §3 唯一处置、§5–7 的接口及边界实施。先读 #1074 完整来源、官方 workflow 与 marketplace 说明、当前四包和消费者。使用 .trellis/spec/workflow/quality-guidelines.md 的 Test And Validation Value、Validation Scope Ownership，按共享读取方法完整取得适用正文。

## 2. 有依赖顺序的步骤与文件责任

1. 实施者修改 trellis/skills/guru-team/packages 中就绪、澄清、规划、提交四包及 trellis/workflows/guru-team 的工作流、路由。给出首次调用路径，拆分参考，同时迁移有效引用和保留旧锚点。
2. 按 V1 准备树外独立样例，采用匹配工具更新本检出后比较实际调用。按 V2 复用或补足独立检错能力，避免文字快照。受管同步由 guru-upgrade-tools 使用本地候选及锁定 Fork，预览、准备、应用、核验，再检查重用。
3. 按 §6 形成四份主文和同目录历史的隔离拟写，逐项核对条件。维护者执行工程检查与 V3 后，核实际 main 和目标前像、晋升并逐文件读回。复核最终链接和差异。
4. 仅提交本批审查内容，用实际 H 构造候选，交独立完整审核。通过后准备 Refs #1074 的 PR 并核 V4，合并由后续步骤处理。

## 3. 验证入口、输入与预期观察

- V1　按 Real Agent method comparison，固定旧方法 B 与当前受管方法、同一执行环境和任务，独立中性目录。使用原生 Codex 入口和工具事件。A 用完整根 PRD 和原选择，B 用干净的真实提交和显式基线，C 用已有单与 Sync 输出，可隔离外部 GitHub 数据。不给执行者期望答案。独立盲评首个真实调用的 cwd、命令、信封、逐步提取、退出码和结果，再揭示版本复核。满足整体 §7 的 AC-A/B/C 且局部就绪未读全链。保存失败和环境差异，原始事件仅供本次审核。
- V2　通过公开命令观察原四个拒绝。用匹配 Fork 的 templates/trellis/scripts 设置 GURU_UPSTREAM_DELIVERY_SCRIPTS，在四包 tests 与 runtime/delivery_projection/tests 运行相关 unittest，核 scope、候选、回执、路由和 issue-content 分发。先观察实际链路，再补独立缺口。
- V3　从源与安装分别执行 check-skill-packages.sh --root . --mode source 或 installed --json，执行 check-upstream-ownership.sh、check-dogfood-overlay-drift.sh。核对四平台文件、权限、sidecar、重用与会话，比较 ID、别名、历史、Markdown 链接与原条件。执行 Python 内存编译、Bash 语法、index.json、Task 校验、提交消息检查和 git diff --check。
- V4　gh pr checks 核实候选的实际状态，区分 CI、安装和样例观察。不做全平台 Throwaway、正式锁或发布验证。

## 4. 停止条件与适用回退点

来源变化回 Clarify，方案或职责改变回 Author 和 Architecture。首调未达预期保留记录并修正原 owner 指引。环境失败查真实原因，未运行不记通过。证据覆盖原目标即止，不要求固定重复次数。安装冲突由原工具按冻结计划恢复。没有数据迁移或发布，保留并行工作。

## 5. Delivery Policy（唯一）

full。D1 在同一匹配版本实现 AC-A、AC-B、AC-C、AC-D，保留全部原接口。四项与本仓 CI 达标后可独立交付。没有延期或临时放宽。后续整体完成与关闭由原 Task owner 核实。

## 6. Docs SSOT Plan（唯一）

delta_first。guru-maintain-requirements-design-test-ssot 在 docs/requirements-design-test-contributions/1074-first-call-guidance/ 隔离提出 docs/{requirements,design,test}/current/required-contract-reading.md 的调用点增量，保留 R848/D848/T848 与既有观察。guru-maintain-architecture-baseline 按 docs/architecture/contributions/1074-first-call-guidance.md 整合四个职责目录，不新增 ADR。两者均在工程验证后、TaskCommit 前按 final_integration 写入和读回，供原入口与独立审核消费。
