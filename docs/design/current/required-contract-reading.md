# 必需正文读取的设计职责

Identity：`RDT-DES-REQUIRED-CONTRACT-READING`；检索别名：`D848`、首读导航、provider-aware reading。原语义 owner：`guru-maintain-requirements-design-test-ssot`。承接 `docs/requirements/current/required-contract-reading.md` 的 R848；验证关系为 `docs/test/current/required-contract-reading.md` 的 T848。适用基线为 Git `0fb7dc9aac817a684c2f95bebb6570061a5ef868`，版本由本单元的实际 Git 内容定位。repository-relative locator 从仓库根解析。

知识状态：本候选已实现的设计，验证范围见 T848；共享整合及正式质量判断分别由原 owner 完成，不从文件位置推断。

## D848-01 / CON848-METHOD：唯一方法与判断职责

`trellis/presets/guru-team/spec/workflow/companion-scripts.md#reading-required-contracts-in-full` 单独拥有完整操作方法。当前 AI 根据确需正文、已有完整上下文和真实工具选择直接读取、补显或补读，亲自核验全文及文件尾。分段大小、预算请求及显示结果不成为脚本评分或自动通过条件。

执行顺序为：确需范围/完整上下文复用 → 容量允许时显式两层预算直接读 → 核对实际显示 → 依据内层缺失或仅外层截断补读/原内存补显 → 原 owner 的依赖判断。prose 已读结果只使用既有调用内存；跨调用补显需原结果真实存活，局部变量失效时按原方法补读。结果消费后释放引用，没有新增缓存服务、文件状态或生命周期。

选取直接修改原方法及薄导航。新增 reader 无法保证模型已获得正文，却增加 API 和状态；一律先固定行数分段会保留预算/首读缺口。因此采用原 AI 职责内的工具选择和实际显示核验。宿主名义参数未生效的内部原因保持未知，不以该方案宣称已经修复。

## D848-02 / CON848-ENTRY：导航与 provider 边界

原 installer 的 `AGENTS_AI_FIRST_BLOCK` 只分发短节 locator。canonical workflow 的 Phase Index、continuation/caller 及现有 descriptor-bound Guru finish payload 在首次长文要求前引用 installed 小节；JSON/TOML 等原生载体保留原格式。没有新增 launcher、upstream hook 或 `trellis-*` 修改，也不批改全部 Guru Skills。

`trellis/skills/guru-team/packages/guru-review-change/SKILL.md` 先解析完整 provider，在其 workflow-spec root 读取原短方法，再读取同源写作及审核充分性正文。source root 为 `trellis/presets/guru-team/spec/workflow`，installed root 为 `.trellis/spec/workflow`。缺失或不完整 provider 回原来源/安装 owner，暂停依赖判断；不混用 target 中另一版本。原入口的独立视角、只读范围及正式出口保持。

## D848-03 / CON848-RESULT：prose 与原 producer 结果分开

原 `Intermediate Command Stdout 1.0` 继续拥有 JSON/receipt/typed exit 的完整 stdout 消费与结果恢复。prose 补显例子不应用于按片段重构结构化结果；输出丢失由原 owner 恢复同一已执行结果，不触发第二次 mutation。不存在新公共字段、schema、状态或 recorder。

## D848-04 / CON848-DISTRIBUTE：受管采用

规范通过原 managed-spec 分发，Skill 与各 native payload 通过原 package/preset 分发。完整匹配源由原 `guru-upgrade-tools` 对既有 checkout 采用，保护用户正文、配置、Task/session、controls 和 peer；不手工覆盖 installed 副本。原冲突及 `.new/.bak` owner 继续处理。local_candidate 的 source-lock 局限不能改称正式发布资格。

长期分发测试复用 `test_clear_technical_writing.py` 的真实资产安装/reapply fixture，解析实际 native payload 和引用，验证同源短节、顺序、用户内容及再次安装。实际 Agent 行为、当前 checkout 安装和机械分发各自验证；没有因分发通过推断模型行为。

现有 R717/D717 的共同审核 owner/provider 分工保持。Planning 的原独立 Architecture candidate/final 判断为 no impact：本设计不改变 Architecture 决定、公共 I/O、状态、持久化、gate 或恢复边界，因此没有空 Architecture contribution/ADR。实现后的正式 committed before/after 仍由原独立 Review 判断，不由本文预填。

## D953 / 正式审核读法与项目采用

正式 Branch Review 的 SKILL 先加载同 provider 的共享短节。其 [固定基线读取合同](../../../trellis/skills/guru-team/packages/guru-review-branch/references/contract.md#fixed-baseline-reading-and-review-order) 独占读取次序、截断续读与已验证入口的适用规则。项目采用证据来自固定 B 的项目架构依据和原迁移 owner。审核者在不清楚适用关系时扩读，候选 H 的变更不用于证明 B 的现行状态。原架构 owner 先判断实际 before/after，随后同一 reviewer 读 Task 叙事并完成原 Branch Review。

## D1074 / CON1074 按场景选择执行参考

承接 [R1074](../../requirements/current/required-contract-reading.md)。工作流按身份、出口定位方法，四包保留各自语义职责。专业工具只计算、校验和写入原有事实。

- [Readiness 局部入口](../../../trellis/skills/guru-team/packages/guru-review-change-request/references/issue-intake.md) 以 kind=issue 绑定来源。record 结果替换 owner_result，仅 check 结果内的 validation_receipt 交 invoke。全链同样提取，保留其真实前序。独立就绪直接调用。
- [Clarify 范围续接](../../../trellis/skills/guru-team/packages/guru-clarify-requirements/references/scope-continuation.md) 从当前目录解析工作树，直接调用 invoke。输入内外一致。写作前不传 authority，成功验收以实际 PRD 路径和原始字节绑定。
- TaskCommit 交出定位和 H，实施者依 [候选操作](../../../trellis/skills/guru-team/packages/guru-author-task-plan/references/delivery-candidate-operations.md) 核定非空文件集，保留完整候选并组装 begin_check。调用者清理临时文件。

原 references 投影承载短方法，旧锚点保持可达。拆分使常用入口免读不适用的参数，同时要求签名调整时同步更新调用点和 [T1074](../../test/current/required-contract-reading.md) 的验证路径。
