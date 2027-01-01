# `guru-clarify-requirements` Contract

All GitHub reads and confirmed writes use the shared authenticated, repo-bound
`gh` adapter in `.trellis/spec/workflow/workflow-contract.md`; there is no App,
MCP, connector, or browser fallback.

## Reading map

Read each selected section in full before the action it governs. Add every
applicable row. Direct profiles use [their own methods](../SKILL.md#choose-the-invocation).

| When | Required sections |
| --- | --- |
| All three-step profiles | [Ownership](#ownership-and-modes), [executing owner](#current-executing-owner), [source roles](#intake-semantic-ownership-and-source-selection-250), [forward sequence](#forward-behavior). At step 5 always read [convergence](#questions-and-convergence) before judging clarity. |
| `standard_intake` or `reviewed_plan_intake` | [Public input](public-handoff.md#initial-issue-input) before reviewing the target |
| Initial target or disposition, including blocked decisions | [Target and duplicate facts](#target-disposition) |
| Proposal, authority action or answer | [Proposals](#scope-proposals) and [source actions](#source-actions-and-mutation-boundary) before proposing or writing |
| Either qualifier returns a choice | [Confirmation and context repair](#qualification-confirmation-context-811) before assembling input |
| Missing context, including the first standalone review | [Context return](public-handoff.md#missing-or-stale-context) within the selected profile |
| Every three-step call, including supplements | [Recorder, source selection and exits](#recorder-checker-and-exits), [authoring](#minimal-recorder-authoring), [handoff and recovery](#interface-110-public-handoff) before authoring the result |
| `issue_readiness_supplement` | Also read [the local method](issue-readiness-supplement.md). Its payload carriers replace initial duplicate and transition data. Keep the common reads and gate. |
| Pinned active 4.0 only | [Historical scope](#historical-active-task-scope-change--private-40--scope_ready-10) |
| Schema2 Task scope | [Scope revision](#delivery-scope-revision), [whole-scope publication](#whole-scope-writer-and-publication-migration-schema2) and [acceptance authoring](#scope-acceptance-authoring) |
| New read-only Issue requirements review | [Direct review](#direct-independent-issue-requirements-review) |
| Explicit Issue or draft wording review | [Bounded review](wording-review.md) |

## Ownership And Modes

The global workflow owns mandatory invocation and unique exit consumers. This
package declares `judgment_mode=semantic` and owns:

```text
forward_behavior -> ai_review_gate -> conditional_human_confirmation -> recorder_validator -> typed_exit
```

Workflow and standalone modes have identical freshness, current-evidence and
complete preset requirements. Standalone removes only global routing.
Load `trellis-brainstorm` as the questioning method. It remains discoverable
whether initially unselected, automatically selected or deliberately reused.
Constrain it to this stage, input, consumer and
question policy. It cannot start another interview, planning or mutation path,
bypass Guru gates or transfer Task creation, activation or completion duties.
Clarification needs and establishes no task personnel identity.

Apply [Qualification Applicability](../SKILL.md#qualification-applicability) before
a new scenario becomes a proposal, question, scope decision, Task update or draft.
Send normal only actual nonempty candidate refs and live locators. `classified`
returns here. A required replacement needs fresh qualification. Never escalate
a rejected candidate into dialogue or authority mutation.

## Qualification Confirmation Context (#811)

Read [the confirmation method](qualification-confirmation.md) in full for either confirmation profile.

## Current Executing Owner

The current executing AI is this Skill's semantic owner in both modes.
`owner_not_yet_executed` means continue here. It is not a typed exit.
No agent ID, subagent evidence, pre-existing owner result or corrective
prompt is required. Only the AI can author the semantic result and Gate.

Read all mapped sections, current authority and required upstream outputs.
Use [direct entry selection](../SKILL.md#choose-the-invocation) for direct calls.
Keep authoring and recorded results local to this call. Pass only actual public invoke stdout
through the declared thin projection and never read or reconstruct producer-private results.
Respect workspace, authority, freshness, prerequisite, choice and schema checks.
Complete your own review before authoring the result or invoking commands.
Never invent an answer to obtain clear. Use the declared blocker or re-entry route when a real gap remains.

## Intake semantic ownership and source selection (#250)

Clarify alone owns user intent, requirement authority, source classification,
Issue intent and real unresolved choices. Discovery supplies repository/history
evidence and coverage; Readiness retains its independent judgment.
Read Direct Source, explicitly selected comments and introduced requirements or
design sections fresh. Distinguish normative interfaces, mechanisms, order and
compatibility constraints from advisory candidates; the presence of a design
does not make its normative clauses optional. Clear technical sources need zero
questions. Answer repository-searchable questions from evidence first. Use the
Questions And Convergence method below to expose real choices and carry actual
answers. An actual partial answer stays unresolved.

`standard_intake` is the ordinary initial owner. `reviewed_plan_intake` requires
`source_locators` for the selected existing requirements/design; its name never
substitutes for fresh review. Both retain Discovery's checked duplicate snapshot.
`active_task_scope_change` preserves TaskId/generation and the interrupted
consumer; `standalone_review` preserves its declared `resume_target`.

See [MIGRATION-250.md](./MIGRATION-250.md) for the synchronized public API
replacement and current caller re-entry.

## Forward Behavior

On fresh Intake after Issue creation or a same-scope context return, read the
formal target identity, complete current authority and actual Discovery public
output first. Compare the new target/body and scope with the investigation
already available in this conversation. Reuse facts only where their sources
and conditions still apply; resolve evidence-answerable gaps from those facts
before asking another product question. Do not repeat an interview for an
already clear same-scope fact or rebuild Discovery's private result. This owner
still personally judges current intent, source roles, duplicate disposition
and scope, then produces its own result for Readiness or the original Author.
Changed or unavailable authority returns to the affected original context or
scope owner; an old-target pass cannot supply the current judgment.

For repository-answerable questions, duplicate evidence, and recalled
decisions, first read `.trellis/spec/workflow/semantic-retrieval.md`. The AI
constructs the minimal applicable concept family and assesses coverage inside
the existing clarification gate; the recorder and public outputs receive no
query transcript, keyword list, or search-process field. Negative conclusions
must meet the shared contract's multilingual, literal, and legacy-alias bar.

Execute in this order:

1. validate invocation, review target, current context and authority;
2. classify input into confirmed facts, repository-answerable questions,
   product-intent questions, scope-risk decisions and out-of-scope facts;
3. consume Discovery's checker-passed `duplicate_snapshot` on the current
   initial path and author one mutually exclusive
   target disposition, including a selected/rejected decision for every
   candidate;
4. inspect current Docs/code/tests/history/GitHub/Git evidence until every
   repository-answerable question is `answered` with checked evidence or
   `not_answerable` with checked evidence and a missing reason;
5. discover and present the unresolved choices using Questions And Convergence
   below and the shared Interaction Budget. Each recorded round addresses one
   `question_id`; independent lightweight questions may share one user-visible
   checklist, not one `atomic_group`. Use `atomic_group` only for an indivisible
   product choice and record why it cannot be split. A partial answer closes no
   question. Classify each answer as `load_bearing` or `non_load_bearing` and bind
   its authority actions;
6. propose exact scope decisions and source-of-truth actions;
7. execute the AI Review Gate;
8. when required, show the exact target, target disposition, payload, scope
   delta, affected contracts and executor action. Apply
   `.trellis/spec/workflow/workflow-contract.md#interaction-budget` to this
   preview. Obtain dedicated human confirmation unless an explicit first
   segment covers this converged sync.
9. after confirmation only, the AI may execute a GitHub write, reread live
   facts, and provide objective mutation evidence without serializing the
   authorization;
10. call recorder/checker and return one typed exit.

AI owns question selection, clarity, scope classification, action selection,
confirmation necessity, semantic pass/block and route intent. Scripts never
perform those judgments.

## Questions And Convergence

### Discover the actual choices

Apply `.trellis/spec/workflow/workflow-contract.md#interaction-budget` as the
single shared rule for requirement confirmation, lightweight recommendations,
material options and routine implementation autonomy. Loading brainstorm supplies
an exploration method, not a second owner or a conflicting per-message question
limit; this owner organizes the actual dialogue under the rules below.

Before declaring clarity, compare the requested outcome with the current behavior
and still-applicable decisions. Use concrete normal examples to distinguish two
plausible interpretations. Inspect affected entry points, existing consumers,
relevant historical defects and applicable recovery/compatibility boundaries when
they can change the answer. Retain only examples that resolve real ambiguity or
material risk; do not require an unrelated matrix or ask a quota of questions.
Identify what changes and what must remain unchanged. A missing screen state in a
design does not alone authorize removing its existing business behavior.

When the current request spans several stages of a normal operation, start
from the supported entry the caller actually uses. Trace the caller's starting
state, the events that move the operation forward and the actions available
at each stage. If work continues after a local confirmation, check what the
caller can do while it is pending, including another edit or invocation when
supported. Describe what the caller can observe on success, failure or
abandonment, including what is retained or available when they return, where
applicable. For a noninteractive operation, use its real caller and observable
result.

Use source commitments and checked entry and consumer facts to distinguish
existing behavior from requested behavior. Apply the existing qualification
rules before treating a newly observed scenario as a requirement or question.
If the facts still leave a real choice about caller behavior, resolve it through
this Clarify entry. Leave the mechanism for preserving an agreed outcome to
the technical owner.

Separate evidence-answerable facts, existing constraints/decisions, unresolved
requirement choices and routine implementation details. Verify what a backend or
platform actually does; the user chooses the product response, not the external
fact. When facts and intent are already clear, proceed without an interview.
Otherwise explain the example, why the choice matters and a researched
recommendation. Use a lightweight recommendation/checklist or material options as
defined by the shared rule. Ask the highest-value dependent or material question
first. Never implement a guessed requirement while waiting.

### Carry the answer, not the recommendation

A recommendation checklist is only a presentation. Give each independent item a
distinct `question_id`. One actual reply may answer several items; map its actual
content to each item's record without inventing additional user turns. A clear
acceptance of the fully displayed checklist can answer every listed item. A reply
about one item cannot accept the rest, and disagreement with a recommendation
must change the owning requirement/design and applicable acceptance criteria.
Preserve unresolved items and continue the next question without re-interviewing
already decided same-scope behavior. The examples in
decision exploration (`.trellis/guru-team/skills/packages/guru-clarify-requirements/examples/decision-exploration.md`) illustrate this method;
they are teaching scenarios, not current user answers or behavior evidence.

Record only clarification rounds and answers that actually occurred. Unknown,
unasked, or unanswered choices are not refused, deferred, or answered. In
particular, `answer_status=refused` requires an actual user refusal; absence of
a response is not that evidence. Never invent a question, reply, refusal, or
deferral to satisfy required schema fields, and never claim the user explicitly
declined a choice without that actual response.

When current authority contains an unresolved load-bearing conflict and no real
choice can be obtained, return the existing `blocked` exit with
`ai_review_gate.status=blocked`. Describe the conflicting requirements, missing
choice, and actual evidence in the Gate finding, summary, and result `reason`.
If no clarification round with an actual answer occurred, use
`clarification_rounds=[]`; do not synthesize a round to express the conflict.
Keep `open_questions` consistent with the recorded lifecycle (empty when there
are no recorded rounds), and do not treat that empty array as semantic clarity.
An asked but unanswered question can be described truthfully in the blocked
Gate without assigning it a fictional answer status. Preserve actual prior
rounds and partial answers when present; do not erase them to use the empty
shape. The existing blocker requires no new schema field or runtime judgment.

Every clarification round contains one `question_id` that must be opened in
that round or already belong to the current open set. The reducer enforces
`open_questions = opened - closed`, rejects close-before-open and
reopen-after-close, and does not allow an empty lifecycle to hide a partial
answer. `answer_status=partial` cannot close its own or another question. An
unanswered checklist item has no fabricated answer record: describe that gap in
the blocked Gate, as above. If a partial reply explicitly leaves an opened item
unresolved, retain its real partial record and the existing open set. Separate
question records may describe the same actual reply; unique `round_id` values
identify those records, not a claim that the user sent separate messages. An
unresolved load-bearing decision can produce `blocked`; a rejected/deferred
expansion that leaves current confirmed
scope complete is classified as related, followup, new task or out-of-scope and
does not block that current scope. During an active task, an expansion cannot
receive any of those five scope classifications until the AI has completed the
required dialogue decision.

`clear` is valid only when `open_questions=[]`, the AI Review Gate passed,
source/context authority is current, all proposals have final decisions, and
no successful GitHub mutation remains unrefreshed.

## Target Disposition

Every initial issue/draft review records exactly one disposition:

- `keep_current_open_issue`: retain the current open issue;
- `keep_current_draft`: retain the side-effect-free proposed draft;
- `retarget_existing_issue`: select one different open duplicate candidate;

The independent `standard_intake` and `reviewed_plan_intake` input schemas
replace the retired `initial_change_request` profile. Both require a checked
duplicate snapshot; reviewed-plan input additionally carries explicitly selected
source locators. The snapshot is accepted only when target locator, authority body digest,
query, checked time, candidates and aggregate digest match the current context
transition and the owner disposition. Policy staleness, authority mutation,
retarget or explicit refresh invalidates the projection and routes through the
existing context refresh owner; Clarification never reads Discovery private
state and never performs the normal initial search again.
- `reopen_closed_issue`: retain and reopen the closed source issue;
- `create_followup_draft`: retain the closed issue only as related/reference
  and produce a new side-effect-free issue draft;
- `block_target_complete`: record evidence that the target is complete and no
  independently deliverable gap remains.

Scope/product conflict and target disposition are independent judgments. A
conflict does not make a known issue identity or Discovery duplicate facts
unknown. When current target facts suffice, complete the target disposition
even with a blocked semantic Gate: for example, retain the known open issue
when the reviewed duplicate evidence supports it, while recording the unresolved
product choice as the blocker. This is a fresh AI judgment, not a default keep
decision or a default pass. Preserve the actual Discovery `duplicate_snapshot`,
including its candidate facts and opaque tokens.

`target_disposition=null` is not a blocked shortcut. `needs_context` or a
blocked incomplete target decision may carry no disposition only when the target
decision itself is genuinely missing and the selected invocation permits it.
In particular, initial `source_exit=context_ready` still requires a disposition
matching its snapshot, including on blocked; null does not satisfy that public
invocation. Do not drop the snapshot, change the source exit, or invent a target
decision to bypass the binding. Handle genuine missing target evidence through
the existing context/error route. Except for the non-mutating qualification
confirmation clear in [the confirmation method](qualification-confirmation.md), every progressing `clear`,
`refresh_context`, `retarget_context`, or `new_task` result requires one current
disposition. In particular, an issue comment/body edit or proposed-draft update
cannot use `target_disposition=null` while returning `refresh_context`.

Duplicate search is mandatory even when its candidate set is empty. Every
candidate binds live repo/number/state/URL/updated-at facts and one `selected`
or `rejected` AI decision. Non-empty candidate sets require exact human
confirmation for both a keep decision and a selected replacement, but the
result stores only the final disposition and objective candidate facts.

`retarget_existing_issue` owns one validated `select_existing_issue` action
and returns `retarget_context`. Its unique
consumer is `guru-sync-base`; the complete sync, context discovery,
clarification and change-request review chain reruns for the selected
issue. No target-specific evidence from the old target transfers.

`reopen_closed_issue` owns one completed `reopen_issue` GitHub
mutation and returns `refresh_context`. `create_followup_draft` owns a
`new_issue_draft`, returns `new_task`, and cannot place the original closed
issue in the future task's close set. `block_target_complete` requires a
blocked AI gate and returns `blocked`. Closed issues cannot reach `clear`.

## Scope Proposals

Every proposal binds exact scenario, trigger evidence, proposed contracts,
cost, alternatives, omission consequence, origin status, decision and one
derived digest used only by recorder/checker to validate those current bytes.
The digest is neither workflow authority nor authorization evidence.
`unconfirmed_expansion + accepted_current` requires one dedicated dialogue-local
choice before the decision is finalized. That choice is not copied into the
result or decision trail.

When `optional_mechanism_origin=true`, decision cannot be `accepted_current`.
Remove or replace that mechanism; if independent product value remains, form a
new proposal and decide it separately. Unrequested threat, attack, TOCTOU,
race, fault-injection or cross-OS hardening follows this same rule.

## Source Actions And Mutation Boundary

For review-comment publication/update, first read the single
[review comment rule](issue-review-comment.md). Apply it within the original
exact action scope. A pure read-only request performs no GitHub mutation.


For Issue/draft writing, revision, and requirements review, actually read
[the shared Issue content specification](issue-content.md) and the installed
writing specification before the applicable work. That body owns necessity,
responsibility-boundary selection, result/evidence separation, minimal acceptance
before creation, and complete review before each body writeback. Apply those
methods and their shared validation reference within this owner's writing and
requirements review responsibility, including later rounds and resumed sessions. This contract
retains source actions and their execution order.
When the user requests creation or improvement, organize necessary confirmed
content into the final body under that specification. Ordinary discussion may
still use comments; a comment alone does not complete requested body editing.
Review-only requests do not acquire mutation authority. Apply the shared
complete-body and local-revision rules within this owner's existing gate.

Historical 3.0 actions are exactly `none`, `issue_comment`, `issue_body_edit`,
`proposed_draft_update`, `new_issue_draft`, `select_existing_issue`,
`reopen_issue`, and `active_task_scope_update`. There is no mutation executor
in this package. Current active 4.0 excludes active_task_scope_update;
its independent scope_ready boundary is defined below.

For `issue_comment` or `issue_body_edit`, the AI must reread the live preimage,
match repo/issue/action/payload facts and confirm the exact preview under
`.trellis/spec/workflow/workflow-contract.md#interaction-budget`. Execute the
shared repo-bound `gh` action, reread live facts, then pass only normalized
mutation facts to recorder/checker. Success returns `refresh_context`, never
`clear`, in the private result. For the public exit follow the selected profile,
including the [local supplement](issue-readiness-supplement.md).
Checker requires exact equality among the
action payload body, canonical payload digest, mutation result
content digest, and reread live body/comment bytes. `new_issue_draft` performs no issue creation
and returns `new_task`; #112 owns the complete intake mutation route.

Every clarification round carries an AI-authored `authority_impact` and
`authority_action_ids`. `load_bearing` covers any answer that changes problem,
scope, acceptance, non-goals, issue disposition, risk/test boundary, or another
contract future implementation must consume. For an issue target it requires
a completed `issue_comment` or `issue_body_edit`, followed by live reread and
`refresh_context`; for a draft target it requires a validated
`proposed_draft_update` bound to current draft bytes. `none + clear` is invalid
for a load-bearing round. `non_load_bearing` does not require or permit an
authority action merely to satisfy the contract.

## Historical Active-Task Scope Change — private 4.0 / scope_ready 1.0

Current schema2 installations use the Delivery/whole-scope profiles below and do
not invoke legacy `active_task_scope_change`; see
[historical-migrations.md](historical-migrations.md) for full `MIGRATION-250` /
`MIGRATION-811` / `private 4.0 / scope_ready 1.0` history. In pinned-old active
4.0 validation fixtures (`requirements-clarification-active-task-4.0.schema.json`),
private results retain the compact owner-result `decision_trail` (final
decisions plus remote authority locator and content checksum, with no
authorization), terminal decisions include `mechanism_removed` and
`mechanism_replaced`, GitHub mutations reread authority kind/URL/content and
update time directly before `refresh_context`, and missing context uses
`needs_context` with the original caller-aware Discovery return. Historical
results never convert into a current pass.

## Recorder, Checker, And Exits

Recorder derives proposal/action/payload/content/result SHA-256 values from the
AI-reviewed payload and emits canonical result bytes. Checker recomputes
them and validates supplied schema and content bindings. The AI owns live
GitHub/context reads; public invoke validates the current active task identity. Both are deterministic,
perform no GitHub write, and cannot synthesize a semantic pass.

- `scope_ready` -> `guru-requirements-clear-router` under the
  [current scope contract](scope-continuation.md#delivery-scope-revision);
- `clear` -> workflow target `guru-requirements-clear-router`;
- `needs_context` -> Skill `guru-discover-change-context`;
- `refresh_context` -> Skill `guru-sync-base`;
- `retarget_context` -> Skill `guru-sync-base` and complete initial-intake rerun;
- `new_task` -> workflow target `guru-full-task-intake-chain` (staged #112);
- `blocked` -> stop `requirements-clarification-blocked`.

`blocked` if and only if `ai_review_gate.status=blocked`. Unknown, multiple or
unmapped exits fail closed. Pre-task/standalone results remain stdout-only and
never write a repo cache, workspace journal or fixed handoff. The package
requires the complete current Guru Team preset and is not self-contained or
portable.

The AI authors `source_selection` in the selected 3.0/active 4.0 owner result. Each selected
entry is only `locator`, `section`, and `authority_kind` (`requirement`,
`design_constraint`, or `advisory`). The selection itself carries the
irreducible choice of which comment/section and its authority role. Empty is
legal when there is no introduced source. No full text, final design disposition,
history, source matrix or authorization belongs here. `clear` or `scope_ready` hands it to the
clear router; the transition relays it through current Readiness to
current Planning. Planning rereads sources and owns final retain/change/reject
only in `design.md`. A lost selection re-enters this owner instead of guessing
from task metadata or introducing a persistent cache.

### Minimal Recorder Authoring

Read [recorder inputs and commands](recorder-authoring.md) in full before authoring the private result.

## Interface 1.10 Public Handoff

Read [the public handoff](public-handoff.md#interface-110-public-handoff)
and [result and recovery](public-handoff.md#public-result-and-failure-recovery).
For the initial Issue input and missing context use the [reading map](#reading-map).

## Delivery scope revision

Use [scope judgment and allocation](scope-continuation.md#delivery-scope-revision).

## Whole-scope writer and publication migration (schema2)

Use [the Author and Clarify sequence](scope-continuation.md#whole-scope-writer-and-publication-migration-schema2).

### Scope Acceptance Authoring

Use [the direct scope invocation](scope-continuation.md#scope-acceptance-authoring).

## Direct independent Issue requirements review

Use `standalone_issue_requirements` for a new independent read-only request
about an existing Issue. The [direct review method](standalone-issue-review.md)
owns live reading, bounded supplementation and re-review reuse. Apply the
[Issue content specification](issue-content.md) to goals, boundaries, supported
scenarios, source roles, conditions and observable acceptance. Where linked
sources establish accepted design, verify the exact affected commitments. Report
what can be concluded, any finding and any missing evidence. Return
`issue_reviewed` once the review itself is complete. Use the original
`standalone_review` path for calls already in that profile and for the existing
authorized comment workflow.
