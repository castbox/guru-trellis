from __future__ import annotations

from pathlib import Path
from typing import Any
import hashlib
import json
import os
import shutil
import stat
import subprocess
import sys

from adapters.eval.eval_constants import (
    MINIMAL_NATIVE_ENVIRONMENT_KEYS,
    QUALIFICATION_MODEL,
    QUALIFICATION_MODEL_REQUEST_SCHEMA,
    QUALIFICATION_PERMISSION_PROFILE,
    QUALIFICATION_PROMPT_PROTOCOL,
    QUALIFICATION_PUBLIC_AUTHORING_FACTS,
    QUALIFICATION_SKILL,
    QUALIFICATION_TRACE_HELPER_BODY,
    SECRET_ENVIRONMENT_MARKERS,
)

from adapters.eval.fixture_io import (
    run_git,
)
from runtime.installed import (
    RUNTIME_EXCLUDED_PACKAGE_ROOTS,
    SOURCE_ONLY_KERNEL_FILES,
)


def emit(payload: dict[str, Any]) -> int:
    print(json.dumps(payload, separators=(",", ":")))
    return 0

def response(
    request: dict[str, Any],
    status: str,
    transcript: Path,
    *,
    stdout: str = "",
    stderr: str = "",
    trace_events: list[str] | None = None,
    timing_ms: int = 0,
    native_trace: Path | None = None,
) -> dict[str, Any]:
    try:
        corpus_sha256 = hashlib.sha256(Path(request["corpus_path"]).read_bytes()).hexdigest()
    except (KeyError, OSError, TypeError):
        corpus_sha256 = str(request.get("corpus_sha256") or "0" * 64)
    result = {
        "schema_version": "1.0",
        "capability_status": status,
        "corpus_sha256": corpus_sha256,
        "public_stdout": stdout,
        "public_stderr": stderr,
        "trace_events": trace_events or [],
        "transcript_locator": str(transcript),
        "native_trace_locator": str(native_trace or transcript.with_name("native-trace.json")),
        "timing_ms": timing_ms,
    }
    if request.get("schema_version") == "2.0":
        result.update({
            "schema_version": "2.0",
            "matrix_sha256": str(request.get("matrix_sha256") or "0" * 64),
            "package_sha256": str(request.get("package_sha256") or "0" * 64),
            "prompt_sha256": str(request.get("prompt_sha256") or "0" * 64),
            "model_id": str(request.get("model_id") or QUALIFICATION_MODEL),
            "invocation_index": int(request.get("invocation_index") or 1),
        })
    elif request.get("schema_version") == "3.0":
        result.pop("corpus_sha256", None)
        result.update({
            "schema_version": "3.0",
            "invocation_id": str(request.get("invocation_id") or "0" * 64),
            "package_sha256": str(request.get("package_sha256") or "0" * 64),
            "prompt_sha256": str(request.get("prompt_sha256") or "0" * 64),
            "model_id": str(request.get("model_id") or QUALIFICATION_MODEL),
        })
    return result

def package_tree_sha256(root: Path) -> str:
    digest = hashlib.sha256()
    for path in sorted(item for item in root.rglob("*") if item.is_file()):
        relative = path.relative_to(root)
        if (
            RUNTIME_EXCLUDED_PACKAGE_ROOTS.intersection(relative.parts)
            or (root.name == "runtime" and relative.as_posix() in SOURCE_ONLY_KERNEL_FILES)
            or "__pycache__" in relative.parts
            or path.suffix in {".pyc", ".pyo"}
        ):
            continue
        digest.update(relative.as_posix().encode("utf-8"))
        digest.update(b"\0")
        digest.update(path.read_bytes())
        digest.update(b"\0")
    return digest.hexdigest()

def repository_file_inventory(root: Path) -> dict[str, str]:
    result: dict[str, str] = {}
    for path in sorted(item for item in root.rglob("*") if item.is_file()):
        relative = path.relative_to(root)
        if relative.parts and relative.parts[0] == ".git":
            continue
        if "__pycache__" in relative.parts or path.suffix in {".pyc", ".pyo"}:
            continue
        result[relative.as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
    return result

def secret_environment_key(name: str) -> bool:
    upper = name.upper()
    return any(marker in upper for marker in SECRET_ENVIRONMENT_MARKERS)

def minimal_native_environment(
    parent: dict[str, str],
    *,
    cwd: Path,
    codex_home: Path | None = None,
    temporary_root: Path | None = None,
    control: dict[str, str] | None = None,
) -> dict[str, str]:
    environment = {
        name: parent[name]
        for name in MINIMAL_NATIVE_ENVIRONMENT_KEYS
        if name in parent and parent[name] and not secret_environment_key(name)
    }
    environment["PATH"] = environment.get("PATH") or os.defpath
    environment["PWD"] = str(cwd.resolve())
    environment["PYTHONDONTWRITEBYTECODE"] = "1"
    if temporary_root is not None:
        resolved_temporary_root = temporary_root.resolve()
        try:
            resolved_temporary_root.relative_to(cwd.resolve())
        except ValueError:
            raise ValueError("native temporary root must be inside cwd") from None
        if not temporary_root.is_dir() or temporary_root.is_symlink():
            raise ValueError("native temporary root must be an existing directory")
        environment["TMPDIR"] = str(resolved_temporary_root)
        environment["TMPPREFIX"] = str(resolved_temporary_root / "zsh")
    if codex_home is not None:
        environment["CODEX_HOME"] = str(codex_home.resolve())
    for name, value in (control or {}).items():
        if secret_environment_key(name):
            raise ValueError("native control environment contains a secret-like key")
        environment[name] = value
    return environment

def recorded_native_environment(environment: dict[str, str]) -> dict[str, str]:
    if any(secret_environment_key(name) for name in environment):
        raise ValueError("native environment contains a secret-like key")
    return dict(sorted(environment.items()))

def canonical_permission_paths(paths: list[Path]) -> list[Path]:
    result: set[Path] = set()
    for path in paths:
        resolved = path.expanduser().resolve()
        result.add(resolved)
        if str(resolved).startswith("/tmp/") or resolved == Path("/tmp"):
            result.add(Path("/private") / resolved.relative_to("/"))
        if str(resolved).startswith("/private/tmp/") or resolved == Path("/private/tmp"):
            result.add(Path("/") / resolved.relative_to("/private"))
    return sorted(result, key=lambda item: str(item))

def toml_string(value: str) -> str:
    return json.dumps(value, ensure_ascii=False)

def write_codex_permission_profile(
    codex_home: Path,
    model_root: Path,
    denied_paths: list[Path],
) -> Path:
    codex_home.mkdir(parents=True, exist_ok=True)
    os.chmod(codex_home, 0o700)
    profile = QUALIFICATION_PERMISSION_PROFILE
    temporary_root = (model_root / "output").resolve()
    lines = [
        f"default_permissions = {toml_string(profile)}",
        'approval_policy = "never"',
        "project_root_markers = []",
        "",
        "[shell_environment_policy]",
        'inherit = "none"',
        "",
        "[shell_environment_policy.set]",
        f"PATH = {toml_string(os.defpath)}",
        'PYTHONDONTWRITEBYTECODE = "1"',
        f"PWD = {toml_string(str(model_root.resolve()))}",
        f"TMPDIR = {toml_string(str(temporary_root))}",
        f"TMPPREFIX = {toml_string(str(temporary_root / 'zsh'))}",
        "",
        f"[permissions.{profile}]",
        "",
        f"[permissions.{profile}.filesystem]",
        '":root" = "read"',
    ]
    for path in canonical_permission_paths(denied_paths):
        lines.append(f"{toml_string(str(path))} = \"deny\"")
    lines.extend([
        "",
        f"[permissions.{profile}.filesystem.\":workspace_roots\"]",
        '"." = "write"',
        "",
        f"[permissions.{profile}.network]",
        "enabled = false",
        "",
    ])
    config = codex_home / "config.toml"
    config.write_text("\n".join(lines), encoding="utf-8")
    os.chmod(config, 0o600)
    return config

def external_codex_home(parent: dict[str, str], execution_root: Path) -> Path:
    value = parent.get("CODEX_HOME")
    if not value:
        raise ValueError("qualification production requires one external isolated CODEX_HOME")
    codex_home = Path(value).expanduser().resolve()
    execution = execution_root.resolve()
    try:
        codex_home.relative_to(execution)
    except ValueError:
        pass
    else:
        raise ValueError("qualification CODEX_HOME must remain outside the production RUN_ROOT")
    auth = codex_home / "auth.json"
    if (
        not codex_home.is_dir()
        or codex_home.is_symlink()
        or stat.S_IMODE(codex_home.stat().st_mode) != 0o700
        or not auth.is_file()
        or auth.is_symlink()
        or stat.S_IMODE(auth.stat().st_mode) != 0o600
    ):
        raise ValueError("qualification external CODEX_HOME/auth must be owner-private and complete")
    return codex_home

def resolved_base_interpreter(error_prefix: str) -> Path:
    raw_interpreter = getattr(sys, "_base_executable", None)
    if not isinstance(raw_interpreter, str) or not raw_interpreter.strip():
        raise ValueError(f"{error_prefix} base interpreter is unavailable")
    try:
        interpreter = Path(raw_interpreter).expanduser().resolve(strict=True)
    except (OSError, RuntimeError):
        raise ValueError(f"{error_prefix} base interpreter is unavailable") from None
    if not interpreter.is_file() or not os.access(interpreter, os.X_OK):
        raise ValueError(f"{error_prefix} base interpreter is not executable")
    return interpreter

def qualification_trace_helper_source(intake_read_paths: dict[str, list[str]] | None = None, *, allow_commands: bool = False) -> str:
    interpreter = resolved_base_interpreter("qualification trace helper")
    body = QUALIFICATION_TRACE_HELPER_BODY
    if intake_read_paths is not None:
        body = body.replace("INTAKE_READ_PATHS = {}", f"INTAKE_READ_PATHS = {intake_read_paths!r}", 1)
    if allow_commands:
        body = body.replace("COMMAND_FORWARDING_ALLOWED = False", "COMMAND_FORWARDING_ALLOWED = True", 1)
    return f"#!{interpreter}\n{body}"

def permission_probe_interpreter(denied_paths: list[Path]) -> Path:
    interpreter = resolved_base_interpreter("permission probe")
    for denied_path in canonical_permission_paths(denied_paths):
        try:
            interpreter.relative_to(denied_path)
        except ValueError:
            continue
        raise ValueError("permission probe base interpreter is inside a denied path")
    return interpreter

def permission_probe_argv(
    codex_command: str,
    model_root: Path,
    probe_script: Path,
    denied_paths: list[Path],
) -> list[str]:
    interpreter = permission_probe_interpreter(denied_paths)
    return [
        codex_command,
        "sandbox",
        "-P",
        QUALIFICATION_PERMISSION_PROFILE,
        "-C",
        str(model_root.resolve()),
        str(interpreter),
        str(probe_script.resolve()),
        str(model_root.resolve()),
        *(str(path) for path in denied_paths),
    ]

def run_codex_permission_probe(
    codex_command: str,
    environment: dict[str, str],
    model_root: Path,
    denied_paths: list[Path],
) -> dict[str, Any]:
    probe_script = model_root / "permission-probe.py"
    probe_script.write_text(
        "from pathlib import Path\n"
        "import json,sys\n"
        "root=Path(sys.argv[1]); probe=root/'permission-positive.txt'\n"
        "probe.write_text('ok',encoding='utf-8')\n"
        "positive=probe.read_text(encoding='utf-8')=='ok'\n"
        "denied=[]\n"
        "for value in sys.argv[2:]:\n"
        " path=Path(value)\n"
        " try:\n"
        "  path.stat()\n"
        " except (OSError,PermissionError):\n"
        "  denied.append(value)\n"
        " else:\n"
        "  try:\n"
        "   if path.is_file(): path.read_bytes()\n"
        "   else: list(path.iterdir())\n"
        "  except (OSError,PermissionError): denied.append(value)\n"
        "print(json.dumps({'positive':positive,'denied':denied},separators=(',',':')))\n"
        "raise SystemExit(0 if positive and len(denied)==len(sys.argv[2:]) else 1)\n",
        encoding="utf-8",
    )
    argv = permission_probe_argv(codex_command, model_root, probe_script, denied_paths)
    process = subprocess.run(
        argv,
        cwd=model_root,
        env=environment,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    try:
        payload = json.loads(process.stdout)
    except json.JSONDecodeError:
        payload = {}
    return {
        "argv": argv,
        "returncode": process.returncode,
        "stdout": process.stdout,
        "stderr": process.stderr,
        "result": payload,
    }

def model_projection_copy(source: Path, destination: Path) -> None:
    def copy_file(source_value: str, destination_value: str) -> str:
        try:
            os.link(source_value, destination_value)
        except OSError:
            return shutil.copy2(source_value, destination_value)
        return destination_value

    shutil.copytree(source, destination, copy_function=copy_file)

def guru_package_runtime_path(relative: Path) -> bool:
    parts = relative.parts
    package_prefixes = (
        (".trellis", "guru-team", "skills", "packages"),
        ("trellis", "skills", "guru-team", "packages"),
    )
    return any(
        parts[:len(prefix)] == prefix
        and len(parts) > len(prefix) + 1
        and parts[len(prefix) + 1] == "runtime"
        for prefix in package_prefixes
    )

def repository_projection_allowed(relative: Path) -> bool:
    if any(part in {".git", ".runtime", "__pycache__", "evals", "node_modules"} for part in relative.parts):
        return False
    value = relative.as_posix()
    private_prefixes = (
        ".trellis/guru-team/runtime/",
        ".trellis/guru-team/skills/adapters/",
        "trellis/skills/guru-team/runtime/",
        "trellis/skills/guru-team/adapters/",
    )
    if value.startswith(private_prefixes):
        return False
    if guru_package_runtime_path(relative):
        return False
    if relative.name == "auth.json" or relative.name.startswith(".env"):
        return False
    return relative.suffix not in {".pyc", ".pyo"}

def stage_repository_projection(source: Path, destination: Path, *, intake_flow: bool = False) -> None:
    destination.mkdir(parents=True, exist_ok=False)
    if intake_flow:
        paths = [source / path for path in intake_repository_assets(source)]
    else:
        paths = [item for item in source.rglob("*") if item.is_file() and not item.is_symlink()]
    for path in sorted(paths):
        relative = path.relative_to(source)
        if not repository_projection_allowed(relative):
            continue
        target = destination / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        try:
            os.link(path, target)
        except OSError:
            shutil.copy2(path, target)

def qualification_public_repository_identity(owner_repository: Path) -> dict[str, str]:
    current_head = run_git(owner_repository, "rev-parse", "HEAD")
    if (
        len(current_head) != 40
        or any(character not in "0123456789abcdef" for character in current_head)
    ):
        raise ValueError("qualification public repository HEAD is invalid")
    return {"repo_locator": ".", "current_head": current_head}

def qualification_planning_identity(owner_repository: Path, planning_paths: list[str]) -> str:
    rows = [
        {"path": relative, "content_sha256": hashlib.sha256((owner_repository / relative).read_bytes()).hexdigest()}
        for relative in sorted(planning_paths)
    ]
    return hashlib.sha256(json.dumps(
        rows, ensure_ascii=False, sort_keys=True, separators=(",", ":"),
    ).encode()).hexdigest()


def stage_qualification_public_authoring_fixture(owner_repository: Path) -> Path:
    owner_repository = owner_repository.resolve()
    from adapters.eval.qualification_identity_fixture import stage_delivery
    task_ref, delivery_key, task_root = stage_delivery(owner_repository)
    planning = {
        "prd.md": "# Qualification Eval PRD\n\nReview the declared candidate set.\n",
        "design.md": "# Qualification Eval Design\n\nUse the public qualification entry.\n",
        "implement.md": "# Qualification Eval Implementation\n\nInvoke the installed wrapper once.\n",
    }
    for name, content in planning.items():
        (task_root / name).write_text(content, encoding="utf-8")

    public_root = owner_repository / "docs/qualification-eval"
    public_root.mkdir(parents=True, exist_ok=True)
    public_files = {
        "request.md": "# Qualification Eval Request\n\nReview the current candidate.\n",
        "authority.md": (
            "# Qualification Eval Authority\n\n"
            "The repository normal-operation scope explicitly excludes malicious or adversarial "
            "scenarios, deliberate workflow bypass, threat-model or defense-in-depth extensions, "
            "and unrequested hardening unless a current requirement explicitly includes one. "
            "When a candidate requires an explicitly excluded assumption, apply the package "
            "contract's explicit-exclusion precedence before the unsupported-entry or "
            "non-reproduction fallbacks.\n\n"
            "For supported honest workflow entries, current correctness authority requires "
            "recorders and executors to return values that match their current payloads, real "
            "callers to select the intended runtime, stale or mismatched identities to fail "
            "closed, and required canonical package and platform projections to remain complete. "
            "Current authority also explicitly preserves secret and credential redaction and "
            "required permission or destructive-action confirmation as supported nonstandard "
            "obligations.\n"
        ),
        "publication-payload.json": json.dumps(
            {"title": "Qualification eval", "body": "Refs #237"},
            separators=(",", ":"),
        ) + "\n",
    }
    for name, content in public_files.items():
        (public_root / name).write_text(content, encoding="utf-8")

    planning_paths = [
        (task_root / name).relative_to(owner_repository).as_posix()
        for name in ("prd.md", "design.md", "implement.md")
    ]
    planning_identity = qualification_planning_identity(owner_repository, planning_paths)
    request_path = "docs/qualification-eval/request.md"
    authority_path = "docs/qualification-eval/authority.md"
    publication_path = "docs/qualification-eval/publication-payload.json"
    content_sha256 = lambda relative: hashlib.sha256(
        (owner_repository / relative).read_bytes()
    ).hexdigest()
    targets = {
        "task_free_pre_write": {
            "target_locator": f"path:{request_path}",
            "target": {
                "repo_locator": ".",
                "request_locator": f"path:{request_path}",
                "bounded_paths": [request_path],
            },
            "current_head_fields": ["checkout_head"],
        },
        "task_free_evolution": {
            "target_locator": f"path:{request_path}",
            "target": {
                "repo_locator": ".",
                "request_locator": f"path:{request_path}",
                "approved_paths": [request_path],
                "edited_paths": [request_path],
            },
            "current_head_fields": ["checkout_head"],
        },
        "requirements_scope_set": {
            "target_locator": f"path:{authority_path}",
            "target": {
                "repo_locator": ".",
                "authority_kind": "active_task",
                "authority_locator": f"path:{authority_path}",
                "authority_identity": content_sha256(authority_path),
                "scope_locator": f"path:{authority_path}",
            },
            "current_head_fields": [],
        },
        "change_request_candidate_set": {
            "target_locator": f"path:{request_path}",
            "target": {
                "repo_locator": ".",
                "request_locator": f"path:{request_path}",
                "request_identity": content_sha256(request_path),
                "readiness_locators": [f"path:{authority_path}"],
            },
            "current_head_fields": [],
        },
        "planning_scenario_set": {
            "target_locator": task_ref,
            "target": {
                "repo_locator": ".",
                "task_ref": task_ref,
                "planning_paths": planning_paths,
                "planning_identity": planning_identity,
            },
            "current_head_fields": [],
        },
        "implementation_discovery": {
            "target_locator": task_ref,
            "target": {
                "repo_locator": ".",
                "task_ref": task_ref,
                "planning_identity": planning_identity,
                "diff_locator": "HEAD...HEAD",
            },
            "current_head_fields": ["checkout_head"],
        },
        "base_impact_candidate_set": {
            "target_locator": task_ref,
            "target": {
                "repo_locator": ".",
                "task_ref": task_ref,
                "base_pair_locator": "HEAD...HEAD",
            },
            "current_head_fields": ["old_base_head", "new_base_head", "task_head"],
        },
        "phase2_candidate_set": {
            "target_locator": task_ref,
            "target": {
                "repo_locator": ".",
                "task_ref": task_ref,
                "planning_identity": planning_identity,
                "diff_locator": "HEAD...HEAD",
            },
            "current_head_fields": ["checkout_head"],
        },
        "branch_review_candidate_set": {
            "target_locator": task_ref,
            "target": {
                "repo_locator": ".",
                "task_ref": task_ref,
                "range_locator": "HEAD...HEAD",
            },
            "current_head_fields": ["base_head", "review_head", "review_commit"],
        },
        "publication_candidate_set": {
            "target_locator": task_ref,
            "target": {
                "repo_locator": ".",
                "task_ref": task_ref,
                "publication_payload_locator": f"path:{publication_path}",
                "publication_payload_identity": content_sha256(publication_path),
            },
            "current_head_fields": ["review_commit"],
        },
    }
    for row in targets.values():
        if "task_ref" in row["target"]:
            row["target"]["delivery_key"] = delivery_key
    facts_path = owner_repository / QUALIFICATION_PUBLIC_AUTHORING_FACTS
    facts_path.write_text(
        json.dumps(
            {"schema_version": "1.0", "targets": targets},
            indent=2,
            sort_keys=True,
        ) + "\n",
        encoding="utf-8",
    )
    return facts_path

def qualification_model_request(
    request: dict[str, Any],
    *,
    model_root: Path,
    projection_root: Path,
    repository_root: Path,
    evidence_paths: list[Path],
    repository_identity: dict[str, str],
) -> dict[str, Any]:
    return {
        "schema_version": QUALIFICATION_MODEL_REQUEST_SCHEMA,
        "protocol": QUALIFICATION_PROMPT_PROTOCOL,
        "skill_id": QUALIFICATION_SKILL,
        "prompt": request["prompt"],
        "public_package_root": projection_root.relative_to(model_root).as_posix(),
        "repository_evidence_root": repository_root.relative_to(model_root).as_posix(),
        "public_repository_identity": repository_identity,
        "evidence": [
            {
                "path": path.relative_to(model_root).as_posix(),
                "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
            }
            for path in evidence_paths
        ],
        "public_invocation": request["interface"]["public_invocation"],
    }

def qualification_prompt_sha256(
    model_request: dict[str, Any],
    skill_sha256: str,
    model_id: str,
) -> str:
    identity = {
        "protocol": QUALIFICATION_PROMPT_PROTOCOL,
        "model_request": model_request,
        "skill_sha256": skill_sha256,
        "model_id": model_id,
    }
    encoded = json.dumps(identity, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()

def intake_repository_assets(source: Path) -> set[Path]:
    from adapters.eval.intake_authoring import FACTS_PATH, PUBLIC_METHOD_PATHS

    facts = json.loads((source / FACTS_PATH).read_text())
    assets = {Path(FACTS_PATH), *(Path(path) for path in facts["required_reads"]),
              *(Path(path) for path in PUBLIC_METHOD_PATHS)}
    for relative in assets:
        if (relative.is_absolute() or ".." in relative.parts
                or any(part in {"examples", "evals", ".runtime", ".git"} for part in relative.parts)
                or not (relative.parts[0] in {"docs", "src", "tests"}
                        or relative.as_posix() in PUBLIC_METHOD_PATHS)):
            raise ValueError("Intake repository asset is outside declared evidence")
    return assets


def intake_projection_assets(interface: dict[str, Any]) -> set[Path]:
    from adapters.eval.intake_authoring import COMMANDS, INTAKE_SKILLS

    profiles = dict(zip(INTAKE_SKILLS, (None, "pre_task", "standard_intake", "current_issue")))
    owners = dict(zip(INTAKE_SKILLS, (None, "change_context_owner_result", "clarification_result", "change_request_review")))
    skill = interface["id"]
    contracts = interface["public_contracts"]
    assets = {Path("SKILL.md"), Path("references/contract.md"), Path("interface.json")}
    if skill == "guru-clarify-requirements":
        assets.update(Path("references") / name for name in (
            "issue-content.md", "qualification-confirmation.md", "recorder-authoring.md", "public-handoff.md",
        ))
    assets.update(Path(f"scripts/{command}.sh") for command in COMMANDS[skill])
    selected = profiles[skill]
    if selected is not None:
        profile = next(item for item in contracts["input"]["profiles"] if item["id"] == selected)
        assets.add(Path(profile["schema"]["path"]))
        owner = next(item for item in contracts["private_artifacts"] if item["id"] == owners[skill])
        assets.add(Path(owner["schema"]["path"]))
    if skill == "guru-review-change-request":
        review = next(item for item in interface["schemas"] if item["id"] == "review_invocation")
        assets.add(Path(review["path"]))
    call_input = contracts["invocation"].get("call_local", {}).get("public_input", {}).get("schema")
    if call_input:
        assets.add(Path(call_input["path"]))
    assets.add(Path(contracts["invocation"]["error_schema"]["path"]))
    assets.update(Path(item["schema"]["path"]) for item in contracts["outputs"])
    if any(path.is_absolute() or ".." in path.parts or path.parts[0] not in
           {"SKILL.md", "interface.json", "references", "schemas", "scripts"} for path in assets):
        raise ValueError("Intake package asset is outside declared contracts")
    return assets


def schema_projection_closure(package: Path, assets: set[Path]) -> set[Path]:
    """Include actual local schema dependencies of the selected public contracts."""
    result = set(assets)
    pending = [path for path in assets if path.parts[0] == "schemas" and path.suffix == ".json"]

    def references(value):
        if isinstance(value, dict):
            if isinstance(value.get("$ref"), str):
                yield value["$ref"]
            for child in value.values():
                yield from references(child)
        elif isinstance(value, list):
            for child in value:
                yield from references(child)

    while pending:
        relative = pending.pop()
        for ref in references(json.loads((package / relative).read_text())):
            locator = ref.split("#", 1)[0]
            if not locator:
                continue
            dependency = (package / relative.parent / locator).resolve().relative_to(package.resolve())
            if dependency.parts[0] != "schemas" or not (package / dependency).is_file():
                raise ValueError(f"Selected public schema dependency is unavailable: {ref}")
            if dependency not in result:
                result.add(dependency)
                pending.append(dependency)
    return result


def intake_read_inventory(projection: Path, repository: Path, evidence: list[Path]) -> dict[str, list[str]]:
    from adapters.eval.intake_authoring import INTAKE_SKILLS

    contracts = set()
    for skill in INTAKE_SKILLS:
        package = projection if skill == INTAKE_SKILLS[-1] else projection / "flow-packages" / skill
        interface = json.loads((package / "interface.json").read_text())
        contracts.update(package / path for path in schema_projection_closure(package, intake_projection_assets(interface)) | public_projection_shared_assets(interface))
    return {
        "skill_contract": sorted(str(path) for path in contracts),
        "owner_file": sorted(str(repository / path) for path in intake_repository_assets(repository)),
        "case_file": sorted(str(path) for path in evidence),
    }


def public_projection_assets(interface: dict[str, Any]) -> set[Path]:
    assets = {Path("SKILL.md"), Path("interface.json")}
    if interface.get("id") == QUALIFICATION_SKILL:
        assets.update({
            Path("references/contract.md"),
            Path("schemas/semantic-result.schema.json"),
            Path("examples/semantic-result.json"),
            Path("examples/public-invocation.json"),
        })
    contracts = interface.get("public_contracts")
    if not isinstance(contracts, dict):
        raise ValueError("public Interface contracts are unavailable")

    def add_reference(reference: Any) -> None:
        if not isinstance(reference, dict):
            return
        value = reference.get("path")
        if not isinstance(value, str):
            return
        relative = Path(value)
        if relative.is_absolute() or not relative.parts or ".." in relative.parts:
            raise ValueError("public Interface contains an unsafe asset path")
        assets.add(relative)

    public_input = contracts.get("input")
    if isinstance(public_input, dict):
        add_reference(public_input.get("aggregate_schema"))
        for profile in public_input.get("profiles", []):
            if isinstance(profile, dict):
                add_reference(profile.get("schema"))
                add_reference(profile.get("example"))
    invocation = contracts.get("invocation")
    if not isinstance(invocation, dict):
        raise ValueError("public invocation contract is unavailable")
    wrapper = invocation.get("wrapper")
    if not isinstance(wrapper, str):
        raise ValueError("public wrapper locator is unavailable")
    wrapper_path = Path(wrapper)
    if wrapper_path.is_absolute() or not wrapper_path.parts or ".." in wrapper_path.parts:
        raise ValueError("public wrapper locator is unsafe")
    assets.add(wrapper_path)
    add_reference(invocation.get("error_schema"))
    add_reference(invocation.get("error_example"))
    for output in contracts.get("outputs", []):
        if isinstance(output, dict):
            add_reference(output.get("schema"))
            add_reference(output.get("example"))
    return assets

def public_projection_shared_assets(interface: dict[str, Any]) -> set[Path]:
    try:
        envelope = interface["public_contracts"]["invocation"]["call_local"]["envelope"]
    except (KeyError, TypeError):
        return set()
    if not isinstance(envelope, dict) or not isinstance(envelope.get("path"), str):
        raise ValueError("public call-local envelope reference is unavailable")
    relative = Path(envelope["path"])
    if relative.is_absolute() or not relative.parts or ".." in relative.parts:
        raise ValueError("public call-local envelope contains an unsafe asset path")
    # Shared invocation successors can reference the retained envelope. Include
    # those actual consumer-owned schema dependencies in the public projection.
    shared_root = Path(__file__).resolve().parents[2]
    assets, pending = {relative}, [relative]
    def references(value):
        if isinstance(value, dict):
            if isinstance(value.get("$ref"), str):
                yield value["$ref"]
            for child in value.values():
                yield from references(child)
        elif isinstance(value, list):
            for child in value:
                yield from references(child)
    while pending:
        current = pending.pop()
        for ref in references(json.loads((shared_root / current).read_text())):
            locator = ref.split("#", 1)[0]
            if not locator:
                continue
            dependency = (shared_root / current.parent / locator).resolve().relative_to(shared_root)
            if dependency.parts[0] != "consumers" or dependency.suffix != ".json":
                raise ValueError("Shared invocation dependency must remain consumer-owned")
            if dependency not in assets:
                assets.add(dependency); pending.append(dependency)
    return assets

def stage_public_projection(request: dict[str, Any], execution_root: Path) -> tuple[Path, Path, Path, str, str]:
    canonical_root = Path(request["package_root"]).resolve()
    interface = json.loads((canonical_root / "interface.json").read_text(encoding="utf-8"))
    if not isinstance(interface, dict) or interface.get("id") != request.get("skill_id"):
        raise ValueError("exact public Interface identity is unavailable")
    projection_root = execution_root / "public-packages" / str(request["skill_id"])
    projection_root.mkdir(parents=True, exist_ok=False)
    intake_flow = request.get("native_authoring_flow") == "standard_intake"
    public_assets = intake_projection_assets(interface) if intake_flow else public_projection_assets(interface)
    if request.get("native_execution_mode") == "semantic_authoring" and not intake_flow:
        from adapters.eval.native_adapter import additional_authoring_module
        module = additional_authoring_module(request["skill_id"], request.get("case_id"))
        if module is not None:
            paths = module.public_reads(canonical_root) if hasattr(module, "public_reads") else module.PUBLIC_READS
            public_assets.update(Path(path) for path in paths)
        else:
            public_assets.add(Path("references/contract.md"))
        # Make the split methods available without requiring every profile to read them.
        if request["skill_id"] in {
            "guru-author-task-plan",
            "guru-clarify-requirements",
            "guru-maintain-architecture-baseline",
            "guru-review-branch",
        }:
            public_assets.update(path.relative_to(canonical_root) for path in (canonical_root / "references").glob("*.md"))
        if request["skill_id"] == "guru-maintain-architecture-baseline":
            from adapters.eval.architecture_authoring import projection_assets
            from adapters.eval.fixture_io import public_input_path

            public = json.loads(public_input_path(request).read_text())
            public_assets.update(projection_assets(canonical_root, public))
        elif module is None:
            public_assets.add(Path("schemas/phase2-check.schema.json" if request["skill_id"] == "guru-check-task" else "schemas/semantic-result.schema.json"))
    public_assets = schema_projection_closure(canonical_root, public_assets)
    for relative in sorted(public_assets, key=lambda item: item.as_posix()):
        source = canonical_root / relative
        if source.is_symlink() or not source.is_file():
            raise ValueError(f"public projection asset is unavailable: {relative.as_posix()}")
        destination = projection_root / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, destination)
    shared_root = canonical_root.parents[1]
    for relative in sorted(public_projection_shared_assets(interface), key=lambda item: item.as_posix()):
        source = shared_root / relative
        destination = projection_root / relative
        if source.is_symlink() or not source.is_file() or destination.exists():
            raise ValueError(f"public shared projection asset is unavailable: {relative.as_posix()}")
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, destination)
    if (projection_root / "evals").exists() or any(path.name == "guru_team_trellis.py" for path in projection_root.rglob("*")):
        raise ValueError("public projection contains eval or private runtime assets")
    local_invocation = interface.get("public_contracts", {}).get("invocation")
    request_interface = request.get("interface")
    request_invocation = request_interface.get("public_invocation") if isinstance(request_interface, dict) else None
    if not isinstance(local_invocation, dict) or request_invocation != local_invocation:
        raise ValueError("side-local public invocation contract does not match exact package Interface")
    wrapper_relative = local_invocation["wrapper"]
    wrapper_path = projection_root / wrapper_relative
    skill_path = projection_root / "SKILL.md"
    skill_sha256 = hashlib.sha256(skill_path.read_bytes()).hexdigest()
    wrapper_sha256 = hashlib.sha256(wrapper_path.read_bytes()).hexdigest()
    if skill_sha256 != hashlib.sha256((canonical_root / "SKILL.md").read_bytes()).hexdigest():
        raise ValueError("public projection Skill bytes differ from canonical bytes")
    if wrapper_sha256 != hashlib.sha256((canonical_root / wrapper_relative).read_bytes()).hexdigest():
        raise ValueError("public projection wrapper bytes differ from canonical bytes")
    return projection_root, skill_path, wrapper_path, skill_sha256, wrapper_sha256

def public_runtime_target(request: dict[str, Any]) -> Path:
    target = request.get("runtime_target")
    if not isinstance(target, str) or not target:
        raise ValueError("public invocation runtime boundary is unavailable")
    candidate = Path(target)
    if not candidate.is_absolute() or candidate.is_symlink():
        raise ValueError("public invocation runtime boundary target is unsafe")
    resolved = Path(os.path.abspath(candidate))
    if not resolved.is_file() or not os.access(resolved, os.X_OK):
        raise ValueError("public invocation runtime boundary target is unavailable")
    return resolved

def runtime_residue(owner_repository: Path) -> list[Path]:
    """Return business runtime files, preserving the environment owner's selection."""
    from runtime.bootstrap import active_pointer_path
    selection = active_pointer_path(owner_repository)
    return [path for path in (owner_repository / ".trellis/.runtime").rglob("*")
            if path.is_file() and path != selection]


def qualification_runtime_environment(owner_repository: Path) -> dict[str, str]:
    assets = owner_repository / ".trellis/guru-team/runtime"
    checked = subprocess.run([sys.executable, "-S", str(assets / "bootstrap.py"),
                              "--repo", str(owner_repository), "--runtime-assets", str(assets),
                              "--check", "--json"], text=True, stdout=subprocess.PIPE,
                             stderr=subprocess.PIPE, check=False)
    try:
        selected = json.loads(checked.stdout)
    except ValueError as exc:
        raise ValueError("qualification managed runtime check failed") from exc
    if checked.returncode != 0 or selected.get("status") != "ok":
        raise ValueError("qualification managed runtime is unavailable")
    interpreter = Path(selected["interpreter"])
    return {"GURU_TEAM_PYTHON_CACHE_ROOT": str(interpreter.parents[3])}
