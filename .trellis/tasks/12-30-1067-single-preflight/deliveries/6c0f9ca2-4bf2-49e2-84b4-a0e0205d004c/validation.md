# D1 工程验证

## AC02 同条件测量

macOS，CPython 3.14.11，Git 2.54.0。各次初始均为 350 个干净工作树、1250 个本地和 1250 个远程跟踪引用，共享 500 条任务记录，任务树均为 `9af2c55ae0c3a6889e86dccea5800eb55b3d3035`。正式 dispatcher 新建第 351 棵树，检查 created、任务 ID 与 PRD。计时含启动、校验与观测，不含数据准备、shell 启动或清理。

|阶段|基线秒 / Git 进程|候选秒 / Git 进程|共享历史对象解析次数（前 → 后）|
|---|---:|---:|---:|
|预检|35.668 / 1061|9.578 / 16|500 → 500|
|获取至回调入口|10.063 / 710|10.502 / 710|0 → 0|
|写入与控制态|41.587 / 1421|0.309 / 11|500 → 0|
|收尾与会话|5.936 / 361|5.330 / 361|0 → 0|
|合计|93.255 / 3553|25.719 / 1098|1000 → 500|

写入子进程由 1 降为 0。写入阶段未见 for-each-ref、ls-tree、status 或 ls-files。预检比 10 秒目标短 0.422 秒。首轮候选预检 9.325 秒、总计 24.615 秒，表中为调整错误定位后的复测，期间另有本地工具同步。单次耗时不构成 CI 门槛或生产保证。

工作树实时 JSON 解析与历史对象分开计数。基线预检、写入、收尾分别为 0、500、1000 次，候选分别为 175000、1000、1000 次。上游逐树读取当前记录，另有 Guru 路径类型检查。写入只核目标的 500 条记录和控制态所需的本地记录。获取及绑定仍有逐树 Git 开销。

在本仓根目录设置 FORK 为已有 castbox/Trellis 克隆，使用本批同一脚本复现。每次使用新的输出目录。

```bash
set -e
work=$(mktemp -d)
mkdir "$work/base" "$work/old" "$work/new"
git archive 0539aa043d7f6f4750edbd6bc9da87f1f5082549 trellis/skills/guru-team | tar -xf - -C "$work/base"
git -C "$FORK" archive 5bac960a719cb1fbe2c3087ca55b7ffc41d45f35 | tar -xf - -C "$work/old"
git -C "$FORK" archive 93f0a8492147d572af65e51057be86bf29e51426 | tar -xf - -C "$work/new"
run_creation_sample() {
  .trellis/guru-team/runtime/resolve-python.sh . .trellis/guru-team/runtime \
    trellis/skills/guru-team/runtime/task_lifecycle/tests/benchmarks/benchmark_creation.py \
    --source "$1" --fork "$2" --output "$3"
}
run_creation_sample "$work/base" "$work/old" "$work/before"
run_creation_sample . "$work/new" "$work/after"
```

每组输出 summary.json、Git Trace2、观测器及命令输入输出。保留所需结果后可删除本次 work 目录。原始本机记录在 .trellis/.runtime/guru-team/evidence/1067-single-preflight/ 的 before、after 和 final-sample。

## AC01 与 AC03

- 受管 unittest discover 最终通过创建 43 项、生命周期 196 项，另验安装投影 1 项。创建使用 TRELLIS_FIXED_FORK_SOURCE 指向上面 new 源码。生命周期使用同提交的 GURU_UPSTREAM_DELIVERY_SCRIPTS、构建的 CLI/Core 候选 TRELLIS_MAINTENANCE_CANDIDATE 和独立 pytest 9.2.0。初次缺少 pytest 与维护候选，补齐后重测。上游自用 .version 仍为 0.6.14，安装测试改用匹配模板及 CLI 元数据。修正两处退役 wording 测试调用。
- 正式创建和恢复验证一次全量查重、计划后新增占用、工作树与历史首错、未解决资源和缺接口。跨日、部分写入及资源写失败后检查任务、绑定、资源、Git 引用、工作树与标记。会话写入失败后同结果恢复。
- 受管本地候选同步，源码及安装各 41 包。共享、Claude、Cursor 投影对应四个选定平台。官方投影 205 文件及 9 项测试通过，漂移与上游归属检查通过，无 sidecar。414 个 Guru Python 文件内存编译通过。任务上下文两份各 9 条有效，质量规范超出注入长度，按引用分节读取。
- 上游精确锁和 CI 通过官方投影校验。local_candidate 不证明正式 source_locked 安装。未执行多平台发布矩阵、业务仓升级或发布。PR CI 以远端结果为准。

## 首错定位修订后复测

两个入口组合用例先复现路径错误。修订后计划和创建均优先报告 Git 登记顺序中的主树，且同树内较早的 ID 占用先于后续未完成编辑。计划另验未解决资源占用。Fork 拒绝后才按原顺序定位，成功创建仍只做一次完整查重。

创建测试使用上游自用目录时安装被 0.6.14 标记阻塞。取消 GURU_UPSTREAM_DELIVERY_SCRIPTS，按 V2 使用 TRELLIS_FIXED_FORK_SOURCE 指向匹配模板后 45 项通过。生命周期 196 项通过。受管同步后再次核对源码包、安装包、平台漂移和当前会话。

同一任务树和工具版本复测，按预检、获取、写入、收尾顺序列出秒数。工具准备并行时为 11.746、11.440、0.368、5.309，总计 28.863，预检超目标 1.746 秒。独立运行时为 9.497、9.936、0.299、4.948，总计 24.681，预检比目标短 0.503 秒。两次 Git 进程、历史对象和实时解析次数均与上表候选一致，写入子进程为零。原始结果分别见同一证据目录的 fix-sample 和 solo。单次达标不保证所有负载都达标。

## 历史分支首错修订

同一未检出分支中，前一条任务占用 ID，后一条占用目标路径。先观察到计划报告后一条，修订后正式计划与创建均报告前一条。仅在原生历史目标拒绝后按该分支中目标之前的记录补定位。成功路径未变，沿用上节两次性能观察。按 V2 复测创建 46 项、生命周期 196 项通过，原始结果见 creation-history.txt 和 runtime-history.txt。

历史目标仅有 prd.md 时也以该目录在 Git 树中的顺序为界。修订前先复现目录掩盖更早 ID，修订后计划与创建均在单独占位时定位目录，在已有更早 ID 时定位其 task.json。正式创建套件 47 项、生命周期 196 项通过，见 creation-directory.txt 和 runtime-directory.txt。此次只调整同一拒绝分支，成功路径性能证据仍适用。
