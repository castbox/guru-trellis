# Recorder authoring and carriers

This section owns the input recipe for `scripts/review-branch.sh`. Complete
the selected profile's independent semantic review and AI Gate first. The
recorder records that judgment; it does not select findings, sufficiency or
the exit. Workflow and standalone use the same authoring and carrier rules.

## Delivery judgments and projection

Semantic authoring contains candidate_classifications, semantic_review,
delivery_review, verification_evidence={evidence}, adequacy_review (each dimension
has status/summary/evidence), gate_judgments (check and full_review each have the
actual outcome/summary), and planning_revision (null except planning_stale).
Use `.trellis/guru-team/skills/packages/guru-review-branch/examples/authoring-delivery-passed-2.0.json` for structure, never as a pass.
No reviewer transcript, metadata or authorization enters this result.
The recorder supplies objective identity, scope/plan/Planning/candidate binding and original rollback binding only.
The ordinary private schema is delivery-review-gate-2.0 (schema_version8.0);
alignment uses alignment-2.0. Archive retains its separate archived-1.0 contract.

After the actual AI Gate, invoke review-branch, check-review-gate and invoke.
Recorder/checker return non-formal receipts. Invoke records actual check with
Planning predecessor, then actual full_review with that check predecessor.
Both outcomes are authored by the semantic owner; neither is inferred from the
other. These required slots project one review, not two semantic rounds. Only
both exact current results permit passed2.0. No standalone development Check
or second checkpoint is produced. Failed projection retains this one checkpoint;
same-candidate retry verifies it and records only the missing step. After
checkpoint retirement, matching actually recorded public results recover lost
stdout. Missing necessary semantic coverage requires actual review, never empty pass.

## Current schemas and authoring

For current versions use [committed review](contract.md#single-post-commit-independent-review)
and the selected profile. Archive retains its original separate authoring fields
and dedicated read-only gate. Scope revision/withdrawal use their original
public invocation, not this recorder. Legacy maintenance keeps its named entry.
Public input and semantic authoring remain separate. The recorder computes
only schema/Skill identity, timestamp, normalized profile/intent, task locator,
commit/base/content facts, integration pair, rollback binding and local digest.
Never copy another owner's checkpoint or example identities.

## Use the existing carriers and command sequence

Both recorder arguments `--skill-input` and `--semantic-review-file` accept a
regular UTF-8 JSON file or `-` for one JSON object on stdin. Absolute file paths
are accepted; relative files resolve from the repository root, then the package
root. Inline JSON and nonregular file carriers are not supported by these
arguments. Use at most one `-` in a recorder invocation and provide the other
object as a regular file. These rules describe the existing loader; they add
no carrier or parser.

After the actual AI Gate, the ordinary file-based sequence is:

```bash
"$GURU_BRANCH_REVIEW_PACKAGE/scripts/review-branch.sh" \
  --root . --task "$TASK_REF" --skill-input review-input.json \
  --semantic-review-file semantic-review.json --typed-exit "$REVIEW_EXIT"
"$GURU_BRANCH_REVIEW_PACKAGE/scripts/check-review-gate.sh" \
  --root . --task "$TASK_REF" --expected-exit "$REVIEW_EXIT" \
  --delivery-key "$DELIVERY_KEY_JSON"
"$GURU_BRANCH_REVIEW_PACKAGE/scripts/invoke.sh" --input review-input.json
```

Here the package path is the installed public package, `TASK_REF` and
`DELIVERY_KEY_JSON` are the actual selected public identity, and `REVIEW_EXIT`
is this owner's completed judgment. The two files contain the actual objects
described above. Capture each command's exit/stdout/stderr and stop consumption
on failure. The recorder and checker return intermediate receipts, not public
passes; only the successful final invocation returns the declared typed DTO.

For these recorder profiles, public invocation `--input` likewise accepts a
regular JSON file or `-`; `--invocation` accepts a regular file or `-` containing
exactly `{"public_input": ...}`. Pass the same actual public input, not the
semantic file, generated gate or checker receipt. Profile-specific invocation
and recovery follow the [reading map](contract.md#reading-map).

## Gate And Exits

After the AI gate exists, `review-branch` writes one compact owner-private
`review-gate.json` at
`.trellis/.runtime/guru-team/owner-checkpoints/<task-key>/<delivery-uuid>/review-gate.json` and
returns only a minimal task/exit/checkpoint receipt. The task owner and package
resolver determine the path; callers cannot choose a gate locator.
`check-review-gate` resolves that exact checkpoint and validates
objective structure, task/base/reviewed-content identity, complete range, finding
lifecycle, fresh-final intent, facts digest and exact consumer. It never
decides review sufficiency, severity or route. The checker recalculates
`guru-reviewed-content-1.0`: excluded task/runtime metadata may change without
staling the gate, while any reviewed-content change makes it stale. Git commit
anchors remain responsible only for review range and finding ancestry.

The current gate schema directly records this Branch Review owner's final
candidate classifications and, for every candidate, the direct-consumer witness
`requirement_refs`, `supported_entry_refs`, `existing_caller_refs`,
`honest_action_sequence`, `defect_observation`, and `excluded_assumptions`.
It never stores or points to qualification stdout, a result/report, a temporary
locator, or a qualification checkpoint. Legacy gates are stale and require a
fresh complete Branch Review.

The Branch Review public wrapper accepts current public input only, internally
reruns `check-review-gate`, validates the selected output schema and never
accepts caller-authored gate or checker output. The semantic owner's passing
conclusion is provisional. The caller may use the formal wording "Branch
Review passed" only after both the official checker and the public wrapper
return `passed` for the same current task, committed range, review commit, and
reviewed-content identity. A recorder receipt, provisional owner conclusion,
or checker result without the wrapper result cannot support that announcement.
The checker returns `status=owner_checkpoint_validated` and
`formal_exit=false`; it is objective checkpoint evidence only, never a Branch
Review result.
Successful `passed`,
`continuity_passed`, and zero-payload stop `blocked` projection deletes the
checkpoint and empty owner directory. `implementation_required`, `planning_stale` and
`scope_confirmation_required` retain the same checkpoint for their mapped
same-owner re-entry; a
duplicate invocation deterministically returns the same DTO and creates no
second state. Publication eligibility receives the minimal typed DTO and live Git
facts; it never reads or deletes Branch Review private state. A failed checker
or invalid projection retains the checkpoint for same-owner repair. Missing
after retirement, wrong-task/base/HEAD/content, unsafe components, and symlink
ancestors or gate files fail closed.

The current Delivery private gate uses delivery-review-gate-2.0, schema_version8.0,
with the public key, actual two judgments, nine dimensions and profile identity.
For continuity review_commit is current task_head; prior review HEAD remains
separate. Old gates never become current by rewriting their version or owner.

Return exactly one of:

- `passed`: minimal `task_ref`, `delivery_key`, `full_review_result_id`,
  and `branch_review_commit` seed for
  `guru-publication-entry-router`, only after the current Branch Review-stage
  Architecture result passes independently;
- `continuity_passed`: current Delivery output projects the public key, exact pair and
  candidate identity to the workflow-owned `guru-base-continuity-passed-router`,
  sets `branch_review_commit` to the current continuity-reviewed `task_head`,
  and resumes the original target without claiming a full Branch Review;
- `implementation_required`: public key, `branch_review_commit` and current finding refs;
- `scope_confirmation_required`: public key and exact proposal refs;
- `blocked`: stable reason/remediation only;
- `delivery_stopped`: Task locator and TaskKey for whole-task Completion;
- `planning_stale`: actual planning repair/scope handoff to guru-task-check-planning-router.

Unknown, multiple, stale, unmapped or consumer-mismatched results fail closed.
