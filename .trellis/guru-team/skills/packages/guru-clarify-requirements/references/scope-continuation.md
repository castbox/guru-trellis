# Task scope judgment and acceptance

Apply the shared [Clarify responsibilities](../SKILL.md#core-semantic-responsibility--cross-stack-design-iron-laws)
and the [planning body contract](../../guru-author-task-plan/references/planning-body.md).
For acceptance, review the actual root PRD against the
[Task PRD template](../../guru-author-task-plan/templates/task-prd.md).
Use [Scope Acceptance Authoring](#scope-acceptance-authoring) for all three calls.

## Delivery scope revision

Use delivery_active_task_scope_change with exact DeliveryKey, or
delivery_task_scope_revision with TaskKey when whole-task scope changes and
no current Delivery is needed. Initial whole-Task scope after public Task
creation uses the latter profile with source_exit=created and the Creation
resume target. Null accepted_scope is not approval. Review current source,
whole-task authority and the affected Delivery plan when present. Return the
original source_selection/revision_refs and scope_action (revised, no_change
or withdrawal_required) to Author task_scope_requirements. This pre-Author
judgment does not accept_scope or write PRD.

When new requirements affect an existing Delivery, decide their allocation
before adding implementation or acceptance work to that slice. Read the
complete introduced source and compare it with the already accepted
requirements, behavior and acceptance contract. Use that accepted contract as
the baseline to separate defect repairs or equivalent wording corrections that
restore the original contract (same-slice rework) from new capabilities beyond
that contract (added-responsibility allocation), as well as requirements
replacing old behavior. Do not classify a repair as a new requirement merely
because observable behavior changes after the fix, and do not rewrite a new
capability into an existing anchor to bypass allocation judgment. An
instruction to continue the same Task does not require the same Delivery;
preserve an explicit choice to deliver together in the current batch.

Explain what the current candidate still lacks, how the new requirement
depends on it, and whether postponement preserves a lawful independently
deliverable slice. Apply these conditions through the existing owners:

- Original-contract repairs, inseparable dependencies and requirements that
  must replace behavior immediately follow same-slice rework and the affected
  planning reviews.
- An independently postponable capability whose source permits staged delivery
  stays in the same Task's remaining responsibility. Author refreshes only the
  current slice's necessary sources, boundaries, dependencies and Policy; the
  added implementation and acceptance do not automatically enter that slice.
  When successor implementation is needed, original Creation establishes the
  next Delivery without creating a second current execution selection.
- If the new requirement makes the old slice invalid, its current stage owner
  performs legal rework or withdrawal/replanning. Old behavior that is no
  longer accepted cannot be published under the old contract.

When new input is confirmed as added responsibility for this Task, ask the
requester to choose explicitly between the current Delivery and a successor
Delivery, with no default assignment. Ask only for a real business-scope or
delivery-timing choice under `.trellis/spec/workflow/workflow-contract.md#interaction-budget`,
without adding a fixed question or approval round. A prior blanket instruction
such as "do not ask me" or "use the preferred option" does not override genuine
new-requirement ambiguity or scope-allocation choices; consume an explicit,
concrete prior delegation only within its actual scope. If content is already
mixed, judge its actual separability before selecting the route. Preserve the
complete fixed B..HEAD and dirty content under the existing Candidate/base
and Review contracts; a new Delivery identity, fewer selected paths or an
undelivered commit presented as a delivered predecessor cannot narrow them.

When the current Delivery is in `checking`, `blocked`, or carries known gaps,
and a new change does not depend on fixing those gaps and can be independently
verified, proactively propose delivering it as a separate slice. After
requester confirmation, handle it through the existing Clarify, Author and
Creation paths above without silently expanding the work to fix the
pre-existing gaps.

When implementation discovers a pre-existing gap, first explain its impact,
estimated effort and whether it blocks the current Delivery, then ask the
requester to choose among fixing it now, deferring it to a successor Delivery,
or tracking it in a follow-up Issue. A gap that genuinely blocks required
acceptance of the current Delivery cannot be bypassed through deferral wording.

Clarify owns this allocation judgment. The current stage owner executes its
legal rework/stop, Author writes the actual slice boundary and unique Policy,
and Creation owns successor creation. Approval and the later Publication
readiness/execute retain their current responsibility boundaries; the workflow
only routes existing exits.
Carry the result through the existing source_selection/revision_refs,
scope_action, scope_ref and planning bodies without adding an allocation field,
ledger or review step. Whole-Task acceptance still follows the Author and
Clarify publication sequence below before affected-stage execution.

Partial revision returns to the same Delivery's earliest affected owner after
post-Author scope acceptance. Whole withdrawal returns to its current stage
owner for legal public stop and automatic selection release: task_scope must
not impersonate another role. Existing PR/history survives; PR closure/cleanup
remain independent. No-current-Delivery closeout and evidence refresh do not
create empty slices. Legacy active_task_scope_change requires the pinned old
complete installation; it is not a current fallback or schema-2 writer.

## Whole-scope writer and publication migration (schema2)

The single Author owns root whole requirements, while this same Clarify owner
owns the initial source/scope judgment and the post-Author scope publication.
New Delivery scope profiles emit scope_ready2.0 before authoring with original
source_selection/revision_refs and scope_action; they perform no accept_scope.
The task_scope_requirements_acceptance profile consumes the actual Author
scope_requirements_ready requirements_locator plus the original current source
selection. After fresh semantic review it binds the root PRD real revision and
calls installed accept_scope using the declared task_scope owner. It returns
scope_ready2.0 with TaskKey to Creation or affected-stage routing. Missing source
selection refreshes Clarify; it is not recovered from PRD/metadata. Scope-only
writing is not Task Planning and cannot reach Architecture/Approval/Activation.

### Scope Acceptance Authoring

The three current schema2 scope profiles use
`.trellis/guru-team/skills/packages/guru-clarify-requirements/schemas/semantic-scope-continuation-2.0.schema.json` for `owner_result`.
Skip record and check. Use the repository root of the verified Task worktree
as the working directory (`Path.cwd()`, where `.trellis/scripts` lives).
Do not enter the Task directory. Send `{public_input, owner_result}` with
`owner_result.public_input` equal to the outer `public_input`. Use only
`--invocation` (a JSON file or `-` for stdin) and optional `--json`.
Never add `--root`, `--input` or `--owner-result`.

```bash
bash .trellis/guru-team/skills/packages/guru-clarify-requirements/scripts/invoke.sh --invocation - --json
```

Author `typed_exit`, `reason` and `ai_review_gate` (`status`, `summary`).
For `scope_ready` include `source_selection`, nonempty unique `revision_refs`
and the reviewed `scope_action`. Each selected source has a `locator`, `section`
and `authority_kind` (`requirement`, `design_constraint` or `advisory`).
For acceptance, set `public_input.profile=task_scope_requirements_acceptance`,
use the current `mode` and copy `task_ref` and `requirements_locator` from
Author's public output. Retain the original `source_selection` and
`revision_refs` in `public_input`. For `typed_exit=scope_ready`, copy both
unchanged into `owner_result`. After reviewing Author's actual root PRD,
the current Clarify AI must supply `owner_result.authority` itself.
Use `no_change` only when the actual authority equals the existing
`accepted_scope`. Only a successful review warrants `status=passed`.
A digest alone does not establish that review.

`authority` uses the upstream public `AuthorityRef` `{locator, revision}` from
`.trellis/delivery-contract.md`. For this profile, `locator` must be the actual
Author `requirements_locator`, exactly `<task_ref>/prd.md` relative to the
repository root. `revision` must be `sha256:` followed by the lowercase
SHA256 of that file's raw bytes. Read the whole file, including its existing
line endings and final newline; do not hash parsed text, JSON, an old accepted
scope, or another owner's private result. The installed executor independently
reads this file and checks equality with `owner_result.authority` before the
public operation. The upstream reference remains opaque to this package's
schema; the installed public parser/store owns its structural definition.

From the verified repository root, this ordinary file-reading command returns
the current digest and path (replace the example path with the actual locator):

```bash
shasum -a 256 .trellis/tasks/demo/prd.md
```

Set `revision` to `sha256:` followed by the command's first output value.
The complete envelope example is
`.trellis/guru-team/skills/packages/guru-clarify-requirements/examples/task-scope-requirements-acceptance-invocation.json`. Its digest binds
the UTF-8 bytes of `Reviewed whole Task requirements.` followed by one LF.
Replace its locator, digest, selected sources, revision references and review
judgments with the current facts. Feed the complete adapted JSON through stdin
to the invoke command above; the example file is an authoring shape, not a
current result or a ready-to-replay acceptance.

For `blocked`, retain the real blocked Gate (`status=blocked`) and reason; `authority` may be
omitted. The two pre-Author profiles `delivery_active_task_scope_change` and
`delivery_task_scope_revision` omit `authority` and retain their existing
`scope_ready` inputs. This condition documents the existing executor success
domain: acceptance without the reviewed authority never succeeded. Such an
ordinary omission now fails schema validation at `owner_result.authority`;
after confirming the same PRD is still current, complete that field and invoke
again. A changed PRD still requires fresh review and its new factual binding;
do not update a digest to prolong an old judgment. Existing successful calls,
same-authority retries and stale-content rejection retain their semantics.

On command failure retain the first diagnostic and stop the handoff. On
exit code 0 consume the actual `exit_id`. A pre-Author `scope_ready` 2.0
omits `task_key`. After acceptance, verify the returned `task_key` and
the Task's public `accepted_scope` against the actual root PRD locator
and revision before routing. `blocked` cannot publish scope.

Legacy `active_task_scope_change` and missing-key gate results remain historical
validation assets only (see [historical-migrations.md](historical-migrations.md));
current installations re-enter the proper scope/Delivery owner afresh.
