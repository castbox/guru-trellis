# `guru-review-branch` Contract

Read and apply `.trellis/spec/workflow/workflow-contract.md#candidate-applicability-and-coverage`
for shared candidate coverage, engineering facts and recovery. This package
retains its own current judgment, formal result and action boundary.

## Reading map

Read each applicable section in full. Keep the [entry duties](../SKILL.md#provider-and-first-required-reads) and the selected profile's order.

Every profile first reads [shared duties](#preserved-semantic-and-transaction-duties).
- `delivery_branch_review` → [execution preflight](#review-execution-conditions) before large reads, then [committed review](#single-post-commit-independent-review), [ordinary entry](#ordinary-entry), [fixed order](#fixed-baseline-reading-and-review-order), [Wave 1](#two-waves-and-three-perspectives), then [Wave 2](#wave-2) and [ordinary duties](../SKILL.md#ordinary-reviews).
- `delivery_base_continuity` → [integration limits](#bounded-continuity) and [result](#continuity-result).
- `delivery_promotion_reference_alignment` → [alignment](#promotion-reference-alignment) and [complete range](#fixed-complete-range-and-local-integration-coverage).
- `delivery_archived_review` → [archive](#archived-review) and [read-only limits](../SKILL.md#archived-read-only-review).
- `delivery_planning_stale_recovery` → [original rollback](#planning-rollback-and-recovery).
- For scope changes and legacy maintenance read [role limits](#scope-and-legacy-boundaries), then [scope rules](#current-stage-scope-revision) or [legacy maintenance](legacy-maintenance.md) as applicable.

## Preserved semantic and transaction duties

The duties below apply to the current Delivery input and output contracts.
Historical data is read only by its named history or migration owner.

GitHub review/check/mergeability facts use the shared authenticated,
repo-bound `gh` adapter in `.trellis/spec/workflow/workflow-contract.md`; they
remain evidence for, not substitutes for, this Skill's semantic judgment.

Current development Check and early Draft analysis are retired. No push or new
PR precedes current independent review and original readiness. Old operations
use the matching complete pinned provider or original migration owner; preserve
real already-executed facts and do not convert old passes or repeat actions.

## Review execution conditions

The actual reviewer checks its prelude, exact object locators and execution
capability before large authority or candidate reads. Load only the necessary
engineering rules at this point; do not preload Task narratives or judge quality.
Use this package's `scripts/inspect-review-execution.sh` with explicit `--root`,
`--task`, `--delivery-key`, `--purpose branch_review`, fixed `--base-ref` and
`--head-ref`, and `--probe-writes` when establishing required write capability.
The query checks the Delivery phase before opening Planning files. For
Branch Review, it compares the resolved commits against the bound Delivery
candidate and the checkout HEAD. It applies the same clean checkout rule as
formal Review, including the existing metadata and preserved-path exemptions.

Run this check once before the first large read for a Branch Review. The same
executor may reuse the applicable receipt in that invocation's Branch Review
and Architecture assessment. If the candidate, session or execution conditions
change, refresh the affected facts before relying on them.

If public results exist after checkpoint retirement or execution feedback
is missing, apply [execution and result recovery](review-reentry.md#missing-execution-or-result).

Read the intermediate receipt's actual `result.checks`; it is not a typed exit,
a pass, a Task selection or a promise that later writes will succeed. An omitted
probe does not establish write capability. The AI owner interprets the facts and
returns a real execution gap to its existing capability/permission or binding
owner before paying the full read cost. Corrected conditions reenter the same
object. Formal calls still validate their current facts and actual failures.

Candidate source, tests and documents remain read-only by the reviewer's role.
For `branch_review`, probe Git common-dir `trellis/sessions` only if the original
Bind or Delivery Selection still needs to write there. Reuse an exact current selection.
The query validates the existing managed Python environment without saving a
runtime hint. It reads the Git index without refreshing it. For Planning, `candidate_assessment`
checks read access to prd.md and `final_plan` to design.md. Both check existing
session state for conflicts and errors. Neither needs execution selection or
performs write probes, even with `--probe-writes`. A failed object check retains its original
reason code and field location when these are available.
Original Review writes this Task's `task.json` and the official JSON writer's same-directory
temporary file, plus this checkout's original Delivery-scoped
`.trellis/.runtime/guru-team/owner-checkpoints/<task-directory>/<Delivery>/review-gate.json`.
Necessary call-local carriers use the allowed temporary directory. A linked
worktree's workspace write scope does not imply common-dir write capability.
The launcher supplies the smallest actual additional range and verifies it on
the chosen host; never default to the entire `.git` or unrestricted access.
A successful session-directory probe alone is not a complete Review journey.

An assigned generic/CLI reviewer executes its review directly; do not dispatch
another worker for the same responsibility. This prohibition preserves the
lead's own Architecture and Gate duties. It does not prohibit the distinct
Wave 2 duties. Use the recovery rules above if feedback is missing.

Current authority and necessary history follow the shared current-knowledge
contract. Another Task's historical pass is neither this candidate's pass nor
automatically context pollution. Read complete applicable authority and necessary
relationships; do not replace them with cached summaries, path pruning or a
parent's read marker. Actual design facts and object locators are valid review
inputs in their original semantic read position. The original one-review,
two-result-slot and same-candidate recovery contract below remains authoritative.

## Single post-commit independent review

The current `delivery_branch_review` input2.0 carries mode, task_ref,
delivery_key, base_ref, branch_review_commit and review_intent. It contains no
prior check_result_id. Delivery aggregate4.0 and legacy index4.0 select this
contract; old schemas remain pinned validation assets, never runtime fallback.
Both check and full_review owners must be guru-review-branch in the matching
complete workflow. Follow MIGRATION-794 before switching an existing installation.

Enter after TaskCommit pre_review_committed and the original implementation
constructor/begin_check. Freeze the complete fixed B..H Candidate. The first
reviewer must be newly opened and must not have authored or implemented it.
Follow [fixed baseline reading and review order](#fixed-baseline-reading-and-review-order)
for the authority-first assessment and complete review in the same independent
invocation. Planning Architecture remains separate. Material later changes
refresh affected judgments. Original document owners integrate and read back
before commit. Pending integration is not reviewed promotion. Committed review
covers actual before/after and all integration files. Do not modify frozen H
while reviewing it.

Apply [Two waves and three perspectives](#two-waves-and-three-perspectives)
within this invocation.

Committed clean checks honor `preserved_worktree_paths` from
`.trellis/guru-team/config.yml` (omitted or `[]` means no exemptions).
Only exact tracked paths are excluded from that check; other dirty content
still blocks. Candidate paths and verification remain unchanged. Review the
complete B..H, including any listed path changed there, and judge dependency
and test validity against the preserved worktree projection.
For Check and Branch Review, compare the committed dependency data, index
and actual worktree inputs. Distinguish mirror URLs and local path mappings
from changes to versions, `sha256` values and dependency sources. Report the
specific differences and which tests they affect. If the local inputs cannot
establish the delivery result, repeat the affected checks with the delivery
dependencies or state the remaining evidence gap.

For later candidates, findings or integration, also apply [review re-entry](review-reentry.md)
to the relevant facts. For Planning omissions read [rollback](#planning-rollback-and-recovery).
After the AI Gate follow [recorder and exits](recorder-and-exits.md).
A passing judgment stays provisional. Require the official checker and a public wrapper return `passed`
for this Task, committed range, review commit and reviewed-content identity before announcing success.

## Entry

### Ordinary Entry

Use delivery_branch_review2.0 with the exact committed candidate, fixed base and `review_intent=initial_review|fresh_final_review`. TaskCommit supplies identity; live Git and public Candidate establish content applicability.

Workflow and standalone mode use the same eight preconditions: runtime,
workspace, task identity, the committed DTO plus live Git, the current Issue
source Issue identity, complete review range, working tree, and invocation freshness.
The Skill reads Delivery plans and actual public Planning, not Check private state.
Input that does not satisfy the current public schema fails closed.

Within this same independent review, first invoke
`guru-maintain-architecture-baseline:delivery_task_impact_sync(stage=branch_review)`.
That semantic owner independently judges applicable project Architecture checks
and recomputes before/after satisfaction from the complete committed
base-to-HEAD diff. Its current project-check result is mandatory; supporting
engineering commands follow that owner's execution-fact applicability rules.
Branch Review consumes only its fresh checked current route. It then rereads
the applicable live Architecture authority, design constitution and task-local
Architecture change contract. Apply the same completeness and applicability
method while retaining B as the baseline for the committed comparison. Branch
Review uses the public result. Keep Architecture private state with its
original owner. Phase 2 Architecture results do not establish Branch Review
evidence.

Apply the Architecture contract's first independent assessment or lawful
independent continuation entry for this committed candidate. The same compliant
lead must perform Architecture first and this complete current review
afterwards. Do not retroactively turn a narrative-preloaded worker into the
first independent Architecture reviewer. Actual results and exact committed
identities remain separate.

### Fixed baseline reading and review order

Complete the review execution checks before opening large materials. Before
Task narratives or implementer pass claims, read the fixed B design
constitution, change contract and applicable Architecture Baseline in full.

- Use the project's current Architecture entry only when the project authority
  at B establishes its verified adoption for the scope under review. Read that
  entry in full. Read the complete applicable authority units and necessary
  relationships, including domain contracts and ADRs. Apply the shared
  current-knowledge contract to judge applicability and confirm that still
  effective historical constraints have current authority.
- When the verified entry or its applicability is unclear, read the original
  Architecture Baseline in full. Expand reading of applicable relationships
  and relevant history whenever the current entry leaves a constraint or its
  scope unclear. An installed Guru version or a pilot alone cannot establish
  project adoption.

Apply the same provider's
`companion-scripts.md#reading-required-contracts-in-full` to each required
text. For truncated or unreadable material follow [required text recovery](review-reentry.md#missing-required-text).

After the initial authority reads, apply the original receiving-session
continuation. Read H, the complete B..H diff and necessary unchanged
consumers. Use what they reveal about applicability to finish any necessary
authority reads from B. Perform the independent committed Architecture
assessment before reading Task narratives. The Architecture owner retains its
original allowance for a necessary task-local constraint and its source.
Then read the selected Delivery plans, root accepted scope, current source
authority, acceptance and contributions, and complete Branch Review in the
same independent invocation.

### Two waves and three perspectives

For `delivery_branch_review`, use the same provider's
[shared method](../../guru-review-change/references/review-method.md).
Before review, read `clean-design-and-anti-defensive-policy.md` in full.
Neither the lead nor any worker may have authored or implemented the candidate.

**Wave 1.** The new independent lead personally performs
`guru-maintain-architecture-baseline:delivery_task_impact_sync(stage=branch_review)`
in the fixed baseline order above. Finish the isolated Architecture and
clean-design judgment before Task narratives or other reports. Check
all positive requirements, constraints and exceptions, including responsibility
boundaries, role separation, clarity, subtraction and bypasses. Do not
dispatch a second Architecture reviewer.

The lead must apply [mechanism review](../../guru-maintain-architecture-baseline/references/adopted-mechanism-review.md)
§2 and the complete policy to every new mechanism in Wave 1.
Read [Wave 2](#wave-2) in full after Wave 1 and before dispatch.
Apply [worker rules](#whitespace-candidate-hygiene) before assigning work.

### Wave 2

Only after Wave 1, read the selected Task and Delivery material
and dispatch two distinct independent read-only subagents on this B..H.
The business reviewer traces implementation completeness, supported
branches and boundaries through consumers and applies
[Validation and consumption](../../guru-review-change/references/review-method.md#validation-and-consumption).
The test reviewer examines actual declared entries and applies
`quality-guidelines.md#test-and-validation-value` item 5 to every core
branch in the diff.

Each worker reads the complete shared method, required same-provider sources
and actual candidate and consumer evidence for its perspective. All three
reviewers trace every new mechanism in their scope under
[Adopted-mechanism review](../../guru-maintain-architecture-baseline/references/adopted-mechanism-review.md)
§2 and the clean-design policy, applying its exceptions and requiring removal
of unsupported defenses this round. Workers return only transient evidence,
locations, coverage and gaps. For observations outside the plan, stop and
return only the four candidate fields under the worker rule below. Workers
never repair, record results or invoke a formal gate.

Cross-layer changes, multi-module assembly, refactoring and new business
paths always require dispatch. Otherwise, only pure documentation wording or
a tiny isolated change may qualify for the lead to cover both Wave 2 duties
personally. Judge actual impact without file or line thresholds. In that
case show all three perspectives' conclusions in the existing
`adequacy_review` dimension summaries and `delivery_review`.

For concurrency or nesting limits, unfinished work or insufficient independence,
use the existing scheduling and recovery rules to obtain eligible workers
in batches or sequentially. If required independent work remains unavailable,
report the actual limitation, coverage and gaps and return `blocked`.
Never claim complete coverage or use the exception to bypass a dispatch limit.

The lead personally checks original evidence from each perspective, resolves
conflicts, fills gaps and judges all nine dimensions. Personally cover all
remaining duties including Docs SSOT, operations, code and Docs subtraction
and publication impact. Only the lead performs the AI Review Gate and the
existing recorder, checker and public invocation for both results.

Read Author's references/planning-body.md, applicable Delivery PRD/design/implement
templates and all necessary source references with their associated conditions.
Complete nine adequacy responsibilities: requirements, design, implementation,
tests, docs_ssot, cross_layer, compatibility, deployment_and_operations and
verification_completeness. Judge behavior, applicability, sufficiency, document
ownership, exact publication impacts and test effectiveness. Nine filled fields,
prior Planning approval or green commands do not establish pass.

### Engineering validation in the complete review

Use Contract continuity through consumers in
`.trellis/spec/workflow/workflow-contract.md#candidate-applicability-and-coverage`
to independently judge actual consumers and reused-call prerequisites across
the complete range. Apply the test-boundary and fixture method in
`.trellis/spec/workflow/quality-guidelines.md#test-and-validation-value`
to actual test conditions and proof claims. Keep evidence retained from an old
entry distinct from evidence for newly reachable paths; state their actual
applicability and limits in this owner's existing summary.

Apply the shared Candidate Applicability And Coverage contract while independently
judging the complete current range. Determine the current check set before
inspecting original facts. This owner's existing validation summary states
execution/adoption, original source and applicability reason. Its original
recorder/checker binds the actual current conclusion and exact range; Check's
private evidence never supplies that conclusion.

### Whitespace Candidate Hygiene

An extra blank line at end of file, including multiple blank lines after the
last meaningful line, is formatting noise rather than a Branch Review finding
when it is the only observed issue and the file's meaningful bytes are
unchanged. Keep it as a non-blocking observation and do not assign severity or
route it to implementation. This exception is deliberately narrow: trailing
spaces on non-blank lines, indentation changes, whitespace inside strings or
configuration values, invalid encoding, and whitespace that changes a
parser/linter/formatter contract remain reviewable candidates.

Every official independent-review worker is invoked with a prompt that
authorizes approved-plan work only. If it observes a planning-external
candidate, it stops before any edit, added test, self-fix, severity,
classification, or route and returns only the invocation-local
`candidate_ref`, `observed_behavior`, `locators`, and
`minimal_reproduction_hint`. The Guru owner rereads the live range and
authority and applies Qualification Applicability, refreshing affected
judgments through `branch_review_candidate_set` when required before continuing
or redispatching work for that candidate. Official
`trellis-*` agent files remain unchanged and upstream-owned.

## Semantic Review

Before full-range Docs, code, test, fixture, consumer, or history retrieval,
read `.trellis/spec/workflow/semantic-retrieval.md`. Use its minimal concept
family and evidence-coverage bar during candidate qualification, including
before any negative existence or impact conclusion. Search transcripts and
query metadata remain transient and never enter the gate or public handoff.

Independently apply
`.trellis/spec/workflow/quality-guidelines.md#test-and-validation-value` to the
tests, validation gates and proof claims in the complete committed review
range. Check the actual entry, observed behavior and defect detection against
live requirements; neither Phase 2 approval nor passing commands settle test
value. Keep bounded continuity review within its integration surface and
archived review read-only. Qualified current-scope defects and evidence gaps
use the profile's existing finding or blocked routes and existing gate fields.

Perform one independent semantic review of the complete current `base_oid..head_oid` range.
For nonempty candidate sets follow [qualification returns](review-reentry.md#qualification-returns)
before severity or routing.

Before a revision, test, severity or route, independently establish the problem,
the current goal/affected contract that requires fixing it, and mechanism
suitability through this owner's current review and the existing qualification
owners whose conditions require invocation or adoption. Necessary local
refactoring, consumer adaptation and old-path exit remain required; unrelated
historical debt is not automatically a current finding, gate or follow-up.
Task scope does not negate an evidenced Architecture violation, and finding
one does not authorize changing goals or authority. Green tests, prior approval
and reviewer advice are not necessity evidence.

Use that same Test And Validation Value method when judging requests for
additional diagnostic/counterfactual experiments, continued infrastructure
repair or repetition after a stage/executor change. Preserve its required
acceptance and regression exceptions and its evidence-based stopping boundary;
reviewer advice alone does not add a fixed red/green/rollback obligation.

Apply the shared engineering method's failed-validation attribution and
authority-based configuration judgment in
`../../guru-review-change/references/review-method.md`. Keep this stage's
qualification, finding/fix and blocked routes.

For a full `branch_review`, independently bind the approved Delivery slice,
explicit remaining work, observable independent-delivery conditions, and
validation boundary to the complete committed range. Remaining work outside
the current slice is not a current omission, but hidden remaining work, a
current-slice defect, or a slice that depends on the remaining work already
being complete prevents `passed`. This compact semantic evidence remains in
the private gate and does not expand the existing `passed` DTO.

After reconciliation apply [integration coverage](review-reentry.md#after-integration).

For delete, replace, merge, or compatibility-impacting ranges, independently
recompute `code_subtraction` and `docs_ssot_subtraction` using the durable
subtraction-first policy. Check direct evolution, affected deprecated-asset
exit, real supported consumers, current compatibility contracts, and
category-specific reasons for growth. A non-server compatibility mechanism not
specifically approved in the current conversation before coding, compatibility
tests, or self-fixing remains unsupported; it cannot be justified by a generic
safety or compatibility statement.

The review lifecycle is visible in the current dialogue. Immediately before
dispatch, the caller presents the independent reviewer identity, exact
committed `base_oid..head_oid` range, and review target. Immediately after
return, it presents the final finding summary and the semantic owner's
conclusion. These notices and the reviewer transcript are transient dialogue
context only; they do not enter the gate, public DTO, private checkpoint, or a
tracked review report.
`scope_confirmation_required` enters requirements clarification;
`mechanism_revision_required` returns to task work for remove/replace and a
current complete-coverage review under the shared contract; `blocked` stops. Rejected or disproved candidates remain
non-blocking observations and cannot become scope confirmation, negative tests,
implementation, follow-up, or publication blockers,
follow-ups or rejections.

For each touched non-generated code file at or above 3000 lines,
require a mechanical-split or small-decoupling conclusion. Leave untouched
historical files outside that trigger. Do not infer compatibility approval
from Phase 2 evidence. Excluded threat, concurrency, crash or formal
idempotency concerns cannot justify additions. Keep rejected candidates
as `rejected_candidate` without severity or finding-only fields.

The complete-range review independently checks that the committed diff and any
task-owned contribution agree with the current constitution, change path,
required project checks, before/after state, GAP and owner transitions, and ADR
trigger decision. Missing or stale Architecture identity routes
`sync_required`; missing applicable contract/check facts route
`contract_incomplete`; `architecture_conflict` returns to Planning; and a new or
worsened deviation routes `fitness_regression` to implementation/check. These
routes remain owned by `guru-maintain-architecture-baseline` and the global
router, outside the Branch Review exit set.

For an open current-scope finding, a fix or a successor, apply
[findings and successors](review-reentry.md#findings-and-successors).

Original document owners integrate/read back before local commit. Independent
committed Architecture and full review cover all resulting files and actual
before/after responsibilities. Later changes return to their earliest affected
owner. General revisions require full review; alignment retains its narrow limits.

Mapped finding-fix, stale, re-entry and final-review routes continue within the
AI workflow. They are not user choices. A user prompt remains only for real
scope/authority decisions or a separately displayed Git/GitHub side effect.

## Current constitution consumption

Read the unique applicable project constitution in full and independently apply
Adopted-mechanism review in
`.trellis/guru-team/skills/packages/guru-maintain-architecture-baseline/references/contract.md`
to the complete committed range and directly affected unchanged consumers.
Consume task-applicable Architecture conclusions and current evidence under all
five principles, including reuse without an implementation diff and necessary
convergence of existing implementations. A reviewer proposing new or stronger protection bears the
original Protection evidence burden. Judge first-failure observations separately
from retry recovery and preserve the evidence's actual layer and scope. Do not
copy principle prose, repeat the main method or reuse Phase 2 approval. Current
responsibilities and all applicable contracts govern the necessity judgment,
including when functional tests pass.

Qualify concrete observations through existing Branch Review profiles before
severity or findings. `mechanism_revision_required` returns through the
existing mechanism router for remove/replace, preserving accepted scope and
requiring a current complete-coverage review under the shared contract.
A requirement-authority conflict re-enters
the Architecture owner and its `architecture_conflict` Planning consumer,
then existing clarification when source scope changes; review again against
the revised current authority. Missing applicable evidence uses
`contract_incomplete` or existing blocked handling. A real scope choice uses
`scope_confirmation_required`; an open qualified current-scope finding uses
`implementation_required`. These are existing distinct owners and routes.

Neither an approved requirement, future-related word, nor functional-test pass
alone settles the observation. Never silently delete accepted scope. Keep
applicable evidence in existing finding/gate fields without per-capability
records, scores, keyword classifiers, public DTO growth or new exits.

## Causal committed review

Read `.trellis/spec/workflow/causal-completion-semantics.md` and independently
apply it to the exact full committed range and real consumers. Inspect
implementation-time additions, fixture/filter/default/error assertions, known
first failure, sample completeness and failure redistribution. Current
qualification applicability informs the review; Phase 2 pass does not replace
it. Unknown cause alone creates no diagnosis/mitigation finding. Preserve
protection supported by current authority and actual ownership.

Committed mechanism deviations use `implementation_required`; a genuine change
to accepted product scope uses `scope_confirmation_required`. Evidence gaps
are stated at their actual layer and handled under the existing profile's
contracts, without turning mitigation or a test pass into a repair claim.
Bounded continuity remains bounded; archived review remains read-only.

## Fixed complete range and local integration coverage

Review the exact current candidate base/head OIDs, complete two-dot diff and
necessary affected dependencies. PR-target ancestry/latest SHA is not entry or
recording eligibility. A shared fetch cannot change the in-flight object. The
first complete independent Branch Review remains mandatory.

After integration follow [the full re-entry procedure](review-reentry.md#after-integration).

## Actual Candidate Set

Complete the selected profile's semantic review before forming the actual
candidate set. When that complete review finds no real candidate, record
`candidate_classifications=[]` and invoke none of the three nonempty-only
qualification owners. Do not invent a no-defect candidate from a reviewed file,
feature, or a passing check. An empty set does not establish `passed`,
`continuity_passed`, or `archived_review_passed`: every applicable entry,
Architecture, Docs, range, dimension, evidence, freshness and route condition
still applies. Bounded continuity remains bounded and archived review read-only.

When real candidates exist, follow
[Qualification Applicability](../SKILL.md#qualification-applicability)
independently for each owner. Use `branch_review_candidate_set` only when that
owner's conditions require a current invocation. Root accepts this owner's
current scenario and authority-placement judgments plus actual outcomes of
upstream owners that triggered; no outcome is demanded from a correctly
untriggered owner. Keep every actual terminal classification,
witness and semantic disposition. Nonempty all-rejected candidates are distinct
from no candidates. Every finding, proposal, observation, follow-up and rejected
candidate still binds a classified ref; an empty set cannot carry such a row.

## Qualification returns

Read [Qualification returns](review-reentry.md#qualification-returns) in full.

## Planning rollback and recovery

Read [Planning rollback and recovery](planning-rollback.md#planning-rollback-and-recovery) in full.

## Continuity result

Read [Continuity result](base-continuity.md#continuity-result) in full.

## Promotion reference alignment

Read [Promotion reference alignment](promotion-reference-alignment.md#promotion-reference-alignment) in full.

## Scope and legacy boundaries

Read [Scope and legacy boundaries](scope-revision.md#scope-and-legacy-boundaries) in full.

## Current-stage scope revision

Read [Current-stage scope revision](scope-revision.md#current-stage-scope-revision) in full.

### Archived Review

Read [Archived Review](archived-review.md#archived-review) in full.

### Bounded continuity

Read [Bounded continuity](base-continuity.md#bounded-continuity) in full.

## Recorder authoring and carriers

Read [Recorder authoring and carriers](recorder-and-exits.md#recorder-authoring-and-carriers) in full.

### Current schemas and authoring

Read [Current schemas and authoring](recorder-and-exits.md#current-schemas-and-authoring) in full.

### Use the existing carriers and command sequence

Read [Use the existing carriers and command sequence](recorder-and-exits.md#use-the-existing-carriers-and-command-sequence) in full.

## Gate And Exits

Read [Gate And Exits](recorder-and-exits.md#gate-and-exits) in full.
