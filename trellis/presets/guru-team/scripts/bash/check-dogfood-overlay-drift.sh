#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DEFAULT_REPO_ROOT="$(cd "$SCRIPT_DIR/../../../../.." && pwd)"
REPO_ROOT="$DEFAULT_REPO_ROOT"

usage() {
  cat <<'USAGE'
Usage: check-dogfood-overlay-drift.sh [--repo <path>]

Validate the current Guru-owned claims and managed asset/package closure, then
compare the canonical Guru Team workflow with installed dogfood copies, verify
the exact Antigravity/Claude/Codex/Cursor installed selection and selected native
projections, and verify managed workflow specs exist and match. These checks
provide normal version/drift binding, not an
authenticity boundary. The command is read-only and exits non-zero on ownership
failure or when any managed copy is missing or different.
USAGE
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --repo)
      if [[ $# -lt 2 ]]; then
        echo "Missing value for --repo" >&2
        exit 2
      fi
      REPO_ROOT="$2"
      shift 2
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "Unknown argument: $1" >&2
      usage >&2
      exit 2
      ;;
  esac
done

REPO_ROOT="$(cd "$REPO_ROOT" && pwd)"
OWNERSHIP_CHECK="$REPO_ROOT/trellis/presets/guru-team/scripts/bash/check-upstream-ownership.sh"
RUNTIME_ASSETS="$REPO_ROOT/trellis/skills/guru-team/runtime"
DOGFOOD_CHECK="$REPO_ROOT/trellis/presets/guru-team/scripts/python/verify_dogfood_platform_selection.py"

if [[ ! -x "$OWNERSHIP_CHECK" ]]; then
  echo "Missing executable ownership validator: $OWNERSHIP_CHECK" >&2
  exit 2
fi

"$OWNERSHIP_CHECK" --repo "$REPO_ROOT" --json

if [[ ! -f "$DOGFOOD_CHECK" ]]; then
  echo "Missing dogfood platform validator: $DOGFOOD_CHECK" >&2
  exit 2
fi

"$RUNTIME_ASSETS/resolve-python.sh" \
  "$REPO_ROOT" \
  "$RUNTIME_ASSETS" \
  "$DOGFOOD_CHECK" \
  --repo "$REPO_ROOT" \
  --json

missing=0
changed=0
workflow_drift=0
preset_drift=0

workflow_source="$REPO_ROOT/trellis/workflows/guru-team/workflow.md"
workflow="$REPO_ROOT/.trellis/workflow.md"
if [[ ! -f "$workflow_source" || ! -f "$workflow" ]]; then
  printf 'MISSING %s\n' ".trellis/workflow.md"
  missing=$((missing + 1))
  workflow_drift=1
elif ! cmp -s "$workflow_source" "$workflow"; then
  printf 'CHANGED %s\n' ".trellis/workflow.md"
  changed=$((changed + 1))
  workflow_drift=1
fi

while IFS= read -r semantic_spec_source; do
  relative="${semantic_spec_source#$REPO_ROOT/trellis/presets/guru-team/}"
  display_relative=".trellis/$relative"
  semantic_spec="$REPO_ROOT/.trellis/$relative"
  if [[ ! -f "$semantic_spec_source" || ! -f "$semantic_spec" ]]; then
    printf 'MISSING %s\n' "$display_relative"
    missing=$((missing + 1))
    preset_drift=1
  elif ! cmp -s "$semantic_spec_source" "$semantic_spec"; then
    printf 'CHANGED %s\n' "$display_relative"
    changed=$((changed + 1))
    preset_drift=1
  fi
done < <(find "$REPO_ROOT/trellis/presets/guru-team/spec/workflow" -maxdepth 1 -type f -name '*.md' | sort)

if [[ "$missing" -gt 0 || "$changed" -gt 0 ]]; then
  printf 'Dogfood workflow/overlay drift detected: %s missing, %s changed\n' "$missing" "$changed" >&2
  if [[ "$workflow_drift" -gt 0 ]]; then
    printf 'Restore or switch .trellis/workflow.md through the official Trellis workflow marketplace using the intended immutable Guru Team source; preset apply does not manage this path. See trellis/presets/guru-team/README.md.\n' >&2
  fi
  if [[ "$preset_drift" -gt 0 ]]; then
    printf 'For Guru preset-owned overlay/spec copies, the AI selects the owner from the actual update scope and target state. Ordinary current-only apply/reapply uses trellis/presets/guru-team/scripts/bash/apply.sh --repo %q. Existing-checkout tools-only maintenance uses the complete source-owned guru-upgrade-tools contract while preserving Task/session state; an old-Task apply diagnostic does not select migration or permit bypassing the gate. Inspect any .new/.bak files through the selected owner.\n' "$REPO_ROOT" >&2
  fi
  exit 1
fi

echo "Dogfood workflow, selected platform projections, and spec copies match canonical Guru Team sources."
