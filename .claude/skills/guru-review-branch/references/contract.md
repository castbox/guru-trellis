Read and apply `.trellis/spec/workflow/workflow-contract.md#candidate-applicability-and-coverage`
for shared candidate coverage, engineering facts and recovery. This package
retains its own current judgment, formal result and action boundary.

## Reading map

Read each applicable section in full. Keep the [entry duties](../SKILL.md#provider-and-first-required-reads) and the selected profile's order.

- `delivery_branch_review` → [execution preflight](#review-execution-conditions) before large reads, then [committed review](#single-post-commit-independent-review), [ordinary entry](#ordinary-entry), [fixed order](#fixed-baseline-reading-and-review-order), [both waves](#two-waves-and-three-perspectives) and [ordinary duties](../SKILL.md#ordinary-reviews).
- `delivery_base_continuity` → [integration limits](#bounded-continuity) and [result](#continuity-result).
- `delivery_promotion_reference_alignment` → [alignment](#promotion-reference-alignment) and [complete range](#fixed-complete-range-and-local-integration-coverage).
- `delivery_archived_review` → [archive](#archived-review) and [read-only limits](../SKILL.md#archived-read-only-review).
- `delivery_planning_stale_recovery` → [original rollback](#planning-rollback-and-recovery).
- For scope changes and legacy maintenance read [role limits](#scope-and-legacy-boundaries), then [scope rules](#current-stage-scope-revision) or [legacy maintenance](legacy-maintenance.md) as applicable.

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

If both public results are already recorded and the original checkpoint was
retired, recover the result through the original readback. Run write probes only
when returning to work that still needs those writes.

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
Wave 2 duties below. The launcher diagnoses missing
feedback from this invocation's actual handle, stage events and returned
blocker/result. Process liveness, absent stdout or an elapsed wait is not a
quality conclusion. With no new progress, do not loop waits or open replacement
reviewers without diagnosing the missing execution/result and using the original
blocked/re-entry route. A still-compliant reviewer continues the same candidate
and missing work under the existing coverage contract; a real loss of coverage
requires the missing assessment. No new time threshold, ledger or coordinator
service is introduced.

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

Read Author's references/planning-body.md, applicable Delivery PRD/design/implement
templates and all necessary source references with their associated conditions.
Complete nine adequacy responsibilities: requirements, design, implementation,
tests, docs_ssot, cross_layer, compatibility, deployment_and_operations and
verification_completeness. Judge behavior, applicability, sufficiency, document
ownership, exact publication impacts and test effectiveness. Nine filled fields,
prior Planning approval or green commands do not establish pass.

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

Implementation-only findings use implementation_required2.0. Original owners
repair, integrate/read back, validate and commit a successor; rework clears
check/full_review/readiness while preserving legitimate Planning and fixed B.
A retained checkpoint recovers the original handoff without another rework.
Actual original public results/invocation objects and Git can locate prior
coverage. Judge applicability, all successor delta, conflicts and combined
semantics and affected unchanged consumers. Missing coverage or unbounded impact
requires the corresponding complete review. Never review only added lines or
repair points. Determine the current full check set before inspecting original
engineering facts; adopt only applicable inputs/dependencies/tools/environment/
parameters/definitions/expectations and state sources. Execute new, changed,
missing or uncertain checks only. HEAD or reviewer changes alone require no rerun.

## Planning rollback and recovery

Planning omissions use planning_stale2.0. Current-scope repair uses
planning_route=reapprove_plan with concrete revision_actions and no proposal_refs.
Real scope change uses clarify_requirements and actual proposal_refs. Recorder
binds original Planning, candidate, scope and plan before rollback. Invoke
validates authorities, then clears planning/check/full_review/readiness. The
unique guru-task-check-planning-router reaches earliest affected Author/Clarify,
Author/Architecture/Approval. Do not broaden scope or rewrite the frozen candidate.
After rollback, delivery_planning_stale_recovery takes the original_review_input
and reads this same retained checkpoint. Verify same key/B/H/candidate/scope/plans
and cleared slots, then return the same handoff without rework/pass creation.
Original #775 Check rollback recovery remains Check's explicit standalone entry.

## Continuity result

Continuity2.0 binds exact prior review, actual committed integration pair/tree
and original resume target. It reviews bounded integration, never writes a new
check or full_review and does not author full-review dimensions or two passing
judgments. Its existing semantic result carries the bounded conclusion.

## Promotion reference alignment

Alignment2.0 requires real prior passed2.0, fixed base, current
descendant commit and all actual Git delta. It is limited to verifiable promotion
references/status, with no changed obligations or new claims. Original coverage
plus delta and affected consumers must cover all B..H. For alignment use current nine-dimensional coverage
and two actual conclusions for result projection; no prior Check input
or repeat independent round is added. Changed obligations return to their owner;
missing original coverage requires full review. Never reconstruct retired state.

For `delivery_promotion_reference_alignment`, Publication consumes the
new current full_review. Never relabel the old pass or a Phase 2 result.
Keep check and full_review distinct and review all B..H coverage.

## Scope and legacy boundaries

Scope revision and withdrawal keep their independent semantic inputs and actual
same-Delivery rework/stop duties. Both roles belong to this Skill. During checking
use its declared check role; during reviewing use its declared full_review role,
with the exact public phase as precondition. Do not accept arbitrary caller roles.
Archive remains read-only with its original historical stop consumer.

Current development Check and early Draft analysis are retired. No push or new
PR precedes current independent review and original readiness. Old operations
use the matching complete pinned provider or original migration owner; preserve
real already-executed facts and do not convert old passes or repeat actions.

## Preserved semantic and transaction duties

The duties below apply to the current Delivery input and output contracts.
Historical data is read only by its named history or migration owner.

# `guru-review-branch` Contract

GitHub review/check/mergeability facts use the shared authenticated,
repo-bound `gh` adapter in `.trellis/spec/workflow/workflow-contract.md`; they
remain evidence for, not substitutes for, this Skill's semantic judgment.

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

## Entry

### Archived Review

For `delivery_archived_review`, bind the archive Task, delivery_key, HEAD and live PR payload snapshot.
Read the exact archive, current-generation Completion/Closure and selected Delivery planning_root.
It requires committed plans/summary, completely clean checkout, exact registered
branch, selected local/live base, one current Open Ready PR and current payload
snapshot. It does not consume current Check or write active Delivery gates.
Independently review full archived range, requirements, Architecture and tests;
findings or insufficient authority return blocked without repair or mutation.

The independent private schema `guru-review-branch-private-delivery-archived-gate-1.0` (version
`archived-1.0`) binds the current B, A, PR identity and snapshot to the freshly
authored semantic result. Its only outcomes are `archived_review_passed` and
`blocked`. A pass forbids open findings and scope proposals. A blocked result
preserves actual open findings or proposals instead of relabeling them as
external failures, and never routes to restoration or implementation.
Existing recorder/check/invoke commands validate this new variant and retire
it on either successfully projected exit. Ordinary schema 8.0 remains exact
and does not accept this new variant or change its blocked semantics.

The `archived_review_passed` DTO contains task_ref, delivery_key, branch_review_commit A,
pr_payload_snapshot_sha256 and reviewed_base_head B, plus exit_id. Its sole
current consumer is the `legacy-archived-review-disposition-required` stop.
It is read-only historical evidence, not a seed for Delivery, Completion or
Reactivate. The old Publication consumer is available only in a pinned old
graph; it is not invoked from the current graph. Full review bodies, findings,
private checkpoint and the PR number remain private.

Resolve the actual fixed B first. Only for a legacy or stopped candidate
without B, have the range owner select the unique merge base once and pin
it in this checkpoint. Keep the live GitHub target separate. Never fetch,
synchronize or update refs. The workflow invokes fresh read-only Architecture
`delivery_task_impact_sync(stage=branch_review)` with
`source_exit=review_refresh_required` over exact B..A. Missing evidence,
a blocked result or any need for promotion or repair stops here.
Reread live authority and current tests. Keep real findings in the private
result. Never restore a Task, repair content, rewrite history, promote,
update a PR or mutate an Issue. Changed A, B or PR payload, non-Ready state,
dirty archive or mismatched Task/summary identity fails closed.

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
text. If tool output omits required prose, recover it from the same fixed
commit and path. Use the original complete result when only its display was
truncated. Otherwise read the missing text through the actual end using
consecutive ranges as needed. If required text remains unreadable, report B,
the repository-relative path and the missing range. Pause the judgment that
depends on it and use the original continuation.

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

1. **Wave 1.** The new independent lead personally performs
   `guru-maintain-architecture-baseline:delivery_task_impact_sync(stage=branch_review)`
   in the fixed baseline order above. Finish the isolated Architecture and
   clean-design judgment before Task narratives or other reports. Check
   all positive requirements, constraints and exceptions, including responsibility
   boundaries, role separation, clarity, subtraction and bypasses. Do not
   dispatch a second Architecture reviewer.
2. **Wave 2.** Only after Wave 1, read the selected Task and Delivery material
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

### Bounded continuity

The independent current-only `delivery_base_continuity` profile is entered
only from `guru-reconcile-task-base:review_continuity_required`. Its
`branch_review_commit` is the prior full Branch Review commit and its
`task_head` is the current committed reconciled HEAD. The recorder requires
`task_head == HEAD`, requires the prior review commit and `new_base_head` to be
ancestors of that HEAD, and recomputes the committed tree identity to match the
exact `candidate_tree_sha256`. The profile also binds one exact
`old_base_head...new_base_head` pair, relevant paths, and original resume target.
It reviews only that bounded integration surface; it does not rewrite or replay
the task-content review and its success is not a full Branch Review.

The committed-tree reader consumes the candidate row representation defined by
[`guru-reconcile-task-base`](../../guru-reconcile-task-base/references/contract.md#candidate-and-script-boundary).
It includes `160000`/`commit` gitlinks using their recorded path and OID without
reading child objects or initializing submodules. Blob-backed rows and existing
recorder/checker identity comparisons remain unchanged; this consumer does not
define a separate algorithm or rewrite the producer's candidate token.

Live parent-worktree checks ignore child initialization, HEAD and internal
changes. They still include staged parent gitlink additions, pointer updates,
deletions and type replacements from the parent index. Committed-range and
cached differences retain parent gitlinks even when local Git configuration
ignores submodule worktree changes. No child repository is read or updated.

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

Perform one independent semantic review of the complete current
`base_oid..head_oid` range. For a nonempty actual candidate set, apply
Qualification Applicability. When normal requires a current invocation, invoke
`guru-qualify-normal-scenario:branch_review_candidate_set` before assigning
that candidate severity. Candidate input carries no decision, scenario class, severity,
expected route, or caller assertion of a normal path. Only currently eligible
candidates may become a P0-P3 finding; a triggered qualifier must establish
that eligibility through its actual `classified` outcome.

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

After resolved reconciliation, implementation binds the actual committed merged candidate and retained content base. With no prior complete Review, perform
the first independent full-range review. With a genuine prior full_review,
read its actual reviewed HEAD and evidence, independently review the resolution
delta and affected dependencies, and judge coverage of the complete B..Hi.
Record this owner’s actual check and new full_review in order;
a continuity DTO or tree equality alone cannot substitute for that judgment.
Do not replay unrelated validations or manufacture a second Task Commit.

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

Return `implementation_required` for an open current-scope finding. After its
fix passes applicable engineering validation and a successor commit, run one internal closure judgment by the
finding owner or, only after a real unfinished event, a replacement. Retain the
original `introduced_head`, bind the fixing `fix_head`, bind a later
`closure_head`, and carry only concrete closure evidence into the next
judgment. The current final result records `review_commit`. These commit
anchors intentionally differ across a normal fix and closure sequence;
ancestry, not equality, proves finding continuity.

No fixed round count applies. A complete initial review without findings
can pass. For `fresh_final_review` after fixes, the lead and the perspectives
that detected each class of issue review the entire fix delta and affected
consumers together. Re-engage the corresponding independent business
or test reviewer for findings from that perspective. Retain applicable
earlier coverage. If impact cannot be bounded, repeat
the complete three-perspective review under the independent continuation rules.

Closure has no public exit, recorder call, or artifact. The compliant
independent reviewer may continue from closure to the current final judgment.
Apply the same-provider `review-sufficiency.md` later-candidate rule to the
fix and its affected consumers, together with the formal fixed-range and
public-result constraints in Candidate Applicability And Coverage. Only after that
judgment may `review_intent=fresh_final_review` reach the original recorder.
MIGRATION-637 explicitly replaces the old distinct-reviewer requirement while
retaining the wire value and finding-continuity checks. Never project closure
or an old pass directly into passed.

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

## Recorder authoring and carriers

This section owns the input recipe for `scripts/review-branch.sh`. Complete
the selected profile's independent semantic review and AI Gate first. The
recorder records that judgment; it does not select findings, sufficiency or
the exit. Workflow and standalone use the same authoring and carrier rules.

### Current schemas and authoring

The Single post-commit independent review section above owns current profile
versions and authoring. Archive retains its original separate authoring fields
and dedicated read-only gate. Scope revision/withdrawal use their original
public invocation, not this recorder. Legacy maintenance keeps its named entry.
Public input and semantic authoring remain separate. The recorder computes
only schema/Skill identity, timestamp, normalized profile/intent, task locator,
commit/base/content facts, integration pair, rollback binding and local digest.
Never copy another owner's checkpoint or example identities.

### Use the existing carriers and command sequence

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
and recovery duties remain in their existing sections below and above.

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

## Qualification returns

Before severity, findings or blockers, invoke each triggered owner with
`branch_review_candidate_set`. Use the original
[root conditions](../../guru-qualify-root-cause/references/applicability.md).
Explicitly invoke `guru-qualify-root-cause` only when triggered, supplying only actual eligible refs. This caller uses its
current scenario and authority-placement judgments and consumes actual normal
or solution outcomes when those owners triggered. It never requires an outcome
from an owner that correctly did not trigger. Adopt a still-applicable
same-mechanism conclusion and independently review this stage's current
work/evidence; stage or caller change alone does not repeat qualification.
Material changes refresh only affected judgments; a lost necessary conclusion
returns to its original owner for recovery or fresh judgment. Root `classified`
continues this stage, retaining diagnosis or mitigation disposition without
claiming repair. `mechanism_revision_required` removes/replaces that mechanism
and reenters; `diagnosis_required` pauses only the unsupported repair and
continues bounded investigation of the returned gaps through this owner, then
resubmits. A concrete `blocked` stops. Do not turn symptom suppression into
unrelated scope confirmation, cache qualifications, or use qualification as
completion. Actual scope changes use existing routes.

## Current-stage scope revision

`delivery_scope_revision` is this existing owner's semantic re-entry after original
Clarify has published the changed whole-Task scope. Read actual accepted scope,
selected Delivery and obligations; review the retained slice anchors and original
source_selection/revision_refs. Complete the AI gate before invoking this profile.
Do not require stale Planning/Check/Review/Readiness evidence to revise scope.
Project only the reviewed current scope_ref through upstream rework to planning;
invalidate planning/check/full_review/readiness and retain identity, candidate and
historical publication/delivery facts. No new acceptance or approval is inferred.
`delivery_scope_revised` goes only to guru-delivery-scope-revised-router and the
same Delivery Author active_task_scope_change. A retry after lost output reads
matching public scope, planning phase and cleared results; it returns the same
minimal handoff, without replaying rework or installing an approval token.
A new change receives fresh original Clarify and this owner judgment.

## Fixed complete range and local integration coverage

Review the exact current candidate base/head OIDs, complete two-dot diff and
necessary affected dependencies. PR-target ancestry/latest SHA is not entry or
recording eligibility. A shared fetch cannot change the in-flight object. The
first complete independent Branch Review remains mandatory.

After real integration, the original current stage uses legal public rework
to implementation with only readiness cleared; retain the actual prior public
full_review as historical evidence. Implementation begin_check binds B..Hi,
this owner reads the retained prior
full_review, its reviewed Hr/evidence, current candidate and real Hr..Hi delta. Judge
whether prior complete coverage plus reviewed delta/affected dependencies
covers all current B..Hi. Only after this actual judgment may the existing
full_review record_gate write a new result bound to current candidate and this same review’s actual Check
predecessor, then emit passed. Missing/insufficient prior coverage requires the
actual complete review. Do not relabel old pass or continuity_passed, infer
coverage from tree equality, or mechanically replay unrelated work. The
base_continuity capability remains a bounded assessment, not a substitute for
this public gate. Recover only a truly recorded current result.
