"""Public and installed Skill file projections owned by the preset installer."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path


def _load_installed_projection_rules():
    installed_path = (
        Path(__file__).resolve().parents[5]
        / "trellis/skills/guru-team/runtime/installed.py"
    )
    spec = importlib.util.spec_from_file_location(
        "_guru_preset_installed_projection_rules",
        installed_path,
    )
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Unable to load projection rules from {installed_path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


_INSTALLED_RULES = _load_installed_projection_rules()
CACHE_DIR_NAMES = _INSTALLED_RULES.CACHE_DIR_NAMES


def skill_package_source_files(package_root: Path) -> list[Path]:
    return sorted(
        path
        for path in package_root.rglob("*")
        if path.is_file()
        and not path.is_symlink()
        and not CACHE_DIR_NAMES.intersection(path.relative_to(package_root).parts)
        and path.suffix not in {".pyc", ".pyo"}
    )


def skill_package_installed_files(package_root: Path) -> list[Path]:
    """Return package files that belong in the installed runtime projection."""
    return _INSTALLED_RULES.filter_installed_package_files(
        package_root,
        skill_package_source_files(package_root),
    )


def skill_platform_public_files(package_root: Path) -> list[Path]:
    """Return the minimal platform-discoverable projection using the runtime SSOT allowlist."""
    interface = json.loads((package_root / "interface.json").read_text(encoding="utf-8"))
    return _INSTALLED_RULES.filter_platform_public_files(
        package_root,
        interface,
        skill_package_source_files(package_root),
    )
