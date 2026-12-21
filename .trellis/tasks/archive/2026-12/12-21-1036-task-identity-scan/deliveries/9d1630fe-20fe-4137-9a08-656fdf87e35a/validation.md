# D1 创建预检验证

## AC1 身份与异常

在 macOS、受管 CPython 3.14.11、Fork 313ff7a0f3a3f900d30e417d13d6675225c72c14 的脚本上，用 unittest discover 运行 trellis/skills/guru-team 下两组测试。

- runtime/task_lifecycle/tests 共 180 项分批通过。首轮 175 项成功，缺少维护包描述导致 4 项跳过，缺 pytest 导致 1 项出错。补入同一 Fork 的 CLI/Core 描述和临时 pytest 9.2.0 后，分别重跑这 4 项与 1 项均成功。含原对象读取合同及 8 个新增真实 Git 用例，覆盖共享树、detached、本地改动、忽略记录、精确位置、链接和坏记录。
- packages/guru-create-task/tests 通过 30/33。初次夹具未提供子进程保留的脚本路径和同层 .version。改用 GURU_UPSTREAM_DELIVERY_SCRIPTS 指向锁定 Fork 的模板脚本副本，在其父目录放置该 CLI 版本后，test_contract 全部 26 项、test_fixed_base 4 项通过。
- 剩下的 test_delivery_chain 两项和 test_fixed_base 中 test_full_read_intake_creation_with_old_dirty_primary_and_lost_output 均在调用已退役的 wording() 时发生 AttributeError。固定基线单跑这三项也在相同位置报错。前两项已完成创建并进入规划，后一项未到创建。未改旧夹具，不能据此声称三条完整流程通过。

## AC2 同一合成仓前后对照

固定基线 e3ac7f463119518e52f45ed8015347420b5b035a。每组建立独立的真实 Git 仓，前后复用原仓。在 .trellis/tasks/archive/2026-10 下用 CompositionTests.task_metadata 生成 300 个不同 ID 的归档，第二次提交只改最后一项的标题。用 git commit-tree 交替从两棵树创建不同提交，用本地和远程跟踪引用指向这些提交。除主工作树外均为干净的 detached HEAD，指向第二次提交。

复用 CompositionTests.creation 和 acquisition，以空闲 new-task 调用 prepare_creation_inputs，检查返回的任务 ID。每组用 perf_counter 连续计时三次，另用 cProfile 独立观察一次。表中为秒数中位数，读取指 GitObjectBatch.read_bytes 次数，解析为函数内所有 json.loads 调用（含输入合同）。

|引用|工作树|基线秒|候选秒|对象读取（前→后）|JSON 解析（前→后）|
|---:|---:|---:|---:|---:|---:|
|12|2|0.4526|0.3810|3600 → 301|4201 → 302|
|96|2|1.6061|0.5218|28800 → 301|29401 → 302|
|96|12|2.1025|0.9984|28800 → 301|32401 → 302|
|384|12|12.1678|1.2239|115200 → 301|118801 → 302|

基线按引用分别展开 12、96、96、384 次，候选各展开 2 次。基线逐工作树读取 600 或 3600 份磁盘元数据，候选在这四组均未调用磁盘元数据读取函数。早期候选前三组为 0.4572、0.5096、1.3759 秒，补齐特殊布局与编码处理后复测得到表中结果。机器负载与文件系统缓存会影响计时。工作区差异检查仍需逐工作树执行，脏工作树仍读盘。未测现场仓库、上游写入或端到端耗时。

## AC3 受管副本

通过 guru-upgrade-tools 的 local_candidate 同步 0.7.0-guru.16，工作流、任务、计划、AGENTS.md 和两份配置保持原字节。源包和安装包检查均通过（41 个活动包），三个运行文件与源逐字节一致。目标 get_context.py 正确解析当前任务和 D1。check-dogfood-overlay-drift.sh 通过，覆盖 Antigravity、Claude、Codex、Cursor 投影和受管规范，无 .new/.bak。公共接口、Schema、上游脚本无改动，git diff --check 通过。未验证 formal_fork_source_lock、全平台安装升级矩阵、正式发布和业务采用。

## 修订后复测

上表候选为首个提交。修订后仅共享完全由树确定的结论，保留同树不同检出的磁盘差异。成功的 Git 性能跟踪输出不再触发错误，空元数据目录也按磁盘规则处理。

- AC1 新增稀疏检出后检查完整检出、Git 性能跟踪、空 task.json 目录、detached 月份归档冲突、目标元数据链接、UTF-16 检出转换六项。用同一受管环境和上述补齐的依赖整组运行，生命周期 186/186，创建包 30/33，余三项仍为相同的基线错误。
- AC2 复用原四个仓和计时方式，按表中顺序中位数为 0.4730、0.4101、1.1062、1.4265 秒。每组展开 2 次，读取 301 个对象，JSON 解析 302 次，无逐任务磁盘读取。最小组耗时略增，384 个引用、12 个工作树一组约为基线的 12%。结果仅代表合成样本。
- AC3 再次通过同一受管入口同步，源包、安装包、三份运行文件比对、原生任务上下文、四平台漂移和 git diff --check 均通过，未留 .new 或 .bak。验证边界不变。
