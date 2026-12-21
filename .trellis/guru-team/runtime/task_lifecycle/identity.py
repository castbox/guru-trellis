from __future__ import annotations

import json
import re
import subprocess
from dataclasses import dataclass
from pathlib import Path, PurePosixPath
from typing import Any, Iterator

from .errors import LifecycleContractError
from .git_facts import TaskObjectReader, inspect_repository
from .source import normalize_repo_ref, normalize_source


TASK_ID_PATTERN = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")
ACTIVE_TASK_REF = re.compile(r"^\.trellis/tasks/(?!archive(?:/|$))[^/]+$")
ARCHIVE_TASK_REF = re.compile(r"^\.trellis/tasks/archive/[0-9]{4}-[0-9]{2}/[^/]+$")
HISTORY_METADATA = re.compile(r"\.trellis/tasks/(?:archive/.+/)?[^/]+/task\.json")
LEGACY_URL_ISSUE_HINT = re.compile(r"^GitHub issue: https://github\.com/([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)/issues/([1-9][0-9]*)$")
_MISSING = object()
_CURRENT_TASK_FIELDS = frozenset({
    "id", "name", "lifecycle_generation", "source", "title", "description",
    "status", "dev_type", "scope", "package", "priority", "createdAt",
    "completedAt", "base_branch", "worktree_path", "commit", "pr_url",
    "children", "parent", "relatedFiles", "notes", "meta",
})
_LEGACY_TASK_FIELDS = (_CURRENT_TASK_FIELDS - {"lifecycle_generation", "source"}) | {
    "branch", "creator", "assignee", "subtasks",
}


@dataclass(frozen=True)
class TaskArtifactIdentity:
    task_id: str
    task_ref: str
    lifecycle_generation: int
    lifecycle_state: str
    legacy: bool = False

    @property
    def lifecycle_key(self) -> tuple[str, int]:
        return self.task_id, self.lifecycle_generation

    def as_dto(self) -> dict[str, Any]:
        return {
            "task_id": self.task_id,
            "task_ref": self.task_ref,
            "lifecycle_generation": self.lifecycle_generation,
        }


@dataclass(frozen=True)
class ArchivedIssueCandidate:
    task_id: str
    task_ref: str
    lifecycle_generation: int
    archive_head: str


def normalize_task_id(value: Any, *, field_path: str = "task_id") -> str:
    if not isinstance(value, str) or not TASK_ID_PATTERN.fullmatch(value):
        raise LifecycleContractError(
            "invalid_task_id",
            field_path,
            "Use an [A-Za-z0-9][A-Za-z0-9._-]* value.",
        )
    return value


def task_id_key(value: Any, *, field_path: str = "task_id") -> str:
    return normalize_task_id(value, field_path=field_path).casefold()


def normalize_task_ref(value: Any, *, field_path: str = "task_ref") -> str:
    if not isinstance(value, str) or not value or "\\" in value:
        raise LifecycleContractError(
            "invalid_task_ref", field_path, "Use one canonical repository-relative POSIX task locator."
        )
    path = PurePosixPath(value)
    if path.is_absolute() or path.as_posix() != value or any(part in {"", ".", ".."} for part in path.parts):
        raise LifecycleContractError(
            "invalid_task_ref", field_path, "Use one canonical repository-relative POSIX task locator."
        )
    if not (ACTIVE_TASK_REF.fullmatch(value) or ARCHIVE_TASK_REF.fullmatch(value)):
        raise LifecycleContractError(
            "invalid_task_ref", field_path, "Point to one active task or monthly archived task directory."
        )
    return value


def normalize_generation(value: Any = _MISSING, *, field_path: str = "lifecycle_generation") -> int:
    if value is _MISSING:
        return 0
    if type(value) is not int or value < 0:
        raise LifecycleContractError(
            "invalid_lifecycle_generation", field_path, "Use a non-negative integer; an absent legacy value reads as 0."
        )
    return value


def lifecycle_generation(metadata: dict[str, Any], *, field_path: str = "task.lifecycle_generation") -> int:
    if not isinstance(metadata, dict):
        raise LifecycleContractError("invalid_task_metadata", "task", "Use one task metadata object.")
    return normalize_generation(metadata.get("lifecycle_generation", _MISSING), field_path=field_path)


def _task_refs(repo_root: Path) -> Iterator[str]:
    """Discover metadata-backed tasks, leaving historical evidence directories alone."""

    tasks = repo_root / ".trellis" / "tasks"
    if tasks.is_symlink():
        raise LifecycleContractError(
            "invalid_task_ref", ".trellis/tasks", "Keep the canonical task store free of symlink-backed components."
        )
    if not tasks.is_dir():
        return
    for candidate in sorted(tasks.iterdir(), key=lambda item: item.name):
        if candidate.name == "archive":
            continue
        if candidate.is_symlink():
            raise LifecycleContractError(
                "invalid_task_ref", candidate.relative_to(repo_root).as_posix(),
                "Keep canonical task artifacts free of symlink-backed components.",
            )
        metadata = candidate / "task.json"
        if not candidate.is_dir() or not (metadata.exists() or metadata.is_symlink()):
            continue
        yield candidate.relative_to(repo_root).as_posix()
    archive = tasks / "archive"
    if archive.is_symlink():
        raise LifecycleContractError(
            "invalid_task_ref", ".trellis/tasks/archive", "Keep the canonical task archive free of symlink-backed components."
        )
    if not archive.is_dir():
        return
    for month in sorted(archive.iterdir(), key=lambda item: item.name):
        if not re.fullmatch(r"[0-9]{4}-[0-9]{2}", month.name):
            continue
        if month.is_symlink():
            raise LifecycleContractError(
                "invalid_task_ref", month.relative_to(repo_root).as_posix(),
                "Keep canonical archive locators free of symlink-backed components.",
            )
        if not month.is_dir():
            continue
        for candidate in sorted(month.iterdir(), key=lambda item: item.name):
            if candidate.is_symlink():
                raise LifecycleContractError(
                    "invalid_task_ref", candidate.relative_to(repo_root).as_posix(),
                    "Keep canonical task artifacts free of symlink-backed components.",
                )
            metadata = candidate / "task.json"
            if not candidate.is_dir() or not (metadata.exists() or metadata.is_symlink()):
                continue
            yield candidate.relative_to(repo_root).as_posix()


def _read_task_metadata(repo_root: Path, task_ref: str) -> dict[str, Any]:
    ref = normalize_task_ref(task_ref)
    root = repo_root.resolve()
    directory = root / ref
    metadata = directory / "task.json"
    try:
        current = root
        for part in (*PurePosixPath(ref).parts, "task.json"):
            current /= part
            if current.is_symlink():
                raise LifecycleContractError(
                    "invalid_task_ref", ref, "Keep canonical task artifacts free of symlink-backed components."
                )
        if directory.is_symlink() or not directory.is_dir() or metadata.is_symlink() or not metadata.is_file():
            raise LifecycleContractError("task_not_found", ref, "Resolve a current canonical task artifact.")
        metadata.resolve().relative_to(root)
        data = json.loads(metadata.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise LifecycleContractError("invalid_task_metadata", f"{ref}/task.json", "Repair the task metadata JSON.") from exc
    except LifecycleContractError:
        raise
    except (OSError, ValueError) as exc:
        raise LifecycleContractError("invalid_task_ref", ref, "Keep the task artifact inside the selected repository.") from exc
    if not isinstance(data, dict):
        raise LifecycleContractError("invalid_task_metadata", f"{ref}/task.json", "Use one task metadata object.")
    return data


def _read_identity(repo_root: Path, task_ref: str) -> TaskArtifactIdentity:
    ref = normalize_task_ref(task_ref)
    data = _read_task_metadata(repo_root, ref)
    archived = ref.startswith(".trellis/tasks/archive/")
    if data.get("schema_version") == "2.0":
        from ..delivery_projection.adapter import upstream_modules
        try:
            record = upstream_modules(repo_root).delivery_schema.parse_task_v2(data)
        except ValueError as exc:
            raise LifecycleContractError(getattr(exc, "code", "invalid_task_metadata"), ref, "Read a valid upstream Task schema-2 record; do not reconstruct it from a legacy status.") from exc
        return TaskArtifactIdentity(record["id"], ref, record["lifecycle_generation"], "archived" if archived else "active")
    legacy = archived or _known_legacy_active_metadata(data) or _current_task_metadata(data, archived=archived)
    if not legacy:
        raise LifecycleContractError("unsupported_legacy_task", ref, "The task metadata does not match the current upstream schema. Load guru-maintain-legacy-task from a complete matching new source and select this exact task checkout for conversion or historical closeout; the old target parser is not a prerequisite. Full-installation Plan2 remains a separate guru-upgrade-installation choice.")
    return TaskArtifactIdentity(
        normalize_task_id(data.get("id"), field_path=f"{ref}/task.json.id"),
        ref,
        lifecycle_generation(data, field_path=f"{ref}/task.json.lifecycle_generation"),
        "archived" if archived else "active",
        legacy,
    )


def _known_legacy_active_metadata(data: dict[str, Any]) -> bool:
    """Recognize old headers for reservation only, never lifecycle use."""

    if (
        not set(data) <= _LEGACY_TASK_FIELDS
        or not {"id", "name", "title", "status", "creator", "assignee"} <= set(data)
    ):
        return False
    strings = {"id", "name", "title", "description", "status", "priority", "createdAt", "notes", "creator", "assignee"}
    nullable = {"dev_type", "scope", "package", "completedAt", "base_branch", "worktree_path", "commit", "pr_url", "parent", "branch"}
    return (
        all(isinstance(data[field], str) for field in strings & set(data))
        and all(data[field] is None or isinstance(data[field], str) for field in nullable & set(data))
        and all(isinstance(data[field], list) and all(isinstance(item, str) for item in data[field])
                for field in {"children", "relatedFiles", "subtasks"} & set(data))
        and ("meta" not in data or isinstance(data["meta"], dict))
    )


def _current_task_metadata(data: dict[str, Any], *, archived: bool) -> bool:
    if set(data) not in (_CURRENT_TASK_FIELDS, _CURRENT_TASK_FIELDS | {"branch"}):
        return False
    try:
        lifecycle_generation(data)
        normalize_source(data["source"])
    except LifecycleContractError:
        return False
    required_strings = ("name", "title", "description", "status", "priority", "createdAt", "notes")
    nullable_strings = ("dev_type", "scope", "package", "completedAt", "base_branch", "worktree_path", "commit", "pr_url", "parent")
    return (
        (not archived or data["status"] == "completed")
        and all(isinstance(data[field], str) for field in required_strings)
        and all(data[field] is None or isinstance(data[field], str) for field in nullable_strings)
        and all(isinstance(data[field], list) and all(isinstance(item, str) for item in data[field])
                for field in ("children", "relatedFiles"))
        and isinstance(data["meta"], dict)
        and ("branch" not in data or data["branch"] is None or isinstance(data["branch"], str))
    )


def _task_identities(repo_root: Path) -> tuple[TaskArtifactIdentity, ...]:
    root = repo_root.resolve()
    rows = []
    for ref in _task_refs(root):
        try:
            rows.append(_read_identity(root, ref))
        except LifecycleContractError:
            if not ref.startswith(".trellis/tasks/archive/"):
                raise
    return tuple(rows)


def task_inventory(repo_root: Path) -> tuple[TaskArtifactIdentity, ...]:
    return tuple(row for row in _task_identities(repo_root) if not row.legacy)


def _read_reserved_task_id(repo_root: Path, task_ref: str) -> str:
    """Read identity only; lifecycle/schema classification has another consumer."""
    data = _read_task_metadata(repo_root, task_ref)
    return normalize_task_id(data.get("id"), field_path=f"{task_ref}/task.json.id")


def _identity_reservations(repo_root: Path) -> Iterator[tuple[str, str]]:
    root = repo_root.resolve()
    for ref in _task_refs(root):
        try:
            yield _read_reserved_task_id(root, ref), ref
        except LifecycleContractError as exc:
            if ref.startswith(".trellis/tasks/archive/") and exc.code in {
                "task_not_found", "invalid_task_metadata", "invalid_task_id",
            }:
                continue
            raise


def task_target_exists(root: Path, ref: str) -> bool:
    """Even an empty directory reserves the locator. Never follow task links."""
    current = root
    for part in PurePosixPath(ref).parts:
        current /= part
        if current.is_symlink():
            raise LifecycleContractError("invalid_task_ref", current.relative_to(root).as_posix(),
                                         "Keep canonical task artifacts free of symlink-backed components.")
    if (current / "task.json").is_symlink():
        raise LifecycleContractError("invalid_task_ref", ref,
                                     "Keep canonical task artifacts free of symlink-backed components.")
    return current.exists()


def task_identity_reservation(repo_root: Path, task_id: str, task_ref: str) -> str | None:
    """Locate an occupied id/ref without interpreting unrelated lifecycle fields."""
    key = task_id_key(task_id)
    ref = normalize_task_ref(task_ref)
    root = repo_root.resolve()
    if task_target_exists(root, ref):
        return ref
    for existing_id, existing_ref in _identity_reservations(root):
        if existing_id.casefold() == key:
            return f"{existing_ref}/task.json"
    return None


class TaskTreeIdentities:
    """Share decoded blob identities, never a path or source-specific verdict."""

    def __init__(self, reader: TaskObjectReader, task_id: str, task_ref: str):
        self.reader = reader
        self.key = task_id_key(task_id)
        self.target = task_ref
        self.decoded: dict[str, tuple[object, bool]] = {}

    def _identity(self, head: str, path: str) -> tuple[object, bool]:
        oid = self.reader.blob_oid(head, path)
        if oid is not None and oid in self.decoded:
            return self.decoded[oid]
        raw = self.reader.read_path(head, path)
        # Non-UTF-8 JSON and BOMs can have different meanings for the byte
        # decoder (history) and the text file reader (checkout).
        utf8 = raw is not None and not raw.startswith(b"\xef\xbb\xbf") and b"\0" not in raw[:4]
        try:
            data = json.loads(raw) if raw is not None else None
        except UnicodeDecodeError:
            utf8 = False
            data = None
        except json.JSONDecodeError:
            data = None
        result = (data.get("id", "") if isinstance(data, dict) else _MISSING, utf8)
        if oid is not None and raw is not None:
            self.decoded[oid] = result
        return result

    def checkout(self, head: str, root: Path) -> tuple[str | None, bool]:
        """Return the occupied locator and whether the tree alone established it."""
        paths = []
        for path in self.reader.paths_under(head, ".trellis/tasks"):
            # Only the checkout can tell whether a differently cased name
            # resolves to the canonical metadata file or archive directory.
            folded = path.casefold()
            if (folded.endswith("/task.json") and not path.endswith("/task.json")
                    or "/task.json/" in folded
                    or folded.startswith(".trellis/tasks/archive/") and not path.startswith(".trellis/tasks/archive/")):
                return task_identity_reservation(root, self.key, self.target), False
            ref = path.removesuffix("/task.json")
            metadata = ref != path and (ACTIVE_TASK_REF.fullmatch(ref) or ARCHIVE_TASK_REF.fullmatch(ref))
            if self.reader.is_special_tree_entry(head, path) and (
                metadata or ACTIVE_TASK_REF.fullmatch(path) or ARCHIVE_TASK_REF.fullmatch(path)
                or re.fullmatch(r"\.trellis/tasks/archive(?:/[0-9]{4}-[0-9]{2})?", path)
            ):
                # A link or submodule needs the actual
                # filesystem component checks in their original order.
                return task_identity_reservation(root, self.key, self.target), False
            if metadata:
                paths.append(path)
        self.reader.prepare(head, paths)
        # Git's byte order puts archive among active names and compares "/" as
        # part of each path. The filesystem reader sorts directory names first.
        for path in sorted(paths, key=lambda name: (name.startswith(".trellis/tasks/archive/"), name.split("/"))):
            ref = normalize_task_ref(path.removesuffix("/task.json"))
            value, utf8 = self._identity(head, path)
            if not utf8:
                return task_identity_reservation(root, self.key, self.target), False
            try:
                if value is _MISSING:
                    raise LifecycleContractError("invalid_task_metadata", path, "Use one task metadata object.")
                key = task_id_key(value, field_path=f"{path}.id")
            except LifecycleContractError:
                if ARCHIVE_TASK_REF.fullmatch(ref):
                    continue
                raise
            if key == self.key:
                return path, True
        return None, True

    def history(self, head: str) -> str | None:
        paths = [path for path in self.reader.paths_under(head, ".trellis/tasks")
                 if HISTORY_METADATA.fullmatch(path)]
        self.reader.prepare(head, paths)
        for path in paths:
            value, _ = self._identity(head, path)
            target = path.removesuffix("/task.json") == self.target
            if value is _MISSING:
                if target:
                    raise LifecycleContractError("invalid_task_identity", path,
                                                 "Resolve the task artifact on the local branch.")
                continue
            if target or str(value).casefold() == self.key:
                return path
        return None


def _archived_lifecycle_candidates(repo_root: Path, matches: list[tuple[str, str]]) -> list[tuple[str, str]]:
    """Exclude only a retained predecessor related by a public maintenance writer."""
    root = repo_root.resolve()
    historical_sources = set()
    for task_id, ref in matches:
        if not ARCHIVE_TASK_REF.fullmatch(ref):
            continue
        try:
            migration = root / ref / "migration"
            formal = (migration / "formal-archive-reactivation.json").is_file()
            provenance = migration / ("formal-archive-reactivation.json" if formal else "archive-resume.json")
            resumed = json.loads(provenance.read_text(encoding="utf-8"))
            if not isinstance(resumed, dict):
                continue
            source_ref = normalize_task_ref(resumed.get("archive_ref"))
            original_ref = normalize_task_ref(resumed.get("original_task_ref"))
            if (not ARCHIVE_TASK_REF.fullmatch(source_ref) or not ACTIVE_TASK_REF.fullmatch(original_ref)
                    or source_ref == ref or (task_id, source_ref) not in matches):
                continue
            current = _read_identity(root, ref)
            source = _read_task_metadata(root, source_ref)
            if formal:
                from ..delivery_projection.adapter import _installed_modules
                from .git_facts import commit_path_bytes, inspect_repository
                # The installed public relation reader owns legacy family,
                # generation and source projection. Keep the Git binding here.
                native = _installed_modules(root, ("task_utils",)).task_utils
                if (current.legacy
                        or commit_path_bytes(inspect_repository(root), resumed.get("archive_commit", ""), source_ref + "/task.json")
                        != (root / source_ref / "task.json").read_bytes()
                        or native.task_id_collisions(task_id, root / ".trellis/tasks", root, exclude=root / ref)):
                    continue
                historical_sources.add(source_ref)
                continue
            source_generation = lifecycle_generation(source)
            if (current.legacy or source.get("schema_version") == "2.0"
                    or source.get("id") != task_id
                    or resumed.get("key") != {"task_id": task_id, "lifecycle_generation": source_generation}
                    or source_generation > current.lifecycle_generation):
                continue
            # The public writer retained these exact bytes; Finish only moved
            # their containing task tree. Reservation itself keeps both records.
            if (migration / "source-task.json").read_bytes() == (root / source_ref / "task.json").read_bytes():
                historical_sources.add(source_ref)
        except (OSError, ValueError, LifecycleContractError):
            # Missing/stale provenance cannot remove an identity collision.
            continue
    return [(task_id, ref) for task_id, ref in matches if ref not in historical_sources]


def resolve_task_ref(repo_root: Path, task_ref: Any, *, expected_task_id: Any | None = None) -> TaskArtifactIdentity:
    ref = normalize_task_ref(task_ref)
    selected_id = _read_reserved_task_id(repo_root.resolve(), ref)
    if expected_task_id is not None and selected_id != normalize_task_id(expected_task_id, field_path="expected_task_id"):
        raise LifecycleContractError(
            "invalid_task_identity", "expected_task_id", "Use the immutable TaskId declared by the selected task artifact."
        )
    selected = _read_identity(repo_root.resolve(), ref)
    if selected.legacy:
        raise LifecycleContractError("unsupported_legacy_task", ref, "Old records reserve identity but are not lifecycle candidates. Load guru-maintain-legacy-task from a complete matching new source and select this exact task checkout for conversion or historical closeout; the old target parser is not a prerequisite. Full-installation Plan2 remains a separate guru-upgrade-installation choice.")
    if selected.lifecycle_state == "active":
        return _resolve_current_identity(repo_root, selected)
    matches = [(task_id, locator) for task_id, locator in _identity_reservations(repo_root)
               if task_id.casefold() == selected_id.casefold()]
    matches = _archived_lifecycle_candidates(repo_root, matches)
    if len(matches) != 1:
        raise LifecycleContractError("task_id_casefold_collision", "task_id", "Resolve the duplicate archived TaskId before lifecycle use.")
    return selected


def _resolve_current_identity(repo_root: Path, selected: TaskArtifactIdentity) -> TaskArtifactIdentity:
    from ..delivery_projection.adapter import CurrentCheckoutPort, official_session_port
    root = repo_root.resolve()
    official = official_session_port(root)
    try:
        facts = official.repository_facts(root)
        if facts.common_dir is not None:
            from .branch_store import BranchBindingStore, TaskLifecycleKey
            binding = BranchBindingStore(inspect_repository(root)).read(
                TaskLifecycleKey(selected.task_id, selected.lifecycle_generation))
            if binding is None:
                # Identity precedes initial C4 establishment. The public parser
                # has validated this artifact; C4 still owns binding selection.
                occupied = [ref for task_id, ref in _identity_reservations(root)
                            if ACTIVE_TASK_REF.fullmatch(ref)
                            and task_id.casefold() == selected.task_id.casefold()]
                if len(occupied) != 1:
                    raise LifecycleContractError("task_id_casefold_collision", "task_id", "Resolve duplicate active TaskIds before initial binding.")
                return selected
        resolved = CurrentCheckoutPort(official, root).resolve_task_identity(
            facts, selected.task_id, selected.lifecycle_generation)
    except (ValueError, OSError, RuntimeError) as exc:
        code = str(exc).split(":", 1)[0]
        if code == "ambiguous_task_identity": code = "task_id_casefold_collision"
        raise LifecycleContractError(code, "task_id", str(exc)) from exc
    if resolved.task_ref != selected.task_ref or resolved.workspace.resolve() != root:
        raise LifecycleContractError("invalid_task_identity", "task_ref", "Use the active Task resolved by the target's public resolver in the selected checkout.")
    return selected


def task_resource_state(repo_root: Path | str, metadata: dict[str, Any]) -> str:
    """Task resource eligibility, never Delivery development-stage routing."""
    if metadata.get("schema_version") == "2.0":
        from ..delivery_projection.adapter import upstream_modules
        try:
            upstream_modules(repo_root).delivery_schema.parse_task_v2(metadata)
        except ValueError as exc:
            raise LifecycleContractError(getattr(exc, "code", "invalid_task_metadata"), "task.json", "Resolve the public Task record before resource operations.") from exc
        return "active"
    raise LifecycleContractError("unsupported_task_schema", "task.json", "Use the public Task schema-2 installation. Old records reserve identity and status is not execution authority. Load guru-maintain-legacy-task from a complete matching new source with the exact task checkout; full-installation Plan2 remains a separate guru-upgrade-installation choice.")


def resolve_task_id(repo_root: Path, task_id: Any) -> TaskArtifactIdentity:
    requested = normalize_task_id(task_id)
    reservations = list(_identity_reservations(repo_root))
    active = [(candidate_id, ref) for candidate_id, ref in reservations
              if ACTIVE_TASK_REF.fullmatch(ref) and candidate_id.casefold() == requested.casefold()]
    if active:
        # Read the selected generation; the installed resolver owns active uniqueness.
        exact = next((ref for candidate_id, ref in active if candidate_id == requested), active[0][1])
        selected = _read_identity(repo_root.resolve(), exact)
        if selected.legacy:
            raise LifecycleContractError("unsupported_legacy_task", exact, "Old records reserve identity but require the original maintenance owner before current lifecycle use.")
        if selected.task_id != requested:
            raise LifecycleContractError("invalid_task_identity", "task_id", "Use the exact TaskId spelling.")
        return _resolve_current_identity(repo_root, selected)
    matches = [(candidate_id, ref) for candidate_id, ref in reservations
               if candidate_id.casefold() == requested.casefold()]
    matches = _archived_lifecycle_candidates(repo_root, matches)
    if not matches:
        raise LifecycleContractError("task_not_found", "task_id", "Select an existing active or archived TaskId.")
    if len(matches) != 1:
        raise LifecycleContractError("task_id_casefold_collision", "task_id", "Resolve duplicate canonical task artifacts.")
    if matches[0][0] != requested:
        raise LifecycleContractError("invalid_task_identity", "task_id", "Use the exact TaskId spelling.")
    selected = _read_identity(repo_root.resolve(), matches[0][1])
    if selected.legacy:
        raise LifecycleContractError("unsupported_legacy_task", selected.task_ref, "Old records reserve identity but are not lifecycle candidates. Load guru-maintain-legacy-task from a complete matching new source and select this exact task checkout for conversion or historical closeout; the old target parser is not a prerequisite. Full-installation Plan2 remains a separate guru-upgrade-installation choice.")
    return selected


def discover_archived_issue_candidate(
    repo_root: Path, repo_ref: str, issue_number: int, archive_head: str,
) -> ArchivedIssueCandidate:
    """Locate one exact Issue archive; legacy matches are diagnostic only."""

    repository = inspect_repository(repo_root)
    source_repo = normalize_repo_ref(repo_ref)
    if type(issue_number) is not int or issue_number < 1:
        raise LifecycleContractError("invalid_source_relation", "issue_number", "Use a positive source Issue number.")
    matches: list[ArchivedIssueCandidate] = []
    origin_is_source = origin_matches(repository.context_path, source_repo)
    identities = _task_identities(repo_root)
    archives = [artifact for artifact in identities if artifact.lifecycle_state == "archived"]
    paths = [f"{artifact.task_ref}/{name}" for artifact in archives
             for name in ("finish-summary.json", "task.json")]
    with TaskObjectReader(repository) as reader:
        committed = reader.prepare(archive_head, paths)
        for artifact in archives:
            summary_ref = f"{artifact.task_ref}/finish-summary.json"
            task_ref = f"{artifact.task_ref}/task.json"
            try:
                summary_bytes = reader.read_path(committed, summary_ref)
                summary = json.loads(summary_bytes) if summary_bytes is not None else None
                del summary_bytes
                task_bytes = reader.read_path(committed, task_ref)
                task = json.loads(task_bytes) if task_bytes is not None else None
                del task_bytes
            except (UnicodeDecodeError, json.JSONDecodeError):
                continue
            if not isinstance(summary, dict) or not isinstance(task, dict):
                continue
            if "source" in task:
                try:
                    source = normalize_source(task["source"])
                except LifecycleContractError:
                    continue
                matched = (source.get("kind"), source.get("repo_ref"), source.get("number"), source.get("disposition")) == (
                    "issue", source_repo, issue_number, "exact_source",
                )
            else:
                clues: list[set[int]] = []
                github = summary.get("github", {})
                indexed = github.get("source_issues") if isinstance(github, dict) else None
                if origin_is_source and isinstance(indexed, list) and indexed:
                    numbers = {number for number in indexed if type(number) is int and number > 0}
                    if numbers:
                        clues.append(numbers)
                scope = task.get("scope", "")
                url_hint = LEGACY_URL_ISSUE_HINT.fullmatch(scope) if isinstance(scope, str) else None
                if url_hint and url_hint[1] == source_repo:
                    clues.append({int(url_hint[2])})
                if url_hint and url_hint[1] != source_repo and any(issue_number in clue for clue in clues):
                    raise LifecycleContractError("archived_issue_candidate_not_unique", "source_issue", "Conflicting archive Issue repositories require manual disposition.")
                if len(clues) > 1 and any(clue != clues[0] for clue in clues[1:]) and any(issue_number in clue for clue in clues):
                    raise LifecycleContractError("archived_issue_candidate_not_unique", "source_issue", "Conflicting archive Issue clues require manual disposition.")
                matched = bool(clues) and all(clue == {issue_number} for clue in clues)
            if not matched:
                continue
            if artifact.legacy:
                finished = task.get("status") == "completed"
            else:
                from ..delivery_projection.adapter import upstream_modules
                public_record = upstream_modules(repo_root).delivery_schema.parse_task_v2(task)
                completions = [r for r in public_record["completion_results"]
                               if r["lifecycle_generation"] == artifact.lifecycle_generation
                               and r["accepted_scope"] == public_record["accepted_scope"]]
                finished = bool(completions) and any(
                    r["lifecycle_generation"] == artifact.lifecycle_generation
                    and r["completion_result_id"] == completions[-1]["result_id"]
                    for r in public_record["closure_results"])
            if (
                task.get("id") != artifact.task_id
                or (not artifact.legacy and normalize_generation(task.get("lifecycle_generation", 0)) != artifact.lifecycle_generation)
                or not finished
                or summary.get("task", {}).get("archive_dir") != artifact.task_ref
                or summary.get("task", {}).get("status") != "completed"
            ):
                continue
            matches.append(ArchivedIssueCandidate(artifact.task_id, artifact.task_ref, artifact.lifecycle_generation, archive_head))
    if not matches:
        raise LifecycleContractError(
            "archived_issue_candidate_not_found", "source_issue",
            "No archive has a unique exact source Issue clue; continue normal task discovery.",
        )
    if len(matches) != 1:
        raise LifecycleContractError(
            "archived_issue_candidate_not_unique", "source_issue",
            "Review the exact source Issue and archive Git identity before Reactivate.",
        )
    if any(row.legacy for row in identities if row.task_ref == matches[0].task_ref):
        raise LifecycleContractError("unsupported_legacy_task", matches[0].task_ref, "Old archives are read-only diagnostics, not Reactivate candidates. Load guru-maintain-legacy-task from a complete matching new source for selected-task maintenance; full-installation Plan2 remains a separate guru-upgrade-installation choice.")
    return matches[0]


def origin_matches(repo_root: Path, repo_ref: str) -> bool:
    result = subprocess.run(
        ["git", "remote", "get-url", "origin"], cwd=repo_root, text=True, capture_output=True, check=False,
    )
    if result.returncode != 0:
        return False
    url = result.stdout.strip().casefold()
    repo_ref = repo_ref.casefold()
    return url in (f"https://github.com/{repo_ref}", f"https://github.com/{repo_ref}.git",
                   f"git@github.com:{repo_ref}", f"git@github.com:{repo_ref}.git",
                   f"ssh://git@github.com/{repo_ref}", f"ssh://git@github.com/{repo_ref}.git")


__all__ = [
    "ArchivedIssueCandidate", "TaskArtifactIdentity", "discover_archived_issue_candidate", "lifecycle_generation", "normalize_generation", "normalize_task_id",
    "normalize_task_ref", "origin_matches", "resolve_task_id", "resolve_task_ref", "task_id_key", "task_inventory", "task_resource_state",
]
