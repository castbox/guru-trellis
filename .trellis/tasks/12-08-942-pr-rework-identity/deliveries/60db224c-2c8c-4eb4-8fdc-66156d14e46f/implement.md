# D1：实施与验证计划

## 1. 输入与引用

读取整体 prd.md、本批 prd.md 与 design.md 全文；规范性来源的唯一处置见 design第3节。当前候选已通过独立 candidate_assessment，仍需 final_plan/Approval/Activation 后才实施。

Publish contract 的 Shared Open PR recovery、Early Draft revision 与 completed transaction retirement 定义原关系和恢复。Test And Validation Value 定义组件证据边界。开发 B 固定400d3d00，目标 main，不因远端更新替换。

## 2. 有依赖顺序的步骤与文件责任

I1：原 Author 完成规划，独立 Architecture final_plan，原 Approval、展示与 Activation。实际 public Planning accepted 后进入实现。

I2：实现 owner 在 canonical Publish runtime/remote_recovery.py 提取必要的既有PR身份解析，修改 draft.py 与 owner.py 的原关系消费，检查 current.py 的准备/执行和后继事务；不新增公开输入或映射状态。首个里程碑先跑 design V1 最小不同分支路径，确保真实远端ref与原PR贯通。

I3：完成 V2/V3 及必要小修；SKILL/contract/示例说明先Shared recovery建立关系、返工同PR、再新gate发布。原 tools owner同步本checkout受管投影；保护主checkout和其他Task。

I4：原 RDT owner整合本项必要当前定义和验证结果；Architecture无影响则不造贡献。工程自检完成后原TaskCommit精确本地提交，构造固定B..H candidate/begin_check，由独立reviewer完成Architecture before/after及一次完整Review。真实finding回原writer修复/后继提交，不在冻结候选上边审边写。

## 3. 验证入口、输入与预期观察

V1：managed resolver运行 Publication tests/test_current_entry.py 与 test_remote_recovery.py 的新增不同分支往返；首选原Dispatcher run_profile。端口替身仅隔离GitHub写入；公共Task/Delivery、Planning/gates、事务和PR选择逻辑真实。预期同Task/key/PR、本地绑定保持、远端实际head ref、合法gate失效与新审核。

V2：同package现有同分支、Draft丢响应恢复及新候选/关系变化定向案例；保持原migration/legacy恢复边界。预期具体诊断、不误建PR、不用旧gate发布。

V3：设置 TRELLIS_DELIVERY_API_COMMON=$PWD/.trellis/scripts/common，使用 .trellis/guru-team/runtime/resolve-python.sh 运行 unittest discover -s trellis/skills/guru-team/packages/guru-publish-task-delivery/tests；按实际环境修正缺依赖，不能把skip作为验收。原tools更新后source/installed package、dogfood drift、sidecar/mode；内存Python syntax、Task validate、git diff --check。采用同候选且输入仍适用的已执行事实。

## 4. 停止条件与适用回退点

真实source/owner/公共模型缺口回原职责，仅阻塞对应项；普通实现/测试失败在本范围修复。设施重复失败改能区分原因的验证入口，不伪造通过。保持原事务恢复，不手改状态或删除checkpoint。未执行任何真实远端发布，没有数据库/部署回滚；本地修复保留并行改动。

## 5. Delivery Policy（唯一）

full：本D1覆盖整体R1—R5/AC1—AC3，无后继实现切片。完成要求为完整不同分支同PR连续路径、同分支/恢复/诊断、合同投影以及必要独立复审和精确本地提交。工程和知识整合不表示独立通过；本地提交不表示远端交付，Task终态沿原流程权限，不造已合并事实。

## 6. Docs SSOT Plan（唯一）

strategy=delta_first。原RDT writer guru-maintain-requirements-design-test-ssot 在 task-owned docs/requirements-design-test-contributions/942-pr-rework-identity 准备必要完整拟写和追踪；实际共享落点为 docs/requirements/current/task-delivery-lifecycle.md、docs/design/current/task-delivery-lifecycle.md、docs/test/current/task-delivery-lifecycle.md 的942独立条款及必要原关系修正，避免复制whole lifecycle。直接consumer为后续Publication使用与同机制维护/审核。提交前final_integration重读实际目标并整合/readback；提交后独立Review审真实after。Architecture按原no-impact路线不造贡献/ADR。公开精确合同仍由Publish package拥有，README/平台只定位不复制内部步骤。
