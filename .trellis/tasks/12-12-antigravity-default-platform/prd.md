# 将 Antigravity 加入默认狗粮、安装和升级

## 1. 来源与术语

| 来源 | 角色 | 用途 |
| --- | --- | --- |
| 当前 Codex 会话的 Antigravity 安装与升级请求 | 要求 | 定义本仓狗粮和业务仓行为 |
| [评估 Antigravity 支持方式](codex://threads/01a2651e-3238-7c11-9c73-a09e4a7d0705) | 历史证据 | 确认桌面会话解析和分两次交付的边界 |
| [Trellis #70](https://github.com/castbox/Trellis/pull/70) | 上游实现 | 提供 Antigravity 会话解析器和回归测试 |

狗粮指 Guru Trellis 在本仓使用同一套安装产物。平台投影包含 Trellis 原生文件以及 Guru 管理的 Skills 和收尾入口。

## 2. 背景与问题

当前平台目录描述符已经支持 Antigravity。默认选择仍是 Claude、Codex、Cursor。普通 Trellis 工具升级只刷新已由 Trellis 纳管的平台，已有业务仓缺少 Antigravity 时不会补齐原生文件。

## 3. 目标与非目标

让 Guru Trellis 本仓和默认安装的业务仓获得可使用的 Antigravity 投影。正常升级应添加缺少的投影，并更新已有投影。业务仓历史 Task 的迁移范围和现有收尾规则仍由各自的 owner 决定。本 Task 验证桌面续接的交付依赖和安装产物，完整发布与归档演练由后续实际收尾样本验证。

## 4. 真实调用方、场景与流程

| 场景 | 调用方与前置条件 | 动作和可观察结果 |
| --- | --- | --- |
| S1 | Guru Trellis 维护者使用目标源码和匹配的 Trellis 构建 | 安装本仓平台投影。原生和 Guru 入口均可读，漂移检查通过 |
| S2 | 使用默认选择的新业务仓 | 执行文档中的初始化及 preset 安装。四个平台出现在对应的安装清单和受管目录中 |
| S3 | 使用原维护入口升级的已有业务仓 | 补齐默认包含的 Antigravity 或刷新已有投影。原选择、用户内容和 Task/session 状态得到保留 |

## 5. 行为要求

- R1（S1、S2）默认集合包含 Antigravity、Claude、Codex 和 Cursor。业务仓的显式新装选择继续使用指定的平台集合。
- R2（S1、S2、S3）固定已合并且通过 CI 的 Trellis 来源。安装与升级分别检查 Trellis 原生文件和 Guru 投影。
- R3（S3）升级目标默认加入 Antigravity，并保留已配置的平台。已有 Antigravity 进入原维护的刷新流程。普通内容冲突由原安装 owner 审核和处理。
- R4（S3）保持 Task 和 session 的现有语义。重复升级能读回同一平台集合和状态。

## 6. 约束与依赖

Trellis #70 在合并提交 `1e00dcff` 提供会话解析能力。原生文件的安装和模板哈希由 Trellis 管理。Guru preset 管理自身受管投影。升级行为由原 Markdown Skill 定义。

## 7. 可观察验收与验证方式

- AC1（R1、R2）从匹配来源在本仓生成原生工作流及 Guru 收尾入口。验证 canonical、安装副本、权限和 sidecar。
- AC2（R1、R2）在一个干净业务样本走默认新装路径，检查两层投影和平台清单。检查显式平台选择可用。
- AC3（R2、R3、R4）从已安装旧集合的业务样本走升级路径。对比升级前后的平台、用户内容和 Task/session。再用已安装 Antigravity 的状态验证刷新和重复应用。

## 8. 实际未决项

需求层没有待确认事项。原维护 owner 与源版本之间的平台补装顺序和失败后的继续动作由 Delivery 方案确定。
