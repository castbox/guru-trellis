---
name: guru-cleanup-task-resources
description: Clean sealed Guru-owned resources or explicitly selected manual and machine-handoff targets.
---

# Guru Cleanup Task Resources

Before substantive output, read `.trellis/spec/workflow/clear-technical-writing.md`
in full and apply it within this entry's existing scope. Until that read succeeds,
use only short progress messages or concrete missing-dependency diagnostics.
State the current action or missing item; make no unverified claim. If the file
cannot be read, pause substantive output, then read it and resume the same
request when available. No additional approval is needed for that recovery.

Read `.trellis/spec/workflow/workflow-contract.md#interaction-budget` before
any confirmation, choice or clarification. This Skill retains its own action
plan, confirmation boundary and execution/recovery contract.

Current Task archive verification uses stable identity/generation and actual
public Closure together with committed Finish summary/target ancestry, never
Task development status. Keep exact sealed/manual resource selection.
Failed cleanup preserves completed
Task and delivered facts; original business trees and provider resources are
not implied cleanup targets.

## Public invocation and JSON carriers

For `normal`, `select_explicit_cleanup_targets`, and `machine_handoff`, pass
`--input` and `--semantic-result` as paths to separate regular UTF-8 files.
Each file contains one JSON object and must not itself be a symlink.
This command does not read inline JSON or stdin, including the `-` shorthand.
Absolute paths are accepted. Relative paths resolve first from `--root`
(the current directory when omitted), then from this package.

After completing this profile's semantic review and any required deletion
confirmation, invoke the installed public wrapper from a retained checkout
outside the selected deletion set:

```bash
bash .trellis/guru-team/skills/packages/guru-cleanup-task-resources/scripts/invoke.sh \
  --root . --input /path/to/cleanup-input.json \
  --semantic-result /path/to/cleanup-semantic.json --json
```

Add `--confirmed-cleanup` only under the deletion-confirmation boundary below.
The file paths above are placeholders for caller-authored input and judgment;
package examples describe their shapes and do not supply current results.

## Read-only resource preview

Before Finish and again from the retained checkout after Finish, run this
query with the absolute checkout root, exact TaskId and lifecycle generation.
A relative `--root` resolves from the launcher's repository root.

```bash
bash .trellis/guru-team/skills/packages/guru-cleanup-task-resources/scripts/preview-task-cleanup-resources.sh \
  --root "$checkout" --task-id "$task_id" --lifecycle-generation "$generation" --json
```

Use the intermediate receipt's `result` only for review. The query requires
no seal and never performs deletion. Do not read the private ledger directly.
`ownership=registered` can have an empty `resources` list.
`ownership=resource_ownership_missing` means no registration for this
generation. Report that gap and exclude automatic deletion. A failed query
also stops automatic deletion.

Compare each resource by kind, full ref and applicable checkout path or
remote name and repository. Current resources change from `state=current`
to `state=cleanup_pending` at sealing. Check `present`, `live_head`, worktree `dirty`
and local branch `checked_out`. A missing target has no live HEAD. Before
Finish, a remote may already have a publication head. After Finish, verify
`finish_result_id` against the handoff and compare each live HEAD with its
`expected_cleanup_head`. Allow only the planned advance to the bookkeeping
commit for current resources. Earlier retired targets retain their own
expected HEAD. The Agent judges the match and reports discrepancies.

## Deletion confirmation

Before Finish, the Agent previews the archive and bookkeeping PR together
with the Guru-owned linked worktree paths, local branches and remote refs
from the read-only query. One confirmation under Interaction Budget covers
Finish and the listed normal deletions after `success`.

After success switch to a retained checkout in the same Git common-dir outside
the deletion set. Normal Cleanup consumes only ResourceSealRefDTO and resolves
Guru-owned incarnations from the ledger. Independently compare the sealed
resources and live facts with the preview. For an exact match invoke
`profile=normal` with `--confirmed-cleanup` directly without a second prompt.
The seal carries no authorization. Never persist the dialogue confirmation.

If the preview or confirmation is unavailable, a worktree is dirty, HEAD
differs from the sealed bookkeeping commit, the set changes, no retained
checkout exists or Finish returns `manual_cleanup_required`, stop and report.
Obtain separate confirmation for the exact eligible targets after resolving
the discrepancy. No confirmation overrides live checks. Partial or failed
Cleanup leaves the verified Finish archive intact.

- **Action** — The Agent checks ownership, paths and refs against the
  confirmed preview and invokes `scripts/invoke.sh --confirmed-cleanup`
  for the matching normal plan. Only the executor deletes resources.
- **Boundary** — The executor preserves caller-owned and unknown resources.
  It deletes managed remote refs with `--force-with-lease` at the exact
  sealed HEAD. Missing terminal ownership returns `manual_cleanup_required`
  with live candidates for this call, without reconstructing ownership.
- **Verified signal** — The Agent checks `cleaned` against `git ls-remote`,
  `git worktree list` and `git show-ref` for the selected resources.

For `manual_cleanup_required`, the common-dir Finish result identifies the archived
task and summary in its target commit; the retained invocation checkout may
still be behind that commit.
`select_explicit_cleanup_targets` first accepts an empty
`selected_candidate_ids` list with the exact terminal Finish identity and
returns the live candidates. Its next call accepts only selected candidate IDs
from that result.
Machine handoff has a separate profile.

For #454, the former public `manual` profile and `manual_selection_required`
exit are retired without aliases. Callers replace `selected_targets` with
`selected_candidate_ids` from the current `manual_cleanup_required` output.
The changed input, semantic-result and aggregate-output schema IDs are 3.0;
the unchanged normal and machine-handoff output shapes retain their IDs.
Invoke from a retained checkout of the same Git common-dir that is outside
the selected deletion set (`--root` may name that checkout). After Finish in a
linked task worktree, first move the Cleanup invocation to the retained
checkout. If none is available, stop for manual disposition; do not attempt
to remove the invoking checkout.

The executor rechecks the exact Git ref, HEAD and registered worktree state
before each deletion.
An absent resource converges through the same ledger resolution. Normal cleanup
removes linked worktrees, then local branches, then remote branches under exact
HEAD checks. A moved or dirty target blocks the affected action. The shared
ledger resolves the complete Guru-owned pending set only after deletion.
Caller-owned retained resources are never included in normal deletion. An exact
common-dir result receipt lets the same Finish seal input recover the same
`cleaned` output after successful deletion and lost output; an unrelated stale
inventory still blocks.

## Explicit candidate selection and machine handoff

- **Action** — Only `select_explicit_cleanup_targets` uses candidate IDs.
  The Agent enumerates candidates, verifies ownership, common-dir, kind, ref,
  live HEAD, registered clean checkout path (if any) and current non-use.
  The Agent shows the exact paths and refs and confirms this preview afresh
  under Interaction Budget, including any matching second segment for
  dedicated `caller_owned` targets. It then invokes
  `scripts/invoke.sh --confirmed-cleanup`.
- **Boundary** — Selection grants no ownership. With a ledger the executor
  accepts only `caller_owned` entries marked `retained/manual_only`.
  Without a ledger the Agent verifies attribution against the terminal
  Finish result.
  The executor checks the set and each deletion. Active entries or bindings
  block even from an older checkout. Stale or dirty candidates also block.
  For other Task directories the executor excludes the target branch, verifies
  first-parent retirement ancestry and checks for changes in task-owned
  commits. It compares subtree IDs with the baseline at every sync and at
  the tip. Unproven inheritance returns `blocked`
  (`resource_in_current_use`).
- **Verified signal** — The Agent verifies `cleaned` against live Git refs
  and worktrees. Selected resources are absent and unselected ones remain.

Machine handoff reads a released source inventory and resolves only
its Guru-owned pending local resources. Explicit selection and machine handoff require independent deletion
confirmation and can reread a recorded result after output loss. The active
#434 workflow invokes normal Cleanup after Finish; this package does not
choose the global consumer route.

Read `.trellis/spec/workflow/companion-scripts.md#intermediate-command-stdout-10` for receipts and `result` projection.
Only the declared public invocation emits a formal exit; follow its consumer and positive-exit conditions.
