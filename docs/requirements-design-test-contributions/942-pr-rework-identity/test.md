# #942 测试拟写与工程观察

状态：integrated_pending_review。下节已整合至 `docs/test/current/task-delivery-lifecycle.md`，链接按最终 current 位置解析。前驱为 Git `400d3d00fe147195aa8b83a798046000d66bf07e` 的同名完整单元。

## T942：同 PR 连续路径与诊断

| 场景 → 要求/设计 | 正常输入与入口 | 必须观察及边界 |
| --- | --- | --- |
| T942-01 → R942-01..03、D942-01..03 | 真实公共 Task/Delivery store，经 Shared Ready recovery 建立原 PR 关系；独立 clone 本地 `replacement/local`、原 PR head `feat/flow`；公开返工，再修订并经新 gate 后公开发布 | 同 PR Ready→Draft→修订后 Ready，同 Task/key/本地绑定；push 使用实际远端 ref，无第二 PR。旧 check/full_review/readiness 清除，新候选不用旧 pass。GitHub 端口替身只证明组件链。 |
| T942-02 → R942-02、D942-02 | 同分支原输入；不同分支 Draft 已成功但响应丢失，由原 same-plan resume 续接 | 原成功域保持；同 PR 读回、补原公共 rework，零重复 Draft/PR create；完成事务核验退役后可准备后继。 |
| T942-03 → R942-04、D942-01..03 | 实现内容真实前进、目标不符、公开事实与原事务 PR 身份不一致；另以仅 workflow metadata 的后继作合法对照 | 具体候选/关系诊断，依赖动作前停止，不误用其他 PR 或旧 gate；metadata 对照只在内容比较相同且身份仍有效时保候选。 |
| T942-04 → R942-01..04、D942-01..03 | 受影响 package、公开示例/合同、matching tools 更新及 installed/reapply/drift、sidecar/mode | 原公开输入/出口和 owner 保持，canonical/受管投影一致。source、组件、安装和真实外部效果分开，不扩完整多平台 Release 矩阵。 |

实际工程结果及首次失败由 [#942 验证记录](../../requirements-design-test-contributions/942-pr-rework-identity/test.md#工程观察截止) 定位。本单元定义预期，不以拟写或知识整合替代 committed independent Review。

## 工程观察截止

修复前，原生产 `draft.plan` 在本地 `feat/flow`、PR `published/flow` 同 HEAD 的正常状态返回 `pr_identity_stale`；此观察由本项实施 owner 提供，尚未作为当前通过。

本候选 V1：实施 owner 报告通过 managed resolver、`TRELLIS_DELIVERY_API_COMMON=$PWD/.trellis/scripts/common` 单项运行 `test_shared_pr_return_to_draft_and_successor_publish_keep_remote_ref`，1 test，24.633s。原 RDT owner 已核该真实测试正文和 `runtime/draft.py`、`owner.py`、`remote_recovery.py` 实际差额，未重跑此项。

该测试通过公开 `run_profile`，在独立 clone 的 `replacement/local` 本地分支承接原 `feat/flow` PR。Shared Ready recovery 后，Draft 成功丢响应；same-plan resume 两次返回同结果，原 gate 清除，旧 preparation 返回 `review_stale`。随后修改 `app.txt`、提交并建立测试边界内的新 gate，经原 preparation/execution 回到同 PR Ready。断言使用实际远端 push ref、本地绑定保持，create 与 draft 各一次。这证明公共 store/事务与 Publication 组件链；fixture 建立的新 gate 不代表本 Task 已独立通过。

实施 owner 提供完整 Publish suite 的实际终态：66 tests，340.932s，OK，无 skip。执行命令为：

```sh
TRELLIS_DELIVERY_API_COMMON="$PWD/.trellis/scripts/common" \
  .trellis/guru-team/runtime/resolve-python.sh "$PWD" "$PWD/.trellis/guru-team/runtime" \
  -m unittest discover -s trellis/skills/guru-team/packages/guru-publish-task-delivery/tests
```

采用该同候选结果，未重复运行。package 范围覆盖不同分支连续路径、同分支、响应丢失、候选变化/错误目标、共享恢复、事务 migration 与公共错误。原 RDT owner 已检查相关实际差额和新测试，当前实现未再变化。内存 syntax 412 文件、Task validate、diff check 通过；上下文注入长度及代码引用 warnings 保留，不作为正文读取或通过的替代。

安装 owner 的正式结果为 `tools_upgraded`，installed_version `0.7.0-guru.13`，recovery_ref `119fe58e-e44a-494a-845b-89a92eae0f88`，同操作 recovery 返回同结果。其目标 managed resolver、installed runtime、native get_context continuation 和 dogfood drift 通过；六个受影响 package 文件字节/mode 一致，冲突与 sidecar 为零。结果保留 `unverified: [formal_fork_source_lock]`：本次为 `local_candidate` 定向采用，不证明正式 `source_locked` 或完整 Release 矩阵。

原 RDT owner 已将本项三层定义实际写入当前生命周期单元并读回，状态为 `integrated_pending_review`。本事实只说明文档整合完成；尚待 TaskCommit 和固定 committed before/after 的独立 Review。未执行真实 GitHub 发布或业务现场恢复，端口替身结果不证明这些外部效果。
