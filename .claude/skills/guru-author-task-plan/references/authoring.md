# Current requirements and Delivery planning authoring contract

## Identity, input and authority

This is the sole planning writer. Before each write batch resolve the same
TaskId/generation, Direct Source, registered checkout and current session
through their original owners. Read live source, selected comments, current
requirement/design authorities and actual repository files. Ordinary dirty
work is valid. Missing identity returns to its original resolution owner;
never reset a branch, infer source selection from metadata, or create another
Task. Source selection retains locator/section/authority_kind. Normative design
is a constraint; advisory design remains advisory.

Current aggregate 3.0 has nine independent profiles and five exits (historical
Task-root planning validation notes live in
[historical-migrations.md](historical-migrations.md)).

## Profile-specific body loading

Before writing, actually read [the shared body contract](planning-body.md),
the templates selected below, and the complete applicable sources and necessary
references. Template paths are relative to this reference. The shared contract
owns source roles, structure, depth, trimming and stage completeness; templates
own each body's ordered sections and specific fields. They produce Markdown,
not a new public input/output or an Interface artifact inventory.

| Profile | Templates to load and current writing boundary |
| --- | --- |
| task_scope_requirements | [Task PRD](../templates/task-prd.md); complete whole requirements before scope_requirements_ready, then original Clarify reviews for accept_scope. No Delivery solution is required here. |
| delivery_initial_review | [Delivery PRD](../templates/delivery-prd.md); complete slice requirements and context before requirements_ready. |
| delivery_active_task_scope_change | [Task PRD](../templates/task-prd.md) to read the already published whole requirements, plus [Delivery PRD](../templates/delivery-prd.md) to revise affected slice requirements. Do not republish scope here. |
| delivery_requirements_revision | [Delivery PRD](../templates/delivery-prd.md); converge actual requirements and context before requirements_ready. |
| delivery_solution_planning | [Delivery design](../templates/delivery-design.md) and [Delivery implement](../templates/delivery-implement.md); consume current candidate_assessment and complete applicable solution/execution/context before plan_ready. Read current PRD and its necessary references too. |
| delivery_content_revision | Load each affected body's [PRD](../templates/delivery-prd.md), [design](../templates/delivery-design.md) or [implement](../templates/delivery-implement.md) template. Equivalent wording refreshes only affected gates; changed mechanism returns to candidate assessment before substantive solution writing. |
| delivery_approval_revision | Load the templates for actual revision_actions: [PRD](../templates/delivery-prd.md), [design](../templates/delivery-design.md), [implement](../templates/delivery-implement.md). Execution-only repair may return plan_ready; requirements/design repair returns to candidate assessment. |
| delivery_delivery_plan_revision | [Delivery implement](../templates/delivery-implement.md) for the same slice Policy; load [PRD](../templates/delivery-prd.md) and [design](../templates/delivery-design.md) when their actual context or delta changes. Preserve remaining responsibility and whole Completion conditions. |
| delivery_architecture_conflict_resolution | [Delivery design](../templates/delivery-design.md) and [Delivery implement](../templates/delivery-implement.md), plus [Delivery PRD](../templates/delivery-prd.md) when requirements are affected. Revise only after the applicable original dependency; a real scope choice returns Clarify. |

Read affected templates again on legitimate re-entry or recovery when their
current content is unavailable. For Delivery profiles, read the actual selected
planning_root, whole scope and prior results; do not overwrite historical plans.
The scope-only profile requires no Delivery. Draft gaps name the
missing content, original owner and dependent stop. Complete each body at its
own existing boundary, rather than demanding future stages early. The complete
detailed (`.trellis/guru-team/skills/packages/guru-author-task-plan/examples/planning-body/detailed/process.md`) and
brief (`.trellis/guru-team/skills/packages/guru-author-task-plan/examples/planning-body/brief/process.md`) examples teach this method;
they are not current requirements, actual user replies or behavioral test proof.

## Whole-Task requirements, without Task Planning

`task_scope_requirements` consumes original Clarify source_selection and
revision_refs with mode/task_ref. It writes only root `prd.md`: overall
requirements, acceptance responsibilities and concrete source locators. It
never writes root design, implement or context, does not require a Delivery,
and does not assess an implementation mechanism or approve/activate a plan.
Public accepted_scope remains the single acceptance relation; a PRD seed or
file presence cannot establish it.

Review requirement completeness and source commitments, qualify genuine scope
questions with the original requirements_scope_set owner, and return exactly:
`scope_requirements_ready` with task_ref/requirements_locator to the original
Clarify scope continuation; `clarify_scope` for a real unresolved scope choice;
or `blocked` for named missing authority. No candidate qualification cache,
Task Planning state, or second requirements writer is introduced. Clarify
freshly reviews this actual output and original source selection before its
public accept_scope operation. On output loss, rerun this read-only validation
against the current whole requirements; on source-selection loss, refresh
Clarify rather than reconstructing its judgment from the PRD.

## Eight Delivery profiles

Every profile carries the exact opaque upstream DeliveryKey and task_ref.
Resolve its public planning_root/current selection through the installed API;
read the Task's overall scope separately. All three documents and two JSONL
files belong to that Delivery. D2 never overwrites D1's plan. Delivered/stopped
or historical keys are read as facts, not accepted as current Author entries.
The current stage owner performs legal rework to planning before writing here.
When the official context resolver has no key, pass this profile's explicit
DeliveryKey to the original projection for current-generation/C4/public-record
validation; no session selection is required or written. With context, retain
official current-selection matching. Before any planning write or invoke,
the receiving Author executes its Skill's original-owner entry recovery for
missing binding/selection and rereads the same key, phase, scope and root.
Actual stale/conflicting/terminal/error conditions stop at their original
owners; they are never reclassified as missing facts or no-context mode.
The successful `delivery_initial_review` public invoke internally asks Creation
to validate and retire its matching pending operation before returning
`requirements_ready`. The caller consumes that stdout directly through the
original Architecture `candidate_assessment` consumer. It performs no separate
retirement call and does not import or read private ports or pending inputs.

| Profile | Actual producer and positive behavior |
| --- | --- |
| delivery_initial_review | Explicit Creation result plus original source_selection; converge slice requirements and actual candidate. |
| delivery_active_task_scope_change | Original Clarify published scope_ready plus selection/revision_refs and affected key; revise only affected slice requirements/candidate after root requirements publication. |
| delivery_content_revision | Actual content change_refs on this same Delivery; equivalent wording or execution-only edits without requirement/design/architecture semantic change return `plan_ready` (routed by `guru-task-plan-ready-router` using objective `final_plan` identity); any substantive requirement, design, mechanism, or architecture contribution change returns `requirements_ready`. |
| delivery_approval_revision | Actual Approval revision_actions, or Check planning_stale/reapprove_plan revision_actions for every current-scope planning repair, including retained current_scope decisions and same-owner recovered or corrected handoff; execution-plan-only fixes or equivalent wording without requirement/design/architecture semantic change return `plan_ready` (routed by `guru-task-plan-ready-router` using objective `final_plan` identity); requirements/design/mechanism/contribution fixes return `requirements_ready` to candidate assessment. |
| delivery_delivery_plan_revision | Publication delivery_policy_gap/revision_refs; revise the same key's actual slice policy (execution-only or semantically equivalent edits return `plan_ready` to `guru-task-plan-ready-router`; substantive design/architecture changes return `requirements_ready`). Completion next_independent_delivery goes to Creation first, then delivery_initial_review on its new UUID. |
| delivery_requirements_revision | Original Clarify source_selection/revision_refs; converge the current slice without a caller-preselected decision. |
| delivery_solution_planning | Actual current Architecture candidate_assessment; write design/implement/context using its thin assessment. |
| delivery_architecture_conflict_resolution | Actual Architecture purpose/conflict_refs; revise the mechanism, returning to fresh candidate assessment or Clarify for a real requirement choice. |

All profiles can return clarify_scope or blocked with their precise refs and
same key. Missing/stale producer output refreshes that original owner. Routine
technical re-entry or missing ephemeral output requires no planning consent.

## Requirements and candidate before substantive solution writing

For a newly created Task or a later Delivery, compare the current complete
source, accepted whole-Task requirements and actual slice with the investigation
already read. Reuse verified applicable facts and necessary whole-Task
definitions by reference; reread changed source sections, affected dependencies
and any complete content no longer available. Do not restart the same code
investigation or product interview merely because Task or Delivery identity was
created. Each profile still owns its current completeness and mechanism
judgment. Source/scope changes return to Clarify; stale or missing source
evidence returns to its original owner. The resulting requirements still enter Architecture `candidate_assessment`, and `plan_ready` enters `guru-task-plan-ready-router` before Approval (always running `final_plan` for initial planning or whenever `design.md`, applicable contribution, or matching `final_plan` output changed, and directly projecting an objectively unchanged matching `final_plan` output to `delivery_revision_reentry` on revision profiles).

Use `.trellis/spec/workflow/workflow-contract.md#interaction-budget` when
candidate/solution work exposes a choice. Reusing a completed interview does not
close a newly discovered requirement ambiguity. Research facts and viable options,
then return the actual unresolved requirement through the existing `clarify_scope`
route. Routine implementation remains this owner/Architecture's responsibility;
do not transfer coding decisions to the user or hide behavior/risk/cost choices
under a technical label. Carry the actual answer into the affected requirements,
solution and acceptance, refreshing only dependent judgments.

Converge PRD without lowering accepted scope to fit current Architecture.
Identify interfaces, mechanisms, ordering, compatibility and semantic owners.
Enforce `.trellis/spec/workflow/clean-design-and-anti-defensive-policy.md` when
forming candidates and solutions: keep single responsibility and clean
entry/domain/utility decoupling (separating business identity, persisted
literals, and display copy), derive the shortest direct feasible path to the
supported caller's promised result (Pure Read queries, batch I/O), and reject
in-round any unrequested feature switches/config gates, config key/value test
assertions, locks/leases/CAS/TOCTOU re-reads, custom idempotency/receipts,
non-accounting ledgers/internal business versions, token/call/rate/retry budgets,
multi-level fallbacks/speculative hooks, or non-security-framework custom
encryption, HMAC/JWT signing, `KeyRing` rotation, TTL, replay nonces, and
tamper-proof digest chains—admitting a listed mechanism only when explicitly
user-confirmed as the core business deliverable itself (never for generic
technical rationale), while preserving genuine auth, server-side
permission/ownership filtering, secret redaction, standard password hashing,
inherent protocol `timeout/cancel`, and existing bounded LLM API call retries.
For asynchronous choices, follow completion through
the usable result; an earlier acceptance response is not completion.
Read the standalone
[Adopted-mechanism review](../../guru-maintain-architecture-baseline/references/adopted-mechanism-review.md)
(installed at `.trellis/guru-team/skills/packages/guru-maintain-architecture-baseline/references/adopted-mechanism-review.md`)
when forming and comparing the candidate, including reuse without an original
implementation diff. New or strengthened protection consumes the original
Protection qualification with its proposer evidence burden. Necessary adaptation
of existing implementations and whole-Task responsibility follow the shared current-knowledge
contract; carry their actual scope and executable transition in the existing
design, Delivery Policy and Docs Plan. These references do not replace any
qualification or independent Architecture assessment below.
Apply Contract continuity through consumers in
`.trellis/spec/workflow/workflow-contract.md#candidate-applicability-and-coverage`
to the actual candidate and solution. Make the producer-to-consumer and reused
parameter prerequisites concrete in the existing design; read only the bounded
`.trellis/spec/workflow/quality-guidelines.md#test-and-validation-value` section
(stopping before `## Validation Scope Ownership`) for the planned test boundary,
fixtures and formal-path conditions. Carry remaining evidence and adoption
obligations in the existing Policy and Docs Plan; a successful producer or
public source change does not discharge them.

When findings share a mechanism, revisit the choice behind them before
patching individual symptoms. Trace the affected reads, writes, direct callers
and recovery paths together. Revise the candidate as a whole, removing work
needed only by a discarded choice while preserving every required outcome and
existing caller compatibility. Reuse applicable evidence and refresh the
affected judgments through the original revision profile. Do not start
implementation during Planning.

Form only the current call-local design_locator, or design_facts with source
constraint_refs when no substantive design exists. Facts describe mechanisms,
not PRD narrative, approval or acceptance claims. Do not persist a parallel
candidate/proposal/cache. Before loading a qualifier in full, read its short
[normal](../../guru-qualify-normal-scenario/references/applicability.md),
[solution](../../guru-qualify-solution-mechanism/references/applicability.md), and
[root](../../guru-qualify-root-cause/references/applicability.md) conditions.
Judge each independently for `author_candidate_set`: adopt a still-applicable
conclusion, or explicitly load and invoke the original stable Skill when its
conditions require a current invocation, using only its actual nonempty set.
An untriggered owner needs no full body, input or invented result; pure ordinary
features do not enter root merely to obtain not_incident_applicable. Root uses
this caller's current scenario/authority-placement judgments and actual
outcomes of upstream owners that triggered. Original non-passing exits and
unique consumers remain effective, and Author still reviews the whole candidate.
Only when constructing a required current `author_paths` / `author_identity`
input, load the shared
[file-set identity format and recipe](../../guru-qualify-normal-scenario/references/contract.md#file-set-identity).
The actual requirements_ready output reaches independent Architecture
candidate_assessment before the first substantive design/implement write.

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
Full describes the selected current coverage; it does not automatically assign
every future Task requirement to the current Delivery. Consume original
Clarify's [scope allocation judgment](../../guru-clarify-requirements/references/contract.md#delivery-scope-revision)
in the Delivery PRD and this unique Policy. When responsibility remains for a
successor, use the existing partial/staged semantics to state the actual slice,
remaining work and whole-Task Completion conditions. Changing the Policy label
alone does not change the implementation or acceptance boundary.
Apply the same [Delivery scope revision](../../guru-clarify-requirements/references/contract.md#delivery-scope-revision)
boundary for independent-delivery proposals on a `checking`, `blocked`, or
known-gap slice and for pre-existing gap disposition: do not silently expand an
independently verifiable change into repairing pre-existing gaps, and do not
allow deferral wording to pass a gap that genuinely blocks required acceptance
of the current slice. During same-slice scope rework, also review slice purity
against [Delivery Creation](../../guru-create-delivery/references/contract.md).
When mixed responsibilities require redefining scope, return to original Clarify
through the existing `clarify_scope` exit without adding a new profile, exit,
schema or ledger.
Publication and Completion inspect policy, never write it. Select one
Docs SSOT strategy (ssot_first, delta_first, bootstrap_or_repair_docs,
no_docs_update_needed) and name the original RDT writer/direct consumer.
Integrate and read back a delta through the original maintenance owner before TaskCommit. Preserve truthful causal and completion
semantics; package checks are not incident or remote-success proof.

For a real temporary limit, apply planning-body.md §4 in the existing Policy,
steps and Docs Plan. Name its object, reason, release condition, stage boundary
and successor owner. On a later Delivery, compare actual predecessor results
with that condition. Plan necessary current behavior, guidance and assertion
updates under their original owners; retain historical observations. Review
these responsibilities before plan_ready, without creating a restriction ledger
or treating a local limit as a freeze of the whole Task.

Select business context for the installed official `task.py add-context
<task_ref> <implement|check> <file> <reason> --delivery <actual UUID>`.
Official scripts execute, while Author judges context relevance. Context JSONL
entries must name actual file/reason; no brainstorm second writer or hook patch.
Include the shared body contract and the applicable current templates when
they are necessary implement/check inputs. Select their actual installed file
paths and reasons through the same official add-context entry; do not copy
their rules into an official agent, generator or hook. Necessary planning
references and their associated conditions must actually be read, not merely
listed in JSONL.
An existing empty official context JSONL is a valid empty selection, including
byte-preserving migration. Require both regular files, validate every actual
entry, and let Author judge sufficiency; do not add entries solely to pass a
nonempty-file check or force a migrated clean candidate to be recommitted.

## Gate, typed exits and recovery

Review the complete current profile: source disposition, requirements,
mechanism/Architecture dependency, policy/Docs plan, official context, scope and
validation boundary. Apply the existing selection contract in planning-body.md:
compare the live selected scope_ref anchors with the design's in-slice commitments
and implement's Delivery Policy. Preserve whole-source conditions and exceptions
as applicable compatibility boundaries; reading them does not select additional
requirements for this Delivery. Correct wider body promises to match the actual
selection; only a real scope change returns to the original scope owner.
Invoke scripts/invoke.sh with the exact input and current
call-local owner result. The validator checks identity/files/minimal handoff;
it does not write planning, decide routes, or replace Approval. No persistent
Author checkpoint or authorization record is created.

requirements_ready.key/candidate -> Architecture candidate_assessment -> this
same key's solution_planning; plan_ready.key -> `guru-task-plan-ready-router`
(Architecture `final_plan` -> Approval, or direct projection of an objectively
unchanged matching `final_plan` output to Approval `delivery_revision_reentry`
on revision profiles). Candidate assessment cannot substitute for final_plan.
clarify_scope -> original Clarify; blocked -> declared fail-closed stop.
scope_requirements_ready goes only to whole-scope Clarify, never Architecture.

No-PRD, PRD-only, seed, design-only, partial or stale documents are normal
states to read and converge; document count does not establish readiness.
Source/scope changes go through Clarify/root requirements before affected
Delivery writing. Mechanism changes refresh candidate assessment; equivalent
wording refreshes dependent gates only. Informational Related Work alone does
not replan. Approval does not write planning; Activation alone writes the public
Planning acceptance after current presentation/acceptance. Lost semantic
outputs fresh re-enter their producers; historical commits/PR/merge facts
remain facts. Byte-equivalent Plan2 path migration does not force a new commit.
Ordinary implementation repair/evidence completion stays with its existing
Phase 2/Completion owner unless actual planning authority changed.

## Fixed Delivery range

Select the development baseline, Delivery content range and PR target separately.
Author and the original implementation coordinator own range selection. Read
this section before constructing or refreshing an implementation Candidate.
Use the installed public entry; do not import Guru runtime modules or copy a
content-identity algorithm:

```bash
bash .trellis/guru-team/scripts/bash/construct-delivery-candidate.sh \
  --root . --task <actual-TaskRef> --delivery-key <actual-DeliveryKey-JSON> \
  --development-base <selected-B> --head <actual-HEAD> \
  --paths <owner-selected-content-paths...>
```

Replace every placeholder with the actual public identity or reviewed fact.
`--delivery-key` accepts inline JSON, a regular UTF-8 JSON file, or `-` for
stdin. `--paths` accepts one or more repository-relative file paths. Directories
are not expanded recursively; enumerate the individual files in a changed
directory. Include deleted file paths under the existing deletion contract;
the selected files need not all exist in the current worktree. Include
the actual dirty increment; the original constructor adds the complete B..HEAD
committed paths under its existing metadata exclusions. Do not select
Task/session/private-result files as content. `--head` must resolve to this
checkout's actual HEAD and is emitted as a complete commit OID.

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
base of one observed target commit. To use the latter input, replace
`--development-base` with `--observed-target <one-locally-available-OID>`;
the options are mutually exclusive. Both may be omitted when a same-Delivery
or prior-delivery base is already available. Missing/incomparable facts return
to this owner. No fetch, integration or state write occurs. Record B and its
source in the existing Delivery design. Planning H0 is an observation, not the
final implementation head. Do not repeat D1 in D2 or add a Task baseline field.

### Public implementation operations

The constructor's stdout is the existing complete Candidate object:
`{kind,content_ref,paths,head_ref,base_ref}`. Capture its original exit,
stdout and stderr before consuming it. A nonzero exit supplies no Candidate;
follow the reported field and original recovery owner. The output is a fact,
not a semantic gate or formal Skill exit. Keep it call-local, or use one
temporary regular UTF-8 JSON file until its direct consumer completes.

After original knowledge integration/readback and exact local TaskCommit,
the implementation owner checks the complete committed scope and genuine
engineering results, then assemble the existing public `begin_check` operation:

```json
{
  "api_version": "1.0",
  "operation": "begin_check",
  "key": {
    "task_id": "example-task",
    "lifecycle_generation": 0,
    "delivery_id": "bb8fed1b-a4a1-4c30-bcd6-e0b5f19e9829"
  },
  "owner_role": "implementation",
  "owner_id": "guru-delivery-implementation-projection",
  "expected_phase": "implementing",
  "candidate": {
    "kind": "git",
    "content_ref": "sha256:aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
    "paths": ["src/example.py"],
    "head_ref": "bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb",
    "base_ref": "cccccccccccccccccccccccccccccccccccccccc"
  }
}
```

This illustrative object shows the complete public shape; its identities and
content values are examples. Use the actual DeliveryKey, the implementation
owner from the current workflow's public runtime declaration, and the
constructor's unchanged Candidate object. Do not fill its digest or Git facts
by hand.
Run `python3 .trellis/scripts/delivery.py begin-check --task <TaskRef>
--input <operation.json>`. This command accepts complete inline JSON or a
regular UTF-8 JSON file; it does **not** accept `-` as stdin. Its operation
receipt is not semantic success. The independent merged Review owner judges
the fixed committed candidate and records the real check/full_review results.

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

## Content and semantic preservation

Before returning the current plan, compare it with complete applicable sources.
Preserve confirmed requirements and source meaning, complete conditions,
negation, exceptions and sequence. Select one actual implementation path with
Architecture; define objective conditions for deterministic gates and observable
acceptance. Keep external quotations, advice and historical facts in their actual
source role. These are Author's existing content responsibilities, assessed again
by original Architecture and Approval within their own scope. Do not create seven
boolean fields, vocabulary classifications or another gate.

For delivery_content_revision, first read current change_refs and all necessary
current planning context. Equivalent edits refresh only directly affected content
and judgments. Requirement, mechanism, Architecture or acceptance changes return
to the earliest affected original owner; preserve the Task/Delivery and valid
coverage. It is neither first activation nor an instruction to rerun every stage.
