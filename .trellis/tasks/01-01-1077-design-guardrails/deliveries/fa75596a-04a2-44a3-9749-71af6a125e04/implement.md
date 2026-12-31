# D1 实施与验证计划

## 1. 输入与引用

读取[整体需求](../../prd.md)、[本批需求](prd.md)、[设计](design.md) 第 3 节处置和第 4–8 节边界。使用 #1077 正文及复审评论，按 .trellis/spec/workflow/quality-guidelines.md 的 Test And Validation Value 和 Validation Scope Ownership 组织验证。以 B 和现行宪法为起点，无前序 Delivery。

## 2. 有依赖顺序的步骤与文件责任

1. 在 guru-maintain-architecture-baseline 原 Schema、示例、夹具和包测试中落地第四原则成对兼容。核实所有实际消费者与别名。
2. 在 preset 的跨栈规范写明三元组和第十类，按设计第 4 节重构六包入口和长方法，修正相关现行模板与直接引用。在原分发测试覆盖选定方法的实际投影和链接。
3. guru-upgrade-tools 按本地候选和匹配 Fork 预览、准备、应用并验证本检出，保留会话和 Task，核实安装与重用。完成 V1–V3 和本地 V4。
4. 原知识维护方按第 6 节整合和读回。复查实际差异、链接与工程结果，提交本批内容，按固定 B..H 独立审查，再发布 Refs #1077 的 PR，核对远端 V4。

## 3. 验证入口、输入与预期观察

- V1（AC01、03）用 git show B:path、wc、git diff 比较源文件与首屏行数、重复清单。人工沿原入口逐项核对生成、证据、十类约束与例外，对照 interface.json、脚本、schema、确认、时效与恢复逐一核查。量化正文不推断模型效果。
- V2（AC02）设置 GURU_UPSTREAM_DELIVERY_SCRIPTS 指向锁定 Fork 的工具模板，执行 python -m unittest discover -s 对应包 tests，覆盖六包和受影响引用。验证合法新旧原则、次序变化以及错误组合。验证失败时保留首次错误并定位实际触发入口。
- V3（AC03）跑 preset 下 test_issue_content_distribution、test_planning_body_distribution、test_review_sufficiency_distribution 和受影响文档校验。用 check-skill-packages.sh 分别校验 source、installed，执行 check-upstream-ownership.sh、check-dogfood-overlay-drift.sh，核对四平台投影、权限、无残留 sidecar 和 Task 选择。执行 Python 内存编译、Bash 语法、index.json、Task 校验、提交消息和 git diff --check。
- V4（AC04）执行 python -m unittest discover -s ci -p test_targeted_ci.py -v。通过 gh pr checks 与 gh run view 核对本次 PR 的 targeted-ci.yml 在 Linux、macOS、Windows 的实际作业。不执行完整升级矩阵和发布验证。

## 4. 停止条件与适用回退点

来源变化回 Clarify，机制变化回 Architecture，输入不兼容或断链回实施。投影冲突保持用户修改，由原安装 owner 恢复同一事务。设施失败先区分环境与产品差额，改用可达的同层验证或标明缺口，不反复重试冒充通过。证据充分后停止补测。无数据与发布回滚。仅修订本批文件，保留并行工作。

## 5. Delivery Policy（唯一）

full。一次交付 AC01–AC04。六入口、共享规范、宪法、公开输入兼容与受管分发共同生效。无后继实现或跨仓服务接口。提交后审核通过才能发布 PR。CI 及实际合入由后续阶段验证，Task Completion 另行判断。

## 6. Docs SSOT Plan（唯一）

delta_first。guru-maintain-requirements-design-test-ssot 在 docs/requirements-design-test-contributions/1077-design-guardrails/ 提出规范消费、加载与契约验证差额，整合 docs/{requirements,design,test}/current 的相关原单元。guru-maintain-architecture-baseline 根据 docs/architecture/contributions/1077-design-guardrails.md 整合宪法、基础定位、当前系统、治理合同、决策与实际受影响投影。两者在工程验证后、TaskCommit 前按 final_integration 重读目标、写入并读回，供后续 Agent 和独立审核使用。
