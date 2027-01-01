---
name: guru-review-branch
description: Review committed formal task content when invoked by the workflow or requested as a formal stage result, plus bounded base continuity and completed-archive review. Retain each profile's prerequisites and scope. 审核分支, 审核 PR or code review alone does not select formal Branch Review; independent read-only review belongs to guru-review-change even when a Task/Delivery exists.
---

# Guru Review Branch

- **Generate** — Trace the selected committed range through changed and unchanged consumers in the independent read order.
- **Boundary** — Check both forced coupling and unsupported machinery. Keep continuity bounded and archives read-only.
- **Verify** — Verify actual compiler, architecture guard, contract, package or inventory results against the promised behavior at their real layer.

**Policy** — Read `clean-design-and-anti-defensive-policy.md` in full from
the provider below before judgment. `judgment_mode=semantic`.

## Provider and first required reads

Use the complete provider supplying this Skill: `trellis/presets/guru-team/spec/workflow`
in source or `.trellis/spec/workflow` installed. Resolve target authority separately.
An external review does not require installing Trellis in the target.

1. Before long reads, read only `companion-scripts.md#reading-required-contracts-in-full`
   (reuse its complete current text). Before substantive output read
   `.trellis/spec/workflow/clear-technical-writing.md` in full. Until available
   give only brief progress or a missing-path diagnostic. Resume after reading
   without another approval.
2. Use the [reading map](references/contract.md#reading-map). For committed review, first apply [execution conditions](references/contract.md#review-execution-conditions)
   to the exact object and actual prelude. Before review, read the full policy
   and `review-sufficiency.md`. Before searching, apply `semantic-retrieval.md`.
3. Read the sections below in full when their condition holds. Keep the
   [fixed read order](references/contract.md#fixed-baseline-reading-and-review-order).
   Apply `workflow-contract.md#candidate-applicability-and-coverage`,
   `quality-guidelines.md#specialist-review-standards`, applicable specialist
   standards, [shared method](../guru-review-change/references/review-method.md)
   and `causal-completion-semantics.md` within the selected scope.
   Independent read-only requests use `guru-review-change` even with a bound Task.
   No specialist report replaces this owner's judgment.

## Single post-commit independent review

For `delivery_branch_review`, enter after `pre_review_committed`, Candidate
construction and `begin_check`. Freeze B..H. No prior Check input.
Read [current integration](references/contract.md#single-post-commit-independent-review)
and [ordinary entry](references/contract.md#ordinary-entry). Immediately before dispatch, announce the
independent reviewer identity, exact committed `base_oid..head_oid` range
and target in the dialogue. Immediately after return give the final finding
summary and conclusion. Notices and transcripts do not enter the gate, DTO,
checkpoint or tracked report.

1. A fresh independent lead reads B authority first, then uses the workflow's
   explicit receiving-session continuation. Verify the selected key and fixed
   Candidate before session-dependent calls. Original owners restore only missing
   binding or selection. Preserve frozen H. Planning preflights stay read-only.
2. Follow [both waves](references/contract.md#two-waves-and-three-perspectives).
   Personally finish Architecture and clean design before Task narratives.
   Then inspect Planning and dispatch independent business and test reviews
   under the stated exceptions and worker rules. Missing mandatory coverage
   after recovery blocks. Never use pending integration as reviewed promotion.
3. Apply [ordinary review](#ordinary-reviews) and judge all nine dimensions.
   Review [complete coverage](references/contract.md#fixed-complete-range-and-local-integration-coverage)
   including all affected unchanged consumers and actual integration changes.
   No push or new PR before independent pass and original readiness.

Each worker prompt authorizes approved-plan work only. Outside that boundary
stop before any edit, test addition, self-fix, classification, severity or route.
Return only `candidate_ref`, `observed_behavior`, `locators` and
`minimal_reproduction_hint`. The lead rereads live facts and applies fresh
qualification as required before continuing or redispatching.
Upstream-owned `trellis-*` agent files stay unchanged.

## Ordinary Reviews

Apply [engineering validation](references/contract.md#engineering-validation-in-the-complete-review)
and [whitespace and worker rules](references/contract.md#whitespace-candidate-hygiene).
Read [semantic review](references/contract.md#semantic-review),
[constitution](references/contract.md#current-constitution-consumption) and
[causality](references/contract.md#causal-committed-review).
For deletion, replacement, merge or compatibility changes use
`.trellis/spec/workflow/subtraction-first-compatibility.md`.
An extra blank line or several at EOF alone are non-blocking when meaningful
bytes are unchanged. Keep trailing spaces on nonblank lines, indentation,
string or configuration changes, encoding and parser rules in scope.
Apply [qualification](#qualification-applicability) and the
[actual candidate set](#actual-candidate-set) before disposition.

After the AI Gate use [recorder and carriers](references/contract.md#recorder-authoring-and-carriers)
and [gate and exits](references/contract.md#gate-and-exits) for recorder profiles.
Read `.trellis/spec/workflow/companion-scripts.md#intermediate-command-stdout-10`.
Only invoke emits a formal exit after matching recorder and checker facts.
For full Review record actual check then full_review with its predecessor.
The AI conclusion is provisional. Require checkpoint validation and a
public wrapper return `passed` for the same Task, range, commit and content
identity before announcing success. Only matching current results and `passed` reach `guru-publication-entry-router`.
Preserve failed checkpoints and recover the same operation. This package
requires the complete matching installation.

## Qualification target identity

For a required `branch_review_candidate_set` invocation, use input 2.0 and
load the original qualifier's
[explicit-target contract](../guru-qualify-normal-scenario/references/contract.md#explicit-taskdelivery-target).
Supply this invocation's actual complete DeliveryKey as `target.delivery_key`,
after the original Identity/Ensure/Bind/selection checks. Retain this caller's
TaskRef/key/profile and purpose in memory while consuming the original result;
resume this same stage and its remaining obligations. Do not infer identity
from inventory or create qualification state. A present official context must
match; only a truly absent key uses explicit-task validation.

## Other profiles and recovery

- Finding or plan gap → [rework and recovery](references/contract.md#single-post-commit-independent-review)
  and [finding closure](references/contract.md#semantic-review) or [planning rollback](references/contract.md#planning-rollback-and-recovery). Keep
  `implementation_required`, `planning_stale`, `scope_confirmation_required`
  and `blocked` distinct. Use `delivery_planning_stale_recovery` only for
  the original rollback. After fixes use `fresh_final_review` only after closure.
- `delivery_base_continuity` → [bounded integration](references/contract.md#bounded-continuity).
  `continuity_passed` never establishes full Review.
- `delivery_promotion_reference_alignment` → [alignment limits](references/contract.md#promotion-reference-alignment)
  and [complete coverage](references/contract.md#fixed-complete-range-and-local-integration-coverage).
  For both profiles apply [ordinary duties](#ordinary-reviews) only within their stated boundaries.
- Selected legacy control inspection or retirement → [legacy maintenance](references/legacy-maintenance.md)
  for `scripts/legacy-maintenance.sh` inspection, then `scripts/invoke.sh`
  for retirement and `legacy_controls_retired`.

## Archived Read-Only Review

For `delivery_archived_review` use the [archive contract](references/contract.md#archived-review)
and applicable ordinary duties within its read-only limits. Only
`archived_review_passed` or `blocked` may result. Both stop without repair.

## Current-stage scope revision

For `delivery_scope_revision` or `delivery_scope_withdrawal` read the
[current role rules](references/contract.md#scope-and-legacy-boundaries)
and [scope procedure](references/contract.md#current-stage-scope-revision).
Use the original public invocation, without the recorder. Only the actual
phase role can emit `delivery_scope_revised` or `delivery_stopped`.

## Qualification Applicability

At this Skill's candidate boundary, first read the original owners' short
[normal](../guru-qualify-normal-scenario/references/applicability.md),
[solution](../guru-qualify-solution-mechanism/references/applicability.md), and
[root](../guru-qualify-root-cause/references/applicability.md) conditions before
loading any qualifier in full. This owner judges each condition independently
from current authority, actual candidates and material changes; it does not
copy a qualifier's complete verdict. Adopt a still-applicable conclusion. Only
when an owner's conditions require a current invocation, explicitly load that
stable Skill and invoke it with its real applicable nonempty set and the
[applicable profile](#qualification-target-identity). If it does not trigger, load no qualifier body, assemble no
input and emit no empty, classified or skipped result for it. The complete
current-stage judgment and all applicable non-passing routes remain required.

## Actual Candidate Set

Follow [candidate handling](references/contract.md#actual-candidate-set).
For no candidates use `candidate_classifications=[]` without a qualifier call.
Otherwise apply [returns](references/contract.md#qualification-returns) and
[explicit identity](#qualification-target-identity) for triggered invocations.

## Pre-Invoke Semantic Self-Check

- For `delivery_branch_review`, verify Wave 1 isolated Architecture preceded Task narratives.
  Confirm independent Wave 2 business and test coverage or the stated exception.
  Apply all ten constraints and four policy boundaries. For `passed`, author both Check and full_review judgments for the same candidate.
- Keep continuity bounded, alignment limited to reviewed references and archives read-only.
  Stop on `archived_review_passed` or `blocked`. For stale-plan recovery, restore only the original handoff.
  Keep scope and legacy actions on their own profiles.
- Use one declared exit and its consumer. Preserve finding and recovery evidence. Never persist authorization.
