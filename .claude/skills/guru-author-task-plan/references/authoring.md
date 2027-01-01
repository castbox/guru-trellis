# Current requirements and Delivery planning authoring contract

## Reading map

Read every applicable section in full before its step.

- Start with [identity](#identity-input-and-authority) and [body loading](#profile-specific-body-loading).
  For Task scope alone use [whole requirements](#whole-task-requirements-without-task-planning).
- Every Delivery uses [Delivery identity and profile](#eight-delivery-profiles).
  For revisions read [affected rows and methods](delivery-revisions.md) before editing.
- Before forming or consuming a candidate or writing a solution read [candidate review](#requirements-and-candidate-before-substantive-solution-writing).
  Before forming one also read [candidate inputs](#candidate-inputs).
  Before solution or execution writing read [solution and Policy](#solution-writing-and-complete-positive-capability).
  For context writing use [context selection](planning-gate.md#context-selection).
- Before selecting B or constructing a committed Candidate read [fixed range](#fixed-delivery-range).
  Before returning read [preservation](#content-and-semantic-preservation) and [gate and exits](#gate-typed-exits-and-recovery).
  On missing output, changed inputs or re-entry use [recovery](planning-gate.md#recovery-and-re-entry).

## Identity, input and authority

Before each write batch resolve TaskId/generation, Direct Source, registered
checkout and current session through their owners. Read live source, selected
comments, current requirement/design authorities and actual files. Keep
locator, section and authority_kind. Distinguish constraints from advice.
Accept ordinary dirty work. Return missing identity to its owner. Never reset
a branch, infer selection from metadata or create another Task.

Aggregate 3.0 exposes nine profiles and five exits. Read [history](historical-migrations.md)
only for old Task-root fixtures.

## Profile-specific body loading

Before writing read [the shared body contract](planning-body.md), applicable
templates, complete sources and necessary references. Use that contract for
source roles, structure, depth, trimming, draft gaps, stage boundaries and example limits.
Templates govern Markdown sections and fields only. They add no public I/O
or Interface inventory. On recovery or re-entry reload unavailable templates.

| Profile | Input, templates and required result |
| --- | --- |
| delivery_initial_review | Use explicit Creation output and original source_selection. Complete [Delivery PRD](../templates/delivery-prd.md), context and actual candidate before requirements_ready. |
| delivery_solution_planning | Consume the same key's current Architecture candidate_assessment. Read the actual PRD and necessary references. Use Architecture's thin assessment to complete [design](../templates/delivery-design.md), [execution](../templates/delivery-implement.md) and context before plan_ready. |
| task_scope_requirements | Read [the Task PRD row and scope method](task-scope-requirements.md). |
| Other Delivery entries | Select the affected [revision and conflict rows](delivery-revisions.md). |

## Whole-Task requirements, without Task Planning

Read [the complete scope method](task-scope-requirements.md) for `task_scope_requirements` only.

## Eight Delivery profiles

Use the exact opaque upstream DeliveryKey and task_ref. Resolve the selection and
planning_root via the installed API and apply [receiving-session rules](../SKILL.md#receiving-session-invocation--typed-exits).
With context require a matching official selection. Only confirmed no-context
permits explicit-key projection through current generation, C4 and public
record validation without requiring or writing a session selection. Return stale, conflicting,
terminal and error states to their owners. Never treat them as absent.

Read the whole scope, actual selected root and prior outcomes separately.
All three bodies and both JSONL files belong to the selected Delivery. Never
write over another plan or enter on a delivered, stopped or historical key.
The current stage owner performs any legal rework to planning first.

All profiles can return clarify_scope or blocked with their precise refs and
same key. Missing/stale producer output refreshes that original owner. Routine
technical re-entry or missing ephemeral output requires no planning consent.

## Requirements and candidate before substantive solution writing

Compare the complete current source, accepted whole requirements and slice
with prior investigation. Apply [source and choice handling](planning-body.md#2-从来源到正文)
and the shared Interaction Budget even after a completed interview. Reuse
verified applicable facts and definitions by reference. Reread changes, affected
dependencies and unavailable bodies. A new Task or Delivery alone requires
neither repeated research nor another interview. Reassess current completeness
and mechanism. Refresh missing or stale source evidence at its owner. Return source
or scope changes to Clarify. Never hide behavior, risk or cost choices as
routine coding. Resolve genuine ambiguity through `clarify_scope`. Carry actual
answers into affected requirements, solution and acceptance. Refresh only dependent judgments.

Preserve accepted scope even on Architecture conflict. Identify interfaces,
mechanisms, order, compatibility and semantic owners. Apply
`.trellis/spec/workflow/clean-design-and-anti-defensive-policy.md` and
[Adopted-mechanism review](../../guru-maintain-architecture-baseline/references/adopted-mechanism-review.md)
(installed at `.trellis/guru-team/skills/packages/guru-maintain-architecture-baseline/references/adopted-mechanism-review.md`)
to each candidate and solution, including reuse without implementation changes.
Apply all four boundaries. Remove unsupported mechanisms and forced coupling.
Name the tool observation for each independent axis. Trace asynchronous
completion through the usable result, beyond any early acceptance response.
New or stronger protection requires original Protection qualification with
the proposer evidence burden. Apply the shared current-knowledge contract
to existing adaptations and whole-Task duties. Record scope and executable
transitions in design, Policy and Docs Plan.

Apply Contract continuity through consumers in
`.trellis/spec/workflow/workflow-contract.md#candidate-applicability-and-coverage`
to the actual candidate and solution. Make the producer-to-consumer and reused
parameter prerequisites concrete in the existing design; read only the bounded
`.trellis/spec/workflow/quality-guidelines.md#test-and-validation-value` section
(stopping before `## Validation Scope Ownership`) for the planned test boundary,
fixtures and formal-path conditions. Carry remaining evidence and adoption
obligations in the existing Policy and Docs Plan; a successful producer or
public source change does not discharge them.

When findings share a mechanism, first [revisit that choice](delivery-revisions.md#findings-with-a-shared-mechanism).
Do not start implementation during Planning.

Before loading a qualifier in full apply [Qualification Applicability](../SKILL.md#qualification-applicability).
When constructing a required `author_paths` / `author_identity` input read the
[file-set identity recipe](../../guru-qualify-normal-scenario/references/contract.md#file-set-identity).
Ordinary features do not enter root merely to obtain not_incident_applicable.
Retain original non-passing exits and unique consumers. Review the whole
candidate even when adopting prior qualifications.

Before the first substantive design/implement write verify that actual
`requirements_ready` reached independent Architecture and consume the real
`candidate_assessment` for this same candidate and key.

## Candidate inputs

Form only the current call-local design_locator, or design_facts with source
constraint_refs when no substantive design exists. Facts describe mechanisms,
not PRD narrative, approval or acceptance claims. Do not persist a parallel
candidate/proposal/cache.

## Solution writing and complete positive capability

Consume only the actual candidate_assessment from this same candidate/key.
Use current constitution, baseline, required concerns and project checks, and
its impact/change path/decision refs, to author a genuine contribution and
necessary ADR candidate. Shared integration remains with its original Architecture owner at
final_integration after approved Planning, complete implementation and genuine
engineering results. It returns integrated_pending_review, then TaskCommit
and implementation's committed-candidate/begin_check precede the one independent
committed Review. No candidate Check or independent precommit implementation
Architecture assessment is required. Only actual committed before/after review
may establish reviewed_promoted.
Planning cannot promote shared authority. Preserve a rereadable pre-promotion
authority and write the baseline's facts, decisions, sources and verification
limits without requiring a later documentation commit for final Review or HEAD.

Use [planning-body.md §4](planning-body.md#4-delivery-与来源设计) for the
single source-design disposition in Delivery design and the references from
PRD/implement. Scope choices return Clarify; Architecture conflicts return its
owner; other technical constraints require their real upstream disposition.

Implement owns one Delivery Policy: full by default; partial requires an
independent slice, remaining work and whole Completion conditions; staged
requires ordered/current stage, entry/exit, remaining stages and final conditions.

Full describes the selected current coverage; it does not automatically assign
every future Task requirement to the current Delivery. Consume original
Clarify's [scope allocation judgment](../../guru-clarify-requirements/references/scope-continuation.md#delivery-scope-revision)
in the Delivery PRD and this unique Policy. When responsibility remains for a
successor, use the existing partial/staged semantics to state the actual slice,
remaining work and whole-Task Completion conditions. Changing the Policy label
alone does not change the implementation or acceptance boundary.

Before writing the Policy read all applicable methods below.

- Service/backend work with new or changed cross-repository or client APIs, approved
  prerequisite design or upstream semantic API changes → [contract first](#external-api-contracts).
- Independent-delivery proposals for checking, blocked or known-gap slices,
  pre-existing gaps, same-slice rework or mixed scope → [scope allocation](#slice-rework-and-gaps).
- Real temporary restrictions → [temporary limits](#temporary-limits).

Publication and Completion inspect policy, never write it. Select one
Docs SSOT strategy (ssot_first, delta_first, bootstrap_or_repair_docs,
no_docs_update_needed) and name the original RDT writer/direct consumer.
Integrate and read back a delta through the original maintenance owner before TaskCommit. Preserve truthful causal and completion
semantics; package checks are not incident or remote-success proof.

Before selecting or writing official context read [context selection](planning-gate.md#context-selection).

## External API contracts

When a backend or service Task introduces or modifies external APIs consumed by
other repositories/clients (or consumes an approved prerequisite design or
upstream semantic API delta), prefer a contract-first `staged`/`partial` D1
slice—unless an explicit repository ADR/authority specifies single-delivery—to
deliver the formal machine-readable contract (`.proto`/OpenAPI/schema),
generated artifacts, and consumer API guide (`docs/api-guides/` or repository
contract authority) first, with a pinned-commit notification to verified
downstream consumer/controller Issues upon merge before D2 runtime completion
(and even in an authorized `full` Delivery, sequence formal contract + generated
artifacts + repository API-policy checks as Step 1 and retain post-merge
pinned-commit consumer notification).

## Slice rework and gaps

Apply Clarify's [Delivery scope revision](../../guru-clarify-requirements/references/scope-continuation.md#delivery-scope-revision)
boundary for independent-delivery proposals on a `checking`, `blocked`, or
known-gap slice and for pre-existing gap disposition: do not silently expand an
independently verifiable change into repairing pre-existing gaps, and do not
allow deferral wording to pass a gap that genuinely blocks required acceptance
of the current slice. During same-slice scope rework, also review slice purity
against [Delivery Creation](../../guru-create-delivery/references/contract.md).
When mixed responsibilities require redefining scope, return to original Clarify
through the existing `clarify_scope` exit without adding a new profile, exit,
schema or ledger.

## Temporary limits

For a real temporary limit, apply planning-body.md §4 in the existing Policy,
steps and Docs Plan. Name its object, reason, release condition, stage boundary
and successor owner. On a later Delivery, compare actual predecessor results
with that condition. Plan necessary current behavior, guidance and assertion
updates under their original owners; retain historical observations. Review
these responsibilities before plan_ready, without creating a restriction ledger
or treating a local limit as a freeze of the whole Task.

## Gate, typed exits and recovery

Before returning, read [the gate](planning-gate.md#gate-typed-exits-and-recovery),
[the semantic self-check](planning-gate.md#pre-invoke-semantic-self-check) and
[invocation and exits](planning-gate.md#invocation-and-exits). On missing output,
changed inputs or re-entry read [the recovery method](planning-gate.md#recovery-and-re-entry).

## Fixed Delivery range

For Delivery planning, read [fixed range and baseline selection](delivery-candidate-operations.md#fixed-delivery-range).

### Public implementation operations

For implementation, read [Candidate construction and public operations](delivery-candidate-operations.md#fixed-delivery-range).

## Content and semantic preservation

Read [preservation](planning-gate.md#content-and-semantic-preservation) before returning.
For `delivery_content_revision` first read [content revision](delivery-revisions.md#content-revision).
