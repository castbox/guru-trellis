# Delivery D3 需求说明书（Issue #1009 gen 2：PR #1021 合并后 3 项跟进修复）

## 1. 需求权威与范围

- **源权威**：`issue:castbox/guru-trellis#1009`（`REQ-1`、`REQ-2`、`REQ-4`、`AC-4`）、任务根需求 `.trellis/tasks/12-19-1009-tighten-skill-projection-whitelist/prd.md`、架构基线 `docs/architecture/04-integrations/distribution.md`（`ARCH-INT-006`、`ARCH-INT-012`）及 `docs/architecture/adr/skill-projection-whitelist.md`（`ADR-SKILL-PROJECTION-WHITELIST`）。
- **切片目标**：在 `062672515`（PR #1021 合并后 `main`）上闭合 3 项已核实的跟进 Findings，不修改历史无关失败断言，不新增公共 Skill/Schema/DTO/配置开关。

## 2. 本切片需求明细

| 编号 | 严重度 | 问题描述与需求目标 |
| --- | --- | --- |
| `F-D3-1`（P2） | P2 | `trellis/presets/guru-team/scripts/python/test_verify_trellis_upgrade_contract.py` 中 `test_capability_projection_is_compact_and_complete` 的 L2013–L2025 新增白名单回归断言位于必败历史断言 L2005–L2008（`skill_invokes == 36` 等）之后，在 `unittest` 入口下永不可达。保持 L2005–L2008 原样不动，将 L2013–L2025 拆为独立测试方法 `test_capability_projection_distribution_matches_extension_whitelist`，使其在 `unittest` 中真实可执行并通过。 |
| `F-D3-2`（P3-1） | P3 | `trellis/skills/guru-team/runtime/installed.py` 中 `_validate()`（L524）跳过 `{"__pycache__", ".pytest_cache"}` 目录，而 `collect_files()`（L159）仅跳过 `"__pycache__"`，导致平台投影目录存在常规 `.pytest_cache/` 时 `collect_files()` 仍收集其内部文件并触发 `does not match allowlist`，与 `_validate()` 自相矛盾且与 `validate.py:395` 不对称。在 `installed.py` 统一定义 `CACHE_DIR_NAMES = frozenset({"__pycache__", ".pytest_cache"})`，在 `collect_files()`、`_validate()` 及 `validate.py` 中一致使用，补充双校验器 `.pytest_cache/` 回归用例，并通过 `guru-upgrade-tools` 同步本仓 dogfood。 |
| `F-D3-3`（P3-2） | P3 | `trellis/skills/guru-team/adapters/eval/native_adapter.py:20-25` 仍残留 `if (_SKILLS_ROOT.parent / "runtime").is_dir(): sys.path.insert(0, str(_SKILLS_ROOT.parent))` 已安装布局回退死分支与过时注释（`in both source and installed layouts`）。删除该死分支并将注释更新为 `source-only` 语义。 |

## 3. 验收标准

- **AC-D3-1**：通过 `unittest` 直接运行 `test_capability_projection_distribution_matches_extension_whitelist` 通过，验证 `3,131` 项分布一致、零 `/evals/` 及零平台冗余 `.json`，且原方法 L2005–L2008 历史断言未被改动。
- **AC-D3-2**：在平台投影目录下放置 `.pytest_cache/v/cache/lastfailed` 时，`runtime.installed.validate` 与 `runtime.validate.validate` 均一致跳过且不报 `does not match allowlist` 或 `unexpected directory`；本仓 dogfood 副本与 canonical 一致且零漂移。
- **AC-D3-3**：`native_adapter.py` 不再包含 `(_SKILLS_ROOT.parent / "runtime").is_dir()` 回退分支或 `installed layouts` 过时注释，源码仓 eval 回归套件全绿。
