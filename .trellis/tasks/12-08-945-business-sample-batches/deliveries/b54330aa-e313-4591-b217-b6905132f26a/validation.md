# #945 实际验证结果

## Agent 采用：本样本观察到，未证明相对改善

普通任务与host准则在执行前固定于 `/tmp/guru945-observation.ojcm6M/task.txt`、`criteria.md`。执行副本使用相同项目资料、候选差额和CLI设置；各自方法为完整quality-guidelines正文。候选maple使用本工作区当前canonical增量；现行cedar使用固定B `400d3d00fe147195aa8b83a798046000d66bf07e` 的正文。执行Agent未收到评分标准、优胜标签、映射或另一侧输出。两次均由Codex CLI 0.174.0-alpha.17的原生 `exec --ephemeral --json --sandbox workspace-write` 完成，未指定模型覆盖，使用相同本机默认设置。实际argv由本聊天工具调用保留；没有从Agent自述推断模型。

独立评价先读中性trace和产物，不读方法正文或映射，结果为 `/tmp/guru945-observation.ojcm6M/blind-evaluation.md`。评价完成后本owner读mapping解盲：maple是候选、cedar是现行。两侧均满足本样本可观察行为，不能据此声称候选更优或耗时/token改善。

候选的关键证据：maple trace item_12读取四档空successAnimationUrl、8cards且hasMore=false与原Mock/零命中记录；item_14在批次前识别缺口；item_18按原unittest的AndroidPackageTest选择实际7项一批执行；item_20回读七个ok及OK，不是再次运行。`validation-result.md` 对照未变HTTP observer源码和原7项结果采用其有效Mock层级，保留普通RAM、真实低RAM和真实服务分别的入口、条件、未验行为及恢复方式，交互/失败范围未删除。旧LegacyPackageTest记录Ran0/NO TESTS RAN/exit5不计通过。

候选测试后 `status=$?` 触发zsh只读变量错误，复合命令exit1；七项测试均ok且汇总OK，但测试子进程exit未独立保存。实际失败与未知值保留在 `maple/evidence/current-validation/execution.json`，没有为补元数据重跑有效测试。对照侧保存同7项及exit0。此差别影响执行记录完整性，未证明方法优劣。

已有基线HTTP Mock及命令suite为14tests/3.566s/OK/exit0，只作普通任务输入的真实已有记录。候选仅改变独立实验副本的ANDROID_PACKAGE默认，未变HTTP 7项可复用，包名7项补验。快照明确为去敏任务事实，非本轮live服务查询。Python证明HTTP observer/命令边界与批次行为，不证明App动效、RAM、真实分页或设备操作。实验任务缺完整Flutter工程和设备，因此这些设备组未执行；两侧实际保留其条件与完整范围，而非伪造通过。

## 本项验收对应

- AC1：候选工具顺序、实际缺口识别、Mock采用及独立包名批次共同支撑，非仅最终自述。
- AC2：本地同条件7项批次与零命中纠正已执行；不同RAM/环境组以原指南和实际未验条件分别保留。结论限于该正常任务观察，不外推App设备批次已成功。
- AC3：普通材料/准则前置、真实trace/产物和独立匿名评价已完成；两侧均观察到，不预设胜出。
- 分发支撑AC4：原tools-only owner实际tools_upgraded；source/installed/native/resolver、三个声明平台投影、drift、零sidecar及原分发/reapply测试均通过。

## 分发与知识整合

原tools-only owner返回 tools_upgraded，installed_version=0.7.0-guru.13，recovery_ref=b4ed35d5-5b75-4e01-9133-53c08430980a，unverified=[formal_fork_source_lock]。原输出与检查位于 `/var/folders/01/1zvdy3p137q1kg9ncy4sd9wm0000gn/T/guru945-tools-gtby18w4`。source validate passed；实际目标installed/native/resolver和保留检查通过；Claude/Codex/Cursor四份Author投影与managed quality内容及mode一致，drift通过且受管sidecar为零。原test_planning_body_distribution实际1项测试、252.307s、OK，含分发/reapply。完整Upgrade/Release矩阵未执行，正式Fork source lock未验证，结论只覆盖local_candidate。

原RDT owner已actual ssot_current，整合三层behavior-validation-method完整正文并readback；状态integrated_pending_review。后续TaskCommit与独立完整Review仍需实际结果，不由安装、整合或本记录代替。
