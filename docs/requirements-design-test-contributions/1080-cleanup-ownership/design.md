# 资源交接

RDT-DES-COMPLETION 的 Finish 末尾加入 D454-D436-03 的推送责任，Cleanup 首段改为 D454-D436-04 的占用和删除条件。保留原 Reactivate 定义。

D454-D436-03 由 Publication 在推送收敛时登记 origin 远端责任，Ready 恢复只在远端仍等于审核提交时补齐。核实本地 Task、未封存账本、当前绑定修订和分支名。重准备保留最初远端快照，首次不存在且非共享恢复才记为 `guru_owned`。Finish 在记账推送收敛后、查 PR 前登记。无记录而推送前已有分支时，包括中断重试，记为 `caller_owned`。已有 `current_delivery` 只前推 `expected_cleanup_head`。重绑退休旧记录，封存重入不改责任。

D454-D436-04 由 Cleanup 独占删除。normal 核对当前 ResourceSealRef、common-dir 账本、精确路径与引用、未提交内容、可达性及使用者。只处理 cleanup_pending/retired_cleanup 的 Guru 资源，按封存 HEAD 对远端做条件删除。保留调用方、归属未知和其他 Task 的资源。若执行检出在删除集合内，须先切到保留检出。无保留检出时停止并交人工处理。machine_handoff 与显式选择各自核验输入，不能互用回执。失败保留 Completion、Closure 和 Finish。

`select_explicit_cleanup_targets` 独立确认实际候选与实时 HEAD。有账本只接受 `caller_owned` 且 `retained/manual_only` 的对应项，退役锚点取该项预期 HEAD 或封存 HEAD。无账本用已核实终态的 `finish_head`。整批与逐项检查保留当前账本和绑定拦截。按提交批读 task.json，无异单直接结束历史检查。有异单时，从同代归档或任务记录定位基线，排除目标分支，要求候选首亲包含锚点。

依次检查终态目标提交、远端跟踪分支、本地基线。取首亲链不含锚点的首个目标，与锚点首亲链求首个交点作为分叉。无独立目标时，从含本代记录的锚点回溯至首个不含该记录的祖先。第二父在基线首亲链上时，用该双亲合并切分历史。前段止于第一父，后段自合并起算。本分支自有区间不得改动异单目录，即使事后还原也须拦截。逐次合并与基线第二父、末端与最后同步点或分叉处的异单子树 OID 须一致。末态相同不能排除曾经使用，因此按区间查历史。按候选 HEAD、锚点和 ref 复用判断，避免逐目录查询。真实占用或继承无法证明时返回 resource_in_current_use，保留原漂移与不可读错误边界。
