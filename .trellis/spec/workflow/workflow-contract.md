# Workflow Contract

## Canonical Sources

`trellis/workflows/guru-team/workflow.md` is the reusable marketplace workflow
contract. `.trellis/workflow.md` is the dogfood installation copy and must be
byte-identical after every canonical workflow change.

The workflow marketplace installs only `.trellis/workflow.md`. The complete
Guru Team extension, public Skill projections, package runtimes, minimal shared kernel, schemas, platform
discovery copies, and Guru-owned explicit entries are installed by the preset.

Guru task workspace terminology means the isolated task checkout/worktree and
current task/branch/session binding. It never refers to the retired
`.trellis/workspace/<developer>/journal-*` namespace. Current task resolution
uses TaskId/generation, task metadata, branch binding, and live Git checkout
facts; old task/workspace mappings and checkout paths are not identity authority.
No normal workflow path initializes or reads developer identity, workspace
journal/index, session recording, or legacy agent traces.

## SSOT Boundary

The global workflow owns only:

- phase order and the public Task/Delivery availability router;
- one mandatory invocation marker per active stable `guru-*` Skill id;
- every declared typed exit and its single consumer;
- workflow targets, fail-closed stops, and automatic mapped re-entry;
- tool-free initial request classification;
- workspace/task boundary selection and Delivery activation;
- Docs SSOT and post-Completion external-work-item Closure integration points;
- human-readable artifact presentation;
- the user interaction and external side-effect boundaries.

Each active package under `trellis/skills/guru-team/packages/` owns its own
entry preconditions, `judgment_mode`, forward behavior, semantic review when
applicable, conditional confirmation, recorder/validator sequence, private
checkpoint, freshness, recovery, and public DTO. Workflow, README, prompts,
commands, launchers, breadcrumbs, hooks, and agents must not restate those
step-local contracts.

The active registry, package `interface.json`, independent per-exit output
schemas, consumer input contracts, and `public_contracts.projections[]` are the
only public I/O graph authority. Workflow prose must never infer a route from a
private checkpoint, digest, recorder result, example, or runtime implementation.

## Independent Change Review

Independent review of code, engineering documents or tests explicitly invokes the standalone
`guru-review-change` owner with the user's selected target and scope, whether
or not a Task/Delivery exists. Its own package defines the complete review,
same-provider framework methods, read-only Git validation and user report.
The selected target repository need not contain a Trellis installation.

Review verbs such as 审核、审查、评审、复审 and review do not select the object.
Issue content, requirements themselves and initiatives/proposals retain their
existing review owners under the global workflow's object routing. Reviewing
whether code and tests implement a requirement is implementation review;
reviewing whether that requirement is complete or reasonable is source review.
An Issue or initiative used as implementation authority does not change that
distinction. A clear conversational object supplies a short follow-up's scope;
an unresolved object requires clarification before owner invocation.

Its `reviewed` and `blocked` outputs terminate at the package-declared response
consumers. They do not enter Task or Delivery lifecycle, provide a formal pass,
or replace missing formal prerequisites. Check and Branch Review read the
same package-owned `references/review-method.md` within their original order,
qualification and result contracts; they do not invoke the standalone owner
to obtain their stage result. The global workflow retains only this routing.

## Candidate Applicability And Coverage

This section owns formal candidate binding, engineering-fact applicability and
action continuity for Architecture, Check, TaskCommit, Branch Review, Delivery
Review, Publication, Merge and their continuation.
Each original owner applies it within its own responsibility and produces its
own current formal result. It adds no Skill, phase, public field or evidence store.

Keep three kinds of evidence distinct:

- Engineering execution facts are actual command results for specific checked
  inputs, dependencies, toolchain, environment, parameters, check definition
  and expectations. They may remain applicable after a candidate changes.
- Semantic judgments are an owner's actual conclusions about its current
  responsibility and exact candidate. An old pass never supplies a new pass.
- Git/PR facts identify commits, trees, ranges, payloads and remote outcomes.
  Read current facts for the action; they do not prove semantic coverage or
  engineering execution.

### Original coverage and current judgment

Apply [Review Sufficiency](review-sufficiency.md) for common coverage formation,
continuation and completion. The first formal candidate requires a complete
independent review; planning and implementation self-checks do not replace it.
Original coverage plus the reviewed later delta and affected dependencies must
cover the complete current fixed-base-to-HEAD range. The owner personally judges
the current candidate and uses its original recorder/validator/public entry.
This includes normal integration, finding fixes and other content changes; the
narrow promotion-reference-alignment profile retains its own input limits.

Use only actual retained public Task/Delivery results or public invocation
objects, exact Git objects and ranges, current bodies, and verifiable original
command results. A passed public full_review can locate its formal coverage
through candidate, scope, plan, outcome and predecessor. A planning AuthorityRef
does not establish command execution. If rework cleared a result slot, use a
still-held actual public output or its original producer's supported recovery.
Never read another owner's private checkpoint, reconstruct retired private
state, or add a permanent review/test ledger, transcript or digest chain.

An initial implementation_required has no passed full_review. Its commit and
finding refs locate facts and defects; they do not prove passed coverage.
Any original complete review work used for the next judgment must remain
verifiable through actual public results/invocation objects, Git and current
bodies. Retained reviewer understanding does not create authority. Apply Review
Sufficiency to any missing or no-longer-applicable coverage. A missing private
checkpoint does not invalidate otherwise verifiable public coverage.

Independence means that the reviewer has not authored or implemented the
candidate under review. Keep the Architecture contract's first independent
read order. A compliant independent reviewer may perform Architecture and
then Branch Review, or continue a later candidate. When no new Architecture
fact requires reassessment, do not dispatch another reviewer merely to rebuild
the same understanding. Each stage still personally judges applicability and
produces its own required formal result. An author cannot approve their work.

After a finding fix, verify closure, the fix delta and affected coverage.
The original compliant reviewer may complete the current final judgment;
there is no unconditional distinct-reviewer or identical full-review rerun.
Closure alone is not passed. Existing finding anchors, ancestry and current
result binding remain required. The retained `fresh_final_review` wire value
has the explicit successor meaning and matching-install boundary in
MIGRATION-637; it is not permission to silently reinterpret an old installation.

### Contract continuity through consumers

When replacing an execution chain or expanding an entry, Author and Architecture
trace the actual entry through the new producer's outputs, persisted completion
state and meaning of success to the consumers that still use those results.
Include consumers without a diff. Read the owning contract and actual consumer
conditions: a producer marking itself successful does not establish that its
result satisfies the reader. Check and Branch Review independently judge that
usability within their current complete candidate.

For a reused call, identify what each relevant parameter refers to under the
new caller. Check whether that object already exists at the call, which state
must be persisted, and the required call order. Equal types, parameter names or
a prior review do not establish those prerequisites. Return a real discrepancy
to the earliest affected original owner under the existing routes.

When a backend or service Task introduces or modifies external APIs consumed by
downstream repositories/clients, or implements an approved prerequisite
architecture design / upstream semantic API delta, Author and Approval default
to a contract-first Delivery slice (`staged` or `partial` D1, unless an explicit
repository ADR or authority authorizes single-delivery) that lands the formal
machine-readable contract (such as `.proto`, OpenAPI, or IDL schema), generated
artifacts, and consumer API guide (`docs/api-guides/` or the repository's
contract authority) first, and notifies verified downstream consumer/controller
Issues with the pinned merged commit SHA so consumers can validate and adapt
before full runtime business implementation (D2) finishes. Even under an
authorized `full` single-delivery slice, `implement.md` must sequence formal
contract definition, generated-artifact verification, and repository API-policy
checks ahead of business implementation, and carry the pinned-commit downstream
consumer notification obligation into Publication/Merge.

Compare test evidence with the affected formal path using
[Test And Validation Value](quality-guidelines.md#test-and-validation-value).
When an entry, default path or enablement scope expands, identify newly reachable
inputs and branches before applying the engineering-fact rules below. State
which original facts remain applicable, which do not and what needs evidence;
retain valid local tests without making every change a full-chain E2E task.

For historical analysis, compare the rules actually installed then, the exact
candidate, known conditions, commands and verifiable original stage results.
Separate a defect's introduction from later expansion of its reach. Code and
test observations do not establish a historical reviewer's reasoning or which
old results that reviewer adopted. Identify the adopted parts and basis only
when records support them; missing records do not prove no review occurred.
Keep direct evidence, inference and unavailable reasons distinct in existing
stage explanations. Do not reconstruct another owner's private state or add
a review ledger to fill the gap.

### Engineering fact applicability

Before inspecting prior results, determine the current complete scope, risks,
affected consumers and applicable check set. Adopt an original engineering
result only when accessible and verifiable and its inputs, actual dependencies,
toolchain, environment, invocation parameters, check definition/version and
expectations remain applicable. Reviewer, stage, commit or promotion changes
alone do not require command repetition. A matching path or tree is insufficient.

Run each new or affected check when any input changed, applicability is unknown
or the original result is unavailable. Preserve unaffected verifiable facts.
In existing summary/evidence fields distinguish current execution from adoption,
with the original source, checked object and applicability reason. Never claim
to have executed an adopted command. Complete every current semantic dimension
and report required evidence gaps through the original owner routes. A legal
configuration change is an affected-check input, not an old-value correctness
whitelist; judge usability through appropriate actual integration/E2E execution
under the current profile. Execution-result updates or added external evidence
alone do not redefine the candidate or start identity recomputation loops.
Keep the existing exact-candidate checks, including Task metadata, intact.

### Candidate and action boundaries

A same-tree commit only refreshes necessary commit/candidate binding. It does
not establish unchanged tools, environment or required checks. Review navigation,
version and reference changes for their actual behavior; document suffixes do
not grant exemptions. For conflict resolution, read both sides, the combined
semantics and affected unchanged consumers, rather than only conflict lines.
An unrelated target advance does not replace the fixed review object or require
integration. Real scope, design assumptions, authority or dependency changes
return to the earliest affected original owner.

Publication and Merge consume applicable content review and
judge their own current payload, Issue semantics, candidate and live facts.
They do not repeat unchanged business-design review. Required checks, expected
HEAD, remote transaction readback and each side-effect boundary remain intact.
Same-Delivery recovery uses the original producer and actual public identity;
it requires no new Delivery, empty commit or proof ledger. See
[MIGRATION-637](https://github.com/castbox/guru-trellis/blob/main/trellis/presets/guru-team/MIGRATION-637.md) for matching installation
and in-flight recovery; source edits never hot-migrate an active installation.

## Native Reference And Guru Route Ownership

Upstream bundled `trellis-meta` references are provider-owned and are not
preset overlay targets. They describe generic Trellis facilities; older
candidate references can still name retired Guru Task activation. For a Guru
Team operation, load the installed `.trellis/workflow.md`, current package
registry and this contract before selecting a route. Generic Task start or a
historical bundled reference cannot supply Planning approval or activation.
The current workflow selects `guru-create-delivery` and
`guru-activate-delivery`; public model and transition details remain solely in
upstream `.trellis/delivery-contract.md`. Do not patch bundled references or
introduce a substitute model to reconcile an old route. Report provider
reference drift separately from verified Guru platform-entry behavior.

## GitHub Platform I/O

All Guru Team GitHub platform reads, semantic evidence reads, mutations, and
recovery verification use authenticated GitHub CLI only. Prefer a repo-bound
high-level command (`gh issue`, `gh pr`, or `gh run`); otherwise use `gh api`
with a complete `repos/<owner>/<repository>/...` endpoint. GitHub App, MCP,
connector, browser UI, implicit repository context, and cross-channel fallback
are forbidden.

Every high-level operation supplies `--repo owner/repository`. Mutations bind
the exact number and, where applicable, base, head and expected head SHA or an
equivalent precondition. Required response fields fail closed. Preflight and
runtime distinguish `github_cli_missing`, `github_auth_failed`,
`github_repo_access_denied`, `github_permission_denied`,
`github_api_unavailable`, and `github_response_incomplete`; recovery retries
the same repo-bound owner. These facts never decide scope, readiness, findings,
close semantics, or routes, which remain owned by the semantic Skill.

`git` remains the sole owner of local Git and Git transport (`fetch`, `push`,
`ls-remote`, revisions and worktrees). CLI credentials stay in the credential
store and never enter argv, logs, artifacts or DTOs. Authorization remains
dialogue-local and is never persisted.

## Integrated Public Graph

The current source registry has 41 active packages, 227 package exits, and 123
commands. The business-task workflow routing table declares 33 mandatory
invocations and 191 external exits; standalone-only and explicit maintenance or
orchestration owners (`guru-verify-extension-installation`,
`guru-upgrade-installation`, `guru-maintain-legacy-task`, `guru-upgrade-tools`,
`guru-orchestrate-issue-dag`, `guru-orchestrate-issue-sequence`, plus explicit
check/readiness/wording entry profiles) operate outside that integrated business
spine. These counts are checks against the live registry and workflow markers,
not an alternative routing authority.

The production spine starts at `guru-sync-base` and the object-specific base
router. Existing Issues enter the original Readiness owner first, with local
supplements returning there. Discussion/draft/standalone requests and necessary
full Intake retain context/clarification/wording/change-request review.
`guru-create-issue` completes a proposed draft and its review comment; an
Issue-only request ends there, while requested work uses the formal Issue at
fresh Sync/Readiness. `guru-create-task` for a ready Issue/standalone request ->
identity/binding/checkout/session resolution -> Task scope -> `guru-create-delivery`
-> per-Delivery Planning and `guru-activate-delivery` -> Phase 2 check -> Task Commit -> independent Branch Review -> Architecture publication eligibility
-> Publication -> Delivery Merge -> whole-task Completion -> source Issue
Closure -> Finish -> Cleanup. Incomplete Completion retains the same active
TaskId and routes to the earliest affected owner or next Delivery slice.
Normally finished archives can enter Reactivate under a new generation.

The workflow's `guru-skill-invoke` and `guru-skill-exit` markers, registry and
package interfaces declare every exact exit/consumer pair. No summary in this
contract supersedes that graph. The old `guru-create-task-workspace`,
`guru-review-task-publication`, `guru-finalize-task`, `guru-merge-task-pr`, and
`guru-restore-archived-task` packages have no current production edge. Historical
IDs and old DTOs cannot be projected into the new lifecycle.

Missing Skill packages, missing or duplicate markers, unknown/multiple/unmapped
exits, a consumer mismatch, a dangling target, a kind mismatch, or an invalid
projection always fails closed. The installed graph validator checks every
parsed invocation and exit against the current registry/interface declarations;
an extra retired marker fails even when all required markers remain present.
Frontmatter discovery is only a convenience and
never substitutes for a mandatory workflow invocation marker.

### Normal-scenario qualification invocation

`guru-qualify-normal-scenario` is the only semantic owner for candidate
qualification. Its package owns `references/applicability.md`, which callers
read before loading the full Skill. The global workflow names the stable Skill
id, the ten lifecycle profiles and existing `author_candidate_set`, their
pre-judgment boundaries, the four exits above, and the
unique consumer of each exit. It does not restate scope-first reasoning,
security-candidate evidence, severity quarantine, decision criteria, or
mechanism revision semantics.

The ten profiles are `task_free_pre_write`, `task_free_evolution`,
`requirements_scope_set`, `change_request_candidate_set`,
`planning_scenario_set`, `implementation_discovery`,
`base_impact_candidate_set`, `phase2_candidate_set`,
`branch_review_candidate_set`, and `publication_candidate_set`. Their
classified and mechanism-revision returns go only to the original profile
owner. Scope confirmation goes only to
`guru-clarify-requirements:normal_scenario_scope_confirmation`; blocked stops at
`normal-scenario-qualification-blocked`. Unknown, empty, multiple, stale, or
mismatched profile/result routing fails closed.

At each boundary, the original caller applies each qualifier's own short
applicability contract. A triggered judgment without a still-applicable
conclusion explicitly loads and invokes the original stable Skill on its real
nonempty applicable candidates. An untriggered qualifier requires neither full
loading nor an invocation or fabricated result. The caller continues its own
stage judgment. Material authority, mechanism, conditions or evidence changes
refresh affected judgments; stage or caller change alone does not repeat them.
Lost necessary conclusions return to their original owners for recovery or
fresh judgment. A new invocation still binds current deterministic facts and
does not replay an old envelope.

For Phase 2, `guru-phase2-implementation-coordinator` applies these conditions
at `implementation_discovery` before any planning-external candidate can cause
an edit or test. Its existing deterministic resume target remains
`guru-resume-implementation`. Rejected candidates never enter clarification,
acceptance, negative tests, implementation, P0-P3 findings, follow-up work, or
publication blocking.

### Solution-mechanism qualification invocation

`guru-qualify-solution-mechanism` is the only semantic owner for proposed
solution-mechanism qualification. It is independent from
`guru-qualify-normal-scenario`: the former judges whether a mechanism can carry
business authority, while the latter judges whether a problem scenario is
qualified. The global workflow names the same lifecycle and Author profiles and consumes
the four exits declared by the solution-mechanism interface.

The ten profiles are `task_free_pre_write`, `task_free_evolution`,
`requirements_scope_set`, `change_request_candidate_set`,
`planning_scenario_set`, `implementation_discovery`,
`base_impact_candidate_set`, `phase2_candidate_set`,
`branch_review_candidate_set`, and `publication_candidate_set`. Each caller
first reads this original package's `references/applicability.md`; when it
triggers, the caller provides only its applicable profile-specific nonempty
candidate set and live locators. The Skill
reads current requirement, planning, architecture/spec, dependency/caller
graph, diff, tests, and repository contract before making its semantic judgment.

The exits route as follows: `classified` returns through
`guru-solution-mechanism-classified-router` to the original profile owner;
`scope_confirmation_required` invokes
`guru-clarify-requirements:solution_mechanism_scope_confirmation`;
`mechanism_revision_required` returns through
`guru-solution-mechanism-mechanism-router` for remove/replace and fresh
qualification; and `blocked` stops at
`solution-mechanism-qualification-blocked`. A forbidden
OS/kernel/process/descriptor mechanism cannot enter scope confirmation.

The package's `record-solution-mechanism-qualification` and
`check-solution-mechanism-qualification` commands are deterministic
recorder/validator components only. They validate shape, identity, freshness,
candidate coverage, and consumer binding; they do not judge mechanism,
architecture, sufficiency, severity, decision, or route. The public invocation
emits one call-local typed exit and creates no qualification artifact,
checkpoint, persistent state store, handoff, or result locator.

## Phase Route

Explicit old-installation upgrades enter standalone `guru-upgrade-installation`
from the reviewed target source, outside business-task Intake/current target
preflight. Its current Interface owns all local behavior and typed exits;
the global workflow declares only terminal consumers. Successful installation
does not imply task re-entry, Planning approval or Release qualification.

### Architecture stage consumption

Every standard Delivery invokes the original Architecture owner at Planning,
qualified implementation-discovery expansion, necessary precommit integration,
the single committed Review, publication eligibility and Completion/Finish. Planning
retains its two purpose-bound assessments. Precommit integration records actual
writes/readback as integrated_pending_review. The committed independent reviewer
reads fixed before authority and complete after content, then performs the actual
Architecture assessment in the same full review. No candidate/final Check or
separate Phase 2 Architecture assessment remains in the normal graph. A prior
Planning or integration result cannot replace the committed judgment.

Planning cannot approve without current baseline, constitution and project
change-contract evidence. A real scope/risk/authority/persistence/SDK/external/
owner/boundary expansion re-enters the original implementation-discovery owner
before the expanded edit or test. Unchanged mechanisms do not repeat qualification
merely because a stage changes. Explicit old in-flight operations retain their
fixed complete provider and MIGRATION-794 route.

Every fresh `baseline_current` binds `constitution_status=current`, an existing
regular project-owned constitution locator, and its exact source profile. Only
`source_profile=delivery_task_impact_sync` may resume a Delivery stage with its
same DeliveryKey and planning root; Task-only acceptance/finish uses
`source_profile=task_impact_sync`. `delivery_bootstrap_foundation|delivery_repair`
reruns `delivery_task_impact_sync(stage=<affected-stage>)` with that same key and
root. Task-only `bootstrap_foundation|repair` reruns the matching
`task_impact_sync` call. `source_profile=delivery_promotion|promotion` returns to
the original Architecture owner for actual-write applicability and its matching
precommit integration result. A consistent write remains pending review.
TaskCommit binds the complete candidate; the single independent committed Review
then judges its actual before/after Architecture and all Check/full_review duties. Missing or stale Architecture evidence,
`architecture_conflict`, `contract_incomplete`, or `fitness_regression` cannot
reach Publication. Stale baseline, constitution, contribution,
expected-current, or stage identity returns `sync_required` to the Architecture
owner. Completion/Finish requires `reviewed_promoted` for a long-term
Architecture change or a current `no_change` proof. This is routing-only
integration; Delivery, Completion, Closure and Finish retain their package-owned
judgments.

The matching nonplanning 6.0 / Delivery 4.0 Architecture current result carries
`before_authority` and `candidate` to this existing current router. The router
preserves them for the original stage owner to read the actual comparison origin
and final candidate; it does not interpret private project checks or decide
applicability. Current before_authority can declare the actual absence of its
three named files at fixed B through optional absent_locators. The original
Architecture owner verifies that before state and the complete current files.
Bootstrap accepts planning|phase2; phase2 maintenance returns only to its original
final-integration promotion. Detailed field and repair rules remain package-owned.

After a full Review, the original Branch Review owner alone handles
`delivery_promotion_reference_alignment`. Its formal `passed` covers the final
candidate by reviewing all source/status alignment delta and dependencies while
retaining a recoverable original complete Review. This narrow profile is not
Git continuity. Missing proof or changed obligations return through the
affected original owner. Completion/Finish never repeats an accepted promotion
or adds baseline prose solely to record final Review/HEAD.

### Workflow mode selection and Phase 0 — Issue-backed intake

Classify the user request before repository/network semantic reads under the
Guru Team Gate five-lane routing (preserving explicit maintenance and by-name
multi-Issue orchestration direct entries). Route Lane 1 (exploration, research,
incident diagnosis, whole-repository thematic read-only scans, option
comparisons, and general Q&A) directly in read-only mode without invoking
`guru-select-workflow-mode`; after option comparison, a brief directional reply
without a landing action asks one concise landing question rather than
auto-launching `standard_intake`. Route Lane 2 (independent read-only reviews)
to their selected semantic owners. Route Lane 3 (independent external operations
and non-code ops, plus Manual Git/GitHub Operations) directly to the global
external-ops / manual-operations boundaries without mode selection. Route Lane 4
(Issue-only creation directly to `guru-create-issue`; unbounded creation
coverage escalates directly to `Sync -> Discovery -> Clarify -> proposed_draft
Readiness -> guru-create-issue`; create-and-start continues from
`guru-create-issue:created` directly to `guru-sync-base ->
guru-issue-intake-base-router -> existing_issue_intake`; existing Issue body
revision to `guru-clarify-requirements`) without routing through
`guru-select-workflow-mode` -> `standard_intake`. For initial no-Task requests,
only fresh Lane 5 (committed repository change delivery: modifying tracked
repository files or starting formal delivery planning for a decided
change/Issue, including committed planning with deferred writes/resources) with
no active Task and no still-current mode selection invokes
`guru-select-workflow-mode`. Already-emitted typed exits always route directly
to their sole declared consumer: `guru-create-issue:created` continues to
`guru-sync-base -> guru-issue-intake-base-router -> existing_issue_intake`,
`guru-execute-task-free-change:reselect_mode` re-enters
`guru-select-workflow-mode`, and
`guru-execute-task-free-change:explicit_choice_required` stays in
`guru-execute-task-free-change`. Method loading does not replace the actual
selection or Clarify entry from current Discovery for qualifying fresh Lane 5 work.
The selector's `standard_intake` exit enters `guru-sync-base`, then the explicit
object-specific router. Existing Issues enter Readiness's current-applicability
profile; its declared local/full/refresh/blocked exits preserve original owner
responsibility. Other objects retain the complete applicable chain and the
`guru-task-intake-router`. Its `task_free` exit enters only the bounded
task-free edit owner, which determines linked non-base execution before the
first write.

`guru-sync-base` public invocation is the only authoritative synchronization
entry. The workflow, platform launchers, prompts, and Skill Markdown do not
pre-run low-level resolve/execute/check commands. Those commands remain
deterministic components inside the public Skill and focused diagnostics/tests.
Each refresh edge starts one new complete public sync invocation and discards
the stale transition; it does not maintain a parallel evidence track.

The retained full Intake route carries a workflow-owned closed transition:

```text
base_current -> guru-discover-change-context
context_current -> guru-clarify-requirements
clarity_current -> guru-review-change-request
readiness_current -> guru-task-intake-router
```

The router accepts the independent existing-Issue ready result under
MIGRATION-819, preserving its source and the original Create Task gate. For
retained full-chain results, it uses `ready.transition.target.kind`: `proposed_draft` invokes
`guru-create-issue` with its own exact Issue/comment action boundary. Only a
request to start work continues through Sync and existing-Issue Readiness; `existing_issue` and `standalone_request` invoke
`guru-create-task`. Only that checked created result enters a newly created
Task's first whole-scope Author step; an existing active Task follows its
current identity/binding/checkout and actual continuation owner.
A direct creation refresh returns to the original Create owner for the same
pending draft. An independent Issue review's `issue_reviewed` ends at the user
response. Identity, branch binding, checkout and session owners resolve the
exact TaskId/generation for subsequent Task phases.

The producer's actual checked stdout is projected into the next stage and then
combined only with that consumer's current semantic authoring input. Normal
pre-task routing writes no owner-result, prerequisite, or transition file under
`.trellis/tasks/**`, `.trellis/workspace/**`, or `.trellis/.runtime/**`.
Missing/stale stage identity, unknown or multiple exits, or an unmapped consumer
stops fail closed. Retired `prepare-task` is never a Phase 0 hop.

Initial Task intake enters whole-scope writing through
`guru-create-task:created`. Existing active continuation does not require the
original creation DTO or replay initial creation; it retains current identity,
binding/checkout and all applicable stage-owner gates. An incomplete or
conflicting active-task identity is terminal at the unique `invalid-task-state`
consumer and never re-enters Intake or automatic recovery. The workflow does not
create an issue, branch, worktree, or task directly and does not copy their
owners' selection, recovery, confirmation, executor, or checker behavior.

The pre-selection identity check is scoped to the current workspace and the
requested Issue, not the repository-wide active-task inventory. Unrelated
active Tasks, including Tasks owned by the same user, do not prevent
`guru-select-workflow-mode` and do not justify asking the user to select an
unrelated task or use task-free. A checkout path or old mapping is not a task
binding. Validate the exact TaskId/generation and resolve an unfinished task
for the same Issue before selecting new work; incomplete or conflicting
relevant identity remains fail closed. An archived incomplete closeout blocks
only when live task, branch, PR and lifecycle facts bind it to the current
identity. Old in-flight Finalizer residue is a legacy stop, not a current task
route. None of these relevance checks permits mutation or cleanup.

Every fresh initial Lane 5 repository-change request with no active task and no
still-current mode selection invokes the selector, including requests without an
Issue or task-free wording. Already-emitted typed exits always continue directly
to their sole declared consumer rather than re-entering Gate classification:
`guru-create-issue:created` for create-and-start proceeds directly to
`guru-sync-base -> guru-issue-intake-base-router -> existing_issue_intake`,
`guru-execute-task-free-change:reselect_mode` (automatic task-free expansion)
re-enters `guru-select-workflow-mode`, and
`guru-execute-task-free-change:explicit_choice_required` (explicit task-free
expansion) stays in `guru-execute-task-free-change`; unbounded Issue-only
creation escalates directly from `guru-create-issue` to `Sync -> Discovery ->
Clarify` without invoking the selector.
Explicit task-free intent selects that route without another confirmation.
Without explicit intent, high-confidence bounded, reversible, low-risk work
automatically selects task-free; likely suitability with insufficient scope or
risk evidence asks once; clearly complex or high-risk work selects standard
Intake. Issue presence, file count, path, or keywords do not independently
decide the mode. Mapped exits, ordinary recovery, and same-scope retries reuse
the current selection. A failure to bootstrap the normal workflow is not
permission to switch to task-free.

Selector `task_free` invokes semantic `guru-execute-task-free-change` through a
target-owned authoring seed without expanding the selector DTO. The execution
Skill owns checkout suitability, bounded edit, targeted checks, post-write
scope/risk review, interaction re-entry, and its seven typed exits. Post-write
expansion routes bind real partial-edit and stopped-remaining-write evidence.
The `completed` workflow handoff reports only actual edited paths, concise
validation results, and unverified boundaries. The global workflow owns only
their unique consumers and fail-closed routing.

Task-free mode never establishes a Task identity. Its existing execution owner
handles linked non-base location acquisition and suitability; isolation alone
does not select standard Intake. The Guru workflow caller consumes actual
upstream no_current_task into fresh no-Task routing without modifying upstream
entries. Native caller delivery remains distinct from serializer evidence.
New formal Task primary rejection belongs only to create preparation; existing
primary recovery, clean acquisition, Sync and Cleanup retain their owners.

### Phase 1 — Planning

The #531 source candidate directly evolves the delivered #292 Author contract:
one scope-only profile writes Task root requirements, while eight Delivery
profiles write the public planning_root. Matching package Interfaces and thin
projections must be reviewed and installed together. Existing development Tasks
keep their complete installed runtime; source import is not runtime cutover.


The canonical workflow delegates planning business writing to mandatory
`guru-author-task-plan`. Its scope_requirements_ready enters original Clarify
task_scope_requirements_acceptance for actual scope publication; pre-publication
scope_ready returns to scope-only Author writing. Accepted scope then routes to
explicit Delivery Creation, affected rework/exit, or Completion by current
obligations. No Task solution-planning state or automatic empty Delivery exists.
The same Author's Delivery profiles own their three planning documents and
official planning JSONL. Their `requirements_ready` enters the original Architecture
owner's planning `candidate_assessment`; that current result returns to Author
for solution writing. Author `plan_ready` enters `guru-task-plan-ready-router`: initial planning and any revision whose `design.md`, applicable contribution, or matching `final_plan` output changed enter Architecture `final_plan`; a revision profile with an objectively unchanged matching `final_plan` `baseline_current` output projects directly to `guru-approve-task-plan:delivery_revision_reentry`. Only an actual current `final_plan` result enters Approval. The packages own their local contracts, including source-design
disposition, Delivery Policy and Docs SSOT Plan. Automatically consume each
declared typed exit. Task scope is distinct from the per-Delivery plan. The first and subsequent
Delivery are created/selected through `guru-create-delivery` before the existing
unique Author writes their public planning_root. D2 never replaces D1 artifacts.
Author, Architecture and Approval retain their original judgments over that exact plan.
Only current approved output enters `phase-1-delivery-activation`, which presents
the complete plan and invokes `guru-activate-delivery` after applying
[Interaction Budget](#interaction-budget) to that plan. No base-pair observation is required. No Task planning/in_progress writer remains.
Same-Delivery rework uses the same owner rather than first/subsequent activation.
The exact profiles and output-loss recovery are step-local package contracts.
Questions, revision requests, partial choices and ambiguous replies remain
paused. Material plan changes re-enter the earliest affected Author/dependency,
route `plan_ready` through `guru-task-plan-ready-router` (refreshing `final_plan`
Architecture whenever design/contribution or matching `final_plan` output changed),
and complete Approval before presentation.
Explicit autonomous execution omits only the ordinary unchanged-plan pause;
scope, authority, material design or risk changes retain their existing boundary.

Read the canonical [#531 migration boundary](task-delivery-migration.md)
for old schema/DTO retirement and cutover; current phase or files never prove
semantic approval. No recorder stores dialogue acceptance. No earlier creation
or old plan confirmation accepts materially changed planning.

### Phase 2 — Implementation and check

Validate the task worktree boundary, read the approved planning artifacts and
relevant specs, implement the current scope, and use the configured Trellis
implement/check agents. Their terminal results and live repository facts are
ephemeral engineering evidence for the committed `guru-review-branch` owner. Do not
create an implementation handoff artifact.

Write long command outputs, raw logs, screenshots and temporary capture
artifacts to the gitignored `.trellis/.runtime/guru-team/evidence/<task-id>/`
directory, using the Task's single safe `<task-id>` path segment. Keep `prd.md`, `design.md` and
`implement.md` limited to normative requirements, design contracts, necessary
conclusions and evidence locators. Do not embed large raw logs in planning
prose, and do not treat a locator index as durable acceptance evidence or a
gate pass. Original gates that have a direct consumer retain their minimal
results under their original owners. Keep secret redaction and permission
boundaries intact (see `clear-technical-writing.md` GTW-008 and `AGENTS.md`),
and do not expand read-only reviewers' write boundaries.

After delegation, the executor autonomously completes command waits, routine
environment diagnosis, the original assertions, artifact retrieval and the
terminal summary within the delegated work package. The planning-external
observation rule below still applies to scope, mechanism or risk changes.

While the executor progresses normally, the main coordinator advances
independent work or waits within the platform's supported bounded-wait
capability. Do not default to tracking the same log in parallel and repeatedly
sending poll, continue or next-step instructions. Necessary progress queries,
evidence reading and the main coordinator's use of adb remain permitted.

Intervene only for a real blocker requiring the original owner's decision,
a scope or mechanism change, a conflicting write, a user stop request, or an
executor that cannot continue. Before diagnosis or intervention, match the
process, logs and artifacts to this run and identify the concrete gap. Do not
turn guesses into restart, rebuild or modification instructions. If the
terminal state is unknown, report it as unknown.

The executor reports the completed work, actual terminal state, result
location and unfinished items in the current conversation, using only the
information needed to consume the result. Normal collaboration does not
require a PID, handle or hash report for every command. If takeover is needed,
first inspect the existing work and continue through a usable original handle;
do not restart by default. Judge log excerpts, a page's PASS, command terminal
state, artifact validation and work-package completion separately.

When the main coordinator needs a write that conflicts with the executor's
current work, first request a pause at a natural boundary. Write the conflicting
content only after the executor confirms the current terminal state and that
it will not start the next round. Notify the executor to resume after the write.
Non-conflicting work continues in parallel. Without a conflicting write need,
the executor continues under the original delegation; do not add a fixed
approval before each round. If writes have already overlapped, assess the
actual impact, disclose invalidated evidence and perform the necessary
validation. Do not require every check to run again.

The main coordinator still checks results against the current requirements,
identifies new defects and returns them to the original owner. The single independent committed Review retains all Check and Branch Review
responsibilities. Adopt verifiable
execution facts after judging their applicability; investigate or rerun only
for a concrete gap or inconsistency. Treat new requirements as an explicit
delta through the original owner, rather than changing implicit completion
conditions through scattered messages.

Every Guru-owned worker invocation prompt authorizes approved-plan work only.
For any planning-external observation it requires only a candidate ref,
observed behavior, locators, and a minimal reproduction hint; the worker must
not edit, add a test, self-fix, assign severity or classification, or select a
route for that observation. The main coordinator rereads those facts and runs
`implementation_discovery` before any follow-up dispatch or change. Official
`trellis-*` agent definitions remain upstream-owned and are not patched by the
Guru preset.

Keep subagent roles decoupled and platform-neutral across native subagents
(including Antigravity `invoke_subagent`/`send_message`, Claude Code and Codex)
and `trellis channel`:

- **Single responsibility**: assign each subagent one clear role —
  implementation, read-only investigation or independent review — and keep
  implementers separate from reviewing their own candidate. Within the
  delegated boundary, the subagent completes in-plan work autonomously; for
  out-of-plan observations, it returns the candidate shape above and stops.
- **Explicit independent dispatch**: state the target deliverable, input
  locators, edit scope, required checks and exit condition explicitly. Run each
  subagent in an independent context without implicitly inheriting main-session
  history (for example `fork_turns=none` on Codex or a native isolated child
  session on Antigravity), select a platform-supported model explicitly by task
  complexity, and do not hardcode models in role definition files. Preserve
  existing independent-review first-read isolation (do not preload Architecture
  or Branch Review reviewers with PRD, acceptance or implementer pass
  narratives).
- **Sequential exclusive writes and event-driven collaboration**: hold writes
  to the same checkout or shared mutable target and exclusive external
  resources (such as a test device) sequentially under one active executor; do
  not design multi-writer concurrent edits or lock-contention schedulers.
  Read-only investigation, independent review and genuinely non-conflicting
  isolated work run in parallel, and any necessary conflicting write from the
  main coordinator follows the pause-and-resume handoff above. Prefer
  asynchronous completion notifications or bounded platform waits over
  high-frequency polling, and communicate only around real blockers, joint
  decisions or result handoffs.

After implementation and engineering self-check, the original Architecture/RDT
owners integrate necessary complete targets and perform actual readback. This is
pending independent review. TaskCommit forms the exact local committed candidate
without a prior Check. The original implementation constructor restores fixed B,
binds complete B..H and invokes begin_check. One new independent reviewer performs
Architecture plus all Check/Branch Review responsibilities and records actual check
then full_review. Independent candidate/final Check, candidate_checked and new early
Draft publication paths are retired. Explicit rollback/legacy and already-executed
old operations follow MIGRATION-794 through their original owners. Finding and
planning-stale exits automatically return to their declared consumers. The workflow
does not reproduce step-local dimensions, severity, commands or private state shape.

### Phase 3 — Delivery cycles and task completion

Mandatory invoke `guru-create-task-commit`, then independently review the
complete committed base-to-HEAD diff with `guru-review-branch`. The checked
`passed` result enters Architecture publication eligibility, then
`guru-publish-task-delivery`. Publication judges the current slice, authors
the exact Chinese `Refs`-only PR payload, and displays the actual pending
push/PR actions. Apply [Interaction Budget](#interaction-budget) to each
Phase 3 confirmation before execution. A material
change to the shown effects requires a fresh preview and confirmation.

Publication recovers completed effects from the same transaction and routes
absent or stale dependencies to their original owners. An observed merged
PR goes to the applicable original Merge recovery. Only current
`ready_for_merge` enters normal Merge, whose expected-head action requires
its own confirmation. A first segment stops before this action. The
`delivered` result represents one Delivery.

Mandatory invoke `guru-review-task-completion` after a checked Delivery result.
It rereads the entire accepted scope, all applicable Deliveries, current
requirements and evidence. Incomplete results keep the same task active and
route to the earliest affected owner, evidence refresh, or next Delivery
planning; only `completed` enters `guru-complete-task-closure`. Closure alone
decides and, where applicable, separately confirms the exact source Issue
mutation. No-Issue, reference-only, follow-up and parent dispositions use
`no_mutation`; neither Delivery nor bookkeeping PR closes an Issue by keyword.

After Closure, fresh `task_impact_sync(stage=acceptance_finish)` gates
`guru-finish-task`. Finish alone persists the terminal archive through its
reviewed local archive and bookkeeping transaction. The same dialogue
confirmation covers matching normal Cleanup after verified target success.
Cleanup reviews the exact resources independently. Partial cleanup does
not undo Completion, Closure or Finish. The global workflow
never invokes package-private closeout scripts directly.

### Active-task continuation authority

For an exact current Task, the active workflow's sole non-empty
`[trellis-continuation]` owns routing. Resolve current public Delivery selection,
phase and evidence through the installed upstream contract, independently of
Task identity/resource bindings. No inventory guessing, Task-status route,
private checkpoint route table or competing native gate is allowed.

Continuation first distinguishes a current adjacent public DTO from lost
output. A still-current adjacent DTO goes directly through its Interface-
declared projection to the unique consumer. A lost DTO returns to the original
producer: deterministic mutation/output loss uses only that producer's formal
recovery or rematerialization, while a semantic result is rerun fresh by its
semantic owner. Missing checkpoints, clean Git state, commit messages, task
status, old summaries, and earlier confirmation are never substitutes.

Planning preserves the original Author, source selection and both
purpose-bound Architecture producers. Incomplete plans and lost source selection
return to their original producer; a legitimate branch rebind never replays
initial creation. Current Author content and final_plan precede fresh Approval.
Adjacent current public DTOs use their Interface projection. Missing outputs
return to their original semantic or transaction producer. Commit/publication/
merge facts survive affected gate rework; their existence does not prove pass.
No-current Delivery legitimately supports scope revision, an explicit first/next
slice, Completion evidence/validation or closeout. It never uniformly creates
an empty slice. D1 and D2 follow the same owners. Ordinary method checks do not
write formal phases. The public runtime declaration supplies unique writers;
platform entries and breadcrumbs only load the sole continuation.

Within the original creation interval, when task creation succeeded but its
created output was lost, return to guru-create-task read-only result recovery
for the exact original TaskId/generation and initial binding/resource facts.
It may rematerialize only that checked result, never create a second Issue,
branch, worktree or task. It does not admit formally rebound active Tasks by
relaxing those checks; existing active continuation uses its current identity,
legal binding, unique checkout and actual owner without reconstructing created. Issue creation output loss belongs to the
separate `guru-create-issue` owner and returns through fresh Intake.

Current recovery remains producer-owned. TaskCommit recovers the same actual
commit using parent, exact content and transaction facts; it does not stage or
create another commit for lost stdout. Review recovers only matching current
candidate/scope/plan/Planning and actual public role results. Missing or stale
semantic coverage requires actual review. A half-written two-role operation is not
a pass. Original #775 rollback recovery preserves cause/revision handoff without
repeating rework. Historical Phase 2 checkpoints are not current normal inputs.

Publication judges applicability of its still-held checked Branch
Review anchor. Normal private checkpoint retirement alone does not invalidate that
DTO. Lost readiness output does not mechanically rerun unaffected owners. New
committed content requires exact current coverage under Candidate Applicability
And Coverage. Already covered engineering work is adopted after applicability
judgment. Pinned-old operations follow MIGRATION-794 without converting old pass.
Publication/Merge recovery belongs to the original owner and
current PR/HEAD transaction. A current checked Delivery result enters
Completion; evidence-only changes use Completion's evidence-refresh entry,
not a fabricated Delivery. Closure, Finish and Cleanup retain their own
generation-bound recovery and consumers.

On resume recover any explicit segment from the current dialogue and apply
[Interaction Budget](#interaction-budget) to the remaining previews. A bare
`确认继续` authorizes only one unique, fully displayed, still-current side-effect
plan in the current dialogue. A verified successful executor result returns the
formal typed exit, and mapped transitions continue automatically until an uncovered
side effect, real choice, or fail-closed stop appears. If no plan is pending and
an exact active task exists, the phrase expresses continuation intent and loads
the same workflow block. Authorization is never written to task, runtime,
checkpoint, gate, DTO, schema, or archive state.

## Consumer Projection

- Producer output is the selected exit's independent public schema.
- Consumer input is owned by the consumer package, workflow target, or stop.
- Projection is the single Interface-declared `direct`, `select`, `rename`, or
  deterministic `normalize` operation.
- When the consumer needs fresh semantic fields, only the target package's
  `skill_input_authoring_seed` may partition producer seed fields from
  caller-authored fields. The partitions must be disjoint, complete, and merge
  without overwrite.
- Private artifacts, digests, live scans, review history, authorization state,
  recorder implementation, and runtime source are never consumer input.

An exit field with no direct consumer use is invalid public output. Digest or
artifact convenience never creates workflow authority.

## Interaction Budget

Ask the user only for unresolved requirement intent, a material scope/plan choice, new external
authority, or one fully displayed side-effect set. Current-dialogue confirmation
for a side effect comes from a clear affirmative reply after plan presentation
or, in an orchestration child, an explicit continuous segment instruction that
exactly matches the live preview under the rules below. Use `确认继续` for one
current, unique, unambiguous plan and accept any clear affirmative reply. Never require
the user to repeat a SHA, digest, ref, or prescribed sentence.

Resolve repository-answerable facts and verify external-system behavior from
evidence first. Existing behavior establishes a baseline, not a decision about
new product intent. Every unresolved requirement choice affecting goals,
observable behavior, scope, compatibility, or acceptance needs the user's
confirmation, even when it is small, reversible, or follows a common pattern.
Do not relabel an unresolved requirement as a non-blocking assumption to implement
it without an answer. Clear requirements need no manufactured questions.

For lightweight ambiguity, present the concrete recommended behavior and its
relevant consequence so the user can accept or correct it with a simple reply.
Independent lightweight choices at the same stage may form a short, explicitly
itemized recommendation checklist. Each item remains a separate question; a
checklist is not an indivisible `atomic_group`. For a material trade-off, research
viable options, explain the recommendation and the options' behavior, cost and
risk, then ask for the choice. Ask dependent choices in order rather than guessing
later answers. Weight changes the presentation, never the need to confirm an
unresolved requirement.

AI owns routine implementation choices within confirmed requirements and existing
constraints. Do not ask the user to supply functions, classes or code. A technical
label does not make an unresolved behavior, data, architecture, compatibility,
risk or cost trade-off a routine implementation detail. The original stage owner
handles that real choice through its existing clarification/plan route.

Recommendations are not decisions. Accept only the items actually covered by the
user's answer; partial answers leave the other items unresolved. Pause only work
that depends on an unresolved choice and continue independent investigation.
Write the resulting behavior into its owning requirements/design and applicable
acceptance criteria; before a Task exists, retain it in the current conversation.
Reuse still-applicable decisions on resume, but handle genuinely new ambiguity.
Requirement confirmation does not grant a separate side effect or bypass the
complete-plan presentation/activation boundary.

Ordinary chat is the default channel for confirmations, real choices and
necessary clarification. Honor an expressed preference for prompt interaction.
The availability of a structured question tool is not a requirement to use it.
Use a structured question only when the user requests that channel or a higher
platform constraint requires it, and only for uses allowed by that tool. An
unanswered question, a preselected option or elapsed waiting time is not an
answer or authorization.

Interpret clear natural-language replies against the current question and its
fully displayed plan. When the current conversation already requests or
confirms the exact action under its owner's contract, consume it through that
owner's execution and validation path; do not switch channels to require a
button, identity restatement or another confirmation of the same action.

Text and button answers belong to the question and plan they answer. A late or
repeated answer to an action already confirmed or completed does not execute it
again and does not authorize a subsequent independent action. Resolve that
relationship in the current dialogue, using the original question and current
execution facts; do not rebind an old answer to a newer pending question. Avoid
leaving both a chat question and an optional structured question pending for the
same choice. Do not create an authorization record or question-state store.

Agent-authored questions are distinct from mandatory platform permission,
sandbox or external-action approvals. When the platform requires approval,
explain its source and corresponding action and follow that requirement. This
contract does not remove or bypass platform approvals; their appearance alone
is not evidence of an extra Agent-authored confirmation question.

Automatically consume mapped typed exits, stale/re-entry/reprepare routes, and
recorder/validator steps. Do not simulate a human approval chain and do not
persist authorization state, text, refs, digests, or process.

### Continuous Segment Confirmation

**Action.** In a DAG or Sequence Issue child, use the explicit segment received
in the current dialogue. The original step's Agent completes its read-only
preflight, semantic gates and live preimage checks. Show the required plan
or preview and summarize the exact pending actions in ordinary text. Match
the repository, Issue, `selected_base`, dedicated worktree and branch to the
segment, including actual host bindings or the unique proposed acquisition
for this node. Check each preview against the current segment.

- Segment one covers Intake, Task creation, approved plan activation and
  delivery to the Ready PR stop. It includes necessary reconciliation,
  converged Issue body and minimal review comment sync with unchanged goal,
  scope and acceptance, and same-PR Draft repair and republication.
- Only a separate second segment matching the PR and reviewed `expected_head`
  covers that merge, whole-Task Completion and applicable Closure, Finish and
  Cleanup.
- After that merge, if `guru-review-task-completion` returns
  `additional_delivery_required` and the second segment directs a return to
  orchestration step 2, resume first-segment preview matching for the next
  Delivery on the same node, `selected_base`, dedicated worktree and branch.
  Continue through creation, planning, activation and publication of a new
  Ready PR. Stop before merge for another independent blind review and fresh
  merge gate. Require a new second segment bound to that PR and reviewed head.

**Boundary.** Respect earlier endpoints, reservations and retention in both
segments. Only a strict match of the live preview and pending effects to
the target, routine actions and limits satisfies `dialogue-local confirmation`
for that preview. On mismatch, material drift, an unresolved choice or an
express direct-human or platform requirement, stop the affected write at
preview. Report the exact difference to the coordinator in ordinary text.
Never call a blocking question tool in the child. Refresh affected gates
and reassess each new preview before proceeding. A segment never resolves a
requirement choice, overrides a stop or covers unrelated writes.

**Verified signal.** For a covered preview proceed without waiting for a reply.
Pass only the owner's existing CLI arguments. The deterministic executor
checks the applicable preimage hash or `expected_head` under its contract.
Verify the actual effect by live readback and consume the original owner's
formal output DTO through its declared exit.

### Other Confirmation Boundaries

Without an explicit segment, preserve each original display and reply
boundary, including standalone execution and manual operations. In that
case keep independent confirmations for new Issue creation, Task creation
and checkout unless explicitly requested, Phase 1 plan acceptance and
activation, Delivery push/PR, merge and applicable source Issue closure
after Completion.

After engineering self-check and knowledge integration, Task Commit proceeds
without a separate pause when `check-task-checkout-boundary.sh` verifies an
isolated task worktree off both base and Delivery target branches and semantic
review finds only `task-reviewed` and protected `unrelated-preserved` paths.
Stage only reviewed changes and continue to independent Branch Review.
Stop for a user decision on `unreviewed-blocking`, `ambiguous-blocking`,
checkout mismatch or a nonstandard commit.

One exact Finish plan covers archive, bookkeeping and the listed normal
Cleanup after success under Post-Delivery Task Lifecycle. No confirmation
extends to effects outside its current plan.
Delivery activation after accepted Planning,
implementation, Phase 2 check, Branch Review, mapped exits and read-only
recovery add no second routine confirmation. Branch classification, protection,
sharing, ownership and PR state are facts, not operation authority.

The canonical workflow retains five `guru-confirmation-boundary` marker IDs
for historical #174 replay compatibility. In particular
`finalizer_side_effect_set` names a retired profile; it does not route to a
Finalizer or define the current lifecycle's confirmation count. Use the
current owners' plans and exits for production authorization.

## Docs SSOT And External Work Items

Every planning cycle chooses one Docs SSOT strategy:
`ssot_first`, `delta_first`, `bootstrap_or_repair_docs`, or
`no_docs_update_needed`. Phase 2 executes that decision; Branch Review verifies
the final reconciliation but must not perform the first merge.

Stage restrictions and their release belong to the original Author and
maintenance Skill methods. The RDT `references/current-knowledge.md` owns current
definition and result-cutoff maintenance; Publication and Completion own
their stage-result and gap judgments. Closure and Finish retain their terminal
responsibilities. This section only locates those methods.

Publication owns each slice's Refs-only PR payload, even for an Issue-backed
Delivery to the default branch. Publication and Merge do not close the source
Issue. Completion owns the whole accepted-scope judgment; only its `completed`
result enters Closure, which reviews the exact source Issue disposition and
performs a separate confirmed close when applicable. No-Issue, reference-only,
follow-up and parent relationships produce `no_mutation`. Finish's bookkeeping
PR is likewise Refs-only. PR merge, Issue state and archive presence never
substitute for Completion or Closure.

Before a planning, Phase 2, Branch Review, Delivery, Completion, Closure, or Finish stop, resolve the
human-authored artifacts and show only files that exist. JSON gates, private
checkpoints, assignment/liveness records, raw agent reports, and digests are not
standard user-facing handoff artifacts.

## Platform And Ownership Boundary

Official Trellis owns `trellis-start`, `trellis-continue`,
`trellis-finish-work`, official hooks, sub-agents, runtime agents, bundled
skills, and meta references. The Guru preset neither installs nor
managed-upgrades those paths.

The continuation extraction/loading protocol and all official platform entry
bytes are likewise upstream-owned. Guru Team owns only the semantic body in its
canonical marketplace workflow and the Guru packages that body names. Preset
apply or reapply must not create, patch, replace, delete, or claim upstream
entries, and must not modify the selected `.trellis/workflow.md` continuation
body. A target with the Guru workflow but without the required Guru preset is
an incomplete contract and stops instead of falling back to native routes.

Mandatory Guru routing is guaranteed by the active workflow markers and
installed `guru-*` packages. Platform discovery copies are generated only under
Guru namespaces. The canonical overlay inventory contains one descriptor-bound
`guru-finish-work` entry for each of the 22 pinned upstream platforms. A target
installs only its exact manifest-selected entries; the guru-trellis dogfood set
is Antigravity, Claude, Codex, and Cursor, while OpenCode remains explicitly selectable.
Every installed entry loads live context, reads this workflow, invokes the
active owners, and contains no step-local logic.

## Validation

At minimum validate:

```bash
.trellis/guru-team/scripts/bash/check-skill-packages.sh --json --mode source
.trellis/guru-team/scripts/bash/check-skill-packages.sh --json --mode installed
trellis/presets/guru-team/scripts/bash/check-upstream-ownership.sh --repo . --json
trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh
```

Combined acceptance also covers clean marketplace init, existing-project
preview/switch, preset initial apply/reapply, official `trellis update`, version
upgrade, the complete descriptor inventory and canonical projections, exact
manifest-selected discovery roots, four-platform dogfood drift, managed hashes,
`.new`/`.bak`, current ownership/installed-manifest validation, executable
modes, README commands, and a recursive zero-sidecar scan.

## Fixed Development Baseline And Actual Integration

Development baseline, Delivery content range and PR target are separate facts.
The implementation owner retains the selected Delivery content base B, binds
actual implementation HEAD H and full B..H paths through begin_check. D2 derives
B from actual preceding delivery_result heads; same-Delivery recovery uses its
own candidate. No fetch, integration candidate or synchronization is required
to obtain a range. The Task's complete accepted scope remains Completion's duty.

Planning, Activation, Check, TaskCommit, BranchReview, DeliveryReview/Publish,
Completion and Finish have no default pair guard/Reconcile edge. The current
owner invokes guru-reconcile-task-base only for an actual conflict, a concrete
required-check integration failure, an existing server-required update already
observed by Merge, an explicit dependency/requirement or user-requested sync.
Behind/latest target SHA alone does not qualify. No Ruleset query gate is added.

An actual operation pins its integration target OID separately from content B.
Its six declared exits retain their unique consumers. The phase2 resume target
means bounded reentry through implementation and Check for the actual delta
and affected dependencies. A real prior Check/full_review remains historical;
new candidate applicability rejects it until the original owners actually judge
coverage and record new results. Prior complete Review plus independently
reviewed resolution delta may cover B..Hi; missing complete Review still
requires the first full Review. Do not relabel continuity, manufacture gates,
repeat unrelated tests, or create another empty/same-content TaskCommit.

In-flight stages retain explicit applicable authority and fixed candidates.
Unrelated CURRENT/navigation/archive/remote-ref advancement cannot replace
these objects. Actual task-applicable authority, scope, dependency or solution
changes return to their original semantic owner. Shared-current promotion
still validates its own expected-current write boundary.

Merge observes actual GitHub eligibility/checks and uses expected task HEAD;
terminal verification uses actual parents/message/merge identity and current
target reachability. Finish preserves the same exact bookkeeping transaction
across unrelated target advances. Completion consumes bounded historical facts
only for their stated coverage, supplements missing task Delivery facts, and
rejudges affected conclusions. #569 alone owns history-query preparation.

## Public Entry And Recovery Routing

Each current package's Interface-declared public invocation is the normal
entry; component record/check/execute commands remain diagnostics or bounded
recovery, not an alternate workflow. Task Commit keeps its reviewed
`prepare-task-commit` and `invoke-guru-create-task-commit` entry. Publication
preparation/readiness/execute and Merge, then Completion, Closure, Finish and
Cleanup use their own current public contracts and mapped exits. A command may reuse
facts only for one current authority identity and mutation boundary. Recovery
may consume a mapped same-plan result only after the original owner proves
the side-effect set unchanged; material scope, payload, HEAD, authority or
action changes invalidate prior confirmation and return to semantic review.
The workflow does not invoke retired Publication/Finalizer/PR Merge wrappers.

## Post-Delivery Task Lifecycle

The five post-Delivery owners are active production consumers, not deferred
packages awaiting cutover. A Delivery merge, PR readiness, deployment, passing
test, closed Issue, or archived directory never implies Task Completion.

`guru-review-task-completion` is the only Completion owner. It rereads accepted
scope, every applicable Delivery fact, current requirement authority, validation
and external evidence. Any remaining work, evidence gap, requirement revision,
implementation revision, or additional Delivery keeps the same task active and
returns the earliest affected owner. Only `completed` enters Closure.

`guru-complete-task-closure` owns the source Issue disposition after Completion.
No-Issue, reference-only, follow-up and parent-only relationships produce
`no_mutation`. An exact-source relation may also produce reviewed `retain_open`
with a no-mutation result; the step-owned disposition and matching consumer
contract live in `guru-complete-task-closure` and `guru-finish-task`.
Apply [Interaction Budget](#interaction-budget) separately to the exact
source close and to the Finish and Cleanup previews. Preserve same-transaction
recovery and post-read verification. Delivery
and bookkeeping PRs contain no Issue-closing keyword.

When the original private transaction is unavailable, explicit shared inputs
enter the same owner through its declared recovery profile. Publication owns
the existing Open PR profiles; Closure owns `closure_shared_result_recovery`.
The global continuation selects the original package and consumes its existing
typed exits. It does not infer readiness, reconstruct a private transaction,
close an Issue, or treat a shared carrier as terminal proof. Package contracts
own the precise input and remaining-action behavior.

`guru-finish-task` owns terminal archive persistence after Closure. It reviews a
lifecycle-only allowlist. Before execution show the archive destination,
exact `.trellis/` paths, repository, base/head, bookkeeping commit and push,
PR creation and expected-head merge. Include the Guru-owned linked worktree
paths, local branches and remote refs to delete after success, using Git
common-dir registration and live Git facts. Confirm this complete plan once.
The administrative PR creates no Task or Delivery result and never re-enters
Completion. Finish verifies the unique archive and readable terminal metadata
on the remote target with no active copy before sealing the resources.

After `success`, switch to a retained checkout in the same Git common-dir
outside the deletion set. `guru-cleanup-task-resources` uses ResourceSealRefDTO
to review the sealed targets and live state. For an exact match to the current
plan invoke `normal` with `--confirmed-cleanup` without asking again. Never
include caller-owned or unknown resources in normal Cleanup. If a worktree
is dirty, HEAD differs from the sealed bookkeeping head, the set changes,
no retained checkout exists, the plan is unavailable or Finish returns
`manual_cleanup_required`, stop and report. Obtain fresh confirmation before
eligible deletion. For covered dedicated `caller_owned` resources, confirm
the separate `select_explicit_cleanup_targets` preview under the same segment
rule only after verifying ownership, cleanliness and no process or Task use.
Cleanup failure or partial deletion preserves all prior
lifecycle results. Reactivate invalidates the prior Finish receipt.
If the terminal resource ledger is missing, manual selection also requires the
exact same-generation manual Finish result from the common-dir store; archived
status alone does not authorize resource deletion.
For a noncanonical legacy active task, Closure may freeze a freshly reviewed
non-exact source without a metadata-only write. Finish consumes that frozen
source and materializes it in the required archive metadata mutation.

`guru-reactivate-task` handles only a normally finished original task. It
preserves TaskId, source and accepted scope, verifies archive/base identity,
increments the lifecycle generation and establishes a current branch/checkout
binding. Its normal exit returns to Planning; session recovery, same-transaction
resume use their declared consumers. The current shared-archive profile does
not mutate historical source; invalid legacy source returns to its original owner. It never
creates a replacement task, reopens an Issue, or treats prior
Completion/Closure/Finish as current approval. An old in-flight Finalizer
residue is not a normally finished archive: inspect exact task/PR/local/remote/
base facts, then use a pinned compatible old version or explicit per-case
manual disposition. Never adapt old Publication/Finalizer/Merge/Restore DTOs
into new Delivery or Completion results. `archived_review_passed` stops at
`legacy-archived-review-disposition-required` in the current graph.

## Root-Cause Global Routing

The original caller first reads each qualifier's own short applicability
contract. When root triggers for a new or materially changed mechanism and no
still-applicable conclusion is available, explicitly load and invoke
`guru-qualify-root-cause` on its real eligible set. Root consumes the caller's
current scenario and authority-placement judgment, including actual
normal/solution outcomes when those qualifiers triggered; it does not require
invented outcomes for correctly untriggered qualifiers. The ten lifecycle
profiles and existing Author profile keep their original consumers. Three root
routers return to original owners; root stop consumes a concrete reason.
Step-local admission, adoption and material-change refresh remain package-owned.
#383 retains common completion ownership. Apply the complete matching provider
under `trellis/presets/guru-team/MIGRATION-793.md`.

## #250 Intake profile routing

The current global route retains Sync → Discovery → Clarify. Clarify owns six
profiles and source authority; Discovery's context_ready returns the original
four context-capable profiles using Interface 1.8 handoff_profile projection.
Current Planning consumes adjacent minimal source_selection after task identity
resolution, rereads selected sources, and owns final design dispositions. Lost
selection returns to original Clarify/context. Upstream brainstorm remains a
discoverable method constrained by the Guru owner, never a second workflow.

The global initial classifier separates exploration, research, incident
diagnosis, whole-repository scans, option comparisons, general Q&A (Lane 1),
independent reviews (Lane 2), independent external/non-code ops (Lane 3), and
Issue creation/revision (Lane 4) from committed repository change delivery
(Lane 5). Deferred file writes or resource creation preserve Lane 5 intent when
the user has committed to delivering a repository change or starting formal
delivery planning, without pulling exploratory or diagnostic discussions into
mode selection. See the marketplace workflow Guru Team Gate for the single
routing definition.

## Current scope judgment, writing and acceptance (#657)

Clarify's current delivery_active_task_scope_change and
delivery_task_scope_revision profiles judge live source/scope and return
pre-Author scope_ready 2.0 with source_selection/revision_refs and scope_action,
without task_key. The existing clear-router projects only the declared fields
to Author task_scope_requirements. Author alone writes the whole root PRD;
its actual scope_requirements_ready locator and original selection then enter
Clarify task_scope_requirements_acceptance. Only that owner reviews the actual
AuthorityRef and calls public accept_scope. Its post-acceptance scope_ready 2.0
contains the real task_key and returns through the clear-router to actual
current-stage rework/withdrawal, explicit Creation or Completion.

revised, no_change and withdrawal_required all preserve this two-part boundary.
Pre-Author output cannot advance/rework/stop a Delivery; post-acceptance output
does not repeat root writing. With no current Delivery, obligations determine
Creation or Completion, never an empty slice solely for withdrawal. The actual
stage owner alone performs legal rework/stop and selection release; public
phase does not prove a gate. Preserve the same Task/Delivery identity/history
and refresh only affected original-owner judgments.

The prior #292 private4.0/scope_ready1.0, old active_task_scope_change Author
profile and Task-status activation/resume route describe pinned-old complete
installations only. Their immutable schemas/examples are not current fallback
or conversion inputs. Freshly re-enter current original owners; do not append
a key or reconstruct source selection/pass from PRD or metadata. The complete
matching workflow/preset/packages/consumers switch and evidence limits are
specified in MIGRATION-657; source convergence does not establish native or
Release qualification.

## Independent maintenance routing

Explicit tools-only and selected legacy Task maintenance load their standalone source packages before old target preflight; they do not enter standard Intake or infer a task from inventory. The original history/control owner exits return through their unique thin selected-maintenance consumers. Only verified target-native current continuation resumes the original lifecycle owner. History-retention stops without Completion/Closure/Finish. Full Plan2 and ordinary current-only remain separate contracts.


## Manual archive resume (#577)

Manual historical archive resume enters the existing standalone maintenance owner archive_resume profile. Formal Finish archives still enter Reactivate; unfinished Closure/Finish/Finalizer work returns to its original owner. Only actual installed identity/checkout/binding/session, target-native continuation and next semantic-owner validation may resume current execution.

## Early Draft routing (#636)

The canonical workflow uniquely consumes draft_committed, draft_published,
draft_revision_ready, draft_content_reviewed and draft_revision_required. It
explicitly invokes original TaskCommit, Publication and early Branch Review;
profiles and internal behavior remain package-owned. Draft feedback dispatches
independent fixed B/H content analysis and implementation/Check-owned HEAD
validation in parallel. Final Check, formal full_review, readiness and Merge
remain mandatory. Target advancement, conflicts and absent merge refs do not
block the supported HEAD entry; target/integration evidence stays separate.
Current continuation uses public phase plus original-owner transaction readback,
never Draft as gate authority. See task-delivery-early-draft-migration.md.
