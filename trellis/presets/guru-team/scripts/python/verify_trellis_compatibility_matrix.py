#!/usr/bin/env python3
"""Run and validate the live-manifest-derived Trellis compatibility matrix.

The matrix runner deliberately keeps semantic release judgment outside this
module.  It executes the deterministic platform/scenario cells and emits a
compact capability projection that the owning AI can review for migration
losses.  Full command logs and temporary checkout paths stay below the caller's
explicit work root and never become repository artifacts.
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import os
import re
import shutil
import stat
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path
from typing import Any, Iterable, Mapping, Sequence
from urllib.parse import urlsplit


SCRIPT_ROOT = Path(__file__).resolve().parent
if str(SCRIPT_ROOT) not in sys.path:
    sys.path.insert(0, str(SCRIPT_ROOT))

from compatibility_matrix_errors import (
    MatrixError,
    _stable_command_label,
    command_timeout_seconds,
    matrix_failure_payload,
)
from compatibility_matrix_support import (
    _canonical_json,
    _digest,
    _executable_projection,
    _installed_mode_declarations,
    _managed_asset_executable,
    _sorted_strings,
)
from compatibility_platform_inventory import (
    SCENARIOS,
    build_matrix,
    derive_platform_inventory,
    platform_init_flag,
    platform_skill_roots,
)
from guru_platform_inventory import PLATFORM_BY_FLAG, PLATFORM_FLAGS
from verify_native_platform_load import NativeLoadError, verify_native_platform_load


SCHEMA_VERSION = "1.0"
SHARED_PLATFORM = "shared"
PLATFORM_PATH_RE = re.compile(r"^\.(claude|codex|cursor|opencode)/")
SHA256_RE = re.compile(r"[0-9a-f]{64}")
VERSION_RE = re.compile(r"^\s*([0-9]+\.[0-9]+\.[0-9]+(?:-[0-9A-Za-z.-]+)?(?:\+[0-9A-Za-z.-]+)?)\s*$", re.MULTILINE)
SIDECAR_SUFFIXES = (".new", ".bak")
DEFAULT_BEFORE_TAG = "v0.6.5-guru.10"
DEFAULT_BEFORE_CLI = "0.6.5"
DEFAULT_TARGET_CLI = "0.6.17"
EXCLUDED_BUILT_TEMPLATE_NAMES = {
    "__pycache__",
    ".DS_Store",
    "init_developer.py",
    "get_developer.py",
    "add_session.py",
}
EXCLUDED_BUILT_TEMPLATE_SUFFIXES = {".pyc", ".pyo", ".ts"}
def _load_json(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise MatrixError(f"cannot read JSON {path}: {exc}") from exc


def _require_dict(value: Any, label: str) -> dict[str, Any]:
    if not isinstance(value, dict):
        raise MatrixError(f"{label} must be an object")
    return value


def _require_string_list(value: Any, label: str) -> list[str]:
    if not isinstance(value, list) or not all(
        isinstance(item, str) and item for item in value
    ):
        raise MatrixError(f"{label} must be a non-empty-string array")
    return value


def _shared_applicable_eval_case_ids(
    declared_cases: list[Any], skill_id: str
) -> list[str]:
    expected: list[str] = []
    for index, row in enumerate(declared_cases):
        if not isinstance(row, dict) or not isinstance(row.get("id"), str):
            raise MatrixError(
                f"installed {skill_id} eval case {index} has no valid id"
            )
        mode = row.get("native_execution_mode", "post_owner")
        if mode != "semantic_authoring" or row.get("native_execution_adapter") == "shared":
            expected.append(row["id"])
    if len(expected) != len(set(expected)):
        raise MatrixError(f"installed {skill_id} eval corpus has duplicate applicable case ids")
    return expected


def _assert_shared_eval_case_identity(
    skill_id: str, declared_cases: list[Any], actual_cases: Any
) -> list[str]:
    expected = _shared_applicable_eval_case_ids(declared_cases, skill_id)
    if not isinstance(actual_cases, list):
        raise MatrixError(f"installed {skill_id} profile eval cases must be an array")
    actual: list[str] = []
    for index, row in enumerate(actual_cases):
        if not isinstance(row, dict) or not isinstance(row.get("case_id"), str):
            raise MatrixError(
                f"installed {skill_id} eval result case {index} has no valid case_id"
            )
        actual.append(row["case_id"])
    if len(actual) != len(set(actual)) or sorted(actual) != sorted(expected):
        raise MatrixError(
            f"installed {skill_id} shared eval case identity mismatch: "
            f"expected={sorted(expected)}, actual={sorted(actual)}"
        )
    return expected


def _platforms_from_paths(values: Iterable[str]) -> set[str]:
    platforms: set[str] = set()
    for value in values:
        matched = PLATFORM_PATH_RE.match(value)
        if matched:
            platforms.add(matched.group(1))
    return platforms


def _predecessor_seed_platform(
    predecessor_extension: Mapping[str, Any], target_platform: str
) -> str:
    public_api = _require_dict(
        predecessor_extension.get("public_api"), "predecessor public_api"
    )
    managed_paths = _require_string_list(
        public_api.get("managed_paths"), "predecessor public_api.managed_paths"
    )
    supported = _platforms_from_paths(managed_paths)
    if target_platform in supported:
        return target_platform
    for fallback in ("codex", "cursor", "claude"):
        if fallback in supported:
            return fallback
    raise MatrixError(
        f"predecessor has no supported seed platform for target {target_platform}"
    )


def _active_registry_rows_from(skill_root: Path) -> list[dict[str, Any]]:
    registry = _require_dict(
        _load_json(skill_root / "registry.json"),
        "skill registry",
    )
    skills = registry.get("skills")
    if not isinstance(skills, list):
        raise MatrixError("skill registry skills must be an array")
    rows: list[dict[str, Any]] = []
    for index, raw in enumerate(skills):
        row = _require_dict(raw, f"skill registry row {index}")
        if row.get("state") == "active":
            rows.append(row)
    if not rows:
        raise MatrixError("skill registry contains no active rows")
    return rows


def _active_registry_rows(repo_root: Path) -> list[dict[str, Any]]:
    return _active_registry_rows_from(repo_root / "trellis/skills/guru-team")


def _workflow_markers(
    workflow_path: Path,
    extension_root: Path,
    *,
    before_observation: bool = False,
) -> dict[str, list[str]]:
    text = workflow_path.read_text(encoding="utf-8")
    # Only an explicit before snapshot retains the original inline observation.
    # Current snapshots and previews use the same reference reader as runtime.
    if not (before_observation and "guru-routing-reference" not in text):
        reader_path = Path(__file__).resolve().parents[5] / "trellis/skills/guru-team/runtime/installed.py"
        spec = importlib.util.spec_from_file_location("guru_matrix_routing_reader", reader_path)
        if spec is None or spec.loader is None:
            raise MatrixError("matching workflow routing reader is missing")
        reader = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(reader)
        try:
            _, text = reader.read_workflow_routing(workflow_path, extension_root)
        except (OSError, ValueError) as exc:
            raise MatrixError(f"cannot read matching workflow routing reference: {exc}") from exc
    marker_pattern = re.compile(
        r"<!--\s+(guru-(?:skill-invoke|skill-exit|workflow-target|stop-target)):\s*"
        r"(\{.*?\})\s*-->",
    )
    groups: dict[str, list[str]] = {
        "skill_invokes": [],
        "skill_exits": [],
        "workflow_targets": [],
        "stop_targets": [],
    }
    mapping = {
        "guru-skill-invoke": "skill_invokes",
        "guru-skill-exit": "skill_exits",
        "guru-workflow-target": "workflow_targets",
        "guru-stop-target": "stop_targets",
    }
    for kind, raw in marker_pattern.findall(text):
        try:
            marker = json.loads(raw)
        except json.JSONDecodeError as exc:
            raise MatrixError(f"invalid workflow marker {raw}: {exc}") from exc
        groups[mapping[kind]].append(
            json.dumps(marker, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
        )
    return {key: _sorted_strings(values) for key, values in groups.items()}


def _interface_projection_from(
    skill_root: Path, row: Mapping[str, Any]
) -> dict[str, Any]:
    skill_id = str(row["id"])
    interface_path = str(row["interface"])
    interface = _require_dict(
        _load_json(skill_root / interface_path),
        f"interface {skill_id}",
    )
    public = _require_dict(interface.get("public_contracts"), f"{skill_id}.public")

    def schema_ids(values: Any) -> list[str]:
        if not isinstance(values, list):
            return []
        ids: list[str] = []
        for value in values:
            if not isinstance(value, dict):
                continue
            schema = value.get("schema")
            if isinstance(schema, dict) and isinstance(schema.get("schema_id"), str):
                ids.append(schema["schema_id"])
        return _sorted_strings(ids)

    outputs = public.get("outputs") if isinstance(public.get("outputs"), list) else []
    consumers = (
        public.get("consumer_inputs")
        if isinstance(public.get("consumer_inputs"), list)
        else []
    )
    return {
        "id": skill_id,
        "interface_schema_id": row.get("interface_schema_id"),
        "judgment_mode": interface.get("judgment_mode"),
        "workflow_route_id": row.get("workflow_route_id"),
        "platform_destinations": _sorted_strings(
            _require_string_list(
                interface.get("platform_destinations"),
                f"{skill_id}.platform_destinations",
            )
        ),
        "input_kind": _require_dict(public.get("input"), f"{skill_id}.input").get(
            "kind"
        ),
        "invocation_command": _require_dict(
            public.get("invocation"), f"{skill_id}.invocation"
        ).get("command_id"),
        "external_exits": _sorted_strings(
            str(value.get("exit_id"))
            for value in outputs
            if isinstance(value, dict) and isinstance(value.get("exit_id"), str)
        ),
        "public_output_schema_ids": schema_ids(outputs),
        "private_schema_ids": schema_ids(public.get("private_artifacts")),
        "consumers": _sorted_strings(
            json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
            for value in consumers
            if isinstance(value, dict)
        ),
    }


def _interface_projection(repo_root: Path, row: Mapping[str, Any]) -> dict[str, Any]:
    return _interface_projection_from(repo_root / "trellis/skills/guru-team", row)


def predecessor_capability_projection(repo_root: Path) -> dict[str, Any]:
    """Snapshot the immutable legacy authority without requiring current fields."""
    canonical = _require_dict(
        _load_json(repo_root / "trellis/guru-team-extension.json"),
        "predecessor extension manifest",
    )
    public_api = _require_dict(
        canonical.get("public_api"), "predecessor public_api"
    )
    managed_paths = _sorted_strings(
        _require_string_list(
            public_api.get("managed_paths"), "predecessor public_api.managed_paths"
        )
    )
    rows = _active_registry_rows(repo_root)
    projection = {
        "schema_version": SCHEMA_VERSION,
        "projection_kind": "legacy_predecessor_source",
        "extension": {
            "extension_id": canonical.get("extension_id"),
            "version": canonical.get("version"),
            "target_trellis_cli": canonical.get("target_trellis_cli"),
        },
        "distribution": {
            "platforms": sorted(_platforms_from_paths(managed_paths)),
            "managed_paths": managed_paths,
        },
        "skill_api": {
            "active_ids": sorted(str(row["id"]) for row in rows),
        },
        "workflow": _workflow_markers(
            repo_root / "trellis/workflows/guru-team/workflow.md",
            repo_root / "trellis/workflows/guru-team",
            before_observation=True,
        ),
        "task_data": {
            "artifact_contracts": _sorted_strings(
                _require_string_list(
                    public_api.get("artifact_contracts"),
                    "predecessor public_api.artifact_contracts",
                )
            )
        },
    }
    projection["projection_sha256"] = _digest(projection)
    return projection


def predecessor_installed_capability_projection(target: Path) -> dict[str, Any]:
    """Snapshot the matching installed legacy state before current update."""
    installed = _require_dict(
        _load_json(target / ".trellis/guru-team/extension.json"),
        "predecessor installed manifest",
    )
    extension = _require_dict(
        installed.get("extension"), "predecessor installed extension"
    )
    public_api = _require_dict(
        extension.get("public_api"), "predecessor installed public_api"
    )
    selected_sets = [
        _sorted_strings(
            _require_string_list(
                _require_dict(installed.get(section), f"predecessor installed {section}").get(
                    "selected_platforms"
                ),
                f"predecessor installed {section}.selected_platforms",
            )
        )
        for section in ("install", "skill_packages", "overlays")
    ]
    if not selected_sets[0] or any(
        selected != selected_sets[0] for selected in selected_sets[1:]
    ):
        raise MatrixError(
            f"predecessor installed platform declaration drift: {selected_sets}"
        )
    rows = _active_registry_rows_from(target / ".trellis/guru-team/skills")
    managed_paths = _sorted_strings(
        _require_string_list(
            public_api.get("managed_paths"),
            "predecessor installed public_api.managed_paths",
        )
    )
    projection = {
        "schema_version": SCHEMA_VERSION,
        "projection_kind": "legacy_predecessor_installed",
        "extension": {
            "extension_id": extension.get("extension_id"),
            "version": extension.get("version"),
            "target_trellis_cli": extension.get("target_trellis_cli"),
        },
        "distribution": {
            "platforms": selected_sets[0],
            "managed_paths": managed_paths,
        },
        "skill_api": {
            "active_ids": sorted(str(row["id"]) for row in rows),
        },
        "task_data": {
            "artifact_contracts": _sorted_strings(
                _require_string_list(
                    public_api.get("artifact_contracts"),
                    "predecessor installed public_api.artifact_contracts",
                )
            )
        },
    }
    projection["projection_sha256"] = _digest(projection)
    return projection


def capability_projection(repo_root: Path, *, before_observation: bool = False) -> dict[str, Any]:
    """Build a compact complete projection from current canonical authorities."""

    canonical = _require_dict(
        _load_json(repo_root / "trellis/guru-team-extension.json"),
        "canonical extension manifest",
    )
    public_api = _require_dict(canonical.get("public_api"), "public_api")
    ownership = _require_dict(
        _load_json(
            repo_root
            / "trellis/presets/guru-team/ownership/upstream-ownership.json"
        ),
        "upstream ownership",
    )
    rows = _active_registry_rows(repo_root)
    interfaces = [_interface_projection(repo_root, row) for row in rows]
    platform_inventory = derive_platform_inventory(repo_root)
    installed_manifest = _require_dict(
        _load_json(repo_root / ".trellis/guru-team/extension.json"),
        "source dogfood installed manifest",
    )
    mode_declarations = _installed_mode_declarations(installed_manifest)

    commands: list[str] = []
    companion = public_api.get("companion_scripts")
    if isinstance(companion, list):
        for row in companion:
            if isinstance(row, dict) and isinstance(row.get("id"), str):
                commands.append(row["id"])
            elif isinstance(row, str):
                commands.append(row)
    elif isinstance(companion, dict):
        commands.extend(str(key) for key in companion)

    overlay_files = []
    overlay_root = repo_root / "trellis/presets/guru-team/overlays"
    for path in sorted(item for item in overlay_root.rglob("*") if item.is_file()):
        executable = _executable_projection(path)
        overlay_files.append(
            f"{path.relative_to(repo_root).as_posix()}:{executable}"
        )

    docs_locators: list[str] = []
    for relative in (
        "docs/requirements/README.md",
        "docs/design/README.md",
        "docs/test/README.md",
        "docs/architecture/README.md",
        ".trellis/spec/docs/requirements-design-test-ssot.md",
        ".trellis/spec/architecture/baseline-usage.md",
    ):
        path = repo_root / relative
        if not path.is_file():
            raise MatrixError(f"missing Docs authority locator {relative}")
        docs_locators.append(relative)

    projection: dict[str, Any] = {
        "schema_version": SCHEMA_VERSION,
        "extension": {
            "extension_id": canonical.get("extension_id"),
            "version": canonical.get("version"),
            "target_trellis_cli": canonical.get("target_trellis_cli"),
            "requires_trellis_cli": _require_dict(
                canonical.get("requires"), "requires"
            ).get("trellis_cli"),
            "tested_trellis_cli": _sorted_strings(
                _require_string_list(
                    _require_dict(canonical.get("tested"), "tested").get(
                        "trellis_cli"
                    ),
                    "tested.trellis_cli",
                )
            ),
        },
        "distribution": {
            "platforms": platform_inventory["platforms"],
            "managed_paths": _sorted_strings(
                _require_string_list(
                    public_api.get("managed_paths"), "public_api.managed_paths"
                )
            ),
            "artifact_contracts": _sorted_strings(
                _require_string_list(
                    public_api.get("artifact_contracts"),
                    "public_api.artifact_contracts",
                )
            ),
            "platform_descriptors": _sorted_strings(
                json.dumps(row, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
                for row in ownership.get("platform_descriptors", [])
                if isinstance(row, dict)
            ),
            "derived_managed_claims": _sorted_strings(
                _require_string_list(
                    public_api.get("managed_paths"), "public_api.managed_paths"
                )
            ),
            "overlay_files_and_modes": mode_declarations[
                "overlay_files_and_modes"
            ],
            "skill_package_files_and_modes": mode_declarations[
                "skill_package_files_and_modes"
            ],
            "managed_asset_files_and_modes": mode_declarations[
                "managed_asset_files_and_modes"
            ],
            "canonical_overlay_files_and_modes": overlay_files,
        },
        "skill_api": {
            "interfaces": interfaces,
            "public_input_schema_ids": _sorted_strings(
                _require_string_list(
                    _require_dict(
                        public_api.get("skill_contracts"), "skill_contracts"
                    ).get("public_input_schema_ids"),
                    "skill_contracts.public_input_schema_ids",
                )
            ),
            "typed_output_schema_ids": _sorted_strings(
                _require_string_list(
                    _require_dict(
                        public_api.get("skill_contracts"), "skill_contracts"
                    ).get("typed_output_schema_ids"),
                    "skill_contracts.typed_output_schema_ids",
                )
            ),
            "private_artifact_schema_ids": _sorted_strings(
                _require_string_list(
                    _require_dict(
                        public_api.get("skill_contracts"), "skill_contracts"
                    ).get("private_artifact_schema_ids"),
                    "skill_contracts.private_artifact_schema_ids",
                )
            ),
            "commands": _sorted_strings(commands),
        },
        "workflow": _workflow_markers(
            repo_root / "trellis/workflows/guru-team/workflow.md",
            repo_root / "trellis/workflows/guru-team",
            before_observation=before_observation,
        ),
        "task_data": {
            "artifact_contracts": _sorted_strings(
                _require_string_list(
                    public_api.get("artifact_contracts"),
                    "public_api.artifact_contracts",
                )
            ),
            "route_ids": _sorted_strings(
                str(row.get("workflow_route_id"))
                for row in rows
                if isinstance(row.get("workflow_route_id"), str)
            ),
            "companion_commands": _sorted_strings(commands),
        },
        "docs_authority": {"locators": docs_locators},
    }
    projection["projection_sha256"] = _digest(projection)
    return projection


def installed_capability_projection(target: Path, *, before_observation: bool = False) -> dict[str, Any]:
    """Project the same semantic groups from one installed matrix cell."""

    installed = _require_dict(
        _load_json(target / ".trellis/guru-team/extension.json"),
        "installed manifest",
    )
    extension = _require_dict(installed.get("extension"), "installed extension")
    public_api = _require_dict(extension.get("public_api"), "installed public_api")
    skill_root = target / ".trellis/guru-team/skills"
    rows = _active_registry_rows_from(skill_root)
    interfaces = [_interface_projection_from(skill_root, row) for row in rows]
    selected_sets = []
    for section in ("install", "skill_packages", "overlays"):
        selected_sets.append(
            _sorted_strings(
                _require_string_list(
                    _require_dict(installed.get(section), f"installed {section}").get(
                        "selected_platforms"
                    ),
                    f"installed {section}.selected_platforms",
                )
            )
        )
    if not selected_sets[0] or any(value != selected_sets[0] for value in selected_sets[1:]):
        raise MatrixError(f"installed platform declaration drift: {selected_sets}")

    commands = public_api.get("companion_scripts")
    command_ids = (
        _sorted_strings(str(value) for value in commands)
        if isinstance(commands, list)
        else _sorted_strings(str(value) for value in commands)
        if isinstance(commands, dict)
        else []
    )
    overlays = _require_dict(installed.get("overlays"), "installed overlays")
    mode_declarations = _installed_mode_declarations(installed)
    overlay_files = _sorted_strings(
        f"{row.get('source')}:{1 if row.get('executable') else 0}"
        for row in overlays.get("files", [])
        if isinstance(row, dict)
        and isinstance(row.get("source"), str)
        and isinstance(row.get("executable"), bool)
    )
    docs_locators = []
    for relative in (
        "docs/requirements/README.md",
        "docs/design/README.md",
        "docs/test/README.md",
        "docs/architecture/README.md",
        ".trellis/spec/docs/requirements-design-test-ssot.md",
        ".trellis/spec/architecture/baseline-usage.md",
    ):
        if (target / relative).is_file():
            docs_locators.append(relative)

    skill_contracts = _require_dict(
        public_api.get("skill_contracts"), "installed skill_contracts"
    )
    projection: dict[str, Any] = {
        "schema_version": SCHEMA_VERSION,
        "extension": {
            "extension_id": extension.get("extension_id"),
            "version": extension.get("version"),
            "target_trellis_cli": extension.get("target_trellis_cli"),
            "requires_trellis_cli": _require_dict(
                extension.get("requires"), "installed requires"
            ).get("trellis_cli"),
            "tested_trellis_cli": _sorted_strings(
                _require_string_list(
                    _require_dict(extension.get("tested"), "installed tested").get(
                        "trellis_cli"
                    ),
                    "installed tested.trellis_cli",
                )
            ),
        },
        "distribution": {
            "platforms": selected_sets[0],
            "managed_paths": _sorted_strings(
                _require_string_list(
                    public_api.get("managed_paths"), "installed managed_paths"
                )
            ),
            "artifact_contracts": _sorted_strings(
                _require_string_list(
                    public_api.get("artifact_contracts"),
                    "installed artifact_contracts",
                )
            ),
            "platform_descriptors": _sorted_strings(
                json.dumps(row, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
                for row in _require_dict(
                    public_api.get("platform_capabilities"),
                    "installed platform_capabilities",
                ).get("upstream_platforms", [])
                if isinstance(row, dict)
            ),
            "derived_managed_claims": _sorted_strings(
                _require_string_list(
                    public_api.get("managed_paths"), "installed managed_paths"
                )
            ),
            "overlay_files_and_modes": mode_declarations[
                "overlay_files_and_modes"
            ],
            "skill_package_files_and_modes": mode_declarations[
                "skill_package_files_and_modes"
            ],
            "managed_asset_files_and_modes": mode_declarations[
                "managed_asset_files_and_modes"
            ],
            "canonical_overlay_files_and_modes": overlay_files,
        },
        "skill_api": {
            "interfaces": interfaces,
            "public_input_schema_ids": _sorted_strings(
                _require_string_list(
                    skill_contracts.get("public_input_schema_ids"),
                    "installed public_input_schema_ids",
                )
            ),
            "typed_output_schema_ids": _sorted_strings(
                _require_string_list(
                    skill_contracts.get("typed_output_schema_ids"),
                    "installed typed_output_schema_ids",
                )
            ),
            "private_artifact_schema_ids": _sorted_strings(
                _require_string_list(
                    skill_contracts.get("private_artifact_schema_ids"),
                    "installed private_artifact_schema_ids",
                )
            ),
            "commands": command_ids,
        },
        "workflow": _workflow_markers(
            target / ".trellis/workflow.md", target / ".trellis/guru-team",
            before_observation=before_observation,
        ),
        "task_data": {
            "artifact_contracts": _sorted_strings(
                _require_string_list(
                    public_api.get("artifact_contracts"),
                    "installed artifact_contracts",
                )
            ),
            "route_ids": _sorted_strings(
                str(row.get("workflow_route_id"))
                for row in rows
                if isinstance(row.get("workflow_route_id"), str)
            ),
            "companion_commands": command_ids,
        },
        "docs_authority": {"locators": docs_locators},
    }
    projection["projection_sha256"] = _digest(projection)
    return projection


def compare_capabilities(before: Mapping[str, Any], after: Mapping[str, Any]) -> dict[str, Any]:
    """Compare observable capabilities while isolating versioned projections.

    Distribution inventories and Skill API/schema projections are implementation
    assets. Their consistency is checked independently by the install and
    package validators; they are not observable workflow capability markers.
    """

    version_fields = (
        "version",
        "target_trellis_cli",
        "requires_trellis_cli",
        "tested_trellis_cli",
    )
    before_extension = _require_dict(before.get("extension"), "before extension")
    after_extension = _require_dict(after.get("extension"), "after extension")
    version_binding = {
        "before": {field: before_extension.get(field) for field in version_fields},
        "after": {field: after_extension.get(field) for field in version_fields},
    }
    differences: list[dict[str, Any]] = []
    additive_differences: list[dict[str, Any]] = []
    before_identity = {
        key: value for key, value in before_extension.items() if key not in version_fields
    }
    after_identity = {
        key: value for key, value in after_extension.items() if key not in version_fields
    }
    extension_identity = {
        "before": before_identity,
        "after": after_identity,
        "consistent": before_identity == after_identity,
    }
    for group in ("workflow", "task_data", "docs_authority"):
        before_group = _require_dict(before.get(group), f"before {group}")
        after_group = _require_dict(after.get(group), f"after {group}")
        missing: dict[str, Any] = {}
        added: dict[str, Any] = {}
        for field in sorted(set(before_group) | set(after_group)):
            before_value = before_group.get(field)
            after_value = after_group.get(field)
            if isinstance(before_value, list) and isinstance(after_value, list):
                missing_values = _sorted_strings(
                    str(value) for value in set(before_value) - set(after_value)
                )
                added_values = _sorted_strings(
                    str(value) for value in set(after_value) - set(before_value)
                )
                if missing_values:
                    missing[field] = missing_values
                if added_values:
                    added[field] = added_values
            elif before_value != after_value:
                if field not in before_group:
                    added[field] = after_value
                elif field not in after_group:
                    missing[field] = before_value
                else:
                    missing[field] = before_value
                    added[field] = after_value
        if missing:
            differences.append({"group": group, "missing": missing})
        if added:
            additive_differences.append({"group": group, "added": added})
    result = {
        "schema_version": SCHEMA_VERSION,
        "version_binding": version_binding,
        "extension_identity": extension_identity,
        "blocking_differences": differences,
        "additive_differences": additive_differences,
        "capabilities_preserved": not differences,
    }
    result["comparison_sha256"] = _digest(result)
    return result


def runtime_contract_projection(projection: Mapping[str, Any]) -> dict[str, Any]:
    """Select the contract that must be identical in source and installation."""

    return {
        "schema_version": projection.get("schema_version"),
        "extension": _require_dict(projection.get("extension"), "projection extension"),
        "workflow": _require_dict(projection.get("workflow"), "projection workflow"),
        "task_data": _require_dict(projection.get("task_data"), "projection task_data"),
        "docs_authority": {},
    }


def _assert_projection_consistency(
    comparison: Mapping[str, Any], projection_name: str, *, require_exact: bool = False
) -> None:
    if not comparison.get("capabilities_preserved"):
        raise MatrixError(
            f"{projection_name} capability projection changed outside version binding: "
            + json.dumps(comparison.get("blocking_differences"), ensure_ascii=False)
        )
    extension_identity = _require_dict(
        comparison.get("extension_identity"),
        f"{projection_name} extension identity",
    )
    if extension_identity.get("consistent") is not True:
        raise MatrixError(
            f"{projection_name} extension identity changed: "
            + json.dumps(extension_identity, ensure_ascii=False)
        )
    if require_exact and comparison.get("additive_differences"):
        raise MatrixError(
            f"{projection_name} projection contains unmatched current entries: "
            + json.dumps(comparison.get("additive_differences"), ensure_ascii=False)
        )
    if require_exact:
        version_binding = _require_dict(
            comparison.get("version_binding"),
            f"{projection_name} version binding",
        )
        if version_binding.get("before") != version_binding.get("after"):
            raise MatrixError(
                f"{projection_name} version binding changed: "
                + json.dumps(version_binding, ensure_ascii=False)
            )


def _run(
    argv: Sequence[str],
    *,
    cwd: Path | None = None,
    env: Mapping[str, str] | None = None,
    log: Path | None = None,
    capture: bool = False,
    input_text: str | None = None,
) -> str:
    merged_env = os.environ.copy()
    if env:
        merged_env.update(env)
    timeout = command_timeout_seconds()
    try:
        completed = subprocess.run(
            list(argv),
            cwd=str(cwd) if cwd else None,
            env=merged_env,
            text=True,
            encoding="utf-8",
            errors="strict",
            input=input_text,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
            timeout=timeout,
        )
    except subprocess.TimeoutExpired as exc:
        # TimeoutExpired retains raw bytes, possibly ending partway through a
        # character. Preserve both streams without obscuring the timeout with
        # a decoding error or claiming an ordering between the streams.
        diagnostics = f"stdout (partial):\n{exc.stdout!r}\nstderr (partial):\n{exc.stderr!r}"
        if log:
            log.write_text(diagnostics, encoding="utf-8")
        raise MatrixError(
            f"command timed out after {timeout:.3f}s: {_stable_command_label(argv)}",
            command_label=_stable_command_label(argv),
            exit_code=124,
            error_tail=(
                f"command timed out after {timeout:.3f}s\n"
                f"{diagnostics}"
            ),
        ) from exc
    output = completed.stdout or ""
    diagnostics = f"stdout:\n{output}\nstderr:\n{completed.stderr or ''}"
    if log:
        log.write_text(diagnostics, encoding="utf-8")
    if completed.returncode != 0:
        raise MatrixError(
            f"command failed ({completed.returncode}): {_stable_command_label(argv)}",
            command_label=_stable_command_label(argv),
            exit_code=completed.returncode,
            error_tail=diagnostics,
        )
    return output if capture else ""


def _git(repo: Path, *args: str, capture: bool = True) -> str:
    return _run(("git", "-C", str(repo), *args), capture=capture).strip()


def _before_tag_ref(repo_root: Path, before_tag: str) -> tuple[str, str]:
    """Return one exact tag name/ref without accepting revision expressions."""

    tag_name = before_tag.strip()
    if not tag_name or tag_name != before_tag or tag_name.startswith("refs/"):
        raise MatrixError(
            "before tag must be one exact tag name",
            command_label="git",
        )
    tag_ref = f"refs/tags/{tag_name}"
    checked = subprocess.run(
        ("git", "-C", str(repo_root), "check-ref-format", tag_ref),
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=False,
    )
    if checked.returncode != 0:
        raise MatrixError(
            f"invalid before tag name: {tag_name}",
            command_label="git",
            exit_code=checked.returncode or 2,
            error_tail=checked.stdout or f"invalid before tag name: {tag_name}",
        )
    return tag_name, tag_ref


def _local_before_tag_identity(
    repo_root: Path,
    tag_ref: str,
) -> tuple[str | None, str | None, str]:
    """Resolve the exact tag ref and its peeled commit without raising."""

    outputs: list[str] = []
    values: list[str | None] = []
    for revision in (tag_ref, f"{tag_ref}^{{commit}}"):
        resolved = subprocess.run(
            ("git", "-C", str(repo_root), "rev-parse", "--verify", revision),
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            check=False,
        )
        output = resolved.stdout or ""
        outputs.append(output)
        oid = output.strip()
        values.append(
            oid
            if resolved.returncode == 0 and re.fullmatch(r"[0-9a-f]{40}", oid)
            else None
        )
    return values[0], values[1], "".join(outputs)


def _local_before_tag_ref_exists(repo_root: Path, tag_ref: str) -> bool:
    """Return whether one exact local tag ref exists."""

    resolved = subprocess.run(
        (
            "git",
            "-C",
            str(repo_root),
            "show-ref",
            "--verify",
            "--quiet",
            tag_ref,
        ),
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=False,
    )
    if resolved.returncode == 0:
        return True
    if resolved.returncode == 1:
        return False
    raise MatrixError(
        f"failed to inspect local before tag ref: {tag_ref}",
        command_label="git",
        exit_code=resolved.returncode or 2,
        error_tail=resolved.stdout
        or f"failed to inspect local before tag ref: {tag_ref}",
    )


def resolve_before_tag(repo_root: Path, before_tag: str) -> dict[str, Any]:
    """Resolve one local before tag, fetching only that exact tag when absent."""

    tag_name, tag_ref = _before_tag_ref(repo_root, before_tag)
    local_ref_exists = _local_before_tag_ref_exists(repo_root, tag_ref)
    tag_object, commit, resolution_tail = _local_before_tag_identity(
        repo_root,
        tag_ref,
    )
    if local_ref_exists:
        if tag_object is None or commit is None:
            raise MatrixError(
                f"local before tag is not a resolvable commit: {tag_ref}",
                command_label="git",
                error_tail=resolution_tail
                or f"local before tag is not a resolvable commit: {tag_ref}",
            )
        return {
            "before_tag": tag_name,
            "before_tag_object": tag_object,
            "before_commit": commit,
            "fetch_performed": False,
        }

    _run(
        (
            "git",
            "fetch",
            "--no-tags",
            "--depth=1",
            "origin",
            f"{tag_ref}:{tag_ref}",
        ),
        cwd=repo_root,
        capture=True,
    )
    tag_object, commit, resolution_tail = _local_before_tag_identity(
        repo_root,
        tag_ref,
    )
    if tag_object is None or commit is None:
        raise MatrixError(
            f"before tag remains unavailable after exact fetch: {tag_ref}",
            command_label="git",
            error_tail=resolution_tail
            or f"before tag remains unavailable after exact fetch: {tag_ref}",
        )
    return {
        "before_tag": tag_name,
        "before_tag_object": tag_object,
        "before_commit": commit,
        "fetch_performed": True,
    }


def source_state(repo_root: Path) -> dict[str, Any]:
    """Bind one HEAD plus the exact tracked and untracked candidate delta."""

    head = _git(repo_root, "rev-parse", "HEAD")
    tracked = subprocess.run(
        ("git", "-C", str(repo_root), "diff", "--binary", "HEAD", "--"),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if tracked.returncode != 0:
        raise MatrixError(
            "cannot capture source tracked delta: "
            + tracked.stderr.decode("utf-8", errors="replace")
        )
    untracked = subprocess.run(
        (
            "git",
            "-C",
            str(repo_root),
            "ls-files",
            "--others",
            "--exclude-standard",
            "-z",
        ),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if untracked.returncode != 0:
        raise MatrixError(
            "cannot capture source untracked paths: "
            + untracked.stderr.decode("utf-8", errors="replace")
        )
    untracked_rows: list[dict[str, Any]] = []
    for raw in (item for item in untracked.stdout.split(b"\0") if item):
        relative = raw.decode("utf-8")
        path = repo_root / relative
        if path.is_symlink():
            content = os.readlink(path).encode("utf-8")
            mode = "120000"
        elif path.is_file():
            content = path.read_bytes()
            mode = "100755" if _executable_projection(path) else "100644"
        else:
            raise MatrixError(f"unsupported untracked source entry: {relative}")
        untracked_rows.append(
            {
                "path": relative,
                "mode": mode,
                "sha256": hashlib.sha256(content).hexdigest(),
            }
        )
    with tempfile.TemporaryDirectory(prefix="guru-matrix-source-index-") as directory:
        index_path = Path(directory) / "index"
        index_env = {**os.environ, "GIT_INDEX_FILE": str(index_path)}
        for argv in (
            ("git", "-C", str(repo_root), "read-tree", "HEAD"),
            ("git", "-C", str(repo_root), "add", "-A", "--", "."),
        ):
            completed = subprocess.run(
                argv,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                env=index_env,
                check=False,
            )
            if completed.returncode != 0:
                raise MatrixError(
                    "cannot build source candidate tree: "
                    + completed.stderr.decode("utf-8", errors="replace")
                )
        written = subprocess.run(
            ("git", "-C", str(repo_root), "write-tree"),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            env=index_env,
            check=False,
        )
        if written.returncode != 0:
            raise MatrixError(
                "cannot write source candidate tree: "
                + written.stderr.decode("utf-8", errors="replace")
            )
        candidate_tree = written.stdout.decode("ascii").strip()
    state: dict[str, Any] = {
        "head": head,
        "candidate_tree": candidate_tree,
        "tracked_delta_sha256": hashlib.sha256(tracked.stdout).hexdigest(),
        "untracked_files": sorted(
            untracked_rows, key=lambda row: str(row["path"]).encode("utf-8")
        ),
        "dirty": bool(tracked.stdout or untracked_rows),
    }
    state["identity_sha256"] = _digest(state)
    return state


def _parse_cli_version(output: str) -> str:
    matches = VERSION_RE.findall(output)
    if not matches:
        raise MatrixError(f"cannot parse Trellis CLI version from: {output!r}")
    return matches[-1]


def validate_fork_source(repo_root: Path, source: Path) -> dict[str, Any]:
    """Read the supplied build in place; never install or repair its source."""
    lock = _require_dict(_load_json(
        repo_root / "trellis/presets/guru-team/source/trellis-source.json"
    ), "Trellis source lock")
    parents = lock.get("parents")
    if lock.get("schema_version") != "1.0" or any(
        not isinstance(lock.get(key), str) or not lock[key]
        for key in (
            "repository",
            "commit",
            "tree",
            "cli_version",
            "package_manager",
        )
    ) or not re.fullmatch(r"[0-9a-f]{40}", lock["commit"]) or (
        not re.fullmatch(r"[0-9a-f]{40}", lock["tree"])
    ) or not isinstance(parents, list) or not parents or not all(
        isinstance(parent, str) and re.fullmatch(r"[0-9a-f]{40}", parent)
        for parent in parents
    ) or (
        type(lock.get("ci_run_id")) is not int or lock["ci_run_id"] <= 0
    ):
        raise MatrixError("invalid Trellis source lock")
    result = _validate_source_build(source, lock)
    _validate_source_ci(lock, source.resolve())
    result["ci_run_id"] = lock["ci_run_id"]
    return result


def _validate_source_ci(lock: Mapping[str, Any], source: Path) -> None:
    """Check upstream CI independently of the supplied local build evidence."""
    repository = urlsplit(lock["repository"]).path.strip("/").removesuffix(".git")
    raw = _run(("gh", "api", f"repos/{repository}/actions/runs/{lock['ci_run_id']}"),
               cwd=source, capture=True)
    try:
        run = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise MatrixError("invalid fork CI run response") from exc
    if not isinstance(run, dict) or (
        run.get("id") != lock["ci_run_id"]
        or run.get("head_sha") != lock["commit"]
        or run.get("status") != "completed"
        or run.get("conclusion") != "success"
        or not isinstance(run.get("repository"), dict)
        or run["repository"].get("full_name") != repository
    ):
        raise MatrixError("fork CI run identity/status does not match source lock")


def validate_predecessor_source(args: argparse.Namespace) -> dict[str, Any]:
    source = getattr(args, "predecessor_source", None)
    commit = getattr(args, "predecessor_commit", None)
    if source is None or not commit:
        raise MatrixError(
            "blocked: full matrix requires --predecessor-source and --predecessor-commit "
            "(TRELLIS_PREDECESSOR_SOURCE / TRELLIS_PREDECESSOR_COMMIT); no npm fallback",
            command_label="predecessor-source-validation",
        )
    if not re.fullmatch(r"[0-9a-f]{40}", commit):
        raise MatrixError("predecessor commit must be a full SHA", command_label="predecessor-source-validation")
    lock = _require_dict(_load_json(
        args.repo_root / "trellis/presets/guru-team/source/trellis-source.json"
    ), "Trellis source lock")
    return _validate_source_build(source, {
        "repository": lock["repository"], "commit": commit, "cli_version": args.before_cli,
    }, allow_flat_layout=True)


def _validate_source_build(
    source: Path, lock: Mapping[str, Any], *, allow_flat_layout: bool = False,
) -> dict[str, Any]:
    source = source.resolve()
    head = _run(("git", "rev-parse", "HEAD"), cwd=source, capture=True).strip()
    if head != lock["commit"]:
        raise MatrixError("fork source HEAD does not match source lock")
    parents = _run(
        ("git", "show", "-s", "--format=%P", "HEAD"), cwd=source, capture=True
    ).strip().split()
    tree = _run(
        ("git", "rev-parse", "HEAD^{tree}"), cwd=source, capture=True
    ).strip()
    if "parents" in lock and parents != lock["parents"]:
        raise MatrixError("fork source ordered parents do not match source lock")
    if "tree" in lock and tree != lock["tree"]:
        raise MatrixError("fork source tree does not match source lock")
    if _run(("git", "status", "--porcelain", "--untracked-files=no"),
            cwd=source, capture=True).strip():
        raise MatrixError("fork source has dirty tracked files")
    def repository_id(value: str) -> str:
        if value.startswith("git@"):
            value = "ssh://" + value.replace(":", "/", 1)
        parsed = urlsplit(value)
        return (parsed.hostname or "") + parsed.path.rstrip("/").removesuffix(".git")
    remotes = _run(("git", "remote"), cwd=source, capture=True).splitlines()
    observed = [
        _run(("git", "remote", "get-url", name), cwd=source, capture=True).strip()
        for name in remotes if name in ("origin", "upstream")
    ]
    matches = [url for url in observed if repository_id(url) == repository_id(lock["repository"])]
    if not matches:
        raise MatrixError("fork source remote does not match source lock")
    package = source / "packages/cli"
    if allow_flat_layout and not (package / "package.json").is_file():
        package = source
    version = _require_dict(_load_json(package / "package.json"), "CLI package").get("version")
    manager = _require_dict(_load_json(source / "package.json"), "workspace package").get("packageManager")
    if version != lock["cli_version"] or ("package_manager" in lock and manager != lock["package_manager"]):
        raise MatrixError("fork source version/package manager does not match source lock")
    if "ci_run_id" in lock:
        core_version = _require_dict(_load_json(source / "packages/core/package.json"),
                                     "core package").get("version")
        if core_version != version:
            raise MatrixError("fork core version does not match CLI source lock")
    build_paths = [package / "bin/trellis.js", package / "dist/cli/index.js"]
    if package != source:
        build_paths.append(source / "packages/core/dist/index.js")
    for path in build_paths:
        if not path.is_file():
            raise MatrixError(f"supplied fork build is missing: {path}")
    build_origin = package / "dist/.guru-source-commit"
    if not build_origin.is_file() or build_origin.read_text(encoding="utf-8").strip() != head:
        raise MatrixError(
            "missing or stale fork build origin; run the checkout's normal build "
            "and record HEAD in dist/.guru-source-commit only after success"
        )
    templates = package / "src/templates"
    tracked = _run(("git", "ls-files", "-z", templates.relative_to(source).as_posix()),
                   cwd=source, capture=True).split("\0")
    assets = [
        source / name
        for name in tracked
        if name
        and Path(name).name not in EXCLUDED_BUILT_TEMPLATE_NAMES
        and Path(name).suffix not in EXCLUDED_BUILT_TEMPLATE_SUFFIXES
    ]
    if not assets:
        raise MatrixError("fork source template inventory is empty")
    for path in assets:
        built = package / "dist/templates" / path.relative_to(templates)
        if not built.is_file() or path.read_bytes() != built.read_bytes():
            raise MatrixError(f"stale fork template build: {path.relative_to(templates)}")
    node = shutil.which("node")
    if not node:
        raise MatrixError("node is required for the supplied fork build")
    command = (node, str(package / "bin/trellis.js"))
    actual = _assert_version(command, version, {})
    return {"schema_version": "1.0", "repository": f"https://{repository_id(matches[0])}.git", "commit": head,
            "parents": parents, "tree": tree,
            "cli_version": actual, "package_manager": manager,
            "command": list(command), "template_count": len(assets)}


def _assert_version(binary: Sequence[str], expected: str, env: Mapping[str, str]) -> str:
    actual = _parse_cli_version(_run((*binary, "--version"), env=env, capture=True))
    if actual != expected:
        raise MatrixError(f"Trellis CLI version mismatch: expected {expected}, got {actual}")
    return actual


def _init_git_repo(target: Path) -> None:
    target.mkdir(parents=True)
    _run(("git", "init", "-q"), cwd=target)
    _run(("git", "config", "user.name", "Guru Team Compatibility Matrix"), cwd=target)
    _run(
        ("git", "config", "user.email", "guru-team-matrix@example.invalid"), cwd=target
    )
    _run(("git", "branch", "-M", "main"), cwd=target)
    (target / ".throwaway-baseline").write_text("compatibility matrix baseline\n")
    for domain in ("requirements", "design", "test", "architecture"):
        readme = target / "docs" / domain / "README.md"
        readme.parent.mkdir(parents=True, exist_ok=True)
        readme.write_text(
            f"# Matrix {domain.title()} Authority\n\n"
            f"This exact business-owned {domain} authority must survive install and update.\n",
            encoding="utf-8",
        )
        versioned = (
            target
            / "docs"
            / domain
            / "versions"
            / "current-business"
            / "authority.md"
        )
        versioned.parent.mkdir(parents=True, exist_ok=True)
        versioned.write_text(
            f"# Current {domain.title()} Body\n\n"
            f"This versioned business-owned {domain} body must survive install and update.\n",
            encoding="utf-8",
        )
    _run(("git", "add", ".throwaway-baseline", "docs"), cwd=target)
    _run(("git", "commit", "-q", "-m", "chore: initialize compatibility cell"), cwd=target)


def _export_git_tree(repo_root: Path, ref: str, destination: Path, archive: Path) -> None:
    with archive.open("wb") as stream:
        completed = subprocess.run(
            ("git", "-C", str(repo_root), "archive", "--format=tar", ref),
            stdout=stream,
            stderr=subprocess.PIPE,
            check=False,
        )
    if completed.returncode != 0:
        raise MatrixError(
            f"cannot export {ref}: {completed.stderr.decode('utf-8', errors='replace')}"
        )
    destination.mkdir(parents=True)
    with tarfile.open(archive) as bundle:
        bundle.extractall(destination)


def _apply_preset(
    source_root: Path,
    target: Path,
    platform: str,
    log: Path,
    *,
    previous_root: Path | None = None,
) -> dict[str, Any]:
    argv = (
        sys.executable,
        str(
            source_root
            / "trellis/presets/guru-team/scripts/python/apply_guru_team_trellis_preset.py"
        ),
        "--repo",
        str(target),
        "--platform",
        platform,
    )

    def invoke() -> tuple[int, str, dict[str, Any]]:
        completed = subprocess.run(
            argv,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            check=False,
        )
        output = completed.stdout or ""
        try:
            payload = _require_dict(json.loads(output), "preset result")
        except (json.JSONDecodeError, MatrixError) as exc:
            raise MatrixError(
                f"preset returned invalid JSON: {output[-4000:]}",
                command_label=_stable_command_label(argv),
                exit_code=completed.returncode,
                error_tail=output,
            ) from exc
        return completed.returncode, output, payload

    returncode, output, payload = invoke()
    log.write_text(output, encoding="utf-8")
    if returncode == 0:
        if payload.get("status") != "ok" or _sidecars(target):
            raise MatrixError("preset success did not produce a sidecar-free ok result")
        return {"status": "passed", "reconciled_backups": []}
    if returncode != 2 or previous_root is None or payload.get("status") != "conflict":
        raise MatrixError(
            f"preset apply failed ({returncode}): {output[-4000:]}",
            command_label=_stable_command_label(argv),
            exit_code=returncode,
            error_tail=output,
        )

    skill_packages = _require_dict(
        payload.get("skill_packages"), "preset skill_packages"
    )
    overlays = _require_dict(payload.get("overlays"), "preset overlays")
    declared_sidecars = _sorted_strings(
        path
        for paths in (
            _require_string_list(payload.get("new_copies"), "preset new copies"),
            _require_string_list(
                payload.get("managed_backups"), "preset managed backups"
            ),
            _require_string_list(
                skill_packages.get("sidecars"), "preset skill package sidecars"
            ),
            _require_string_list(
                overlays.get("sidecars"), "preset overlay sidecars"
            ),
        )
        for path in paths
        if Path(path).suffix in SIDECAR_SUFFIXES
    )
    actual_sidecars = _sidecars(target)
    if declared_sidecars != actual_sidecars:
        raise MatrixError(
            "preset sidecar inventory does not match the installed repository"
        )

    reconciled: list[str] = []
    for relative in actual_sidecars:
        relative_path = Path(relative)
        if (
            relative_path.is_absolute()
            or ".." in relative_path.parts
            or relative_path.suffix != ".bak"
        ):
            raise MatrixError(f"unexpected preset migration sidecar: {relative}")
        current_relative = Path(relative.removesuffix(".bak"))
        backup = target / relative_path
        current = target / current_relative
        previous = previous_root / current_relative
        candidate = source_root / current_relative
        for label, path in (
            ("backup", backup),
            ("current", current),
            ("previous", previous),
            ("candidate", candidate),
        ):
            if path.is_symlink() or not path.is_file():
                raise MatrixError(
                    f"preset migration {label} is unavailable for {relative}"
                )
        if backup.read_bytes() != previous.read_bytes():
            raise MatrixError(
                f"preset backup is not the immutable before-state for {relative}"
            )
        if current.read_bytes() != candidate.read_bytes():
            raise MatrixError(
                f"preset current file is not the candidate projection for {relative}"
            )
        backup.unlink()
        reconciled.append(relative)

    returncode, second_output, second_payload = invoke()
    log.write_text(
        output + "\n--- reconciled known upgrade backups ---\n" + second_output,
        encoding="utf-8",
    )
    if (
        returncode != 0
        or second_payload.get("status") != "ok"
        or _sidecars(target)
    ):
        raise MatrixError(
            f"preset reapply did not converge after known backup migration: "
            f"{second_output[-4000:]}"
        )
    return {
        "status": "passed",
        "reconciled_backups": _sorted_strings(reconciled),
    }


def _prepare_clean_candidate_source(source_root: Path, destination: Path) -> Path:
    source_root = source_root.resolve()
    destination.mkdir()

    def ignore(directory: str, names: list[str]) -> set[str]:
        relative = Path(directory).resolve().relative_to(source_root)
        ignored = {
            name
            for name in names
            if name == "__pycache__" or name.endswith((".pyc", ".pyo"))
        }
        if relative == Path(".trellis"):
            ignored.update(
                name
                for name in names
                if name in {".developer", ".runtime", "agent-traces", "tasks", "workspace"}
                or name.startswith(".backup-")
            )
        return ignored

    for source in sorted(source_root.iterdir(), key=lambda item: item.name):
        if source.name == ".git":
            continue
        target = destination / source.name
        if source.is_dir():
            shutil.copytree(source, target, ignore=ignore)
        else:
            shutil.copy2(source, target)
    _run(("git", "init", "-q", "-b", "main", str(destination)))
    _run(("git", "config", "user.name", "Guru Team Matrix"), cwd=destination)
    _run(
        ("git", "config", "user.email", "guru-team-matrix@example.invalid"),
        cwd=destination,
    )
    _run(
        (
            "git",
            "remote",
            "add",
            "origin",
            "https://github.com/castbox/guru-trellis.git",
        ),
        cwd=destination,
    )
    _run(("git", "add", "."), cwd=destination)
    _run(
        ("git", "commit", "-q", "-m", "chore: stage clean matrix candidate"),
        cwd=destination,
    )
    if _git(destination, "status", "--porcelain"):
        raise MatrixError("clean candidate source preparation left a dirty tree")
    return destination


def _workflow_source_requires_local_sample(repo_root: Path, workflow_source: str) -> bool:
    if workflow_source not in {
        "gh:castbox/guru-trellis/trellis",
        "gh:castbox/guru-trellis/trellis#main",
    }:
        return False
    current_branch = _git(repo_root, "branch", "--show-current")
    dirty = _git(
        repo_root,
        "status",
        "--short",
        "--",
        "trellis/index.json",
        "trellis/workflows/guru-team/workflow.md",
    )
    return current_branch != "main" or bool(dirty)


def _install_workflow(
    target: Path,
    binary: Sequence[str],
    env: Mapping[str, str],
    platform: str,
    workflow_source: str,
    repo_root: Path,
    allow_local_sample: bool,
    cli_version: str,
    log: Path,
) -> bool:
    local_sample = _workflow_source_requires_local_sample(repo_root, workflow_source)
    if local_sample and not allow_local_sample:
        raise MatrixError(
            "candidate workflow is not addressable through the configured marketplace; "
            "push an exact ref or set TRELLIS_ALLOW_PUBLIC_MARKETPLACE_SAMPLE=1 and "
            "report the unpublished local-sample boundary"
        )
    workflow_arguments = ("--workflow", "guru-team", "--workflow-source", workflow_source)
    _run(
        (
            *binary,
            "init",
            "-y",
            platform_init_flag(platform),
            *workflow_arguments,
        ),
        cwd=target,
        env=env,
        log=log,
    )
    if local_sample:
        shutil.copyfile(
            repo_root / "trellis/workflows/guru-team/workflow.md",
            target / ".trellis/workflow.md",
        )
    return local_sample


def _preview_and_switch_workflow(
    target: Path,
    binary: Sequence[str],
    env: Mapping[str, str],
    workflow_source: str,
    repo_root: Path,
    expected_managed_workflow: Path,
    local_sample: bool,
    work_root: Path,
) -> None:
    workflow = target / ".trellis/workflow.md"
    sidecar = target / ".trellis/workflow.md.new"
    backup = target / ".trellis/workflow.md.bak"
    if (
        sidecar.exists()
        or sidecar.is_symlink()
        or backup.exists()
        or backup.is_symlink()
    ):
        raise MatrixError("workflow switch found an unresolved .new/.bak sidecar")
    if not workflow.is_file() or workflow.is_symlink():
        raise MatrixError("managed workflow is missing or not a regular file")
    if (
        not expected_managed_workflow.is_file()
        or expected_managed_workflow.is_symlink()
        or workflow.read_bytes() != expected_managed_workflow.read_bytes()
    ):
        raise MatrixError("current workflow is not the expected managed before-candidate")
    managed_before = workflow.read_bytes()
    if local_sample:
        shutil.copyfile(
            repo_root / "trellis/workflows/guru-team/workflow.md",
            sidecar,
        )
    else:
        _run(
            (
                *binary,
                "workflow",
                "--marketplace",
                workflow_source,
                "--template",
                "guru-team",
                "--create-new",
            ),
            cwd=target,
            env=env,
            log=work_root / "workflow-preview.log",
        )
    if not sidecar.is_file() or sidecar.is_symlink():
        raise MatrixError("workflow preview did not create .trellis/workflow.md.new")
    preview = sidecar.read_bytes()
    if not preview:
        raise MatrixError("workflow preview candidate is empty")
    if workflow.read_bytes() != managed_before:
        raise MatrixError("current workflow changed while validating the preview")
    if not local_sample:
        expected_candidate = repo_root / "trellis/workflows/guru-team/workflow.md"
        if (
            not expected_candidate.is_file()
            or preview != expected_candidate.read_bytes()
        ):
            raise MatrixError("workflow preview does not match the expected marketplace candidate")
    elif not any(_workflow_markers(sidecar, repo_root / "trellis/workflows/guru-team").values()):
        raise MatrixError("workflow preview has no Guru Team workflow markers")
    if local_sample:
        shutil.copyfile(sidecar, workflow)
        sidecar.unlink()
    else:
        sidecar.unlink()
        _run(
            (
                *binary,
                "workflow",
                "--marketplace",
                workflow_source,
                "--template",
                "guru-team",
                "--force",
            ),
            cwd=target,
            env=env,
            log=work_root / "workflow-switch.log",
        )
    if workflow.read_bytes() != preview:
        raise MatrixError("active workflow does not match the validated preview candidate")
    if sidecar.exists() or backup.exists():
        raise MatrixError("workflow switch left an unresolved .new/.bak sidecar")


def _sidecars(target: Path) -> list[str]:
    return _sorted_strings(
        path.relative_to(target).as_posix()
        for path in target.rglob("*")
        if path.is_file() and path.suffix in SIDECAR_SUFFIXES
    )


def _assert_installed_file_modes(
    target: Path, installed: Mapping[str, Any], source_root: Path
) -> None:
    skill_packages = _require_dict(installed.get("skill_packages"), "skill_packages")
    files = skill_packages.get("files")
    if not isinstance(files, list) or not files:
        raise MatrixError("installed skill package file inventory is empty")
    for index, raw in enumerate(files):
        row = _require_dict(raw, f"skill_packages.files[{index}]")
        relative = row.get("path")
        executable = row.get("executable")
        if not isinstance(relative, str) or not isinstance(executable, bool):
            raise MatrixError(f"invalid installed file row {index}")
        path = target / relative
        if not path.is_file():
            raise MatrixError(f"missing installed managed file {relative}")
        actual = bool(path.stat().st_mode & stat.S_IXUSR)
        if actual is not executable:
            raise MatrixError(
                f"installed executable mode mismatch for {relative}: "
                f"expected {executable}, got {actual}"
            )
    overlays = _require_dict(installed.get("overlays"), "overlays")
    overlay_files = overlays.get("files")
    if not isinstance(overlay_files, list) or not overlay_files:
        raise MatrixError("installed overlay file inventory is empty")
    for index, raw in enumerate(overlay_files):
        row = _require_dict(raw, f"overlays.files[{index}]")
        relative = row.get("path")
        source = row.get("source")
        executable = row.get("executable")
        if (
            not isinstance(relative, str)
            or not isinstance(source, str)
            or not isinstance(executable, bool)
        ):
            raise MatrixError(f"invalid installed overlay row {index}")
        target_path = target / relative
        source_path = source_root / source
        if not target_path.is_file() or not source_path.is_file():
            raise MatrixError(f"missing overlay source/target for {relative}")
        if target_path.read_bytes() != source_path.read_bytes():
            raise MatrixError(f"overlay byte drift for {relative}")
        actual = bool(target_path.stat().st_mode & stat.S_IXUSR)
        if actual is not executable:
            raise MatrixError(f"overlay executable mode mismatch for {relative}")

    install = _require_dict(installed.get("install"), "install")
    managed_assets = _require_string_list(
        install.get("managed_assets"), "install.managed_assets"
    )
    managed_hashes = _require_dict(
        install.get("managed_asset_hashes"), "install.managed_asset_hashes"
    )
    if not set(managed_hashes).issubset(managed_assets):
        raise MatrixError("managed asset path/hash inventory mismatch")
    for relative in managed_assets:
        target_path = target / relative
        if not target_path.is_file():
            raise MatrixError(f"missing managed asset {relative}")
        if relative in managed_hashes:
            digest = hashlib.sha256(target_path.read_bytes()).hexdigest()
            if managed_hashes[relative] != digest:
                raise MatrixError(f"managed asset digest mismatch for {relative}")
        expected_executable = _managed_asset_executable(relative)
        target_executable = bool(target_path.stat().st_mode & stat.S_IXUSR)
        if target_executable is not expected_executable:
            raise MatrixError(f"managed asset mode drift for {relative}")


def _assert_platform_projection(target: Path, platform: str) -> None:
    shared_root = target / ".agents/skills"
    selected_roots = tuple(target / root for root in platform_skill_roots(platform))
    if not shared_root.is_dir() or any(not root.is_dir() for root in selected_roots):
        raise MatrixError(f"missing shared or selected {platform} skill projection")
    shared_ids = {path.name for path in shared_root.glob("guru-*") if path.is_dir()}
    if not shared_ids:
        raise MatrixError("shared Guru skill projection is empty")
    for selected_root in selected_roots:
        selected_ids = {
            path.name for path in selected_root.glob("guru-*") if path.is_dir()
        }
        if shared_ids != selected_ids:
            raise MatrixError(
                f"shared/{platform} skill projection mismatch: "
                f"shared={sorted(shared_ids)} selected={sorted(selected_ids)}"
            )
    for root in dict.fromkeys((shared_root, *selected_roots)):
        for skill_id in sorted(shared_ids):
            package = target / ".trellis/guru-team/skills/packages" / skill_id
            interface = _require_dict(
                _load_json(package / "interface.json"),
                f"{skill_id}.interface",
            )
            public_contracts = _require_dict(
                interface.get("public_contracts"),
                f"{skill_id}.public_contracts",
            )
            invocation = _require_dict(
                public_contracts.get("invocation"),
                f"{skill_id}.public_contracts.invocation",
            )
            is_agent = invocation.get("kind") == "agent"
            entry_kind = "entrypoint" if is_agent else "wrapper"
            entry_value = invocation.get(entry_kind)
            if not isinstance(entry_value, str):
                raise MatrixError(f"{skill_id} public {entry_kind} is missing")
            entry_relative = Path(entry_value)
            if (
                entry_relative.is_absolute()
                or not entry_relative.parts
                or ".." in entry_relative.parts
            ):
                raise MatrixError(f"{skill_id} public {entry_kind} is unsafe")
            scripts = root / skill_id / "scripts"
            public_entry = root / skill_id / entry_relative
            package_entry = package / entry_relative
            if not public_entry.is_file() or (
                not is_agent and not os.access(public_entry, os.X_OK)
            ):
                requirement = (
                    "declared entrypoint" if is_agent
                    else "executable declared wrapper"
                )
                raise MatrixError(
                    f"public projection has no {requirement}: "
                    f"{public_entry.relative_to(target).as_posix()}"
                )
            if (
                not package_entry.is_file()
                or public_entry.read_bytes() != package_entry.read_bytes()
                or stat.S_IMODE(public_entry.stat().st_mode)
                != stat.S_IMODE(package_entry.stat().st_mode)
            ):
                raise MatrixError(
                    f"public projection declared-{entry_kind} drift: "
                    f"{public_entry.relative_to(target).as_posix()}"
                )
            leaked = [
                path.relative_to(target).as_posix()
                for path in scripts.rglob("*")
                if path.is_file() and path != public_entry
            ]
            if leaked:
                raise MatrixError(
                    f"platform public projection leaked private wrappers: {sorted(leaked)}"
                )
    selected_relative_roots = set(platform_skill_roots(platform)) | {Path(".agents/skills")}
    for other, descriptor in PLATFORM_BY_FLAG.items():
        if other == platform:
            continue
        for root in descriptor.skill_roots:
            if root in selected_relative_roots:
                continue
            if any((target / root).glob("guru-*")):
                raise MatrixError(f"unselected platform projection exists: {other}")


def _template_hash_state(root: Path) -> dict[str, Any]:
    template_hashes = _require_dict(
        _load_json(root / ".trellis/.template-hashes.json"), "template hashes"
    )
    if template_hashes.get("__version") != 2:
        raise MatrixError(".trellis/.template-hashes.json is not schema version 2")
    hashes = template_hashes.get("hashes")
    if not isinstance(hashes, dict) or not hashes:
        raise MatrixError("template hash inventory is empty")
    missing: list[str] = []
    mismatched: list[str] = []
    for relative, digest in hashes.items():
        if not isinstance(relative, str) or not isinstance(digest, str) or not SHA256_RE.fullmatch(digest):
            raise MatrixError(f"invalid template hash row: {relative!r}")
        path = root / relative
        if not path.is_file():
            missing.append(relative)
        elif hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            mismatched.append(relative)
    return {
        "schema_version": 2,
        "entry_count": len(hashes),
        "missing": _sorted_strings(missing),
        "mismatched": _sorted_strings(mismatched),
        "identity_sha256": _digest(hashes),
    }


def _capture_agents_preimage(target: Path) -> bytes:
    path = target / "AGENTS.md"
    if not path.is_file():
        raise MatrixError("AGENTS.md template preimage is missing")
    original = path.read_bytes()
    expected = _load_json(target / ".trellis/.template-hashes.json")["hashes"].get("AGENTS.md")
    if hashlib.sha256(original).hexdigest() != expected:
        raise MatrixError("AGENTS.md preimage does not match its original template hash")
    return original


def _known_agents_projection(target: Path, original: bytes | None) -> bool:
    from apply_guru_team_trellis_preset import render_agents_ai_first_principles

    expected = _load_json(target / ".trellis/.template-hashes.json")["hashes"].get("AGENTS.md")
    if original is None or hashlib.sha256(original).hexdigest() != expected:
        return False
    return (target / "AGENTS.md").read_bytes() == render_agents_ai_first_principles(original)


def _assert_template_hashes(
    target: Path, source_root: Path, agents_preimage: bytes | None = None,
) -> dict[str, Any]:
    target_state = _template_hash_state(target)
    if target_state["missing"]:
        raise MatrixError(
            f"template hash inventory has missing files: {target_state['missing']}"
        )
    source_state = _template_hash_state(source_root)
    allowed_mismatches = set(source_state["mismatched"]) - {"AGENTS.md"}
    known_projections = []
    if "AGENTS.md" in target_state["mismatched"]:
        if _known_agents_projection(target, agents_preimage):
            allowed_mismatches.add("AGENTS.md")
            known_projections.append("AGENTS.md")
    unknown = sorted(
        set(target_state["mismatched"]) - allowed_mismatches,
        key=lambda item: item.encode("utf-8"),
    )
    if unknown:
        raise MatrixError(f"unknown template-hash drift in isolated cell: {unknown}")
    return {
        "schema_version": 2,
        "entry_count": target_state["entry_count"],
        "matched_count": target_state["entry_count"] - len(target_state["mismatched"]),
        "preserved_local_edit_paths": target_state["mismatched"],
        "known_preset_projection_paths": known_projections,
        "unknown_drift_count": 0,
        "identity_sha256": target_state["identity_sha256"],
    }


def _docs_authority_snapshot(target: Path) -> dict[str, str]:
    docs_root = target / "docs"
    if not docs_root.is_dir():
        raise MatrixError("business repository has no Docs authority root")
    expected = {
        path.relative_to(target).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
        for path in sorted(docs_root.rglob("*"))
        if path.is_file() and not path.is_symlink()
    }
    for domain in ("requirements", "design", "test", "architecture"):
        prefix = f"docs/{domain}/"
        if not any(relative.startswith(prefix) for relative in expected):
            raise MatrixError(f"complete {domain} authority was not frozen")
        if not any(
            relative.startswith(f"{prefix}versions/") for relative in expected
        ):
            raise MatrixError(f"versioned {domain} authority was not frozen")
    return expected


def _assert_docs_authority(target: Path, expected: Mapping[str, str]) -> None:
    if not expected:
        raise MatrixError("complete Requirements/Design/Test/Architecture authority was not frozen")
    authority_bytes: list[bytes] = []
    for relative, digest in expected.items():
        path = target / relative
        if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise MatrixError(f"official update/preset changed Docs authority {relative}")
        authority_bytes.append(path.read_bytes())
    spec_root = target / ".trellis/spec"
    if not spec_root.is_dir():
        raise MatrixError("installed repository has no .trellis/spec projection")
    for path in (item for item in spec_root.rglob("*") if item.is_file()):
        if path.read_bytes() in authority_bytes:
            raise MatrixError(
                f".trellis/spec duplicated a business authority body: "
                f"{path.relative_to(target).as_posix()}"
            )


def _run_installed_smokes(
    target: Path,
    source_root: Path,
    work_root: Path,
    scenario: str,
    platform: str,
    run_cumulative_smokes: bool = True,
) -> dict[str, Any]:
    wrappers = target / ".trellis/guru-team/scripts/bash"
    _run(
        (str(wrappers / "check-skill-packages.sh"), "--root", str(target), "--json", "--mode", "installed"),
        log=work_root / "check-skill-packages.log",
    )
    try:
        native_load = verify_native_platform_load(target, platform, work_root / "native-load")
    except NativeLoadError as exc:
        raise MatrixError(str(exc), command_label="native-platform-load") from exc
    if not run_cumulative_smokes:
        return {
            "package_validator": "passed",
            "native_load": native_load,
            "cumulative_runtime_smokes": False,
            "runtime_smokes": [],
        }
    installed_profile_smokes = []
    for skill_id in (
        "guru-maintain-requirements-design-test-ssot",
        "guru-maintain-architecture-baseline",
        "guru-bootstrap-repository-ssot",
    ):
        discovery_log = work_root / f"discover-{skill_id}.log"
        discovery_output = _run(
            (
                str(wrappers / "discover-skill-contract.sh"),
                "--root",
                str(target),
                "--mode",
                "installed",
                "--skill",
                skill_id,
                "--json",
            ),
            capture=True,
            log=discovery_log,
        )
        discovery_result = _require_dict(
            json.loads(discovery_output), f"installed {skill_id} discovery result"
        )
        if discovery_result.get("status") != "ok":
            raise MatrixError(f"installed {skill_id} contract discovery did not pass")
        package = target / ".trellis/guru-team/skills/packages" / skill_id
        interface = _require_dict(_load_json(package / "interface.json"), "interface")
        public_contracts = _require_dict(
            interface.get("public_contracts"), "public_contracts"
        )
        input_contract = _require_dict(public_contracts.get("input"), "public input")
        declared_profiles = _sorted_strings(
            str(row.get("id"))
            for row in input_contract.get("profiles", [])
            if isinstance(row, dict) and isinstance(row.get("id"), str)
        )
        discovered_input = _require_dict(
            discovery_result.get("input"), f"installed {skill_id} discovery input"
        )
        discovered_profiles = _sorted_strings(
            str(row.get("id"))
            for row in discovered_input.get("profiles", [])
            if isinstance(row, dict) and isinstance(row.get("id"), str)
        )
        if discovered_profiles != declared_profiles:
            raise MatrixError(
                f"installed {skill_id} profile discovery mismatch: "
                f"declared={declared_profiles}, discovered={discovered_profiles}"
            )
        installed_profile_smokes.append(
            {
                "skill_id": skill_id,
                "platform_projection": platform,
                "profiles": discovered_profiles,
                "status": "passed",
            }
        )
    dispatcher_output = _run(
        (
            str(wrappers / "run-skill-command.sh"),
            "--package-root",
            str(target / ".trellis/guru-team/skills/packages/guru-verify-extension-installation"),
            "--validator",
            "extension_version_projection",
            "--",
            "--root",
            str(target),
        ),
        capture=True,
        log=work_root / "run-skill-command-smoke.log",
    )
    dispatcher_result = _require_dict(
        json.loads(dispatcher_output), "installed run-skill-command smoke result"
    )
    extension_result = _require_dict(
        dispatcher_result.get("result"), "installed run-skill-command smoke payload"
    )
    if _require_dict(extension_result.get("guru_team_extension"), "extension projection").get("status") != "ok":
        raise MatrixError("installed run-skill-command smoke did not verify extension projection")
    clean_source = _prepare_clean_candidate_source(
        source_root, work_root / "clean-candidate-source"
    )
    _apply_preset(
        clean_source,
        target,
        platform,
        work_root / "preset-clean-provenance.log",
    )
    # Pre-434 phase0/task-workspace/closeout transcripts require the pinned old
    # graph. Current installed behavior is covered by the runtime smokes above.
    return {
        "package_validator": "passed",
        "native_load": native_load,
        "cumulative_runtime_smokes": True,
        "installed_profiles": installed_profile_smokes,
        "runtime_smokes": [row["skill_id"] for row in installed_profile_smokes],
    }


def validate_cell(
    target: Path,
    platform: str,
    scenario: str,
    expected_cli: str,
    cli_version: str,
    source_root: Path,
    work_root: Path,
    before_cli: str = DEFAULT_BEFORE_CLI,
    run_cumulative_smokes: bool = True,
    agents_preimage: bytes | None = None,
) -> dict[str, Any]:
    if platform not in PLATFORM_BY_FLAG or scenario not in SCENARIOS:
        raise MatrixError(f"invalid cell identity: {platform}/{scenario}")
    if cli_version != expected_cli:
        raise MatrixError(f"cell CLI mismatch: expected {expected_cli}, got {cli_version}")
    project_version = (target / ".trellis/.version").read_text(encoding="utf-8").strip()
    if project_version != expected_cli:
        raise MatrixError(
            f"project .trellis/.version mismatch: expected {expected_cli}, got {project_version}"
        )
    installed = _require_dict(
        _load_json(target / ".trellis/guru-team/extension.json"), "installed manifest"
    )
    extension = _require_dict(installed.get("extension"), "installed extension")
    if extension.get("target_trellis_cli") != expected_cli:
        raise MatrixError("installed target_trellis_cli does not match exact target")
    for section in ("install", "skill_packages", "overlays"):
        selected = _require_string_list(
            _require_dict(installed.get(section), f"installed {section}").get(
                "selected_platforms"
            ),
            f"installed {section}.selected_platforms",
        )
        if selected != [platform]:
            raise MatrixError(
                f"installed {section} platform set mismatch: expected {[platform]}, got {selected}"
            )
    _assert_installed_file_modes(target, installed, source_root)
    _assert_platform_projection(target, platform)
    template_hashes = _assert_template_hashes(target, source_root, agents_preimage)
    sidecars = _sidecars(target)
    if sidecars:
        raise MatrixError(f"unresolved cell sidecars: {sidecars}")
    smokes = _run_installed_smokes(
        target,
        source_root,
        work_root,
        scenario,
        platform,
        run_cumulative_smokes,
    )
    sidecars = _sidecars(target)
    if sidecars:
        raise MatrixError(f"installed smokes left cell sidecars: {sidecars}")
    result = {
        "platform": platform,
        "scenario": scenario,
        "cli_before": before_cli if scenario == "existing" else expected_cli,
        "cli_after": cli_version,
        "project_version": project_version,
        "extension_version": extension.get("version"),
        "target_trellis_cli": extension.get("target_trellis_cli"),
        "selected_platforms": [platform],
        "shared_projection": True,
        "template_hashes": template_hashes,
        "sidecar_count": 0,
        "installed_smokes": smokes,
        "status": "passed",
    }
    return result


def _checkout_predecessor_source(repo_root: Path, before_tag: str, source_root: Path, cell_root: Path) -> None:
    _run(("git", "clone", "--shared", "--no-checkout", str(repo_root), str(source_root)),
         log=cell_root / "before-source-clone.log")
    _git(source_root, "remote", "set-url", "origin", "https://github.com/castbox/guru-trellis.git")
    _git(source_root, "checkout", "--detach", before_tag)


def _upgrade_native_bootstrap_tools(
    repo_root: Path, target: Path, fork_source: Path, source_ref: str,
    installed: Mapping[str, Any], cell_root: Path, env: Mapping[str, str],
) -> dict[str, Any]:
    """Maintain tools only; the caller already checked the fixed init fixture."""
    import base64

    runtime = repo_root / "trellis/skills/guru-team"
    sys.path.insert(0, str(runtime))
    try:
        spec = importlib.util.spec_from_file_location(
            "matrix_maintenance_transport", runtime / "runtime/maintenance_transport.py")
        transport = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(transport)
        cli = fork_source / "packages/cli"
        source = transport._invoke(cli, "source")
        candidate = source["contract"]
        descriptor = {
            "cli_package_root": str(cli), "dependency_mode": "source_locked",
            "guru_source_root": str(repo_root), "fork_source_root": str(fork_source),
            "expected_candidate": {
                "cli_version": candidate["cli_version"], "core_version": candidate["core_version"],
                "cli_digest": transport.package_digest(cli),
                "core_digest": transport.package_digest(Path(source["core_package_root"])),
            },
        }
    finally:
        sys.path.pop(0)
    package = runtime / "packages/guru-upgrade-tools"
    def save(name: str, value: Any) -> Path:
        path = cell_root / ("tools-" + name + ".json")
        path.write_text(json.dumps(value), encoding="utf-8")
        return path
    public = save("input", {"profile": "install", "source_ref": source_ref,
                            "dependency_mode": "source_locked", "checkout": str(target)})
    def call(script: str, *extra: str) -> dict[str, Any]:
        output = _run((str(package / "scripts" / script), "--root", str(target),
                       "--input", str(public), *extra), cwd=repo_root, env=env,
                      capture=True, log=cell_root / ("tools-" + script + ".log"))
        return _require_dict(json.loads(output), "tools owner output")
    preview = call("preview.sh", "--upstream-source", str(save("source", descriptor)))["result"]
    files = preview["public_tools"]["files"]
    agents = next(row for row in files if row["path"] == "AGENTS.md")
    prepare = save("prepare", {
        "upstream_source": descriptor,
        "tools_input": {"root": str(target), "workflow": {
            "action": "install", "template_id": "guru-team", "ownership": "custom",
            "provider": "gh:castbox/guru-trellis/trellis#" + source_ref,
            "content": (repo_root / "trellis/workflows/guru-team/workflow.md").read_text(),
        }, "file_decisions": [{
            "path": "AGENTS.md", "source": agents["source"], "action": "custom",
            "content": base64.b64decode(agents["source"]["content_base64"]).decode("utf-8"),
        }, *[
            {"path": row["path"], "source": row["source"], "action": "preserve"}
            for row in files
            if row["path"] != "AGENTS.md" and row["status"] == "conflict" and not row["required"]]]},
        "selected_platforms": installed["install"]["selected_platforms"], "guru_decisions": [],
    })
    frozen = save("plan", call("prepare.sh", "--plan", str(prepare))["result"]["plan"])
    result = call("invoke.sh", "--plan", str(frozen))
    save("output", result)
    if result.get("exit_id") != "tools_upgraded" or result.get("unverified"):
        raise MatrixError("original tools owner did not complete the source-locked bootstrap maintenance")
    return result


def _upgrade_bootstrap_fixture(
    repo_root: Path, target: Path, fork_source: Path, workflow_source: str,
    cell_root: Path, env: Mapping[str, str],
) -> dict[str, Any]:
    """Run the original maintenance owner for the fixed init/bootstrap scenario.

    Legacy bootstrap stays defer; native schema2 bootstrap stays unchanged. It is
    not an inventory planner for business Tasks or session restoration.
    """
    import base64
    source_ref = _git(repo_root, "rev-parse", "HEAD").strip()
    provider, _, provider_ref = workflow_source.partition("#")
    if (provider != "gh:castbox/guru-trellis/trellis"
            or _git(repo_root, "rev-parse", f"{provider_ref or 'main'}^{{commit}}").strip() != source_ref):
        raise MatrixError("existing fixture provider must resolve to the source candidate")
    package = repo_root / "trellis/skills/guru-team/packages/guru-upgrade-installation"
    def save(name: str, value: Any) -> Path:
        path = cell_root / ("upgrade-" + name + ".json")
        path.write_text(json.dumps(value), encoding="utf-8")
        return path
    installed = _load_json(target / ".trellis/guru-team/extension.json")
    public = save("input", {
        "profile": "delivery_upgrade", "target_source_ref": source_ref,
        "source_profile": "guru0.7.0-family" if installed["extension"]["version"].startswith("0.7.0") else "guru0.6-family",
    })
    fork = str(fork_source / "packages/cli/bin/trellis.js")
    def call(script: str, *extra: str) -> dict[str, Any]:
        output = _run(
            (str(package / "scripts" / script), "--root", str(target),
             "--input", str(public), "--fork", fork, *extra),
            cwd=repo_root, env=env, capture=True,
            log=cell_root / ("upgrade-" + script + ("-planned" if extra else "") + ".log"),
        )
        return _require_dict(json.loads(output), "upgrade owner output")
    preview = call("preview.sh")
    save("inventory", preview)
    facts = preview["result"]
    inventory = facts.get("inventory", {})
    workspaces = inventory.get("workspaces", [])
    if (len(workspaces) != 1 or Path(workspaces[0]["root"]).resolve() != target.resolve()
            or inventory.get("common_sessions") or workspaces[0].get("local_sessions")):
        raise MatrixError("existing fixture requires its single init workspace without sessions")
    workspace = workspaces[0]
    tasks = workspace["tasks"]
    if ([row["task_ref"] for row in tasks] != [".trellis/tasks/00-bootstrap-guidelines"]
            or inventory.get("branch_bindings")):
        raise MatrixError("existing fixture requires exactly the init-owned bootstrap Task")
    task = tasks[0]
    def raw(path: Path) -> dict[str, Any] | None:
        if not path.exists():
            return None
        content = path.read_bytes()
        return {"sha256": hashlib.sha256(content).hexdigest(),
                "mode": stat.S_IMODE(path.stat().st_mode),
                "content_base64": base64.b64encode(content).decode()}
    native = _load_json(target / task["task_ref"] / "task.json")
    if native.get("schema_version") == "2.0":
        if native.get("lifecycle_generation") != 0 or native.get("deliveries") != []:
            raise MatrixError("existing fixture requires the untouched native init bootstrap")
        result = _upgrade_native_bootstrap_tools(
            repo_root, target, fork_source, source_ref, installed, cell_root, env)
        for name, original in task["artifacts"].items():
            actual = raw(target / name)
            if actual is not None:
                actual = {key: actual[key] for key in ("sha256", "mode")}
            if actual != original:
                raise MatrixError("bootstrap fixture bytes or modes changed during tools maintenance")
        return result
    if native.get("schema_version", "1.0") != "1.0":
        raise MatrixError("existing fixture bootstrap schema is unsupported")
    templates = workspace["prospective_templates"]
    workflow = (repo_root / "trellis/workflows/guru-team/workflow.md").read_text()
    contract = json.loads(workflow.split("[trellis-runtime-contract]", 1)[1].split("[/trellis-runtime-contract]", 1)[0])
    files = [{"target": {"kind": "project", "workspace": "primary", "path": name},
              "owner": "preserve", "action": "preserve", "source": original}
             for name, original in task["artifacts"].items()]
    for item in templates["files"]:
        name = item["path"]
        files.append({"target": {"kind": "project", "workspace": "primary", "path": name},
                      "owner": "template", "action": "write", "source": raw(target / name),
                      "target_content_base64": templates["contents"][name], "target_mode": item["mode"]})
    files.append({"target": {"kind": "project", "workspace": "primary", "path": ".trellis/workflow.md"},
                  "owner": "workflow", "action": "write", "source": workspace["workflow_source"],
                  "target_content_base64": base64.b64encode(workflow.encode()).decode(), "target_mode": 0o644})
    receipt = json.loads(base64.b64decode(workspace["receipt_source"]["content_base64"]))
    for name in receipt["hashes"]:
        if name not in templates["contents"] and name.startswith((".trellis/scripts/", ".trellis/agents/")):
            files.append({"target": {"kind": "project", "workspace": "primary", "path": name},
                          "owner": "preserve", "action": "preserve", "source": raw(target / name)})
    core_plan = {
        "schema_version": "2.0",
        "source": {"version": facts["installed_core"], "task_schema": "mixed", "delivery_api": None},
        "target": {"version": "0.7.0-castbox.4", "task_schema": "2.0", "delivery_api": "1.0"},
        "workspaces": [{"id": "primary", "root": str(target.resolve()), "project_relative": None}],
        "installations": [{"workspace": "primary", "version_source": workspace["version_source"], "receipt_source": workspace["receipt_source"]}],
        "tasks": [{"workspace": "primary", "task_ref": task["task_ref"], "source": task["source"],
                   "source_task_schema": "1.0", "disposition": "defer"}],
        "sessions": [], "workflows": [{"workspace": "primary", "template_id": "guru-team", "contract": contract}],
        "templates": [{"workspace": "primary", "candidate_sha256": templates["candidate_sha256"], "files": templates["files"]}],
        "files": files, "branch_bindings": [],
    }
    plan = save("plan", {
        "core_plan": core_plan, "dependency_mode": "source_locked", "fork_source_root": str(fork_source.resolve()),
        "source_candidate": facts["source_candidate"], "fork_candidate": facts["fork_candidate"],
        "guru_workspaces": [{"workspace": "primary", "selected_platforms": installed["install"]["selected_platforms"], "decisions": []}],
        "controls": [], "owner_migrations": [],
    })
    planned = call("preview.sh", "--plan", str(plan))
    if planned.get("result", {}).get("exit_id") == "blocked":
        raise MatrixError("original installation owner rejected the fixed bootstrap projection")
    result = call("invoke.sh", "--plan", str(plan))
    save("output", result)
    if result.get("exit_id") != "upgraded" or result.get("unverified"):
        raise MatrixError("original installation owner did not complete the source-locked fixture upgrade")
    for name, original in task["artifacts"].items():
        actual = raw(target / name)
        if actual is not None:
            actual = {key: actual[key] for key in ("sha256", "mode")}
        if actual != original:
            raise MatrixError("bootstrap fixture bytes or modes changed during upgrade")
    return result


def _run_cell(
    *,
    repo_root: Path,
    cell_root: Path,
    platform: str,
    scenario: str,
    workflow_source: str,
    before_tag: str,
    before_cli: str,
    target_cli: str,
    allow_local_sample: bool,
    fork_source: Path,
    predecessor: Mapping[str, Any] | None = None,
    run_cumulative_smokes: bool = True,
) -> dict[str, Any]:
    source = validate_fork_source(repo_root, fork_source)
    if scenario == "existing" and predecessor is None:
        raise MatrixError("blocked: existing cell requires a validated predecessor source")
    target = cell_root / "project"
    _init_git_repo(target)
    initial_cli = target_cli if scenario == "clean" else before_cli
    binary = tuple(predecessor["command"] if scenario == "existing" else source["command"])
    env = {"TRELLIS_PYTHON_CMD": "python3"}
    actual_before = _assert_version(binary, initial_cli, env)

    if scenario == "existing":
        source_root = cell_root / "before-source"
        _checkout_predecessor_source(repo_root, before_tag, source_root, cell_root)
        predecessor_extension = _require_dict(
            _load_json(source_root / "trellis/guru-team-extension.json"),
            "predecessor extension manifest",
        )
        if predecessor_extension.get("target_trellis_cli") != before_cli:
            raise MatrixError(
                "predecessor extension target_trellis_cli does not match --before-cli"
            )
        initial_workflow_source = f"gh:castbox/guru-trellis/trellis#{before_tag}"
        predecessor_seed_platform = _predecessor_seed_platform(
            predecessor_extension, platform
        )
    else:
        source_root = repo_root
        predecessor_extension = None
        initial_workflow_source = workflow_source
        predecessor_seed_platform = platform

    local_sample = _install_workflow(
        target,
        binary,
        env,
        platform,
        initial_workflow_source,
        repo_root if scenario == "clean" else source_root,
        allow_local_sample if scenario == "clean" else False,
        initial_cli,
        cell_root / "trellis-init.log",
    )
    if scenario == "existing":
        installed_workflow = target / ".trellis/workflow.md"
        predecessor_workflow = source_root / "trellis/workflows/guru-team/workflow.md"
        if (
            not installed_workflow.is_file()
            or installed_workflow.is_symlink()
            or not predecessor_workflow.is_file()
            or installed_workflow.read_bytes() != predecessor_workflow.read_bytes()
        ):
            raise MatrixError(
                "existing cell did not install the immutable before-tag workflow"
            )
    before_docs = _docs_authority_snapshot(target)
    agents_preimage = _capture_agents_preimage(target)
    initial_preset = _apply_preset(
        source_root,
        target,
        predecessor_seed_platform,
        cell_root / "preset-initial.log",
    )

    if scenario == "existing":
        before_projection = predecessor_capability_projection(source_root)
        before_installed_projection = predecessor_installed_capability_projection(
            target
        )
    else:
        before_projection = capability_projection(source_root, before_observation=True)
        before_installed_projection = installed_capability_projection(target, before_observation=True)
    update_mode = "not_applicable"
    if scenario == "existing":
        before_manifest = _require_dict(
            _load_json(target / ".trellis/guru-team/extension.json"),
            "before installed manifest",
        )
        before_extension = _require_dict(
            before_manifest.get("extension"), "before installed extension"
        )
        if before_extension != predecessor_extension:
            raise MatrixError(
                "existing cell installed extension does not match immutable before tag"
            )
        # No CLI self-upgrade: a separately validated predecessor is required.
        binary = tuple(source["command"])
        actual_after_upgrade = _assert_version(binary, target_cli, env)
        local_sample = _workflow_source_requires_local_sample(repo_root, workflow_source)
        if local_sample:
            raise MatrixError(
                "existing cell candidate workflow is unpublished; exact remote source is required"
            )
        maintenance_agents_preimage = (target / "AGENTS.md").read_bytes()
        maintenance = _upgrade_bootstrap_fixture(
            repo_root, target, fork_source, workflow_source, cell_root, env,
        )
        if maintenance.get("exit_id") == "tools_upgraded":
            agents_preimage = maintenance_agents_preimage
        update_mode = ("source_locked_tools_upgrade" if maintenance.get("exit_id") == "tools_upgraded"
                       else "source_locked_installation_upgrade")
        reapplied_preset = _apply_preset(
            repo_root,
            target,
            platform,
            cell_root / "preset-reapply.log",
            previous_root=source_root,
        )
    else:
        actual_after_upgrade = actual_before
        reapplied_preset = {"status": "not_applicable", "reconciled_backups": []}

    _assert_docs_authority(target, before_docs)

    after_projection = capability_projection(repo_root)
    after_installed_projection = installed_capability_projection(target)
    current_projection_comparison = compare_capabilities(
        runtime_contract_projection(after_projection),
        runtime_contract_projection(after_installed_projection),
    )
    _assert_projection_consistency(
        current_projection_comparison,
        "current source/installed",
        require_exact=True,
    )
    result = validate_cell(
        target,
        platform,
        scenario,
        target_cli,
        actual_after_upgrade,
        repo_root,
        cell_root,
        before_cli,
        run_cumulative_smokes,
        agents_preimage=agents_preimage,
    )
    result.update(
        {
            "update_mode": update_mode,
            "workflow_sample": (update_mode if scenario == "existing" else
                                "public_plus_local_candidate" if local_sample else "exact_marketplace"),
            "before_projection_sha256": before_projection["projection_sha256"],
            "after_projection_sha256": after_projection["projection_sha256"],
            "current_projection_comparison_sha256": current_projection_comparison[
                "comparison_sha256"
            ],
            "before_installed_projection_sha256": before_installed_projection[
                "projection_sha256"
            ],
            "after_installed_projection_sha256": after_installed_projection[
                "projection_sha256"
            ],
            "preset_initial": initial_preset,
            "preset_reapply": reapplied_preset,
        }
    )
    if predecessor_extension is not None:
        result["predecessor"] = {
            "tag": before_tag,
            "extension_version": predecessor_extension["version"],
            "trellis_cli": predecessor_extension["target_trellis_cli"],
            "seed_platform": predecessor_seed_platform,
            "target_platform": platform,
        }
    return result


def _verify_focused_sessions(target: Path, platform: str, work: Path) -> dict[str, str]:
    if platform != "codex":
        return {"status": "UNVERIFIED", "reason": "Codex hooks are outside the selected platform contract"}
    _run((str(target / ".trellis/guru-team/runtime/resolve-python.sh"),
          str(target), str(target / ".trellis/guru-team/runtime"),
          str(SCRIPT_ROOT / "fork_session_probe.py"),
          str(target / ".trellis/scripts"), str(target / ".codex/hooks")),
         cwd=target, log=work / "linked-session.log")
    return {"status": "passed", "scenario": "same-session-linked-worktree-and-foreign-isolation"}


def run_focused(args: argparse.Namespace, source: dict[str, Any]) -> dict[str, Any]:
    """One current-source clean init and reapply, not predecessor upgrade proof."""
    root = args.repo_root.resolve()
    work = args.work_root.resolve()
    if work.exists() and any(work.iterdir()):
        raise MatrixError(f"matrix work root must be empty: {work}")
    work.mkdir(parents=True, exist_ok=True)
    target = work / "project"
    command = tuple(source["command"])
    env = {"TRELLIS_PYTHON_CMD": "python3"}
    def assert_installed_lock() -> None:
        expected = _load_json(root / "trellis/presets/guru-team/source/trellis-source.json")
        actual = _load_json(target / ".trellis/guru-team/trellis-source.json")
        if actual != expected:
            raise MatrixError("installed Trellis source lock does not match candidate")
    _init_git_repo(target)
    sample = _install_workflow(target, command, env, args.platform,
                               args.workflow_source, root, args.allow_local_sample,
                               source["cli_version"],
                               work / "init.log")
    before_docs = _docs_authority_snapshot(target)
    agents_preimage = _capture_agents_preimage(target)
    initial = _apply_preset(root, target, args.platform, work / "preset-initial.log")
    assert_installed_lock()
    _assert_template_hashes(target, root, agents_preimage)
    reapplied = []
    for iteration in (1, 2):
        iteration_root = work / f"update-{iteration}"
        iteration_root.mkdir()
        _run((*command, "update", "--skip-all"), cwd=target, env=env,
             log=iteration_root / "update.log")
        _preview_and_switch_workflow(target, command, env, args.workflow_source,
                                    root,
                                    root / "trellis/workflows/guru-team/workflow.md",
                                    sample, iteration_root)
        reapplied.append(_apply_preset(
            root, target, args.platform, iteration_root / "preset-reapply.log",
            previous_root=root))
        assert_installed_lock()
        hashes = _assert_template_hashes(target, root, agents_preimage)
    _assert_docs_authority(target, before_docs)
    if _sidecars(target):
        raise MatrixError(f"unresolved focused sidecars: {_sidecars(target)}")
    if (target / ".trellis/.version").read_text().strip() != source["cli_version"]:
        raise MatrixError("focused project version does not match supplied source")
    if validate_fork_source(root, args.fork_source) != source:
        raise MatrixError("fork source changed during focused verification")
    try:
        native_load = verify_native_platform_load(target, args.platform, work / "native-load")
    except NativeLoadError as exc:
        raise MatrixError(str(exc), command_label="native-platform-load") from exc
    sessions = _verify_focused_sessions(target, args.platform, work)
    result = {"schema_version": SCHEMA_VERSION, "status": "passed",
              "mode": "focused", "source": source, "platform": args.platform,
              "scenario": "current-source-clean-update-reapply",
              "same_candidate_update_count": len(reapplied),
              "predecessor_upgrade_verified": False, "full_matrix_verified": False,
              "local_workflow_sample": sample, "preset_initial": initial,
              "preset_reapply": reapplied, "template_hashes": hashes,
              "native_load": native_load}
    result["session_binding"] = sessions
    (work / "focused-summary.json").write_bytes(_canonical_json(result))
    return result


def run_matrix(args: argparse.Namespace) -> dict[str, Any]:
    source = validate_fork_source(args.repo_root.resolve(), args.fork_source)
    requested_cli = getattr(args, "target_cli", None)
    if requested_cli is not None and requested_cli != source["cli_version"]:
        raise MatrixError("requested target CLI does not match supplied source lock")
    if args.mode == "focused":
        return run_focused(args, source)
    predecessor = validate_predecessor_source(args)
    args.target_cli = source["cli_version"]
    if args.mode == "existing":
        return run_existing(args, source=source, predecessor=predecessor)
    return _run_historical_matrix(args, source=source, predecessor=predecessor)


def run_existing(
    args: argparse.Namespace,
    *,
    source: Mapping[str, Any],
    predecessor: Mapping[str, Any],
) -> dict[str, Any]:
    """Run one exact historical existing-install cell."""
    stage = "pre-matrix"
    cell_id = f"{args.platform}-existing"
    try:
        repo_root = args.repo_root.resolve()
        work_root = args.work_root.resolve()
        if work_root.exists() and any(work_root.iterdir()):
            raise MatrixError(f"matrix work root must be empty: {work_root}")
        work_root.mkdir(parents=True, exist_ok=True)
        source_before = source_state(repo_root)
        before_identity = resolve_before_tag(repo_root, args.before_tag)
        stage = "matrix-cell"
        cell_root = work_root / cell_id
        cell_root.mkdir()
        cell = _run_cell(
            repo_root=repo_root,
            cell_root=cell_root,
            platform=args.platform,
            scenario="existing",
            workflow_source=args.workflow_source,
            before_tag=str(before_identity["before_tag"]),
            before_cli=args.before_cli,
            target_cli=args.target_cli,
            allow_local_sample=args.allow_local_sample,
            fork_source=args.fork_source,
            predecessor=predecessor,
            run_cumulative_smokes=False,
        )
        cell["cell_id"] = cell_id
        (cell_root / "cell-summary.json").write_bytes(_canonical_json(cell))
        stage = "post-matrix"
        if source_state(repo_root)["identity_sha256"] != source_before["identity_sha256"]:
            raise MatrixError("source repository changed while existing verification was running")
        if validate_fork_source(repo_root, args.fork_source) != source:
            raise MatrixError("fork source changed during existing verification")
        if validate_predecessor_source(args) != predecessor:
            raise MatrixError("predecessor source changed during existing verification")
        summary = {
            "schema_version": SCHEMA_VERSION,
            "status": "passed",
            "mode": "existing",
            "fork_source": source,
            "predecessor_source": predecessor,
            "source_commit": source_before["head"],
            "source_identity_sha256": source_before["identity_sha256"],
            "before_tag": before_identity["before_tag"],
            "before_tag_object": before_identity["before_tag_object"],
            "before_commit": before_identity["before_commit"],
            "before_cli": args.before_cli,
            "target_cli": args.target_cli,
            "workflow_source": args.workflow_source,
            "platform": args.platform,
            "cell_count": 1,
            "cell": cell,
            "predecessor_upgrade_verified": True,
            "full_matrix_verified": False,
        }
        summary["summary_sha256"] = _digest(summary)
        (work_root / "existing-summary.json").write_bytes(_canonical_json(summary))
        return summary
    except MatrixError as exc:
        raise exc.with_context(stage, cell_id if stage == "matrix-cell" else None) from exc
    except (OSError, json.JSONDecodeError) as exc:
        raise MatrixError(str(exc), stage=stage, cell_id=cell_id) from exc


def _run_historical_matrix(
    args: argparse.Namespace, *, source: Mapping[str, Any] | None = None,
    predecessor: Mapping[str, Any] | None = None,
) -> dict[str, Any]:
    """Full standalone catalog using explicitly supplied Fork builds."""
    stage = "pre-matrix"
    cell_id: str | None = None
    try:
        repo_root = args.repo_root.resolve()
        work_root = args.work_root.resolve()
        if work_root.exists() and any(work_root.iterdir()):
            raise MatrixError(f"matrix work root must be empty: {work_root}")
        work_root.mkdir(parents=True, exist_ok=True)
        matrix = build_matrix(repo_root)
        source_before = source_state(repo_root)
        before_identity = resolve_before_tag(repo_root, args.before_tag)
        before_tag = str(before_identity["before_tag"])
        before_commit = str(before_identity["before_commit"])
        before_tag_object = str(before_identity["before_tag_object"])
        results = []
        for cell in matrix["cells"]:
            stage = "matrix-cell"
            cell_id = str(cell["cell_id"])
            cell_root = work_root / cell_id
            cell_root.mkdir()
            result = _run_cell(
                repo_root=repo_root,
                cell_root=cell_root,
                platform=str(cell["platform"]),
                scenario=str(cell["scenario"]),
                workflow_source=args.workflow_source,
                before_tag=before_tag,
                before_cli=args.before_cli,
                target_cli=args.target_cli,
                allow_local_sample=args.allow_local_sample,
                fork_source=args.fork_source,
                predecessor=predecessor,
            )
            result["cell_id"] = cell["cell_id"]
            (cell_root / "cell-summary.json").write_bytes(_canonical_json(result))
            results.append(result)

        stage = "post-matrix"
        cell_id = None

        representative = next(
            work_root / str(row["cell_id"]) / "project"
            for row in matrix["cells"]
            if row["scenario"] == "clean"
        )
        parallel_root = work_root / "parallel-finish"
        installed_python = representative / ".trellis/guru-team/runtime/resolve-python.sh"
        installed_runtime = representative / ".trellis/guru-team/runtime"
        parallel_helper = (
            repo_root
            / "trellis/presets/guru-team/scripts/python/verify_installed_parallel_finish.py"
        )
        parallel_output = _run(
            (
                str(installed_python),
                str(representative),
                str(installed_runtime),
                str(parallel_helper),
                "--installed-repo",
                str(repo_root),
                "--work-root",
                str(parallel_root),
            ),
            capture=True,
            log=work_root / "parallel-finish.log",
        )
        parallel_finish = _require_dict(
            json.loads(parallel_output), "parallel Finish compatibility summary"
        )
        if parallel_finish.get("status") != "passed":
            raise MatrixError("parallel Finish compatibility fixture did not pass")

        source_after = source_state(repo_root)
        if source_after["identity_sha256"] != source_before["identity_sha256"]:
            raise MatrixError("source repository changed while compatibility matrix was running")
        if source is not None and validate_fork_source(repo_root, args.fork_source) != source:
            raise MatrixError("fork source changed during compatibility matrix")
        if predecessor is not None and validate_predecessor_source(args) != predecessor:
            raise MatrixError("predecessor source changed during compatibility matrix")

        legacy_representative = work_root.parent / "project"
        if legacy_representative.exists():
            raise MatrixError(
                f"representative install root already exists: {legacy_representative}"
            )
        shutil.copytree(
            representative,
            legacy_representative,
            ignore=shutil.ignore_patterns(".git", "__pycache__", "*.pyc", "*.pyo"),
        )
        summary = {
            "schema_version": SCHEMA_VERSION,
            "status": "passed",
            "mode": "full",
            "fork_source": source,
            "predecessor_source": predecessor,
            "source_commit": source_before["head"],
            "source_state": source_before,
            "source_identity_sha256": source_before["identity_sha256"],
            "before_tag": before_tag,
            "before_tag_object": before_tag_object,
            "before_commit": before_commit,
            "before_cli": args.before_cli,
            "target_cli": args.target_cli,
            "workflow_source": args.workflow_source,
            "platform_inventory_sha256": matrix["platform_inventory_sha256"],
            "matrix_sha256": matrix["matrix_sha256"],
            "cell_count": len(results),
            "cells": results,
            "parallel_finish": parallel_finish,
            "representative_root": "project",
            "unpublished_candidate_boundary": any(
                row["workflow_sample"] == "public_plus_local_candidate"
                for row in results
            ),
            "external_boundaries": [
                "A github_pr route requires a separately confirmed dedicated disposable GitHub repository"
            ]
            if parallel_finish.get("a", {}).get("real_github_verified") is not True
            else [],
        }
        summary["summary_sha256"] = _digest(summary)
        (work_root / "matrix-summary.json").write_bytes(_canonical_json(summary))
        return summary
    except MatrixError as exc:
        raise exc.with_context(stage, cell_id) from exc
    except (OSError, json.JSONDecodeError) as exc:
        raise MatrixError(str(exc), stage=stage, cell_id=cell_id) from exc


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("derive-platforms", "plan", "project"):
        command = sub.add_parser(name)
        command.add_argument("--repo-root", type=Path, required=True)
    compare = sub.add_parser("compare")
    compare.add_argument("--before", type=Path, required=True)
    compare.add_argument("--after", type=Path, required=True)
    run = sub.add_parser("run")
    run.add_argument("--repo-root", type=Path, required=True)
    run.add_argument("--work-root", type=Path, required=True)
    run.add_argument("--workflow-source", required=True)
    run.add_argument("--before-tag", default=DEFAULT_BEFORE_TAG)
    run.add_argument("--before-cli", default=DEFAULT_BEFORE_CLI)
    run.add_argument("--target-cli", help="optional assertion against the source lock")
    run.add_argument("--allow-local-sample", action="store_true")
    run.add_argument("--fork-source", type=Path, required=True)
    run.add_argument("--predecessor-source", type=Path)
    run.add_argument("--predecessor-commit")
    run.add_argument("--mode", choices=("full", "focused", "existing"), default="full")
    run.add_argument("--platform", choices=PLATFORM_FLAGS, default="codex")
    validate = sub.add_parser("validate-source")
    validate.add_argument("--repo-root", type=Path, required=True)
    validate.add_argument("--fork-source", type=Path, required=True)
    return parser


def main() -> int:
    args = _parser().parse_args()
    try:
        if args.command == "validate-source":
            result = validate_fork_source(args.repo_root.resolve(), args.fork_source)
        elif args.command == "derive-platforms":
            result = derive_platform_inventory(args.repo_root.resolve())
        elif args.command == "plan":
            result = build_matrix(args.repo_root.resolve())
        elif args.command == "project":
            result = capability_projection(args.repo_root.resolve())
        elif args.command == "compare":
            result = compare_capabilities(
                _require_dict(_load_json(args.before), "before projection"),
                _require_dict(_load_json(args.after), "after projection"),
            )
        else:
            result = run_matrix(args)
    except MatrixError as exc:
        print(json.dumps(matrix_failure_payload(exc), ensure_ascii=False, sort_keys=True, separators=(",", ":")))
        return 2
    except (OSError, json.JSONDecodeError) as exc:
        print(json.dumps(matrix_failure_payload(MatrixError(str(exc))), ensure_ascii=False, sort_keys=True, separators=(",", ":")))
        return 2
    print(json.dumps(result, ensure_ascii=False, sort_keys=True, separators=(",", ":")))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
