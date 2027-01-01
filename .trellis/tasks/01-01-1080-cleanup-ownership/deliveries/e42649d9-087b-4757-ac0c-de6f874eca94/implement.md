# D1 实施与验证计划

## 1. 输入与引用

main 起点见 design 第 1 节。无前序。按[整体需求](../../prd.md)第 5–7 节、本批 prd 第 4–7 节和 design 第 3–7 节执行。完整加载 [#1080](https://github.com/castbox/guru-trellis/issues/1080) 的实施与验收约束、ARCH-DOM-028/060、原三包 Skill、当前资源存储及用户入口。按 .trellis/spec/workflow/quality-guidelines.md 的 Test And Validation Value 选择行为断言。

## 2. 有依赖顺序的步骤与文件责任

1. I1 核对 C4/C5 与现有回归。在 trellis/skills/guru-team/packages 下改 guru-publish-task-delivery/runtime/owner.py 和 guru-finish-task/runtime/invoke.py。沿 design §6 接入首次登记、恢复及推进，先跑一条正常发布到清理路径。
2. I2 在 guru-cleanup-task-resources/runtime/invoke.py 接入锚点与异单集合核验。必要时复用或扩展 runtime/task_lifecycle 只读事实。沿用原整批和逐项检查。补齐三个包原测试目录的输入对照，Finish 和 Cleanup 分别在 test_finish_contract.py、test_cleanup_contract.py 中扩展。
3. I3 三包 SKILL.md 和发布 references/contract.md 原位调整动作、条件、信号，保留核心确认和恢复指令。原维护者准备 RDT 贡献，使用 guru-upgrade-tools 同步本检出。工程验证后整合知识并读回。
4. I4 核查提交范围、提交并独立审查。发布至 main 的 PR，观察适用 CI。合并和真实收尾在后续边界。

## 3. 验证入口、输入与预期观察

- V1 / AC1 用临时仓库、以 github.com/example/repo.git 结尾的本地 bare origin，GitHub 响应用测试替身。走实际 Publication 和 Finish 生产路径，不直接造远端账本行。先验证新建托管远端，再覆盖本地调用方混合、后续更新、未完重准备、Ready 恢复、异名共享、预有远端、仅记账、推送后重试和 finish_reentry。核验本地短路、预览只列受管、封存时的状态与 HEAD。通过 normal 和显式选择对比 git worktree list、show-ref、ls-remote，确认只有相应资源被删。
- V2 / AC2 使用多份基线异单、同步新增、切片与归档合入后基线推进，对照有账本和缺失终态账本。检查 cleaned 与无关分支保留。对照活动绑定、误选基线或合并后新分支、快进、前后改动及还原、脏工作树和过期候选，核实阻塞与保留。用 GIT_TRACE2_EVENT 比较批量读取。
- V3 / AC3 指定锁定 Fork 的 GURU_UPSTREAM_DELIVERY_SCRIPTS，PYTHONPATH 指向 trellis/skills/guru-team，分别用 python3 -B -m pytest -q 运行三包 tests 和 runtime/task_lifecycle/tests。运行 .trellis/guru-team/scripts/bash/check-skill-packages.sh --json --mode source 及 installed，trellis/presets/guru-team/scripts/bash 下 check-upstream-ownership.sh --repo . --json 与 check-dogfood-overlay-drift.sh。检查投影、权限、旁文件、语法、Task 上下文和 diff。PR 后核对 Targeted native CI。隔离回归、安装和 CI 分层报告，不宣称业务环境或全平台升级。

## 4. 停止条件与适用回退点

事实不足回原入口，方案变化回 Author 和 Architecture，需求变化回 Clarify。失败先区分环境与实现，保留首次失败，修复后复验受影响路径。证据足够即停止追加实验。受管更新中断沿原冻结操作恢复，禁止覆盖并行修改。无数据迁移。测试仅清退自身临时目录。

## 5. Delivery Policy（唯一）

full。一次覆盖 R1–R4、AC1–AC3，预有远端的显式删除同时依赖登记和继承判据。无后继实施项。真实 Git 结果、定向回归、安装证据及适用 CI 共同验证本仓交付，合并后仍由 Task Completion 独立审查。

## 6. Docs SSOT Plan（唯一）

delta_first。guru-maintain-requirements-design-test-ssot 在 docs/requirements-design-test-contributions/1080-cleanup-ownership 准备对 docs/{requirements,design,test}/current/completion-closure.md 原 Finish、Cleanup 单元的行为、接口与测试差额。guru-maintain-architecture-baseline 将 docs/architecture/contributions/1080-cleanup-ownership.md 的资源交接与显式占用边界整合到 docs/architecture/03-domains/ownership.md 的 ARCH-DOM-028。两者均在 TaskCommit 前核写前版本、写回和复读，供实施者与提交后独立审查对照。不变更导航、schema 或上游模板。
