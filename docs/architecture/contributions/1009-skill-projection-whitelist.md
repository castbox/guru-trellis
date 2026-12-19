# Skill 平台投影白名单与离线评测 source-only 候选贡献

Identity `architecture-contribution-1009-skill-projection-whitelist`。状态 `proposed`。归属 Task `issue-1009-skill-projection-whitelist` generation 0 和 Delivery `d85b3c06-3a01-4b72-b4ae-68d1603257a1`。

固定 before 为 `40364cae77c470395903129b056552034e6fbea6` 的 Architecture Baseline。候选评估为 `architecture_impact` 与 `target_native`。适用 `ADR-CODEX-SHARED-SKILLS`、`ARCH-INT-006`、`ARCH-INT-012`、`ARCH-INT-023`、`ARCH-DOM-005`、`ARCH-DOM-020`。

拟更新 `docs/architecture/04-integrations/distribution.md` 的 `ARCH-INT-006`、`ARCH-INT-012`，并在晋升时落位窄范围 [候选 ADR](1009-skill-projection-whitelist-adr.md)（目标路径 `docs/architecture/adr/skill-projection-whitelist.md`）。`ARCH-DOM-005`、`ARCH-DOM-020` 与 `ARCH-INT-023` 的平台选择与归属责任保持不变；变化仅在于：
1. 平台公共投影规则由黑名单（`PRIVATE_PROJECTION_ROOTS`）加三份跨文件特例覆盖清单（`PLATFORM_PACKAGE_*`）收敛为显式白名单（`SKILL.md`、`references/**`、`templates/**`、`agents/**` 与 `interface.json` 声明的公共 `scripts/<wrapper>`），且由 `trellis/skills/guru-team/runtime/installed.py` 独占纯规则函数，`skill_file_projection.py` 与 `validate.py` 单向复用；
2. 全部离线评测资产（`packages/*/evals/`、`adapters/eval/**`、17 个 `skill-eval*.schema.json`、`runtime/eval_runner.py`、`discover-skill-evals.sh`、`run-skill-evals.sh`）收归 `source-only`，停止向目标业务仓分发，并删除已安装模式回退死分支；
3. 已有仓库沿用既有 `previous_manifest` 差集清理与 `LEGACY_MANAGED_ASSET_HASHES` 冲突保护机制自动退出旧冗余文件与旧 eval 脚本，不新增任何状态字段、双读层或功能开关。

本 Delivery 的 [设计](../../../.trellis/tasks/12-19-1009-tighten-skill-projection-whitelist/deliveries/d85b3c06-3a01-4b72-b4ae-68d1603257a1/design.md) 详述全部文件改动、消费者契约、升级清理边界与验证设计。原 Architecture owner 在实现和自检完成后于 `final_integration` 整合共享目标并读回；独立提交后 Review 核对实际 before/after 变更。

## 项目检查（9 Concerns）

| Concern | 本批判断 |
| --- | --- |
| `authority-binding` | `applicable`：绑定 `guru-maintain-architecture-baseline:planning:3.0`（`final_plan`）、基线 `guru-trellis-architecture`（before `40364cae7`）与 `guru-trellis-architecture-change-contract-v1` |
| `constitution-binding` | `applicable`：命中 `cohesion-change-isolation`（规则单一权威收口至 `runtime/installed.py`）、`minimum-necessary-complexity`（去除平台冗余 JSON 与业务仓离线评测分发）、`debt-one-way-convergence`（`target_native` 直接删除黑名单、特例表与已安装 eval 死分支） |
| `boundary-and-decision` | `applicable`：沿 `target_native` 窄替代 `ARCH-INT-006` 平台投影集合及 `ARCH-INT-012` 已安装 eval 分发假设，详见 [候选 ADR](1009-skill-projection-whitelist-adr.md)；41 个 Skill 协议、`.trellis/guru-team/skills/packages/<id>/` 运行时 DTO 校验链路与 `ARCH-DOM-020` 平台归属均不变 |
| `owner-and-single-writer` | `applicable`：`runtime/installed.py` 独占平台白名单与运行时排除纯函数；`skill_file_projection.py` 单向复用（`preset -> runtime`）；Architecture 共享正文由原 owner 在 `final_integration` 单写并读回 |
| `compatibility-and-exit` | `applicable`：已有仓库通过既有 `previous_manifest` 差集移除旧平台 JSON/离线评测与遗留 `.agent/skills/`，通过 `LEGACY_MANAGED_ASSET_HASHES` 移除旧 `discover-skill-evals.sh`/`run-skill-evals.sh` 并保留本地修改 `.new` 冲突保护；不保留双读或已安装 eval 回退 |
| `gap-and-deviation` | `not_applicable`：本批不新增或恶化任何 GAP/架构偏移；顺带收口历史重复投影实现与黑名单漏洞 |
| `parallel-scope` | `applicable`：Planning 阶段所有拟写隔离在 task 目录与 `docs/architecture/contributions/`，不竞争 `docs/architecture/04-integrations/distribution.md` 或 `docs/architecture/adr/` 共享正文 |
| `evidence-and-freshness` | `applicable`：绑定本批 `design.md` 与隔离贡献字节；实现后提供代表性干净安装、旧版升级清理及本地修改冲突保护、41 包断链静态扫描、源码仓 `--mode source` 评测抽样与本仓单元测试证据 |
| `review-and-promotion` | `applicable`：Planning 经独立 `final_plan` 与 Approval 批准；实现后经 `final_integration` 写入 `distribution.md` 与 `adr/skill-projection-whitelist.md` 并读回（`integrated_pending_review`），最终由提交后独立 Branch Review 核对固定区间建立 `reviewed_promoted` |
