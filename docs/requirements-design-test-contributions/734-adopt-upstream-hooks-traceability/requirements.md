# #734 上游 Hook 能力采纳与收敛追溯需求增量

适用起点：`origin/main@fe7abe5087ae30fde04fdcef4ecfb0b58ed44f1e`。
来源：[Issue #734](https://github.com/castbox/guru-trellis/issues/734)、分拆已交付子项（`#778`、`#779`、`#975`、`#976`、`castbox/Trellis#75` PR `#77`）、已按 `NOT_PLANNED` 关闭的 `castbox/Trellis#76`、Task 根 PRD（`734-adopt-upstream-hooks-traceability`）与 D1 规划（`98c5150f-00d1-45f3-87f5-74ca11a0c229`）。

本提案在 `docs/requirements/current/native-compatibility.md` 中追加 `#734` 上游来源采纳与收敛追溯条款，接续 `#630`、`#687`、`#752` 的当前来源采用关系，不改写既有历史条款与历史观察。

| Identity | 完整行为与边界 |
| --- | --- |
| R734-01 / BEH734-SOURCE | 当前 Guru 上游来源锁更新至 `castbox/Trellis` 提交 `d58304c6617ef5e5fbf4fc1509decaf2c5ca3cb9`（parents `51c4adcfa9358bc0994bd42258fae6fb8a67c222` / `54c031b1b5091c2536642adfea8159d3fc41162b`、tree `cb4be58ab9f928d4d7ded60e0807b0fb30619984`、push CI `49316054576`、CLI `0.7.0-castbox.6`、`package_manager: pnpm@10.32.1`）。因 `packages/cli/src/types/ai-tools.ts` 在 `51c4adcf..d58304c6` 未发生变化，现有 22 平台 pinned inventory 元数据（`51c4adcf` / `trellis-ai-tools-2026-12-14`）保持不变。 |
| R734-02 / BEH734-HOOKS | 通过 `guru-upgrade-tools` 与隔离构建的精确 `castbox/Trellis@d58304c6` 包同步 dogfood 与四默认平台投影（`antigravity`、`claude`、`codex`、`cursor`），不修改共享主 checkout 且不手工 patch 上游文件。同步后：`.codex/hooks.json` 注册 `SessionStart` 并移除 `SubagentStart` 角色白名单 matcher；`.codex/hooks/session-start.py` 支持 `cwd` 向上查找 `.trellis` 根目录与非字符串守卫；`.claude/settings.json` 注册 `SessionStart(resume)`；四平台 `inject-subagent-context.py` 同步为 `d58304c6` 模板（`codex`/`claude`/`antigravity` 通用子代理接收简洁 `# Trellis Workspace Context` 且不内联 PRD/验收叙事，Antigravity `PreToolUse` 出口显式返回 `decision: allow`，Cursor 通用子代理保持原静默行为）；保留 Task/session 与 `AGENTS.md` 用户指令，零 overlay drift、零 `.new`/`.bak` sidecar、`.codex/skills/` 无 `guru-*` 残留。 |
| R734-03 / BEH734-TRACEABILITY | 完整记录 `#734` 原始正文条款到已交付子项（`#778`、`#779`、`#975`、`#976`、`castbox/Trellis#75`）、本轮采纳交付及明确退出项的逐项收敛映射，支撑整任务 Completion 与 Closure 追溯。 |
| R734-04 / BEH734-NONDEFENSIVE | 严守非防御性收敛边界：不引入或恢复原始 `#734` 草稿中已退出的 B1–B4 调用预算、消息台账、20+3 收尾门禁、`handoff-write`、30 KB 整读守卫、派工参数守卫、并发/排他锁、固定重跑上限、轮询阶梯、`scope_too_large` 第五出口或基础设施失败兜底。 |

本增量不改变公共 Guru Skill Interface、typed exit、Task/Delivery 状态模型，不替代 `#630` 三系统脚本验收、`#687` stop 合同、`#752` current-schema worktree 副本迁移，也不替代完整多平台 Release / Throwaway installer 升级矩阵、npm/tag 发布或真实外部业务仓部署验证。
