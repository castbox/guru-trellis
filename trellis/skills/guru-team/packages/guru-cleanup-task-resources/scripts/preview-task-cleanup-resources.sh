#!/usr/bin/env bash
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
LAUNCHER="$SCRIPT_DIR/../../../runtime/launch.sh"
[[ -f "$LAUNCHER" ]] || LAUNCHER="$SCRIPT_DIR/../../../../runtime/launch.sh"
[[ -f "$LAUNCHER" ]] || { echo 'Install or upgrade the complete Guru Team preset.' >&2; exit 2; }
export GURU_TEAM_SKIP_SELECTION_HINT_WRITE=1
# Worktree inspection uses git status. Keep its index refresh in memory.
export GIT_OPTIONAL_LOCKS=0
source "$LAUNCHER" preview-task-cleanup-resources "$@"
