# Delivery Candidate and implementation operations

## Fixed Delivery range

Select the development baseline, Delivery content range and PR target separately.
Author and the original implementation coordinator own range selection.
After knowledge integration/readback and local TaskCommit, start in the verified
Task worktree's repository root. From `pre_review_committed` take `task_ref`,
`delivery_key` and `branch_review_commit` (H). Verify that H is this checkout's
actual HEAD. **Even on a clean tree supply both `--head` and `--paths` with
at least one reviewed content file.**

This entry serves the current Git `pull_request` Delivery with its original
Identity/Ensure-validated Git checkout, C4 binding and current selection.
With context, missing or different selection returns to original Bind/Selection;
without context, the exact explicit key still requires the original checkout
and public relationship checks. Terminal and unsupported profiles stop.
The existing upstream `delivery.py candidate --kind git_free` and its legal
consumers retain their separate boundary; this bridge adds no Git-free Delivery.

The constructor recovers the same Delivery's existing fixed B first. Otherwise
it uses the unique greatest actual prior delivered head ancestral to current
HEAD, then the explicitly selected development baseline or the unique merge
base of one locally available observed target commit. The two baseline
options are mutually exclusive. Missing or incomparable prior facts return
to this owner. No fetch, integration or state write occurs. Record B and its
source in the existing Delivery design. Planning H0 is an observation, not the
final implementation head. Do not repeat D1 in D2 or add a Task baseline field.

### Construct the Candidate

Review `git diff --name-only <B> <H>` against the actual committed scope.
Pass the reviewed repository-relative content files as separate arguments,
including deleted files. If a directory changed, enumerate its files. Never
pass a directory or use Task, session or private metadata as content.
Keep the existing metadata exclusions (`.trellis/tasks`, `.trellis/workspace`,
`.trellis/.runtime`, `.trellis/guru-team/extension.json` and `.DS_Store`).
When constructing with a dirty increment, include its actual content paths
too. The constructor adds all committed B..HEAD content paths, but still
requires a nonempty path list. If no content file qualifies, stop and return
the gap to the range owner.

Use this installed public entry. Replace placeholders with reviewed facts.
This form uses an explicit development baseline. For an observed target,
replace `--development-base <B>` with `--observed-target <OID>`. For a retained
or prior-delivery base, omit that option. Keep `--head` and `--paths` in all
three cases. `--delivery-key` accepts inline JSON, a regular UTF-8 JSON file
or `-` for stdin.

```bash
bash .trellis/guru-team/scripts/bash/construct-delivery-candidate.sh \
  --root . --task <task_ref> --delivery-key '<DeliveryKey-JSON>' \
  --development-base <B> --head <H> --paths <file...>
```

Do not import Guru runtime modules or copy a content-identity algorithm.

### Public implementation operations

The constructor's stdout is the existing complete Candidate object:
`{kind,content_ref,paths,head_ref,base_ref}`. Capture its original exit,
stdout and stderr before consuming it. A nonzero exit supplies no Candidate;
follow the reported field and original recovery owner. Keep the result local.
On exit code 0 verify `base_ref` and `head_ref` equal the complete B and H
commit OIDs, `paths` contains the complete nonempty set of content files
and `content_ref` is present. Use that entire object unchanged. Never fill
its digest or Git facts by hand. Construction supplies facts only.

After checking the complete committed scope and genuine engineering results,
the implementation owner assembles the existing public operation. Here
`delivery_key` is the original TaskCommit key and `candidate` is the parsed
constructor stdout. Use the implementation owner declared by the current workflow.

```python
operation = {
    "api_version": "1.0",
    "operation": "begin_check",
    "key": delivery_key,
    "owner_role": "implementation",
    "owner_id": "guru-delivery-implementation-projection",
    "expected_phase": "implementing",
    "candidate": candidate,
}
```

Serialize the complete operation as one JSON argument in the same worktree.

```bash
python3 .trellis/scripts/delivery.py begin-check --task <task_ref> --input '<operation-JSON>'
```

Alternatively supply the path to a regular UTF-8 JSON file outside the
worktree. Remove temporary files immediately after use, including on error
or abandonment. `begin-check --input` does not accept `-` for stdin.
Leave no dirty input or output file in the worktree.

Verify exit code 0 and public phase `checking` for this Delivery. On failure
preserve the first diagnostic and stop. If the operation result is uncertain,
check the actual public Delivery before continuing with the original owner.
Only the independent merged Review owner judges the fixed committed candidate
and records the real check/full_review results. Neither command gives a
semantic pass or formal Skill exit.

For legal rework, read the shared Public Delivery rework input section at the
repository-relative locator
`.trellis/spec/workflow/companion-scripts.md#public-delivery-rework-input`.
Use its common field and carrier instructions and public parameter sources.
The current original stage owner retains the actual scope and dependency
judgments; the specific implementation scope-revision duties below still apply.

After original Clarify publishes a whole-scope revision during implementing,
the implementation coordinator checks the reviewed slice anchors against the
actual `accepted_scope` and consumes Clarify's allocation judgment before
assigning current-slice work. For an independent capability left to successor
responsibility, Author refreshes the current slice's necessary sources,
boundaries, dependencies and unique Policy while preserving its actual
implementation/acceptance boundary. Same-slice repairs and immediate
replacement refresh the affected planning and reviews. An invalid old slice
uses the original coordinator's legal rework or withdrawal/replanning; it
cannot proceed to publication under superseded behavior. When the current slice
is in `checking`, `blocked`, or has known gaps, apply Clarify's
independent-delivery proposal and pre-existing gap disposition rules without
silently folding old-gap repairs into an independent change or deferring a gap
that blocks required acceptance. Creation establishes
the next Delivery only when successor implementation is needed. Preserve the
fixed range and actual predecessor facts described above in every route.

For the existing current-slice scope-revision rework path, use
`owner_role=implementation`, `expected_phase=implementing`,
`target_role=planning`, `affected_results=[planning,check,full_review,readiness]`
and the reviewed current `scope_ref`; `reason` is that current authority.
After success, project only `mode/task_ref/delivery_key/source_selection/
revision_refs` into Author `delivery_active_task_scope_change`. On output loss,
first reread the explicit Delivery: matching planning scope and all four
cleared results recover the same handoff without another rework or approval.
Otherwise retain the actual mismatch and original owner.

For whole-slice withdrawal during implementing, the same original coordinator
reviews the scope decision, reason and evidence. Submit the existing
`operation=stop` envelope with implementation owner, actual implementing phase
and its reviewed `result={result_id,owner_id,reason,scope_decision,evidence}`;
the three reference fields use the original public AuthorityRef/array shapes.
Use `python3 .trellis/scripts/delivery.py stop --task <TaskRef>
--input <operation.json>`. The public store retains the exact stop result and
releases its matching selections. Output loss retries this unchanged original
operation/result, including an interrupted release, without a second stop or
new result identity. A separate explicit release uses `delivery.py release`
only after reading this session's exact retained terminal selection; it is
not a mandatory second action. The returned operation key projects only
TaskId/generation plus existing TaskRef to original Completion. Stopped is
neither delivered nor completed. Planning and later-stage scope/withdrawal
profiles retain their own original Skill owners.
