Read and apply `.trellis/spec/workflow/workflow-contract.md#candidate-applicability-and-coverage`
for shared candidate coverage, engineering facts and recovery. This package
retains its own current judgment, formal result and action boundary.

# Architecture Baseline: Planning 3.0 and Nonplanning 6.0

## Reading map

Read the [authority model](#authority-model), [knowledge boundaries](#complete-current-knowledge-and-two-source-boundaries),
[constitution and mechanism review](#constitution-applicability-and-existing-revision-owners),
[public boundary](#public-and-owner-boundary),
[responsibility](#responsibility-and-change-causality), [change contract](#task-local-change-contract),
[lifecycle](#stage-lifecycle) and [project checks](#project-architecture-checks) for the current object. Apply
[stage applicability](#stage-applicable-architecture-authority) throughout.
Read each required section in full at the indicated step. Follow the
[Skill entry](../SKILL.md#independent-assessment-stage-profiles--authoring-rules) for the selected profile.

- All Delivery profiles → [Delivery projection](#delivery-architecture-projection).
- Planning, implementation discovery and committed review → [independent assessment](#independent-assessment-entry).
- Planning → [Planning 3.0](#planning-30). Other impact and promotion → [nonplanning bindings](#nonplanning-impact-and-promotion).
- Promotion, bootstrap (planning/phase2) and repair → [final integration and recovery](#final-integration-promotion-60--delivery-40).
- Publication or acceptance → [downstream eligibility](#downstream-eligibility-entry).
- [Archived read-only sources](#archived-read-only-sources) → apply to `review_refresh_required/branch_review`, `archived_review_passed/publication` and `archived_ready/acceptance_finish` before any action.
- Missing facts, conflicts, regressions, stale inputs, uncertain exits or execution errors → read [stable routes](#stable-routes) before deciding or recovering. Keep the single-exit and validation rules in [the Skill](../SKILL.md#invocation-plumbing--error-boundary) for every call.
- After judgment → [result and invocation](owner-result.md).

## Authority model

The business repository Architecture Baseline is the only shared architecture
SSOT. It owns current/target state, decisions, GAPs, owners, compatibility
exits, ADRs, history, evidence, and the design constitution or its unique
locator. Guru Team owns the mandatory lifecycle and typed routes, not the
project's architecture answer.

The constitution projection contains one explicit `current` or
`pending_reviewed_promotion` authority status, one authority locator, one
version or content identity, and exactly these five stable identity/name pairs:

- `mature-practice-applicability` / `成熟实践与适用性`
- `concept-semantic-completeness` / `概念与语义完整性`
- `cohesion-change-isolation` / `职责内聚与变化隔离`
- `non-speculative-low-coupling` / `无投机机制与低耦合`
- `debt-one-way-convergence` / `技术债务单向收敛`

Use the complete fourth pair from the applicable project constitution.
For projects and in-flight work still using the preceding authority, the same
schemas also accept `minimum-necessary-complexity` / `最小必要复杂度` as one
legacy pair. Never mix the pairs or supply both. Keep the original five-item
shape and historical meaning. New examples use the current pair. The Architecture
owner retires old input support through an explicit migration only after
affected readers have finished or migrated and public support has ended.

Principle prose, scores, per-principle verdicts, and mechanical checklists are
not public Skill data.

## Complete current knowledge and two source boundaries

Before every profile, read the shared current-knowledge contract at
`.trellis/guru-team/skills/packages/guru-maintain-requirements-design-test-ssot/references/current-knowledge.md`.
Its canonical source is the same `references/current-knowledge.md` in the
canonical RDT package. It owns reusable complete-unit reading, stable
references, revision and migration; this package owns Architecture-specific
judgment and retains every profile, public I/O and typed route.

Within Architecture, keep FOUNDATION, CURRENT, TARGET, GAP, PLAN, ADR and
EVIDENCE semantically distinct. A current unit states the complete applicable
decision, responsibility, conditions and compatibility limits directly.
**Always place universal principles and absolute responsibility boundaries at
the top (primacy zone) of Architecture Baseline and domain authority documents;
place historical task evolution notes, superseded batch observations, and named
transitional/exception qualifiers at the bottom or in separate historical/index
files so universal constraints are never diluted.**
When a successor replaces only part of a rule, retain the surviving conditions
and state the precise replacement range. Do not leave the current execution
point as an obsolete instruction followed by a chain of override notes.
Preserve ADR/Git reasons and immutable former definitions for historical
queries; an ADR or navigation summary does not replace current baseline prose.

For a technical-stack decision, read both the real versioned generic baseline
and the project selection projection. The generic source owns shared stack
choices and constraints. The project owns selected source/version,
applicability, project constraints and differences. Record the exact source
locator/version and acquisition location in project authority. A local
selection change remains local; a needed generic change is separately
reviewed and written within that source's ownership boundary by this same
maintenance Skill. Do not infer generic authority from a fixture or copy its
shared definitions into project prose.

Task impact reads the applicable bodies and necessary consumers before judgment.
Use the shared contract's bounded responsibility-directory and stable-identity discovery.
For bootstrap, promotion and repair read [unit maintenance](final-integration.md#unit-maintenance).

## Constitution applicability and existing revision owners

Apply the shared current-knowledge contract's Stage limits and result
observations within Architecture's original ownership. When actual implementation
satisfies a temporary condition, maintain affected current Architecture decisions
and their derived guidance at the lawful promotion boundary, preserving historical
observations. General usage or test mismatches remain with implementation, Check
and the original knowledge owner unless they show an actual Architecture defect.
Do not classify an ordinary stale guide as Architecture fitness regression solely
because the candidate makes its described capability available.
Judge each capability and environment separately; phase not yet open does not
erase established contract, source or deployment facts. No actual Architecture
impact still takes the original no-change route, without a contribution or ADR.

Read the project's unique applicable constitution authority in full at Planning,
implementation discovery when facts expand, and independently at committed Branch Review. Apply
all five principles to the actual tradeoffs without ranking them or creating
empty per-principle verdicts. Use the adopted-mechanism review below for the
complete candidate, including public contracts and abstractions. This package
does not own or restate principle prose.

Treat baseline technical decisions as reviewable choices as well as current
constraints. CURRENT describes implemented facts; its presence does not prove
that a mechanism deserves continued adoption. An accepted ADR preserves a
decision's original rationale, not an exemption when its premises fail.
Establish a concrete defect or invalid premise from current consumers,
responsibilities or external constraints; a preference or missing explanation
alone does not disprove an existing decision. Preserve valid behavior and
external contracts while the original owners revise the technical choice.
Use the existing conflict/revision and maintenance routes; never silently
ignore authority or rewrite CURRENT first to manufacture conformity. Correct
the affected normative definition and replacement boundary at the lawful
integration point, while accurately retaining any still-existing implementation
facts. Apply current-knowledge's Migration and retirement to actual adopters;
a GAP or later-work link alone cannot establish that the correction is complete.

Distinguish a current requirement whose mechanism needs revision from a
requirement-authority conflict. For the former, the current stage's qualification
owner consumes `mechanism_revision_required` through its existing mechanism
router to remove/replace the mechanism while preserving accepted scope.
For the latter, select `architecture_conflict` with the concrete authority
conflict; `guru-architecture-baseline-planning-router` returns to the current
Planning owner and, when source scope must change, existing requirements
clarification. Review again against the revised current authority. Missing
applicable necessity evidence uses `contract_incomplete` and the same Planning
router; a real intent choice or unresolved dependency uses existing
clarification or blocked handling. An approved requirement alone cannot replace
this judgment, and this owner never silently deletes accepted scope.

Use existing impact, evidence, finding and route fields only for applicable
conclusions. Do not introduce per-capability records, scores, keyword
classifiers, public fields, or a second constitution checklist.

### Adopted-mechanism review

Read and apply the standalone
[Adopted-mechanism review](adopted-mechanism-review.md) reference in full,
together with `.trellis/spec/workflow/clean-design-and-anti-defensive-policy.md`.
External callers load `adopted-mechanism-review.md` directly so they do not pull
unrelated stage-plumbing sections of this contract into context.

## Public and owner boundary

The current repository 6.0 and nonplanning Delivery delivery-4.0 public inputs are caller-owned
route and authority DTOs. Every profile
identifies the profile, stage, task, current baseline, constitution, project
change contract, requirement/behavior authority, and freshness. Branch Review task impact carries the exact structured committed range.
Promotion carries the real complete worktree candidate and proposed target binding.
Public input never carries an impact decision, change path, contribution
decision, project-check descriptor or result, review conclusion, semantic pass,
or typed route.

The Architecture Skill owns the reviewer method; the contract-selected AI
executor performs its semantic judgment. The caller owns delivery coordination,
not the review conclusion. Baseline maintenance and promotion retain their
existing owner. A wrapper's refusal to generate judgment is not a missing
external approval and does not authorize caller self-assessment.

The owner execution sequence is public input validation, the profile-specific
read order below, applicable project-check execution/evidence review,
semantic Architecture or current eligibility judgment, [result authoring](owner-result.md),
one `scripts/invoke.sh --invocation -` call and consumption of its single typed exit.
Routine confirmation is not an authoring prerequisite. Keep confirmations out of the result.

## Independent assessment entry

The first independent `task_impact_sync` assessment at `planning`, applicable
`implementation_discovery` or `branch_review` uses a fresh independent
subagent, including a proposed no-impact change. The reviewer
has not authored or implemented the current candidate and has not read its PRD,
acceptance criteria, implementation summary, completion claims, prior pass, or
scope defense. Use empty task history, not a full-history fork of the caller.
Necessary AGENTS, engineering specs, this Skill, Architecture authorities and
operating instructions may load; they must not embed a task pass narrative.

The caller supplies exact repository/task locators, stage, current candidate
design locator or full-diff base/head, necessary long-term authority locators
and real constraint sources. These locate the object; they do not preselect
impact, change path, finding, pass or exit. Do not leak task narratives through
a dispatch summary. Planning reviews actual design facts and affected existing
implementation; `design.md` is a design object, not compliance authority. A
call-local design candidate is also valid. No real candidate means no candidate
pass; reading baseline authority alone is not design assessment.

Use the platform's supported fresh Task/Agent/subagent facility and inspect its
actual prelude. For Codex, use a fresh generic worker rather than an official
`trellis-check`, `trellis-implement` or `trellis-research` role whose task
context injection would preload narratives. A changed role name or different
worker id alone does not prove isolation. Do not patch upstream hooks or agent
definitions.

Cross-repository generic subagent hook `actual prelude` invariant (owned here
as the single reusable public contract; `guru-review-branch` and
`guru-review-change` consume it by reference without duplicating its body or
adding a mechanical prelude scanner):

- Upstream `castbox/Trellis` exclusively owns cross-platform hook templates.
  Guru must not patch upstream hooks or agent definitions.
- Allowed prelude content: an upstream generic subagent hook may inject only
  concise workspace pointers, caller or active-task pointers, `.trellis/spec/`
  directory paths, and `.trellis/workflow.md` entry locators.
- Forbidden prelude content and cross-session isolation: generic subagent
  preludes must never inline task PRDs, acceptance criteria, implementation
  summaries, prior passes, or scope defenses. Upstream generic hooks must bind
  only the current session's own context and must never borrow another
  session's active task via the `TRELLIS_CONTEXT_ID` environment variable.
- Explicit review target precedence: hook-injected workspace or task pointers
  are orientation hints only. They must never override an explicit review
  object, repository root, or active Task/Delivery locator given by the caller
  or user in either formal `guru-maintain-architecture-baseline` /
  `guru-review-branch` reviews or task-free `guru-review-change` reviews.
- Platform behavior boundaries: Antigravity built-in non-workspace subagents
  (`browser` and `image-generator`) stay pure passthrough
  (`{"decision":"allow"}` with no `Prompt` overwrite). Antigravity `self` and
  `research`, together with Codex and Claude Code generic subagents, receive
  the concise workspace context above. Cursor generic subagents stay silent
  while dedicated Trellis roles such as `trellis-research` retain upstream
  behavior.
- Re-evaluation trigger: if upstream hook injection structure, platform hook
  trigger events, the non-workspace passthrough subagent set, or independent
  review first-read isolation rules change, the original Author and
  Architecture owners must re-evaluate this invariant.

An assigned executor performs the assessment directly. For unavailable dispatch,
missing feedback, unfinished work or mismatched results, follow [execution gap](assessment-continuation.md#execution-gap).
Never substitute caller self-assessment.

Before the first large authority read, the actual executor checks its native
prelude and object/execution facts under the minimum engineering rules.
For Planning and Branch Review, use the original Review package's
`scripts/inspect-review-execution.sh` with the exact root and Task/Delivery.
Pass `--purpose planning --planning-purpose candidate_assessment|final_plan`
for Planning or `--purpose branch_review --base-ref <B> --head-ref <H>` for the
committed candidate. Request `--probe-writes` only for the original write duties.
For `branch_review`, apply the original Review contract's reuse rule for
this same review invocation. For `implementation_discovery`, check the actual
prelude and object locators here. Apply its original receiving-session and
candidate checks in the authority-first order below.
Both Planning purposes use the complete explicit object read-only:
no session/Task/checkpoint write probe or missing binding/selection recovery,
even with a context key and an unwritable session directory. An exact existing
selection is reused; another selection, corrupt state or a real error retains
its original owner. Other stages retain their original context-dependent
binding and selection duties. The query supplies intermediate facts only; the
AI judges capability and returns a real gap to the existing owner. It cannot
form impact, quality pass, route authority or execution selection. After a
correction, resume the same object and retain still-applicable coverage.

The original Review contract's [execution conditions](../../guru-review-branch/references/contract.md#review-execution-conditions)
own the necessary metadata write locations, explicit temporary probes and
launcher range guidance. Formal calls still report their own actual failure.
Do not read PRD, acceptance or implementer conclusions to perform this check;
semantic judgment retains the authority-first order below. The actual design
object or `design_facts` is a lawful candidate input after authority, not a
forbidden pass narrative. Historical passes for other Tasks in authority do
not establish this candidate's pass and are not automatically pollution.

The reviewer reads and judges in this order:

1. current project constitution, Architecture Baseline and change contract;
2. actual Planning design facts, or the complete implementation candidate:
   implementation discovery includes tracked and untracked work; committed
   Branch Review binds the exact base/head/full diff;
3. changed decisions, defaults, state, rejection conditions, dependencies and
   responsibilities;
4. actual affected consumers, including unchanged callers, state reads/writes
   and runtime assembly;
5. comparable capabilities and their real constraints;
6. form an independent Architecture judgment, then inspect necessary design
   explanations/contribution for accurate attribution and responsibility.

After step 1 and before step 2, both Planning purposes follow
[explicit object validation](planning.md#explicit-object).

Other stages use original Identity/Ensure/Bind and explicit
Delivery Selection when required by their entry. Ordinary execution recovery
may write only the original owner's necessary session runtime. Recheck the same
public key, generation, phase, scope and root, then continue the original
unfinished purpose. Neither entry injects PRD, acceptance, implementation
summary or previous pass, borrows another context or changes environment
identity. Recovery does not establish an Architecture pass.

Prefer durable requirement/design/operations authority for business constraints.
When a necessary new constraint exists only in the task, obtain only that fact
and its source; do not import the whole task narrative. Missing constraints or
evidence remain conditional or use the existing incomplete/blocked route.

Keep normative constraints, source facts, accepted design and design assumptions
distinct. For an assumption that determines feasibility, responsibility,
rejection or a dependency, inspect its supporting original evidence and full
applicable conditions. A complete, applicable source excerpt with an identified
source and revision can supply that fact even when the excerpt is task-local.
Do not require another copy of the original document, an integration run or a
durable-source rewrite solely because the sufficient fact is task-local.
Judge any additional evidence need from the actual constraint or uncertainty.
If a necessary fact, source or applicability is missing, name that gap and
retain the existing incomplete/blocked route. A specification fact supports
only the judgment it covers; it does not prove actual external execution.

The reviewer independently determines the current complete scope, risks,
affected consumers and applicable project-check set before inspecting prior
execution results. It performs every applicable semantic project check for the
current invocation, authors the semantic result and invokes the formal wrapper.
Engineering commands supporting those checks follow the execution-fact rules
below; independent assessment does not require unconditional command repetition.
It returns the actual declared exit/output and current identity to the caller. Structure/schema/green commands,
prefilled owner results, worker labels, and caller self-filled Architecture
results are not evidence of this execution. Normal caller self-authoring can
pass objective validation while failing this Markdown method; re-enter with a
compliant fresh reviewer, not a new authenticity mechanism or hostile fixture.

For later stages or candidates, follow [independent continuation](assessment-continuation.md#later-candidates).
A worker already exposed to narratives cannot supply the first independent read.
An implementer cannot approve the candidate. No independent Phase 2 assessment
or integration replaces the Branch Review-stage judgment.
Review and validation commands are read-only evidence collection; they do not
authorize product fixes, scope changes or promotion.

### Engineering execution facts and current project-check results

Apply the shared Candidate Applicability And Coverage contract after the
independent read order and current check-set determination. This owner records
execution or adoption, source and applicability reason in its existing
project-check evidence/summary. Personally judge every applicable current
semantic project check and bind its descriptor/result to this invocation.
Original descriptor/result and wrapper freshness checks remain unchanged.

## Responsibility and change causality

Apply Contract continuity through consumers in
`.trellis/spec/workflow/workflow-contract.md#candidate-applicability-and-coverage`
when assessing the actual entry and adopted calls. Judge the real consumer's
success prerequisites and the reused object's existence, state and call order;
include unchanged consumers. Use the test-boundary method in
`.trellis/spec/workflow/quality-guidelines.md#test-and-validation-value`
when deciding what the evidence establishes. These methods serve this owner's
current independent judgment and project checks, not another authority or gate.

Determine actual responsibility from the adopted decisions, consumer graph,
state ownership, assembly and dependency direction. Check whether a generic
capability interprets business semantics or treats protocol/model/endpoint/
default configuration as business authority. Compare similar capabilities with
their real constraints; existing implementation is evidence, not an approved
precedent. Evaluate a more direct alternative under the adopted-mechanism
review above, preserving real business and external contracts while allowing
the reviewed technical choice to change through its original contract.
Technical keywords and utility paths are not classifiers;
do not audit unrelated exported symbols or invent future consumers. A controlled
extension example may exercise an existing extension point.

Design/code/tests/contribution consistency, green acceptance, declared owner
agreement, approved plans or user continuation do not establish architectural
correctness. An evidenced current responsibility violation is itself a defect
without first requiring a functional failure. Distinguish an inherited error
from its new expansion or solidification with concrete before/after causality.
New/worsened deviations and necessary local boundary convergence belong to the
current change. Unrelated historical debt may be reported truthfully but does
not automatically become a current P0-P3 finding, release gate, required
follow-up or Issue. Insufficient evidence stays uncertain.

For an evidenced [responsibility deviation](assessment-continuation.md#responsibility-deviation)
or [correction to an existing decision](assessment-continuation.md#correcting-an-existing-decision),
apply each relevant method before concluding.

The reviewer reports Architecture facts and causal effects; delivery owners
separately determine current work and qualification before edits/tests/severity.
Neither scope defense nor discovery alone settles that responsibility or
authorizes changes. If a necessary correction changes product goals or
Architecture authority, stop the affected work through the existing owner route.

## Task-local change contract

Every standard task binds the Guru public contract identity and the project's
baseline/change-contract identities. `no_architecture_impact` is a lightweight
reviewed result and creates neither contribution nor ADR. Except at [prewrite assessment](planning.md#candidate-assessment), its owner result uses
`promotion_state=no_change` and omits `change_path`, contribution fields,
`project_check_descriptors`, `project_checks`, and `review`; those optional
schema properties belong only to the architecture-impact branches that require
them. An architecture impact selects exactly one path: `target_native`,
`legacy_boundary_convergence`, or `dedicated_refactor_slice`.

The project task-local contract owns requirement/behavior authority, boundary,
decision and GAP refs, required concerns with explicit applicability, current
and target owners, one writer, compatibility exit, allowed/forbidden parallel
scope, deviation lifecycle, deletion conditions, design responsibilities,
before/after state, project checks, evidence, contribution, ADR, review,
promotion, and expected current identity.

An ADR candidate is necessary only when the task changes an architecture
decision, principle tradeoff/exception, GAP lifecycle, owner/single-writer, or
compatibility exit. Current-conforming work does not create an ADR.
`adr.required=true` therefore carries a non-empty locator, while `false` carries
an empty locator. `reviewed_promoted` carries a non-empty promoted identity and
is valid only after the contribution has an independent reviewed state.

## Stage lifecycle

Planning assesses the real prewrite candidate before solution writing, then
current Author final facts immediately before Approval. Implementation discovery
re-enters only when a material boundary expands. The original maintenance owner
integrates complete proposed targets before local TaskCommit, using approved
Planning and genuine implementation/engineering results. It returns
`integrated_pending_review`, without requiring candidate Check or an independent
precommit implementation Architecture assessment. The commit includes the actual
integration after-state. The same new independent committed reviewer performs
before/after Architecture once within the merged full review, then returns
`reviewed_promoted` only for actual integrated content that passes that judgment.
Publication and Acceptance/Finish accept only fresh no-change or
reviewed-promoted state; they retain eligibility judgments without repeating the
implementation assessment.

For promotion, bootstrap, repair or changed authority, apply the
[maintenance lifecycle](final-integration.md#maintenance-lifecycle).

## Project architecture checks

Projects declare their own check descriptor, command, and semantics. The AI
owner rereads current descriptor authority and records one `descriptor_identity`, check
identity/version, entrypoint, applicable scope,
rule/decision/GAP refs, result-contract identity, and freshness source. The generic result
contains the same descriptor identity and check identity/version,
applicability, rule/decision/GAP refs,
before/after state, `pass|fail|unverified`, evidence or an unavailable reason,
freshness, and the AI-reviewed `blocking` result derived from applicability and
the task's real dependency. The owner result carries the descriptors and
results. Runtime maps each result to the owner-reread descriptor set by
`descriptor_identity`, requires exact
check id/version and a one-to-one match,
rejects missing, duplicate, unregistered, or extra descriptors/results, binds
applicable scope plus rule/decision/GAP refs exactly, validates the descriptor
entrypoint locator and result-contract identity, and binds every result
freshness to the current invocation. It does not execute the project command
or interpret its semantics. Every descriptor/result binds at least one current rule,
decision, or GAP identity. A blocking failed or unverified check cannot support
`baseline_current`. `not_applicable` requires non-blocking passed evidence that
proves the current applicability decision; fail or unverified cannot use that
label to bypass an applicable concern. A non-blocking evidence gap remains
explicit and cannot be used to close a GAP, approve an exception, or claim
architecture completion.

## Stage-applicable Architecture authority

For task impact and downstream eligibility, current means the authority
applicable to this stage’s actual requirement/plan/candidate. Select and read
that version through its immutable version page or Git history and retain its
identity in existing references. A shared CURRENT/navigation/archive/tool
version advance alone neither replaces it nor requires contribution update,
new assessment or synchronization. Explicit rules applying to this Task,
invalidated assumptions or changed scope/dependencies/solution retain the
original assessment/revision routes. Complete an in-flight assessment on its
fixed design or candidate even when a shared remote-tracking ref advances.
Promotion still rereads live CURRENT and validates its own expected-current
write boundary; it never grants or requires Task branch synchronization.

## Delivery Architecture projection

Nonplanning development stages select delivery_task_impact_sync (schema_version
delivery-4.0; Planning retains delivery-1.0 and purpose-bound 3.0 semantics), carrying the exact opaque DeliveryKey and public planning_root
in addition to this owner's original stage authorities. Read the selected
Delivery's three planning documents and the Task's overall scope separately.
The installed public API validates key/relationship and planning_root; the
semantic owner result binds both fields and its exact public input. Independent
assessment, required concerns, contribution, ADR, project checks and promotion
retain their contracts. Both Planning purposes use the read-only explicit-object
entry in [Planning](planning.md#explicit-object), including when the receiving context has no binding or matching
Task has no selection. Confirmed no-context retains the existing
explicit-key entry with current-generation/C4/public-record checks. Stale,
conflict and errors never enable fallback. Independent review and the original stage responsibilities
remain under this original Architecture owner and contract. No second judgment
or public Planning writer is added. Whole-task acceptance_finish may have no
current Delivery and retains task_impact_sync; other development invocations
without an explicit key are rejected. Delivery exits carry key/root to the
original route; source_profile=delivery_task_impact_sync distinguishes them.
Old Task development inputs require the pinned old complete installation.

For maintenance or sync, use [bootstrap and repair](final-integration.md#bootstrap-and-repair)
and the [sync router](owner-result.md#invocation-and-recovery).

## Stable routes

- `contract_incomplete`: return to Planning or repair for missing applicable
  contract, authority, decision, constitution, or check facts.
- `architecture_conflict`: return to Planning for an authority conflict.
- `fitness_regression`: return to implementation/check for a new or worsened
  deviation, owner expansion, dual writer, or closed-GAP recurrence.
- `sync_required`: return to promotion/repair for stale baseline,
  constitution, contribution, or expected-current identity.

The deterministic invocation records no authorization and makes no semantic
decision. It validates the AI-authored result and serializes exactly one closed
typed output.

`owner_not_yet_executed` is only an internal execution state: the current AI
owner continues the sequence above. Missing authority, constitution, project
contract, descriptor, or required check evidence uses the existing
`contract_incomplete`, `baseline_incomplete`, or `blocked` route as applicable.
A deterministic validation error is repaired by correcting the authored result
or freshly rereading stale identity/freshness facts only after the current
invocation reports the exact error and stops. That correction starts a new
semantic owner round with a newly authored envelope; it is not a retry within
the prior round and the failed invocation is never converted into an
Architecture judgment. Only a platform that cannot perform the required AI
review, public/live reads, result authoring, or formal invocation may report a
true execution-capability gap.

## Planning 3.0

Read the [common Planning rules](planning.md#planning-30), [explicit object](planning.md#explicit-object)
and [freshness](planning.md#freshness) plus the selected [candidate assessment](planning.md#candidate-assessment)
or [final plan](planning.md#final-plan). Use [re-entry](planning.md#re-entry) for other exits.

## Nonplanning impact and promotion

Read [Nonplanning impact and promotion](nonplanning.md#nonplanning-impact-and-promotion) in full.

## Downstream eligibility entry

Read [Downstream eligibility entry](nonplanning.md#downstream-eligibility-entry) in full.

## Archived Read-Only Sources

Read [Archived Read-Only Sources](archived-sources.md#archived-read-only-sources) in full.

## Final-integration promotion 6.0 / Delivery 4.0

Read [Final-integration promotion 6.0 / Delivery 4.0](final-integration.md#final-integration-promotion-60--delivery-40) in full.
