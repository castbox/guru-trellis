# 父仓 Git 内容设计

Identity：RDT-DES-PARENT-GIT-CONTENT；aliases：parent Git、gitlink、submodule。Owner：RDT。Status：current。适用来源与晋升：RDT-REQ-PARENT-GIT-CONTENT；Architecture guru-trellis-architecture及parent-git-content领域/ADR；原Check对291ae210完整候选返回candidate_checked后，原RDT owner在本Delivery final_integration整合并回读。

D739-01（R739-01）：共享runtime.parent_git读取父index/head entries及父状态投影。worktree忽略child，cached父差异仍保留；stage0 mode/OID/absence与普通worktree bytes分开。shared reviewed_content和Check按父原子entry捕获。删除取父absence，即使child目录仍在；replacement按父新类型。committed-tree算法保持。局部算法及payload归canonical runtime和preset spec/workflow/data-contracts.md单写。

D739-02（R739-01/03）：原TaskCommit snapshot以index_blob/mode表示父gitlink，isolated index写被审OID或删除条目；普通文件保持原staging/hook/exact-tree事务。private delivery-3.0替代旧child字段；旧未执行候选不进入新执行，已有receipt先核原commit恢复。公共Delivery authority仍归上游API，Guru不能排除路径或伪造身份绕过公共内容校验。17015调查的regular-only限制在上游#62/PR63的3c37c75897f530c3ae8c5c4d85f6c1f3455b2e5f中解除；匹配工具通过原upgrade-tools采用，API签名与普通文件摘要不变，gitlink摘要采用[path,57344,OID]。

D739-03（R739-02/03）：Check验证真实public Task/Delivery/Planning后精确识别当前task.json，Reconcile同边界保留bytes/index并独占exact tree/parents/message提交。Review/Reconcile及真实快照consumer复用父事实，保留ordinary unstaged/unmerged/stale。canonical合同与受管投影沿原upgrade-tools更新，不热改业务或生成脚本。

当前定义不表示所有上游调用者已具备gitlink能力。父/child边界及权衡由Architecture原单元拥有；本单元消费而不复制其算法。要求：../../requirements/current/parent-git-content.md；测试：../../test/current/parent-git-content.md。

## 已跟踪文件的本地保留

D765-1：parent_git.preserved_worktree_paths 读取项目策略。TaskCommit 在 prepare 和执行校验中检查 exact_stage_paths，包括改名源，沿用隔离索引。Review 与重入不缩小历史范围或候选验证。AI 对照提交、索引和工作树的版本、sha256 及来源，区分本机投影与依赖变更。

D765-2：按各自原始状态检查索引列和精确路径。Sync 在目标工作树保持 clean 三个字段同义。Reconcile 在 stash 前拒绝已暂存保留差异及混合状态。仅有保留差异时直接合并。两者在写入前检查实际覆盖，含本地删除。resolved 入口保持树、父序及当前任务元数据校验，用户改动不得混入合并树。

D765-3：原树新引用保持完整快照。已有目标在准备、执行和恢复时沿用同一目标准入条件。WorktreeFacts.clean 和父仓状态保持原始语义，清理不消费例外。

来源为 #765。R765、D765、T765 按同尾号关联，架构边界见 guru-parent-git-content。提案见 docs/requirements-design-test-contributions/765-preserved-paths。
