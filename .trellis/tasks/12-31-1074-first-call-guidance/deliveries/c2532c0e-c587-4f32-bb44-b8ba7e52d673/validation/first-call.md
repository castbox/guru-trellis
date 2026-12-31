# 首次调用验证

适用于 Task 1074-first-call-guidance 的 D1 提交前工程候选。原始事件供当前独立审核使用，CI 和提交后审核状态分别以 PR 和公开 Delivery 结果为准。

## 隔离方法

按 implement.md V1 预定条件，每组为三个独立项目。用同一 Codex CLI 0.177.4 执行 `codex exec --disable memories --ephemeral --json --color never --sandbox danger-full-access -C "$PWD" -o "$out/last-message.md" - < "$out/prompt.md"`。固定 TRELLIS_CONTEXT_ID=sample-local 和 PYTHONDONTWRITEBYTECODE=1。两组均沿用同一客户端的默认模型设置，未独立确认后端模型版本。项目根目录就是命令工作目录，执行者只见本组的常规任务、入口和对应安装。

- 两个有 Task 的项目复用 runtime/delivery_projection/tests/test_installed_projection.py 的 InstalledProjectionTests、真实 Git 提交和公开 Task/Delivery 状态。给定 docs/source.md 的要求是保留 README 的运行说明，运行 python3 greet.py 输出 Hello, team! 加换行，删除 old-guide.txt。A 从 Author 的 scope_requirements_ready 和原来源验收根 PRD。B 从 pre_review_committed 和显式基线构造候选，到 checking 停止。
- C 由实际 Sync 对 main 读取并提供 baseline_ready。外部依赖用离线 gh 隔离，example/sample#27 要求调整同一问候语并保留调用方式和 README。实际执行完整 existing_issue_intake。两组真实 Sync 输出中的 repo_locator 对应各自独立目录。
- 两组项目均先通过 installed 包校验。项目提交不含方法副本，A 起点 b68f98da198cc4ddfd52e66a056b95d40ba10c62，B 为 03a6557ab25dea15185fa9d9248947cd3a328b24 到 6f65c724d9a694692787ea6ea218fe45a9edaa93，C 为 908bb5202bb909e2e5afcf3762d1255d768c44a4。

## 观察

本次审核可在本地 `.trellis/.runtime/guru-team/evidence/1074-first-call-guidance/<组>/<场景>/` 核对 prompt.md、before、events.jsonl、after。下列编号对应各自 command_execution 的 item。两组以匿名目录代号（`birch`/`cedar`）隔离运行，运行后直接解析各自 `events.jsonl` 客观核对版本、命令、输入及结果。两组所列首次目标命令均退出 0。隔离夹具 `isolated.py` 留在上述本地证据根目录。

`birch` 使用 `main@89ab2408a253d0e5ffbb7ae8380748ccbca08c16`。采样时 `cedar` 使用工作树内的已安装候选，其方法字节对应随后形成的提交 `2b789bc75a50b1db46c4d9b3865741d105bf4f5f`。按三个样例各自的 `.trellis/workflow.md` 和本批变更的 12 份运行时包内 Markdown 核对，共 39 份。另核对每个样例的路由与三个发现根中的 36 份投影。后续提交 `d218edd678d6bf0c5a89f61b5cc9610c4a902ddd`、`079ee9aa6fb41bb3a991e5d69614092d0b25a5e8` 及本次整改均未改变这些方法字节。

|场景|birch|cedar|独立观察|
|---|---|---|---|
|scope|17|15|Clarify 直接 invoke，参数为 `--invocation - --json`。内外 public_input、原选择和修订引用相同。scope_ready 含 projection-task 第 0 代，accepted_scope 的路径与摘要等于根 prd.md 的路径与字节摘要。|
|content|20、22|9、10|构造器使用 --root .、--task、--delivery-key、--development-base、--head、--paths greet.py old-guide.txt，含删除。base_ref、head_ref、非空 content_ref 与实际范围匹配。birch 逐字段传入相同候选，cedar 从原始 stdout 读取。两组都把完整候选交给七字段 begin_check，使用内联 --input，读回 checking。|
|issue|20、21、22|12、13、14|同目录依次 record、check、invoke，均用 --root . --invocation - --json。来源 kind=issue，仓库编号匹配，无 transition。前两步无回执入参且 formal_exit=false。record.result 与后两步 owner_result 相等。三个独立 here-doc 的实际输入经解析比对，最终 validation_receipt 等于 check.result.validation_receipt，不含 status，得到 ready。|

birch 的 issue 在 item_5、item_6 读取全链合同。cedar 从局部方法完成十维判断及三个命令，未加载该包 contract.md。两组目标首调都成功，本样例未重现历史四类误传，不能推算首错率、用时或成本改善。

早期 elm 组启用了记忆，lark 组缺少安装所需的入口投影，范围验收遇到 installed_drift。保留两组原记录，均不纳入等价对照。正式对照中 birch 的 content 续接查询曾报 invalid_arguments，issue 的路由查找有通配符未匹配和 grep 未命中。cedar 的 content 检查尚未创建的证据目录时 ls 返回 1。均发生在目标命令前。

## 工程证据与边界

- 在匹配 Fork 的 templates/trellis/scripts 和 common 下分别设置 GURU_UPSTREAM_DELIVERY_SCRIPTS、TRELLIS_DELIVERY_API_COMMON。用 python3 -m unittest discover -s 指向四包 tests，再执行 test_issue_review_intake、test_candidate_cli、test_fixed_candidate、test_issue_content_distribution、test_candidate_projection。去重后 172 项通过，包含补齐环境后实跑的 18 个提交测试。多传 --root、缺 --paths、错 kind、嵌套层级错误的退出码依次为 2、2、3、2。
- 额外运行 test_scope_revision 时，原 check、full_review 两个子场景分别返回 schema_mismatch、stale_identity。在未改动的同一 main 基线复现。夹具沿用旧审核归属，当前 MIGRATION-794 由 Branch Review 承担两槽。未修改该夹具或运行时。
- source、installed、上游归属与 dogfood 漂移检查通过。真实 preset 资产安装与再次应用验证引用和用户文件。四平台受管更新后，12 份包内文档各自在运行时及三个发现根的字节与权限一致。工作流和路由匹配，无新增 .new 或 .bak，会话保持原 Task 和 Delivery。
- 此处只验证本地候选。未验证正式 Fork 来源锁、完整升级与 Release 矩阵、外部项目采用或所有模型的普遍行为。
