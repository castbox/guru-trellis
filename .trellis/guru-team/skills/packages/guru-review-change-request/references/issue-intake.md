# Existing Issue Readiness

`judgment_mode=semantic`. Use this method for local Intake, supplement returns and independent readiness.
Read the complete live Issue title/body, effective discussions and review comments,
necessary prerequisite deliveries and code changes that affect prior conclusions.
Judge actual coverage, currency, independent delivery and remaining conditions.
A comment's presence, format, author, age or count never establishes readiness.
Clear historical comments can suffice; no comment alone is not a blocker.
Apply the original [Issue content method](../../guru-clarify-requirements/references/issue-content.md)
and its shared validation reference within those ten dimensions, including
responsibility boundaries, minimal acceptance and later-round evidence reuse.
For both Intake and independent review, check implementation and acceptance
against the agreed repository boundary under `delivery_unit_consistency`.
Distinguish excluded cross-repository and cluster reminders from obligations.
Compare the body with confirmed diagnoses and contracts under
`requirement_completeness`. Report material omissions or excess obligations
without editing. In Intake, return ordinary gaps through the supplement exits below.

## Ten readiness dimensions

Under the shared [readiness gate](../SKILL.md#core-readiness-gate--cross-stack-design-iron-laws)
and [qualification rules](../SKILL.md#qualification-applicability), judge each
dimension in order. Use the evidence needed for the current request.

1. `requirement_completeness` — Do the goal, conditions, exclusions, accepted
   design commitments and observable acceptance resolve material choices?
2. `delivery_unit_consistency` — Can this repository deliver and verify the
   whole agreed unit independently, including its necessary dependencies?
3. `implementation_target_evidence` — Which real entry, component and consumers
   establish where the change belongs?
4. `claimed_behavior_current` — Which reported behaviors still hold?
5. `current_implementation_gap` — What remains between actual and required behavior?
6. `docs_code_tests_consistency` — Do current documentation, code and tests
   agree on the relevant behavior and evidence limits?
7. `archived_history_constraints` — Which earlier decisions or results still apply?
8. `duplicate_reuse_validity` — Does any overlapping work affect the proposed
   scope or invalidate an existing reuse decision?
9. `target_authority_current` — Is this still the intended Issue with the
   reviewed content, discussion and source roles?
10. `prerequisite_hash_linkage` — Do actual prerequisite facts and any supplied
    bindings cover this review? Use the selected source and actual return for
    Intake. Independent review requires no prerequisite hash.

Review only. Do not take over duplicate selection, clarification or Issue
editing. Apply the complete matching Guru runtime and freshness requirements
in both modes. Keep the review local and never persist authorization.

## Input and local recording

For `public_input` set `profile=existing_issue_intake`. Copy Sync's
`handoff_mode` to `mode` and `exit_id` to `source_exit` (`baseline_ready` or
`synced`). Retain the exact `issue={repo_ref, number}` and `continuation_id`.
For `base_source`, copy a read
source's kind/selected_ref/commit unchanged. A genuine synchronized source uses
kind=synced_branch, normalized selected_base as selected_ref and decision_head
as commit. Keep the original full Sync stdout available call-locally if complete
Intake becomes necessary. It cannot be rebuilt from these three source fields.

`issue_review_return` keeps that exact Issue/source/continuation. Its separate
closed variants carry actual context_result or requirements_result with source_refs;
Clarify also supplies source_selection. Project
the actual producer result_summary to the corresponding result field, preserving
all other identity/source fields. Add only profile=issue_review_return and map
exit_id to source_exit. Do not handwrite a producer result or copy its private
owner checkpoint. Reread changed authority and judge remaining coverage yourself.

For these two profiles use
`.trellis/guru-team/skills/packages/guru-review-change-request/schemas/issue-review-owner-2.0.schema.json`.
Supply the unchanged `public_input`, one `typed_exit`, `result_summary`,
`source_refs` (strings), `source_selection` (each `locator`, `section` and
`authority_kind` of `requirement`, `design_constraint` or `advisory`),
and `dimensions` as ten `{id, conclusion}` entries in the order above.
Author `ai_review_gate` with `summary` and `status` (`passed` for `ready`,
`blocked` for `blocked`, otherwise `reroute`). Include `gap` for a supplement
and `review_focus` only for `supplement_requirements`. Omit `target`, `findings`,
`scope_conclusion` and `reviewer`.

Build one envelope from the reviewed live Issue and that result. Match the
repository and integer number to `public_input.issue.repo_ref` and
`public_input.issue.number`. Preserve the title, body and update time.
The source kind is `"issue"`. Never use `"existing_issue"` or add a `transition`.

```python
envelope = {
    "schema_version": "1.0",
    "public_input": public_input,
    "owner_context": {"change_request": {
        "kind": "issue", "repo": public_input["issue"]["repo_ref"],
        "number": issue["number"], "title": issue["title"],
        "body": issue["body"], "updated_at": issue["updatedAt"],
    }},
    "owner_result": owner_result,
}
```

From the repository root feed each command the complete current envelope as
JSON on stdin. Keep source and public input unchanged. Check exit code 0
before reading each stdout. On failure stop, preserve the diagnostic and
correct the construction or refresh affected evidence with the original owner.

1. Without `validation_receipt`, run
   `bash .trellis/guru-team/skills/packages/guru-review-change-request/scripts/record-change-request-review.sh --root . --invocation - --json`.
   Read `recorded` with `formal_exit=false` and `result` equal to the owner result.
2. Replace `envelope["owner_result"] = recorded["result"]`. Still omit `validation_receipt`.
   Run `bash .trellis/guru-team/skills/packages/guru-review-change-request/scripts/check-change-request-review.sh --root . --invocation - --json`.
   Check rereads the open Issue. Read `checked` with `formal_exit=false` and
   `result.status="passed"`. Its receipt binds only these adjacent bytes.
3. Set `envelope["validation_receipt"] = checked["result"]["validation_receipt"]`.
   Never copy the whole `checked["result"]` with `status`.
   Run `bash .trellis/guru-team/skills/packages/guru-review-change-request/scripts/invoke.sh --root . --invocation - --json`.
   Only this public `exit_id` and its declared fields pass to the consumer.

## One result and consumer

- ready: coverage sufficient, still applicable and prerequisites met. The original
  task-intake router invokes Create Task with its own scope/resource gate.
- supplement_context: ask original Discovery to resolve the actual fact gap.
- supplement_requirements: ask original Clarify to resolve requirements, source
  roles, scope or delivery-unit questions and actual required choices. Set
  review_focus=requirements; use wording_only for a bounded real wording gap.
  Preserve that exact focus and gap through Discovery context-return.
- full_intake_required: coverage insufficient or change impact cannot be bounded.
  Original Discovery -> Clarify -> current_issue Readiness consumes
  the original actual Sync transition and Issue change_input.
- refresh_issue_baseline: the selected source really became unusable/inapplicable.
  Original Sync gets a dedicated Issue/continuation return identity. A read source
  preserves selected_ref and exact commit; synchronized source requires actual sync.
- blocked: name the unmet prerequisite, real unresolved choice or unavailable
  necessary evidence, and the condition/owner for recovery. Do not create a Task.

Choose the earliest necessary gap in context -> applicable Clarify coverage order.
Each completed supplement returns here; do not automatically run remaining owners.
If investigation proves behavior unchanged, it can be ready immediately. After a
requirement change, refresh only affected original content and readiness judgments. Reuse unaffected coverage. Time, Agent/session changes and unrelated
HEAD movement are not refresh triggers. Missing call-local material returns to its
original producer; never invent receipts or create a durable coverage ledger.

No mutation follows merely from a local review. Only real choices and exact
Git/GitHub side effects use the original interaction boundary. `ready` itself
does not authorize creation. Unknown exits or mismatched identities stop.

## Independent readiness review

For `standalone_issue_readiness`, use the [direct review method](../../guru-clarify-requirements/references/standalone-issue-review.md).
Apply the [ten readiness dimensions](#ten-readiness-dimensions) above to the
actual material. Check the requirements and acceptance, the independent delivery
unit, the actual target, dependencies, current behavior and open prerequisites.
Use the issue, discussion and specific linked sources when they answer those
questions. Look up only the relevant repository paths, successor work, duplicate
candidates or history needed for a missing conclusion. Explain which dimensions
could affect the conclusion and what remains open. Skip record and check. Send the direct
method's reviewed `issue_snapshot` and report to
`bash .trellis/guru-team/skills/packages/guru-review-change-request/scripts/invoke.sh --invocation - --json`
to verify source identity. If the target cannot be identified or read, use
the direct method's `blocked` outcome. That profile has no upstream transition or
prerequisite hashes to assemble.

When a requirements finding affects readiness, explain the affected requirement
and the prerequisite it creates. If the Issue already establishes the needed
facts, continue your review directly. A specific material gap can require a
targeted source read or original owner's advice. If the gap cannot be resolved
within the request, report it as unmet or undetermined. Keep any earlier
still-applicable coverage. The direct profile returns `issue_reviewed` for a
completed independent review regardless of the readiness conclusion.
