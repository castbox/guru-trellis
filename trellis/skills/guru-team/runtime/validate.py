from __future__ import annotations

import argparse
import ast
import json
import re
import sys
from pathlib import Path
from typing import Any

from .io import CommandError, fail, read_json_file, write_json
from .installed import (
    PLATFORM_ALLOWED_TOP_LEVEL_DIRS,
    RUNTIME_EXCLUDED_PACKAGE_ROOTS,
    SOURCE_ONLY_KERNEL_FILES,
    filter_platform_public_files,
    platform_projection_maps,
    validate_skill_installed,
)
from .schema import validate_json


INSTALLED_KERNEL_FILES = {
    "__init__.py",
    "command.py",
    "base_selection.py",
    "content_identity.py",
    "bootstrap.py",
    "bootstrap_check.py",
    "bootstrap_transport.py",
    "compat.py",
    "discovery.py",
    "installed.py",
    "io.py",
    "issue_snapshot.py",
    "git_object_batch.py",
    "git_merge.py",
    "lifecycle_helpers.py",
    "maintenance_transport.py",
    "launch.sh",
    "manage-python.sh",
    "probe.py",
    "parent_git.py",
    "python-runtime.json",
    "reviewed_content.py",
    "qualification_facts.py",
    "requirements.lock",
    "resolve-python.sh",
    "schema.py",
    "temporary-inventory.json",
    "temporary_lifecycle.py",
    "validate.py",
    "worktree_paths.py",
}
APPROVED_KERNEL_FILES = INSTALLED_KERNEL_FILES | SOURCE_ONLY_KERNEL_FILES


def _fold_string(node: ast.AST) -> str | None:
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return node.value
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
        left = _fold_string(node.left)
        right = _fold_string(node.right)
        if left is not None and right is not None:
            return left + right
    return None


def _active_rows(registry: dict[str, Any]) -> list[dict[str, Any]]:
    rows = registry.get("skills")
    if not isinstance(rows, list):
        raise CommandError("schema_mismatch", "registry.skills", "Restore the current Skill registry.")
    active = [row for row in rows if isinstance(row, dict) and row.get("state") == "active"]
    if len(active) != len({row.get("id") for row in active}):
        raise CommandError("owner_mismatch", "registry.skills", "Restore uniquely identified active packages.")
    return active


def _package_paths(root: Path, mode: str) -> tuple[Path, Path, Path, Path]:
    if mode == "source":
        skills = root / "trellis/skills/guru-team"
        return skills, skills / "registry.json", skills / "packages", skills / "runtime"
    extension = root / ".trellis/guru-team"
    skills = extension / "skills"
    return skills, skills / "registry.json", skills / "packages", extension / "runtime"


def validate_interface_contract(
    skills: Path,
    package: Path,
    row: dict[str, Any],
    interface: dict[str, Any],
) -> None:
    interface_schema_id = row.get("interface_schema_id")
    prefix = "guru-team-skill-interface-"
    if not isinstance(interface_schema_id, str) or not interface_schema_id.startswith(prefix):
        raise CommandError(
            "version_state_mismatch",
            f"{row.get('id', 'unknown')}.interface_schema_id",
            "Bind every active package to one published Interface schema id.",
        )
    version = interface_schema_id.removeprefix(prefix)
    expected_ref = f"../../schemas/skill-interface-{version}.schema.json"
    if (
        interface.get("$schema") != expected_ref
        or interface.get("schema_version") != version
        or interface.get("id") != row.get("id")
    ):
        raise CommandError(
            "version_state_mismatch",
            f"{row.get('id', 'unknown')}.interface",
            "Keep registry schema id, Interface schema reference, version and package id identical.",
        )
    schema_path = skills / f"schemas/skill-interface-{version}.schema.json"
    validate_json(interface, schema_path, f"{row['id']}.interface")

    validate_declared_handoffs(skills, package, interface)

    public_contracts = interface.get("public_contracts")
    invocation = public_contracts.get("invocation") if isinstance(public_contracts, dict) else None
    input_contract = public_contracts.get("input") if isinstance(public_contracts, dict) else None
    binding = invocation.get("input_binding") if isinstance(invocation, dict) else None
    selector = binding.get("profile_selector") if isinstance(binding, dict) else None
    if not isinstance(selector, dict):
        return
    if not isinstance(input_contract, dict) or input_contract.get("kind") != "structured_json":
        raise CommandError(
            "profile_binding_mismatch",
            f"{row['id']}.public_contracts.input",
            "Use aggregate public-input profile selection only with a structured input contract.",
        )
    selector_field = selector.get("field")
    profiles = input_contract.get("profiles")
    if not isinstance(selector_field, str) or not isinstance(profiles, list) or not profiles:
        raise CommandError(
            "profile_binding_mismatch",
            f"{row['id']}.public_contracts.invocation.input_binding.profile_selector",
            "Declare one selector field and at least one closed structured input profile.",
        )
    profile_ids = [profile.get("id") for profile in profiles if isinstance(profile, dict)]
    discriminators = [profile.get("discriminator") for profile in profiles if isinstance(profile, dict)]
    discriminator_fields = [item.get("field") for item in discriminators if isinstance(item, dict)]
    discriminator_values = [item.get("value") for item in discriminators if isinstance(item, dict)]
    if (
        len(profile_ids) != len(profiles)
        or len(discriminator_fields) != len(profiles)
        or len(discriminator_values) != len(profiles)
        or len(set(profile_ids)) != len(profiles)
        or len(set(discriminator_values)) != len(profiles)
        or set(discriminator_fields) != {selector_field}
        or profile_ids != discriminator_values
    ):
        raise CommandError(
            "profile_binding_mismatch",
            f"{row['id']}.public_contracts.input.profiles",
            "Keep profile ids and unique discriminator values identical under the declared selector field.",
        )
    aggregate_ref = input_contract.get("aggregate_schema")
    if not isinstance(aggregate_ref, dict) or not isinstance(aggregate_ref.get("path"), str):
        raise CommandError(
            "profile_binding_mismatch",
            f"{row['id']}.public_contracts.input.aggregate_schema",
            "Declare the aggregate public-input schema used by selector binding.",
        )
    aggregate_schema = read_json_file(
        package / aggregate_ref["path"], f"{row['id']}.aggregate_schema"
    )
    profile_schemas: list[dict[str, Any]] = []
    profile_examples: list[dict[str, Any]] = []
    expected_refs: list[dict[str, str]] = []
    for profile in profiles:
        profile_schema_ref = profile.get("schema")
        example_ref = profile.get("example")
        if (
            not isinstance(profile_schema_ref, dict)
            or not isinstance(profile_schema_ref.get("path"), str)
            or not isinstance(example_ref, dict)
            or not isinstance(example_ref.get("path"), str)
        ):
            raise CommandError(
                "profile_binding_mismatch",
                f"{row['id']}.public_contracts.input.profiles",
                "Bind every selected profile to one closed schema and one public example.",
            )
        profile_schema_path = package / profile_schema_ref["path"]
        profile_schema = read_json_file(profile_schema_path, f"{row['id']}.{profile['id']}.schema")
        field_contract = profile_schema.get("properties", {}).get(selector_field)
        if not isinstance(field_contract, dict) or field_contract.get("const") != profile["id"]:
            raise CommandError(
                "profile_binding_mismatch",
                f"{row['id']}.public_contracts.input.profiles.{profile['id']}.discriminator",
                "Keep the closed profile schema const identical to its public discriminator.",
            )
        example = read_json_file(package / example_ref["path"], f"{row['id']}.{profile['id']}.example")
        validate_json(example, profile_schema_path, f"{row['id']}.{profile['id']}.example")
        profile_schemas.append(profile_schema)
        profile_examples.append(example)
        expected_refs.append({"$ref": Path(profile_schema_ref["path"]).name})
    if aggregate_schema.get("oneOf") != expected_refs:
        raise CommandError(
            "profile_binding_mismatch",
            f"{row['id']}.public_contracts.input.aggregate_schema",
            "Keep the aggregate oneOf in the exact declared profile order with package-local schema refs.",
        )
    resolved_aggregate = dict(aggregate_schema)
    resolved_aggregate["oneOf"] = profile_schemas
    try:
        from jsonschema import Draft202012Validator
    except ImportError as exc:
        raise CommandError(
            "runtime_dependency_missing",
            f"{row['id']}.public_contracts.input.aggregate_schema",
            "Install the Python jsonschema dependency.",
        ) from exc
    for profile, example in zip(profiles, profile_examples, strict=True):
        errors = list(Draft202012Validator(resolved_aggregate).iter_errors(example))
        if errors:
            raise CommandError(
                "schema_mismatch",
                f"{row['id']}.{profile['id']}.aggregate_example",
                "Repair the public example to match exactly one aggregate profile schema.",
            )


def validate_declared_handoffs(skills: Path, package: Path, interface: dict[str, Any]) -> None:
    """Validate fixed public declarations; AI still supplies authoring content."""
    from .discovery import call_local_public_input, select_authoring_profile
    contracts = interface.get("public_contracts", {})
    if contracts.get("invocation", {}).get("call_local", {}).get("public_input"):
        call_local_public_input(package, interface)
    for consumer in contracts.get("consumer_inputs", []):
        contract = consumer.get("contract", {})
        if contract.get("kind") not in {"skill_call_local_input", "skill_input_authoring_seed"}:
            continue
        target_path = skills / contract["interface_path"]
        target = read_json_file(target_path, "consumer.interface")
        if contract["kind"] == "skill_call_local_input":
            assets = call_local_public_input(target_path.parent, target)
            for projection in contracts["projections"]:
                if projection["consumer_input_id"] != consumer["id"]:
                    continue
                output = next(row for row in contracts["outputs"] if row["exit_id"] == projection["exit_id"])
                example = read_json_file(package / output["example"]["path"], "producer.example")
                projected = {row["target"]: example[row["source"]] for row in projection.get("mappings", []) if row["source"] in example}
                validate_json(projected, assets["schema"], "consumer.call_local.public_input")
            continue
        if "authoring_profiles" not in contract:
            continue
        rows = contract["authoring_profiles"]
        ids = [row["profile_id"] for row in rows]
        if len(ids) != len(set(ids)):
            raise CommandError("profile_binding_mismatch", "consumer.authoring_profiles", "Declare each target authoring profile exactly once.")
        profiles = {row["id"]: row for row in target["public_contracts"]["input"]["profiles"]}
        for row in rows:
            if row["profile_id"] not in profiles:
                raise CommandError("profile_binding_mismatch", "consumer.authoring_profiles", "Use an actual target-owned public input profile.")
            seed = set(row["seed_fields"])
            for variant in (row, *row.get("alternate_authoring", [])):
                if seed & set(variant["authoring_fields"]):
                    raise CommandError("profile_binding_mismatch", "consumer.authoring_fields", "Keep transported seed and AI authoring fields separate.")
                relative = variant["authoring_example"]["path"]
                path = package / relative
                if not path.is_file():
                    path = target_path.parent / relative
                example = read_json_file(path, "consumer.authoring_example")
                if not set(variant["authoring_fields"]).issubset(example):
                    raise CommandError("profile_binding_mismatch", "consumer.authoring_example", "Provide every declared AI authoring field in the public example.")
        for projection in contracts["projections"]:
            if projection["consumer_input_id"] != consumer["id"]:
                continue
            output = next(row for row in contracts["outputs"] if row["exit_id"] == projection["exit_id"])
            example = read_json_file(package / output["example"]["path"], "producer.example")
            row = select_authoring_profile(contract, example)
            projected = {item["target"]: example[item["source"]] for item in projection.get("mappings", []) if item["source"] in example}
            if set(projected) != set(row["seed_fields"]):
                raise CommandError("profile_binding_mismatch", "consumer.seed_fields", "Project exactly this handoff's declared seed fields.")
            for variant in (row, *row.get("alternate_authoring", [])):
                relative = variant["authoring_example"]["path"]
                path = package / relative
                if not path.is_file():
                    path = target_path.parent / relative
                authored = read_json_file(path, "consumer.authoring_example")
                authored = {key: authored[key] for key in variant["authoring_fields"]}
                profile = profiles[row["profile_id"]]
                validate_json({**projected, **authored}, target_path.parent / profile["schema"]["path"], "consumer.authored_input")


def validate_instruction_package(
    package: Path,
    row: dict[str, Any],
    interface: dict[str, Any],
    *,
    source: bool,
) -> None:
    """Validate managed assets, without evaluating an orchestration decision."""
    package_id = str(row["id"])
    if (
        row.get("interface_schema_id") != "guru-team-skill-interface-1.9"
        or row.get("workflow_integration_state") != "standalone_only"
        or row.get("supported_platforms") != ["codex"]
        or interface.get("platform_destinations") != ["codex"]
        or interface.get("name") != package_id
    ):
        raise CommandError("owner_mismatch", f"{package_id}.instruction_only", "Keep instruction-only packages Codex-only, standalone-only, and bound to Interface 1.9.")
    outputs = interface["public_contracts"]["outputs"]
    exit_ids = [item["id"] for item in interface["external_exits"]]
    output_ids = [item["exit_id"] for item in outputs]
    precondition_ids = [item["id"] for item in interface["entry_preconditions"]]
    if (
        len(set(exit_ids)) != len(exit_ids)
        or output_ids != exit_ids
        or len(set(precondition_ids)) != len(precondition_ids)
        or interface["modes"]["standalone"]["entry_precondition_ids"] != precondition_ids
    ):
        raise CommandError("owner_mismatch", f"{package_id}.contracts", "Give every declared exit one conversation output and select each entry precondition exactly once.")
    allowed_roots = {"references", "agents"} | ({"tests"} if source else set())
    for path in package.rglob("*"):
        relative = path.relative_to(package)
        if "__pycache__" in relative.parts or path.suffix in {".pyc", ".pyo"}:
            continue
        if path.is_symlink() or (
            relative.parts[0] not in allowed_roots
            and relative.as_posix() not in {"SKILL.md", "interface.json"}
        ):
            raise CommandError("contract_asset_invalid", f"{package_id}/{relative.as_posix()}", "Install instruction-only Markdown, metadata and Interface assets; keep tests source-only and omit runtime wrappers or state.")
    required = ["SKILL.md", "agents/openai.yaml", interface["public_contracts"]["input"]["contract"]]
    if source:
        required.extend(interface["tests"])
    for relative in required:
        path = package / relative
        if not path.is_file() or path.is_symlink():
            raise CommandError("missing_contract", f"{package_id}/{relative}", "Restore the declared regular package asset.")
    metadata = (package / "agents/openai.yaml").read_text(encoding="utf-8")
    policy = re.search(r"(?m)^policy:\s*\n((?:[ \t]+[^\n]*\n?)*)", metadata)
    if policy is None or not re.search(r"(?m)^  allow_implicit_invocation: false\s*$", policy.group(1)):
        raise CommandError("projection_invalid", f"{package_id}.agents/openai.yaml", "Declare the native explicit-only policy in block-mapping form.")
    source_text = (package / "SKILL.md").read_text(encoding="utf-8")
    expected_frontmatter = f"---\nname: {package_id}\ndescription: {interface['description']}\n---\n"
    if not source_text.startswith(expected_frontmatter):
        raise CommandError("owner_mismatch", f"{package_id}.frontmatter", "Keep Skill name and description byte-identical to the Interface.")


def validate(root: Path, mode: str, platform_root: Path | None = None) -> dict[str, Any]:
    skills, registry_path, packages, kernel = _package_paths(root, mode)
    registry = read_json_file(registry_path, "registry")
    active = _active_rows(registry)
    command_schema = skills / "schemas/skill-commands-1.1.schema.json"
    error_schema = skills / "schemas/skill-error-catalog.schema.json"
    commands_seen: dict[str, str] = {}
    complete = 0
    public_only = 0
    instruction_only = 0
    package_test_count = 0
    projection_platforms: set[str] = set()
    if platform_root is not None:
        manifest_path = root / ("trellis/guru-team-extension.json" if mode == "source" else ".trellis/guru-team/extension.json")
        manifest = read_json_file(manifest_path, "extension")
        extension = manifest if mode == "source" else manifest.get("extension", {})
        errors: list[str] = []
        roots, _, _ = platform_projection_maps(extension.get("public_api", {}).get("platform_capabilities", {}), errors)
        for platform, relative in roots.items():
            if platform_root.parts[-len(relative.parts):] == relative.parts:
                projection_platforms.add(platform)
        if errors or not projection_platforms:
            raise CommandError("projection_invalid", str(platform_root), "Select one declared platform Skill root from the matching extension manifest.")
    for row in active:
        package_id = row["id"]
        package = packages / package_id
        interface = read_json_file(package / "interface.json", f"{package_id}.interface")
        if platform_root is not None:
            projection = platform_root / package_id
            supported = set(row.get("supported_platforms", []))
            expected = "shared" in supported or bool(projection_platforms & supported)
            if not expected:
                if projection.exists() or projection.is_symlink():
                    raise CommandError("projection_invalid", str(projection), "Remove the package projection from a platform it does not support.")
            else:
                if not projection.is_dir() or projection.is_symlink() or not (projection / "SKILL.md").is_file():
                    raise CommandError("projection_invalid", str(projection), "Install only the declared public package projection.")
                source_files = sorted(
                    path
                    for path in package.rglob("*")
                    if path.is_file()
                    and not path.is_symlink()
                    and not {"__pycache__", ".pytest_cache"}.intersection(path.relative_to(package).parts)
                    and path.suffix not in {".pyc", ".pyo"}
                )
                if projection.is_symlink():
                    raise CommandError("projection_invalid", str(projection), "Install only the declared public package projection.")
                expected_inner = {
                    path.relative_to(package).as_posix()
                    for path in filter_platform_public_files(package, interface, source_files)
                }
                allowed_dirs = set(PLATFORM_ALLOWED_TOP_LEVEL_DIRS)
                if any(item.startswith("scripts/") for item in expected_inner):
                    allowed_dirs.add("scripts")
                actual_inner: set[str] = set()
                for path in projection.rglob("*"):
                    rel = path.relative_to(projection)
                    if {"__pycache__", ".pytest_cache"}.intersection(rel.parts):
                        continue
                    if path.is_symlink():
                        raise CommandError("projection_invalid", str(path), "Install only the declared public package projection.")
                    if path.is_dir():
                        if rel.parts[0] not in allowed_dirs or RUNTIME_EXCLUDED_PACKAGE_ROOTS.intersection(rel.parts):
                            raise CommandError("projection_invalid", str(path), "Install only the declared public package projection.")
                        continue
                    if path.is_file() and path.suffix not in {".pyc", ".pyo"}:
                        actual_inner.add(rel.as_posix())
                if actual_inner != expected_inner:
                    raise CommandError("projection_invalid", str(projection), "Install only the declared public package projection.")
                public_only += 1
        if mode == "source":
            package_test_count += sum(
                1
                for path in package.rglob("*")
                if path.is_file()
                and not path.is_symlink()
                and "tests" in path.relative_to(package).parts
            )
        validate_interface_contract(skills, package, row, interface)
        if interface.get("execution_kind") == "instruction_only":
            validate_instruction_package(package, row, interface, source=mode == "source")
            instruction_only += 1
            continue
        metadata_path = package / "commands.json"
        if not metadata_path.is_file():
            raise CommandError("missing_contract", str(metadata_path), "Restore commands.json for every command-backed package.")
        complete += 1
        metadata = read_json_file(metadata_path, f"{package_id}.commands")
        catalog = read_json_file(package / "errors/catalog.json", f"{package_id}.errors")
        validate_json(metadata, command_schema, f"{package_id}.commands")
        validate_json(catalog, error_schema, f"{package_id}.errors")
        codes = {item["code"] for item in catalog["errors"]}
        declared = {item["id"]: item["command"] for item in interface["validators"]}
        public_wrapper = str(
            interface.get("public_contracts", {})
            .get("invocation", {})
            .get("wrapper", "")
        )
        public_source = (package / public_wrapper).read_text(encoding="utf-8")
        public_commands = {
            validator["runtime_command"] for validator in interface["validators"]
            if validator["command"] == public_wrapper
            and re.search(r'(?:source|exec)\s+"[^"]+"\s+' + re.escape(validator["runtime_command"]) + r'(?:\s|$)', public_source)
        }
        if len(public_commands) != 1:
            raise CommandError("owner_mismatch", f"{package_id}.public_invocation", "Bind the public wrapper to exactly one declared runtime command.")
        actual = {item["validator_id"] for item in metadata["commands"]}
        if set(declared) != actual:
            raise CommandError("owner_mismatch", f"{package_id}.commands", "Cover every interface validator runtime_command exactly once.")
        flags_by_command = {
            command["id"]: {argument["flag"] for argument in command["arguments"]}
            for command in metadata["commands"]
        }
        for command in metadata["commands"]:
            command_id = command["id"]
            if command_id in commands_seen:
                raise CommandError("duplicate_command", command_id, "Assign each global command id to one package owner.")
            commands_seen[command_id] = package_id
            wrapper = package / declared[command["validator_id"]]
            entrypoint = package / command["entrypoint"]
            expected_stdout = "single_typed_exit" if command_id in public_commands else "intermediate_receipt"
            if command["stdout"] != expected_stdout:
                raise CommandError("schema_mismatch", f"{package_id}.{command_id}.stdout", "Classify stdout by the declared public invocation wrapper; other commands return intermediate receipts.")
            if command["owner"] != package_id or not wrapper.is_file() or not entrypoint.is_file() or wrapper.is_symlink() or entrypoint.is_symlink():
                raise CommandError("owner_mismatch", f"{package_id}.{command_id}", "Restore the declared owner, wrapper and entrypoint.")
            expected_role = "preview" if command_id.startswith("preview-") else "sync" if command_id == "sync-base" else Path(command["entrypoint"]).stem
            if command["runtime_role"] != expected_role:
                raise CommandError("owner_mismatch", f"{package_id}.{command_id}.runtime_role", "Match runtime role to the package-local entrypoint.")
            flags = flags_by_command[command_id]
            for argument in command["arguments"]:
                if argument["flag"] in argument["conflicts"] or not set(argument["conflicts"]).issubset(flags):
                    raise CommandError("schema_mismatch", f"{package_id}.{command_id}.arguments", "Declare conflicts only against other arguments of the same command.")
                for conflict in argument["conflicts"]:
                    peer = next(item for item in command["arguments"] if item["flag"] == conflict)
                    if argument["flag"] not in peer["conflicts"]:
                        raise CommandError("schema_mismatch", f"{package_id}.{command_id}.arguments", "Declare argument conflicts symmetrically.")
            wrapper_source = wrapper.read_text(encoding="utf-8")
            if not package_id.startswith("guru-example-") and not all(
                candidate in wrapper_source
                for candidate in (
                    "../../../runtime/launch.sh",
                    "../../../../runtime/launch.sh",
                )
            ):
                raise CommandError(
                    "runtime_dependency_missing",
                    f"{package_id}.{command_id}.wrapper",
                    "Resolve the shared launcher in both canonical and installed package layouts.",
                )
            if (
                declared[command["validator_id"]] == public_wrapper
                and "../../../../.trellis/guru-team/runtime/launch.sh" not in wrapper_source
            ):
                raise CommandError(
                    "runtime_dependency_missing",
                    f"{package_id}.{command_id}.wrapper",
                    "Resolve the installed shared launcher from every declared platform projection.",
                )
            if not set(command["errors"]).issubset(codes):
                raise CommandError("unknown_error", f"{package_id}.{command_id}.errors", "Declare every referenced error in the package catalog.")
            if "guru_team_trellis.py" in wrapper_source or "guru_team_trellis.py" in entrypoint.read_text(encoding="utf-8"):
                raise CommandError("legacy_dependency", f"{package_id}.{command_id}", "Remove the shared monolith dependency.")
    if mode == "source":
        # Nested production modules must be included in the actual installer
        # projection. Top-level kernel checks alone cannot prove importability.
        import runpy
        inventory_path = root / "trellis/presets/guru-team/scripts/python/skill_runtime_inventory.py"
        inventory = runpy.run_path(str(inventory_path))["SKILL_RUNTIME_KERNEL_PATHS"]
        declared_python = {path for path in inventory if path.suffix == ".py"}
        actual_python = {path.relative_to(kernel) for path in kernel.rglob("*.py")
                         if "tests" not in path.relative_to(kernel).parts
                         and "__pycache__" not in path.relative_to(kernel).parts
                         and path.relative_to(kernel).as_posix() not in SOURCE_ONLY_KERNEL_FILES}
        if declared_python != actual_python:
            raise CommandError("missing_contract", "runtime.inventory",
                               "Include every production runtime module in the installer inventory; "
                               f"omitted={sorted(str(p) for p in actual_python - declared_python)}, "
                               f"missing={sorted(str(p) for p in declared_python - actual_python)}.")
    actual_kernel_files = {
        path.name for path in kernel.iterdir()
        if path.is_file() and not path.is_symlink()
    }
    expected_kernel_files = APPROVED_KERNEL_FILES if mode == "source" else INSTALLED_KERNEL_FILES
    if actual_kernel_files != expected_kernel_files:
        unexpected = sorted(actual_kernel_files - expected_kernel_files)
        missing = sorted(expected_kernel_files - actual_kernel_files)
        raise CommandError(
            "kernel_branching",
            str(kernel),
            f"Restore the closed neutral kernel inventory; unexpected={unexpected}, missing={missing}.",
        )
    forbidden_kernel_values = {
        "guru-sync-base", "guru-clarify-requirements", "typed_exit", "profile"
    }
    forbidden_kernel_functions = {"prepare", "reviewed_base_freshness", "_reviewed_base_freshness"}
    for path in kernel.glob("*.py"):
        if path.name == "validate.py":
            continue
        source = path.read_text(encoding="utf-8")
        tree = ast.parse(source)
        folded_values = set()
        for node in ast.walk(tree):
            folded = _fold_string(node)
            if folded is not None:
                folded_values.add(folded)
        function_names = {
            node.name for node in ast.walk(tree)
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
        }
        if forbidden_kernel_values & folded_values or forbidden_kernel_functions & function_names:
            raise CommandError("kernel_branching", str(path), "Keep Skill, profile and typed-exit behavior package-local.")

    if mode == "source":
        compatibility_root = root / "trellis/workflows/guru-team/scripts/bash"
        declared_wrappers = {
            (package_id, Path(item["command"]).name)
            for package_id, interface in (
                (row["id"], read_json_file(packages / row["id"] / "interface.json", f"{row['id']}.interface"))
                for row in active
            )
            for item in interface.get("validators", [])
        }
        for wrapper in compatibility_root.glob("*.sh"):
            source = wrapper.read_text(encoding="utf-8")
            matches = set(
                re.findall(
                    r"(?:skills/guru-team|skills)/packages/(guru-[a-z0-9-]+)/scripts/([a-z0-9-]+\.sh)",
                    source,
                )
            )
            if matches and not matches.issubset(declared_wrappers):
                raise CommandError(
                    "owner_mismatch",
                    str(wrapper),
                    "Route every package compatibility wrapper to a declared active validator wrapper.",
                )
    return {
        "status": "passed",
        "mode": mode,
        "active_packages": len(active),
        "complete_package_commands": complete,
        "instruction_only_packages": instruction_only,
        "public_projections": public_only,
        "commands": len(commands_seen),
        "package_test_count": package_test_count,
    }


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Validate Guru Team package-local command ownership.")
    parser.add_argument("--root", default=".")
    parser.add_argument("--mode", required=True, choices=("source", "installed"))
    parser.add_argument("--platform-root")
    parser.add_argument("--json", action="store_true")
    try:
        args = parser.parse_args(argv)
        root = Path(args.root).resolve()
        if args.mode == "installed":
            result = validate_skill_installed(
                root,
                root / ".trellis/guru-team/skills",
                root / ".trellis/workflow.md",
                root / ".trellis/guru-team/extension.json",
            )
        else:
            result = validate(root, args.mode, Path(args.platform_root).resolve() if args.platform_root else None)
        write_json(result)
        return 0 if result.get("status") == "passed" else 2
    except CommandError as exc:
        return fail(exc)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
