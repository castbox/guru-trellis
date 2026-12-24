"""Explicit legacy installation executor. Semantic decisions are supplied by AI."""
from __future__ import annotations

import argparse
import base64
import hashlib
import importlib.util
import json
import re
import shutil
import subprocess
import sys
import tempfile
import uuid
from pathlib import Path

from files import MigrationError, business_state, control_token, current_baseline, git, relative_file, restore, run as command, snapshot, state, task_token, write_json
from runtime.io import CommandError, read_json
from runtime.schema import validate_json
from runtime.task_lifecycle.identity import task_inventory

TARGET_CORE = "0.7.0-castbox.6"
TARGET_GURU = "0.7.0-guru.17"
GURU_SOURCE_REPOS = frozenset(
    prefix + "castbox/guru-trellis" + suffix
    for prefix in ("https://github.com/", "git@github.com:", "ssh://git@github.com/")
    for suffix in ("", ".git")
)


def formal_guru_source(source: Path, requested_ref: str) -> None:
    head = git(source, "rev-parse", "HEAD")
    if git(source, "rev-parse", requested_ref + "^{commit}") != head:
        raise MigrationError("The formal Guru source ref does not resolve to HEAD")
    if git(source, "status", "--porcelain=v1", "--untracked-files=all", "--", "trellis"):
        raise MigrationError("Formal Guru canonical source has ordinary uncommitted or untracked changes")
    manifest = json.loads(command(["git", "show", head + ":trellis/guru-team-extension.json"], source))
    if manifest["version"] != TARGET_GURU:
        raise MigrationError("The requested Guru commit does not contain the migration candidate version")
    command(["git", "cat-file", "-e", head + ":trellis/skills/guru-team/packages/guru-upgrade-installation/SKILL.md"], source)


def source_root(package: Path) -> Path:
    # Migration must come from target source, never bootstrap through old target.
    for parent in package.parents:
        if (parent / "trellis/presets/guru-team/scripts/python/apply_guru_team_trellis_preset.py").is_file():
            return parent
    raise MigrationError("Load this Skill from the complete target canonical source checkout")


def installer(source: Path):
    path = source / "trellis/presets/guru-team/scripts/python/apply_guru_team_trellis_preset.py"
    spec = importlib.util.spec_from_file_location("migration_preset", path)
    module = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(module)
    return module


def fork_checkout_root(fork: Path) -> Path:
    # The formal bin launcher and local built dist entry share one package.
    for parent in fork.parents:
        if parent.name == "cli" and parent.parent.name == "packages" and (parent / "package.json").is_file():
            return parent.parent.parent
    raise MigrationError("Use the fixed Fork CLI package entry")


def source_profile(version: str) -> str:
    if re.fullmatch(r"0\.6\.\d+-guru\.\d+", version):
        return "guru0.6-family"
    if re.fullmatch(r"0\.7\.0-guru\.\d+", version):
        return "guru0.7.0-family"
    raise MigrationError("Source is outside the supported Guru 0.6.x / 0.7.0 families")


def old_manifest(root: Path, source: Path | None = None) -> dict:
    value = json.loads(relative_file(root, ".trellis/guru-team/extension.json").read_text(encoding="utf-8"))
    if value.get("schema_version") not in {"1.0", "2.0"}:
        raise MigrationError("Unknown installation manifest schema")
    extension = value.get("extension", {})
    source_profile(extension.get("version", ""))
    core = extension.get("target_trellis_cli", "")
    if not re.fullmatch(r"0\.6\.\d+|0\.7\.0-castbox\.\d+", core):
        raise MigrationError("Missing or unsupported actual installed core contract")
    provenance = value.get("source", {})
    observed_repo = provenance.get("repo")
    if not isinstance(observed_repo, str) or not observed_repo or not provenance.get("commit"):
        raise MigrationError("Missing legacy Guru source provenance")
    if observed_repo not in GURU_SOURCE_REPOS:
        # A local clone's recorded origin can disappear. The caller-selected
        # complete source supplies the exact object; never open that old path.
        if source is None or not re.fullmatch(r"[a-f0-9]{40}", provenance["commit"]):
            raise MigrationError("Acquire the exact installed release/source objects before preview")
        legacy_source_commits(value, source)
    return value


def legacy_source_commits(manifest: dict, source: Path) -> list[str]:
    # Early receipts describe the observed working tree, sometimes a release
    # predecessor. Formal tags supply exact canonical bytes, never target hashes.
    candidates = [manifest["source"]["commit"]]
    observed_repo = manifest["source"].get("repo")
    if not observed_repo or observed_repo in GURU_SOURCE_REPOS:
        ref = manifest["source"].get("ref", "")
        if re.fullmatch(r"v0\.(?:6\.\d+|7\.0)-guru\.\d+", ref):
            candidates.append(ref)
        candidates += git(source, "tag", "--list", "v0.6.*-guru.*", "v0.7.0-guru.*").splitlines()
    result = []
    expected = manifest.get("extension", {})
    for candidate in candidates:
        try:
            commit = git(source, "rev-parse", candidate + "^{commit}")
            extension = json.loads(command(["git", "show", commit + ":trellis/guru-team-extension.json"], source))
        except (MigrationError, ValueError):
            continue
        # A dirty receipt describes uncommitted source changes. Its recorded
        # commit remains a per-path source candidate, not whole-tree identity.
        dirty_provenance = (manifest["source"].get("tree_state") == "dirty"
                            and candidate == manifest["source"]["commit"])
        if (expected and not dirty_provenance
                and (extension.get("version") != expected.get("version")
                     or extension.get("target_trellis_cli") != expected.get("target_trellis_cli"))):
            continue
        if commit not in result:
            result.append(commit)
    if not result:
        raise MigrationError("Acquire the exact installed release/source objects before preview")
    return result


def legacy_source_paths(path: str) -> list[str]:
    if path.startswith(".trellis/guru-team/"):
        return ["trellis/workflows/guru-team/" + path.removeprefix(".trellis/guru-team/")]
    # Package receipts normally own this mapping. Early installers projected
    # overlay bytes directly, including upstream-owned claims handed to Fork.
    paths = ["trellis/presets/guru-team/overlays/" + path]
    parts = Path(path).parts
    if len(parts) >= 4 and parts[1] == "skills" and parts[2].startswith("guru-"):
        paths.insert(0, "trellis/skills/guru-team/packages/" + "/".join(parts[2:]))
    if path.startswith(".trellis/spec/workflow/"):
        paths.insert(0, "trellis/workflows/guru-team/spec/" + path.removeprefix(".trellis/spec/workflow/"))
    return paths


def old_paths(manifest: dict, source: Path | None = None, root: Path | None = None) -> dict[str, str | None]:
    hashes = dict(manifest["install"].get("managed_asset_hashes", {}))
    for name in ("skill_packages", "overlays"):
        section = manifest.get(name)
        if section is None:
            continue
        if section.get("status") != "ok" or section.get("conflicts") or section.get("sidecars"):
            raise MigrationError("Resolve the old installation's recorded conflicts and sidecars first")
        for row in section["files"]:
            previous = hashes.get(row["path"])
            if previous is not None and previous != row["sha256"]:
                raise MigrationError(f"Conflicting old managed hash: {row['path']}")
            hashes[row["path"]] = row["sha256"]
    missing = set(manifest["install"].get("managed_assets", [])) - set(hashes) - {".trellis/guru-team/extension.json"}
    # No Guru retirement of upstream files: their source ownership belongs to
    # the Fork even when an early Guru receipt claimed them.
    missing = {p for p in missing if guru_owned(p)}
    if missing:
        if source is None:
            raise MigrationError("Read the exact legacy source to resolve missing managed hashes")
        commits = legacy_source_commits(manifest, source)
        for path in sorted(missing):
            candidates = set()
            for commit in commits:
                for source_path in legacy_source_paths(path):
                    original = subprocess.run(["git", "show", commit + ":" + source_path], cwd=source, capture_output=True)
                    if original.returncode == 0:
                        candidates.add(hashlib.sha256(original.stdout).hexdigest())
                        break
            current = state(relative_file(root, path))["sha256"] if root is not None else None
            if current in candidates:
                hashes[path] = current
            elif len(candidates) == 1:
                hashes[path] = next(iter(candidates))
            else:
                # Missing/ambiguous historical bytes never authorize deletion.
                # The AI must explicitly preserve or replace the actual preimage.
                hashes[path] = None
    for path, digest in hashes.items():
        if digest is not None and not re.fullmatch(r"[a-f0-9]{64}", digest):
            raise MigrationError(f"Invalid exact managed hash: {path}")
    return hashes


def guru_owned(path: str) -> bool:
    if path == ".trellis/guru-team/config.yml":
        return False  # Materialized user configuration, never retired asset bytes.
    parts = Path(path).parts
    if len(parts) >= 3 and parts[:2] == (".trellis", "guru-team"):
        return True
    if path.startswith(".trellis/spec/workflow/"):
        return True
    if len(parts) >= 3 and parts[1] == "skills" and parts[2].startswith("guru-"):
        return True
    return path in {
        ".codex/prompts/guru-finish-work.md",
        ".cursor/commands/guru-finish-work.md",
        ".claude/commands/guru/finish-work.md",
        ".agent/workflows/guru-finish-work.md",
    }


def controls(root: Path, plan: dict) -> dict[str, Path]:
    common = Path(git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
    local = Path(git(root, "rev-parse", "--absolute-git-dir"))
    result = {"python_common": common / "guru-team/python/active.json", "python_checkout": local / "guru-team/python/active.json",
              "python_legacy_local": root / ".trellis/.runtime/guru-team/python/active.json"}
    from runtime.bootstrap import active_pointer_path
    effective = active_pointer_path(root, for_write=True)
    if effective.resolve() not in {path.resolve() for path in result.values()}:
        result["python_effective"] = effective
    for row in plan.get("controls", []):
        base = {"common": common, "checkout": local}[row["location"]]
        if not row["path"].startswith(("trellis/", "guru-team/")):
            raise MigrationError("Control restoration is limited to Trellis/Guru Git-private state")
        result[row["location"] + ":" + row["path"]] = relative_file(base, row["path"])
    return result


def core_preview(root: Path, fork: Path, core_plan: dict, installed_core: str) -> dict:
    # Temporary plan remains outside the repository. No target runtime needed.
    from runtime.temporary_lifecycle import temporary_directory
    with temporary_directory("installation_upgrade_core_preview") as directory:
        path = Path(directory) / "core-plan.json"
        write_json(path, core_plan)
        return json.loads(command(["node", str(fork), "migrate", "--from", installed_core, "--plan", str(path), "--dry-run"], root))


def preview(package: Path, root: Path, public: dict, plan: dict | None, fork: Path | None) -> dict:
    source = source_root(package)
    if public["profile"] != "initial_upgrade":
        raise MigrationError("Preview an initial_upgrade; recovery reads its own private checkpoint")
    if git(source, "rev-parse", public["target_source_ref"] + "^{commit}") != git(source, "rev-parse", "HEAD"):
        raise MigrationError("Target source ref does not resolve to this checkout HEAD")
    manifest = old_manifest(root, source)
    installed_core = (root / ".trellis/.version").read_text().strip()
    if not re.fullmatch(r"0\.6\.\d+|0\.7\.0-castbox\.\d+", installed_core):
        raise MigrationError("Live core is outside the supported predecessor contracts")
    actual_profile = source_profile(manifest["extension"]["version"])
    if public["source_profile"] != actual_profile:
        raise MigrationError("Source family selector differs from actual installed version")
    if manifest["extension"]["version"] == TARGET_GURU:
        raise MigrationError("This target is already installed; use ordinary reapply")
    if actual_profile == "guru0.7.0-family" and int(manifest["extension"]["version"].rsplit(".", 1)[1]) >= int(TARGET_GURU.rsplit(".", 1)[1]):
        raise MigrationError("Upgrade requires a successor target version")
    hashes = old_paths(manifest, source, root)
    rows = []
    for p, expected in sorted(hashes.items()):
        current = state(relative_file(root, p))
        rows.append({"path": p, "previous_sha256": expected, **current,
                     "owner": "guru" if guru_owned(p) else "fork_or_user",
                     "state": "missing" if current["sha256"] is None else "managed" if current["sha256"] == expected else "local_edit"})
    tasks = []
    for path in sorted((root / ".trellis/tasks").glob("*/task.json")):
        record = json.loads(path.read_text(encoding="utf-8"))
        tasks.append({"task_ref": path.parent.relative_to(root).as_posix(), "sha256": state(path)["sha256"],
                      "id": record.get("id"), "status": record.get("status"), "fields": sorted(record),
                      "branch": record.get("branch"), "base_branch": record.get("base_branch"),
                      "worktree_path": record.get("worktree_path"), "pr_url": record.get("pr_url")})
    payload = {"status": "preview", "source_profile": actual_profile, "installed_core": installed_core, "installed_version": manifest["extension"]["version"],
               "recorded_core": manifest["extension"]["target_trellis_cli"], "managed": rows, "tasks": tasks,
               "git_status": git(root, "status", "--porcelain=v1", "-z"),
               "worktrees": git(root, "worktree", "list", "--porcelain"),
               "legacy_source": manifest["source"], "selected_platforms": manifest["install"]["selected_platforms"]}
    if plan is not None:
        if fork is None:
            raise MigrationError("Supply the fixed Fork CLI entrypoint for core preview")
        payload["core"] = core_preview(root, fork, plan["core_plan"], installed_core)
        module = installer(source)
        selected = set(plan["selected_platforms"])
        payload["preset_paths"] = sorted(p.as_posix() for p in module.managed_transaction_paths(root, root / ".trellis/guru-team", selected, None))
        projections = module.managed_source_projections(root, root / ".trellis/guru-team", selected)
        payload["preset_inventory"] = [
            {"path": p, **state(relative_file(root, p)),
             "target_sha256": state(projections[Path(p)])["sha256"] if Path(p) in projections else None}
            for p in payload["preset_paths"]
        ]
        payload["sidecars"] = [p + suffix for p in payload["preset_paths"] for suffix in (".new", ".bak")
                               if relative_file(root, p + suffix).exists()]
    return payload


def validate_plan(package: Path, plan: dict) -> None:
    validate_json(plan, package / "schemas/private-plan.schema.json", "plan")


def begin(package: Path, root: Path, public: dict, plan: dict, fork: Path) -> tuple[Path, dict]:
    facts = preview(package, root, public, plan, fork)
    if facts["core"]["conflicts"]:
        raise MigrationError("Core preview has unresolved file decisions")
    if facts["sidecars"]:
        raise MigrationError("Resolve existing managed .new/.bak files before initial migration")
    source = source_root(package)
    if json.loads((source / "trellis/guru-team-extension.json").read_text())["version"] != TARGET_GURU:
        raise MigrationError("Target Guru source does not contain the migration candidate")
    decisions = {x["path"]: x for x in plan["guru_decisions"]}
    if len(decisions) != len(plan["guru_decisions"]):
        raise MigrationError("Duplicate Guru path decision")
    for row in facts["managed"]:
        if row["owner"] != "guru" or row["sha256"] is None:
            continue
        chosen = decisions.get(row["path"])
        if row["state"] == "local_edit" and chosen is None:
            raise MigrationError(f"Review the local managed edit: {row['path']}")
        if chosen is not None and chosen["expected_sha256"] != row["sha256"]:
            raise MigrationError(f"Stale Guru decision: {row['path']}")
    wf = plan["workflow"]
    if wf["provider_ref"] != public["target_source_ref"] or state(root / ".trellis/workflow.md")["sha256"] != wf["expected_sha256"]:
        raise MigrationError("Workflow source or preimage changed; preview again")
    if plan["dependency_mode"] == "source_locked":
        formal_guru_source(source, public["target_source_ref"])
        lock = json.loads((source / "trellis/presets/guru-team/source/trellis-source.json").read_text())
        if lock["cli_version"] != TARGET_CORE:
            raise MigrationError("The formal migration-capable Fork source lock is not available")
        cli_root = fork_checkout_root(fork)
        verifier_root = source / "trellis/presets/guru-team/scripts/python"
        sys.path.insert(0, str(verifier_root))
        from verify_trellis_compatibility_matrix import validate_fork_source
        verified = validate_fork_source(source, cli_root)
        if verified["cli_version"] != TARGET_CORE:
            raise MigrationError("Formal fixed Fork source lock is not available")
    paths = set(facts["preset_paths"]) | {x["path"] for x in facts["core"]["actions"]}
    paths |= {x["path"] for x in facts["managed"] if x["owner"] == "guru"}
    paths |= {".trellis/guru-team/extension.json", ".trellis/workflow.md", ".trellis/workflow.md.new", ".trellis/workflow.md.bak"}
    # Preset sidecars are adjacent to its declared managed footprint.
    paths |= {p + suffix for p in list(paths) for suffix in (".new", ".bak")}
    ctrl = controls(root, plan)
    reference = str(uuid.uuid4())
    recovery = Path(git(root, "rev-parse", "--absolute-git-dir")) / "guru-team/install-upgrade" / reference
    checkpoint = {"schema_version": "1.0", "root": str(root), "source": str(source), "source_ref": git(source, "rev-parse", "HEAD"),
                  "fork": str(fork), "plan": plan, "phase": "core", "controls": {k: str(v) for k, v in ctrl.items()},
                  "old_installation": {"core": facts["installed_core"], "guru": facts["installed_version"], "source": facts["legacy_source"]},
                  "old_managed": facts["managed"], "preimages": snapshot(root, recovery, paths, ctrl),
                  "business_before": business_state(root, business_managed_paths(paths, plan, root))}
    checkpoint["control_before"] = control_token(checkpoint)
    write_json(recovery / "checkpoint.json", checkpoint)
    return recovery, checkpoint


def business_managed_paths(paths: set[str], plan: dict, root: Path) -> set[str]:
    # User-owned preservation stays in the fixed business-before comparison.
    # Required current package/overlay reconciliation remains managed work.
    preserved = {row["path"] for row in plan.get("guru_decisions", []) if row["action"] == "preserve"}
    if preserved:
        module = installer(source_root(Path(__file__).resolve().parent.parent))
        preserved -= required_reconciliations(root, module, plan).keys()
    preserved.update(row["path"] for row in plan.get("core_plan", {}).get("file_decisions", [])
                     if row["action"] == "preserve")
    if plan.get("workflow", {}).get("action") == "preserve":
        preserved.add(".trellis/workflow.md")
    return paths - preserved


def save_baseline(root: Path, recovery: Path, checkpoint: dict) -> None:
    checkpoint["baseline"] = current_baseline(root, checkpoint)
    checkpoint["business_after"] = migration_business_state(root, recovery, checkpoint)
    write_json(recovery / "checkpoint.json", checkpoint)


def migration_business_state(root: Path, recovery: Path, checkpoint: dict) -> str:
    paths = {k[5:] for k in checkpoint["preimages"] if k.startswith("repo:")}
    managed = business_managed_paths(paths, checkpoint["plan"], root)
    projections = {}
    before = checkpoint["preimages"].get("repo:AGENTS.md")
    current = state(relative_file(root, "AGENTS.md")) if before else None
    old = {key: before[key] for key in ("sha256", "mode")} if before else None
    if before and before["sha256"] is not None and "AGENTS.md" not in managed and current != old:
        # Reuse the preset's exact bounded-region operation on the fixed old
        # bytes. Only its deterministic result is migration work; outside or
        # inside user edits retain their actual state and block rollback.
        module = installer(source_root(Path(__file__).resolve().parent.parent))
        proposals = agents_migration_projections(recovery, before, module, checkpoint)
        if any(current == proposal[0] for proposal in proposals):
            projections["AGENTS.md"] = old
    return business_state(root, managed, projections)


def core_agents_projection(root: Path, fork: Path) -> bytes:
    # Use the formal updater's mixed-ownership merge, not a second copy of its
    # template/block algorithm. The input directory contains only old preimage.
    update = fork_checkout_root(fork) / "packages/cli/dist/commands/update.js"
    script = "const {collectTemplateFiles}=await import(process.argv[1]);const files=await collectTemplateFiles(process.argv[2],{registrySpecs:false});process.stdout.write(Buffer.from(files.get('AGENTS.md'),'utf8').toString('base64'));"
    return base64.b64decode(command(["node", "--input-type=module", "-e", script, update.as_uri(), str(root)], root))


def agents_migration_projections(recovery: Path, before: dict, module, checkpoint: dict):
    with tempfile.TemporaryDirectory(prefix="guru-agents-projection-") as directory:
        projected_root = Path(directory)
        projected = projected_root / "AGENTS.md"
        if before["sha256"] is not None:
            projected.write_bytes((recovery / before["backup"]).read_bytes())
            projected.chmod(before["mode"])
        preserve = any(row["path"] == "AGENTS.md" and row["action"] == "preserve"
                       for row in checkpoint["plan"]["core_plan"].get("file_decisions", []))
        if not preserve:
            projected.write_bytes(core_agents_projection(projected_root, Path(checkpoint["fork"])))
        proposals = [(state(projected), projected.read_bytes())] if projected.exists() else []
        try:
            module.ensure_agents_ai_first_principles(projected_root)
        except SystemExit:
            # Keep the preset's existing ordinary failure/recovery semantics.
            return proposals
        return proposals + [(state(projected), projected.read_bytes())]


def agents_principles_region(data: bytes, module) -> bytes | None:
    lines = data.splitlines(keepends=True)
    start = [i for i, line in enumerate(lines) if line.rstrip(b"\r\n") == module.AGENTS_AI_FIRST_START_MARKER.encode()]
    end = [i for i, line in enumerate(lines) if line.rstrip(b"\r\n") == module.AGENTS_AI_FIRST_END_MARKER.encode()]
    if not start and not end:
        return None
    if len(start) != 1 or len(end) != 1 or start[0] >= end[0]:
        raise MigrationError("AGENTS principles changed since preview; review before resume")
    return b"".join(lines[start[0]:end[0] + 1])


def preserve_agents_work(root: Path, recovery: Path, checkpoint: dict, module) -> None:
    before = checkpoint["preimages"].get("repo:AGENTS.md")
    if not before:
        return
    current = state(relative_file(root, "AGENTS.md"))
    old = {key: before[key] for key in ("sha256", "mode")}
    if current == old:
        return
    proposals = agents_migration_projections(recovery, before, module, checkpoint)
    if not proposals:
        raise MigrationError("AGENTS principles require review before preset resume")
    original = (recovery / before["backup"]).read_bytes() if before["sha256"] is not None else b""
    regions = [agents_principles_region(original, module)] + [agents_principles_region(data, module) for _, data in proposals]
    modes = {old["mode"]} | {proposal[0]["mode"] for proposal in proposals}
    if current["mode"] not in modes or current["sha256"] is None or agents_principles_region(relative_file(root, "AGENTS.md").read_bytes(), module) not in regions:
        raise MigrationError("AGENTS principles or mode changed since preview; preserve new work before resume")


def validate_task_dispositions(root: Path, plan: dict) -> None:
    deferred = plan["core_plan"].get("deferred_tasks", [])
    refs = {row["task_ref"] for row in deferred}
    if len(refs) != len(deferred):
        raise MigrationError("Duplicate deferred task disposition")
    for row in deferred:
        if state(relative_file(root, row["task_ref"] + "/task.json"))["sha256"] != row["expected_sha256"]:
            raise MigrationError("Deferred task bytes changed; review its disposition again")
    # Plan1 historical consumption only: retain the original schema1 distinction
    # without admitting it to the current Delivery lifecycle or public resolver.
    from runtime.task_lifecycle.identity import _task_identities, _current_task_metadata
    _task_identities(root)  # preserve malformed-record diagnostics
    current = {row.task_ref for row in task_inventory(root) if row.lifecycle_state == "active"}
    task_root = root / ".trellis/tasks"
    active = {p.relative_to(root).as_posix() for p in task_root.iterdir()
              if p.name != "archive" and p.is_dir() and (p / "task.json").exists()} if task_root.exists() else set()
    current |= {ref for ref in active if _current_task_metadata(json.loads(relative_file(root, ref + "/task.json").read_text()), archived=False)}
    if active - current != refs:
        raise MigrationError("Active legacy task inventory differs from reviewed deferred dispositions")


def preserved_companions(root: Path, module, plan: dict) -> set[str]:
    companion_paths = {".trellis/guru-team/" + p.as_posix() for p in module.MANAGED_ASSET_PATHS}
    return {row["path"] for row in plan["guru_decisions"]
            if row["action"] == "preserve" and row["path"] in companion_paths}


def required_reconciliations(root: Path, module, plan: dict) -> dict[str, Path]:
    projections = module.managed_source_projections(root, root / ".trellis/guru-team", set(plan["selected_platforms"]))
    companions = preserved_companions(root, module, plan)
    return {row["path"]: projections[Path(row["path"])] for row in plan["guru_decisions"]
            if row["action"] == "preserve" and Path(row["path"]) in projections and row["path"] not in companions}


def preserve_customizations(root: Path, source: Path, module, plan: dict) -> None:
    for path, canonical in required_reconciliations(root, module, plan).items():
        target = relative_file(root, path)
        if target.exists() and target.read_bytes() != canonical.read_bytes():
            pending = relative_file(root, path + ".new")
            pending.parent.mkdir(parents=True, exist_ok=True)
            pending.write_bytes(canonical.read_bytes())
            raise MigrationError(f"Preserved customization requires reconciliation: {path}")


def update_resume_source(package: Path, root: Path, recovery: Path, checkpoint: dict, plan: dict) -> None:
    """Project an explicitly reviewed successor into the same pending transaction."""
    source = source_root(package)
    if checkpoint["root"] != str(root) or checkpoint["source"] != str(source):
        raise MigrationError("Recovery belongs to another source or checkout")
    previous = checkpoint["source_ref"]
    head = git(source, "rev-parse", "HEAD")
    old_plan = checkpoint["plan"]
    if head == previous:
        if plan != old_plan:
            raise MigrationError("Same-source resume requires the unchanged migration plan")
        return
    if checkpoint["phase"] != "guru" or old_plan["dependency_mode"] != "source_locked":
        raise MigrationError("Reviewed source update requires the pending Guru phase and formal source lock")
    if git(source, "rev-parse", old_plan["workflow"]["provider_ref"] + "^{commit}") != previous:
        raise MigrationError("Recovery workflow provider does not bind its source")
    if plan["workflow"]["provider_ref"] != head:
        raise MigrationError("Reviewed resume provider must identify the current source HEAD")
    expected = {**old_plan, "workflow": {**old_plan["workflow"], "provider_ref": head}}
    if plan != expected:
        raise MigrationError("Resume source update cannot change migration decisions")
    # Ancestry is a normal source continuity fact, not a semantic compatibility gate.
    if git(source, "merge-base", previous, head) != previous:
        raise MigrationError("Resume source must be a successor of the recovery source")
    for path in ("trellis/guru-team-extension.json", "trellis/presets/guru-team/source/trellis-source.json"):
        if git(source, "rev-parse", previous + ":" + path) != git(source, "rev-parse", head + ":" + path):
            raise MigrationError("Resume source update changed the target manifest or Fork source lock")
    formal_guru_source(source, head)
    lock = json.loads((source / "trellis/presets/guru-team/source/trellis-source.json").read_text())
    if lock["cli_version"] != TARGET_CORE:
        raise MigrationError("The formal migration-capable Fork source lock is not available")
    sys.path.insert(0, str(source / "trellis/presets/guru-team/scripts/python"))
    from verify_trellis_compatibility_matrix import validate_fork_source
    verified = validate_fork_source(source, fork_checkout_root(Path(checkpoint["fork"])))
    if verified["cli_version"] != TARGET_CORE:
        raise MigrationError("Formal fixed Fork source lock is not available")
    module = installer(source)
    paths = {path.as_posix() for path in module.managed_transaction_paths(
        root, root / ".trellis/guru-team", set(plan["selected_platforms"]), None)}
    paths |= {".trellis/guru-team/extension.json", ".trellis/workflow.md", ".trellis/workflow.md.new", ".trellis/workflow.md.bak"}
    paths |= {path + suffix for path in list(paths) for suffix in (".new", ".bak")}
    covered = {key[5:] for key in checkpoint["preimages"] if key.startswith("repo:")}
    if paths - covered:
        raise MigrationError("Resume successor has target paths outside the original recovery preimages")
    validate_task_dispositions(root, old_plan)
    checkpoint["source_ref"] = head
    checkpoint["plan"] = plan
    # Keep the original preimages and fixed rollback anchors; do not re-baseline.
    write_json(recovery / "checkpoint.json", checkpoint)


def resume(package: Path, root: Path, recovery: Path, checkpoint: dict, reviewed_plan: dict | None = None) -> dict:
    source = source_root(package)
    if reviewed_plan is not None:
        update_resume_source(package, root, recovery, checkpoint, reviewed_plan)
    if checkpoint["root"] != str(root) or checkpoint["source"] != str(source_root(package)):
        raise MigrationError("Recovery belongs to another source or checkout")
    source = source_root(package)
    if git(source, "rev-parse", "HEAD") != checkpoint["source_ref"]:
        raise MigrationError("Recovery source HEAD changed")
    plan = checkpoint["plan"]
    fork = Path(checkpoint["fork"])
    if plan["dependency_mode"] == "source_locked":
        formal_guru_source(source, checkpoint["source_ref"])
    if checkpoint["phase"] == "complete" and (
            current_baseline(root, checkpoint) != checkpoint["baseline"]
            or (migration_business_state(root, recovery, checkpoint) != checkpoint["business_after"]
                and business_state(root, business_managed_paths({k[5:] for k in checkpoint["preimages"] if k.startswith("repo:")}, plan, root)) != checkpoint["business_after"])):
        return {"exit_id": "blocked", "reason": "work_since_completed_migration"}
    try:
        if checkpoint["phase"] != "core":
            validate_task_dispositions(root, plan)
        if checkpoint["phase"] == "core":
            core_path = recovery / "core-plan.json"
            write_json(core_path, plan["core_plan"])
            result = json.loads(command(["node", str(fork), "migrate", "--from", checkpoint["old_installation"]["core"], "--plan", str(core_path)], root))
            if result["status"] != "migrated":
                raise MigrationError("Core migration did not complete")
            checkpoint["task_after_core"] = task_token(root, checkpoint)
            checkpoint["phase"] = "guru"
            save_baseline(root, recovery, checkpoint)
            validate_task_dispositions(root, plan)
        if checkpoint["phase"] == "guru":
            decisions = {x["path"]: x for x in plan["guru_decisions"]}
            for row in checkpoint["old_managed"]:
                if row["owner"] != "guru":
                    continue
                path = relative_file(root, row["path"])
                if row["path"].startswith(".codex/skills/guru-"):
                    continue  # Keep predecessor bytes for the preset transaction.
                current = state(path)["sha256"]
                chosen = decisions.get(row["path"])
                if chosen and chosen["action"] == "preserve":
                    continue
                expected = chosen["expected_sha256"] if chosen else row["previous_sha256"]
                if current is None:
                    continue
                if current != expected:
                    raise MigrationError(f"Managed bytes changed: {row['path']}")
                path.unlink()
            # Explicit ownership transition, not a fabricated current manifest.
            relative_file(root, ".trellis/guru-team/extension.json").unlink(missing_ok=True)
            checkpoint["phase"] = "preset"
            save_baseline(root, recovery, checkpoint)
        if checkpoint["phase"] == "preset":
            module = installer(source)
            # File retirement leaves directories outside the preset's staged
            # file inventory. Prune only parents of reviewed retired paths;
            # retained or unknown content makes rmdir stop without deleting it.
            decisions = {x["path"]: x for x in plan["guru_decisions"]}
            for row in sorted(checkpoint["old_managed"], key=lambda row: len(Path(row["path"]).parts), reverse=True):
                if row["owner"] != "guru" or decisions.get(row["path"], {}).get("action") == "preserve":
                    continue
                path = relative_file(root, row["path"])
                if not path.exists():
                    module.prune_empty_managed_skill_parents(root, path)
                    module.prune_empty_overlay_parents(root, path)
            wf = plan["workflow"]
            if wf["action"] == "replace":
                pending = relative_file(root, ".trellis/workflow.md.new")
                canonical = source / "trellis/workflows/guru-team/workflow.md"
                current_hash = state(relative_file(root, ".trellis/workflow.md"))["sha256"]
                if current_hash not in {wf["expected_sha256"], state(canonical)["sha256"]}:
                    raise MigrationError("Workflow changed since preview; review its local edits before resume")
                if plan["dependency_mode"] == "source_locked":
                    provider = "gh:castbox/guru-trellis/trellis#" + checkpoint["source_ref"]
                    base = ["node", str(fork), "workflow", "--marketplace", provider, "--template", "guru-team"]
                    command(base + ["--create-new"], root)
                else:
                    # Local isolated rehearsal is a canonical projection, never
                    # remote marketplace or exact-release evidence.
                    pending.write_bytes(canonical.read_bytes())
                if pending.read_bytes() != canonical.read_bytes():
                    raise MigrationError("Marketplace preview differs from reviewed canonical workflow")
                if plan["dependency_mode"] == "source_locked":
                    command(base + ["--force"], root)
                else:
                    relative_file(root, ".trellis/workflow.md").write_bytes(pending.read_bytes())
                pending.unlink(missing_ok=True)
                # Workflow provider backup is preserved in migration preimages.
                relative_file(root, ".trellis/workflow.md.bak").unlink(missing_ok=True)
            preserve_customizations(root, source, module, plan)
            preserve_agents_work(root, recovery, checkpoint, module)
            result = module.install_assets(source / "trellis/workflows/guru-team", root / ".trellis/guru-team", root, set(plan["selected_platforms"]),
                                           migration_preserved_paths=preserved_companions(root, module, plan), python=sys.executable,
                                           legacy_codex_hashes={row["path"]: row["previous_sha256"] for row in checkpoint["old_managed"]
                                               if row["owner"] == "guru" and module.legacy_codex_skill_path(Path(row["path"]))
                                               and row["previous_sha256"] is not None})
            if (result["skill_packages"]["status"] != "ok" or result["overlays"]["status"] != "ok"
                    or result["skill_installed_validation"].get("returncode") != 0):
                raise MigrationError("Current preset has unresolved managed edits or sidecars")
            validate_task_dispositions(root, plan)
        # Validate the activated target, not merely the staged file projection.
        runtime_assets = root / ".trellis/guru-team/runtime"
        live_validation = json.loads(command([
            "env", "PYTHONPATH=" + str(root / ".trellis/guru-team"),
            "bash", str(runtime_assets / "resolve-python.sh"), str(root), str(runtime_assets),
            "-m", "runtime.validate", "--root", str(root), "--mode", "installed", "--json",
        ], root))
        if live_validation.get("status") != "passed":
            raise MigrationError("Actual target installed validation failed; review retained local content")
        if checkpoint["phase"] == "preset":
            checkpoint["phase"] = "complete"
            save_baseline(root, recovery, checkpoint)
        return {"exit_id": "upgraded", "installed_version": TARGET_GURU,
                "recovery_ref": recovery.name, "unverified": [] if plan["dependency_mode"] == "source_locked" else ["formal_fork_source_lock"]}
    except (MigrationError, SystemExit, OSError, ValueError, KeyError) as exc:
        checkpoint["failure"] = {"phase": checkpoint["phase"], "detail": str(exc)[:500]}
        save_baseline(root, recovery, checkpoint)
        return {"exit_id": "resume_required", "profile": "resume", "recovery_ref": recovery.name}


def rollback(root: Path, recovery: Path, checkpoint: dict) -> dict:
    paths = {k[5:] for k in checkpoint["preimages"] if k.startswith("repo:")}
    if "control_before" not in checkpoint or (checkpoint["phase"] != "core" and "task_after_core" not in checkpoint):
        return {"exit_id": "blocked", "reason": "recovery_missing_stable_rollback_anchors"}
    if control_token(checkpoint) != checkpoint["control_before"]:
        return {"exit_id": "blocked", "reason": "control_work_since_migration"}
    if "task_after_core" in checkpoint and task_token(root, checkpoint) != checkpoint["task_after_core"]:
        return {"exit_id": "blocked", "reason": "task_work_since_core_migration"}
    if "baseline" not in checkpoint or current_baseline(root, checkpoint) != checkpoint["baseline"]:
        return {"exit_id": "blocked", "reason": "managed_or_control_work_since_migration"}
    before = checkpoint["preimages"].get("repo:AGENTS.md")
    if before:
        current = state(relative_file(root, "AGENTS.md"))
        old = {key: before[key] for key in ("sha256", "mode")}
        if current != old:
            module = installer(source_root(Path(__file__).resolve().parent.parent))
            if not any(current == proposal[0] for proposal in agents_migration_projections(recovery, before, module, checkpoint)):
                return {"exit_id": "blocked", "reason": "business_work_since_migration"}
    plan = checkpoint["plan"]
    if any(row["action"] == "preserve" for row in plan.get("guru_decisions", [])):
        module = installer(source_root(Path(__file__).resolve().parent.parent))
        for path, canonical in required_reconciliations(root, module, plan).items():
            before = checkpoint["preimages"]["repo:" + path]
            current = state(relative_file(root, path))
            old = {key: before[key] for key in ("sha256", "mode")}
            proposal = state(canonical)
            # Consuming .new retains the preimage mode; preset application may
            # apply the canonical source mode. Neither accepts unrelated edits.
            if current != old and not (current["sha256"] == proposal["sha256"]
                                       and current["mode"] in {old["mode"], proposal["mode"]}):
                return {"exit_id": "blocked", "reason": "business_work_since_migration"}
    business = migration_business_state(root, recovery, checkpoint)
    # Existing backups may have recorded the preset block as business_after.
    # The fixed before token, exact managed baseline and preimage projection
    # suffice; refreshing after never makes newer user work rollback eligible.
    if business != checkpoint["business_before"]:
        return {"exit_id": "blocked", "reason": "business_work_since_migration"}
    restore(root, recovery, checkpoint)
    if current_baseline(root, checkpoint) != {k: {"sha256": v["sha256"], "mode": v["mode"]} for k, v in checkpoint["preimages"].items()}:
        raise MigrationError("Restored bytes or modes do not match the preimage")
    shutil.rmtree(recovery)
    return {"exit_id": "rolled_back", "installed_version": checkpoint["old_installation"]["guru"]}


def run(package_root: Path, metadata: dict, argv: list[str]) -> dict:
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--root", required=True)
    parser.add_argument("--input", required=True)
    parser.add_argument("--plan")
    parser.add_argument("--fork")
    args = parser.parse_args(argv)
    root = Path(args.root).resolve()
    public = read_json(args.input, "input")
    profile = public.get("profile")
    delivery_profile = profile in ("delivery_upgrade", "delivery_resume", "delivery_rollback")
    if profile not in ("initial_upgrade", "resume", "rollback") and not delivery_profile:
        raise CommandError("schema_mismatch", "input.profile", "Use a declared upgrade input profile")
    validate_json(public, package_root / f"schemas/public-{profile}-input.schema.json", "input")
    plan = read_json(args.plan, "plan") if args.plan else None
    if plan is not None:
        if delivery_profile:
            validate_json(plan, package_root / "schemas/private-delivery-plan.schema.json", "plan")
        else:
            validate_plan(package_root, plan)
    fork = Path(args.fork).resolve() if args.fork else None
    try:
        if delivery_profile:
            import delivery_upgrade
            if metadata["runtime_role"] == "preview":
                if profile != "delivery_upgrade":
                    raise MigrationError("Delivery recovery consumes its original checkpoint; preview initial delivery_upgrade")
                return delivery_upgrade.preview(package_root, root, public, plan, fork)
            if profile == "delivery_upgrade":
                if plan is None or fork is None:
                    raise MigrationError("Delivery upgrade requires the frozen Plan2/private plan and installed CLI/Core")
                recovery, checkpoint = delivery_upgrade.begin(package_root, root, public, plan, fork)
                result = delivery_upgrade.resume(package_root, root, recovery, checkpoint)
            else:
                recovery = Path(git(root, "rev-parse", "--absolute-git-dir")) / "guru-team/install-upgrade" / public["recovery_ref"]
                checkpoint = json.loads((recovery / "checkpoint.json").read_text())
                validate_json(checkpoint, package_root / "schemas/private-delivery-recovery.schema.json", "recovery")
                result = (delivery_upgrade.rollback(root, recovery, checkpoint) if profile == "delivery_rollback"
                          else delivery_upgrade.resume(package_root, root, recovery, checkpoint, plan))
            validate_json(result, package_root / f"schemas/public-{result['exit_id']}-output.schema.json", "output")
            return result
        # Existing private Plan1 functions remain historical consumers. They
        # cannot be selected as a runtime fallback by the Delivery installation.
        workflow = source_root(package_root) / "trellis/workflows/guru-team/workflow.md"
        if workflow.is_file() and "[trellis-runtime-contract]" in workflow.read_text():
            raise MigrationError("Historical Plan1 input cannot switch a Delivery installation; use delivery_upgrade/resume/rollback")
        if metadata["runtime_role"] == "preview":
            return preview(package_root, root, public, plan, fork)
        if profile == "initial_upgrade":
            if plan is None or fork is None:
                raise MigrationError("Initial execution requires the reviewed private plan and fixed Fork CLI")
            recovery, checkpoint = begin(package_root, root, public, plan, fork)
            result = resume(package_root, root, recovery, checkpoint)
        else:
            recovery = Path(git(root, "rev-parse", "--absolute-git-dir")) / "guru-team/install-upgrade" / public["recovery_ref"]
            checkpoint = json.loads((recovery / "checkpoint.json").read_text())
            validate_json(checkpoint, package_root / "schemas/private-recovery.schema.json", "recovery")
            if checkpoint["root"] != str(root):
                raise MigrationError("Recovery checkout mismatch")
            result = rollback(root, recovery, checkpoint) if profile == "rollback" else resume(package_root, root, recovery, checkpoint, plan)
        validate_json(result, package_root / f"schemas/public-{result['exit_id']}-output.schema.json", "output")
        return result
    except MigrationError as exc:
        return {"exit_id": "blocked", "reason": str(exc)}
    except (OSError, ValueError, KeyError):
        return {"exit_id": "blocked", "reason": "refresh_inventory_or_recovery_facts"}
