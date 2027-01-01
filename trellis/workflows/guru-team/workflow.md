# Guru Team Development Workflow
---

## Installation boundary

Use a complete matching marketplace workflow, managed references, packages and
runtime. Source edits do not update an existing installation. Its original
matching provider remains in charge until the original tools/upgrade owner
applies the complete update and verifies it. Missing assets or projections
stop before the dependent operation; do not mix providers or patch upstream.

## Global Workflow Contract

Read `.trellis/spec/workflow/workflow-contract.md#interaction-budget` for the
shared interaction contract before confirmation, choice or clarification.
Step-local Skills retain their action plans and confirmation boundaries.

This marketplace workflow is the global Guru Team route. It owns only:

- tool-free initial request classification;
- global owner order and public Task/Delivery routing;
- one mandatory invocation marker for each active stable Guru Skill id;
- every external typed exit, its one declared consumer, and every workflow or
  stop target;
- workspace and task boundary selection, plus Delivery activation;
- Docs SSOT and post-Completion external-work-item Closure integration points;
- human-readable artifact presentation;
- user interaction, external side-effect boundaries, and the authenticated repo-bound `gh`-only GitHub I/O contract in `workflow-contract.md`.

The public graph authority is the active registry plus each package
interface.json. Producer outputs, consumer inputs, projections, and target-owned
authoring partitions come only from those interfaces. This workflow never
reconstructs a route from package implementation, runtime state, or package
artifacts.

The workflow marketplace installs only .trellis/workflow.md. The Guru Team
preset installs the compatible active packages and minimal shared kernel. Frontmatter
discovery is optional convenience; it never replaces a mandatory marker.

## Guru Team Gate

Explicit maintenance and by-name multi-Issue orchestration entries retain their
direct routes: an explicit tools-only request loads `guru-upgrade-tools` from
the complete matching reviewed source; a selected legacy conversion, archive
resume or historical-retention request loads `guru-maintain-legacy-task`; an
old-installation upgrade request loads `guru-upgrade-installation` (load their
exact entry contracts and `.trellis/guru-team/references/legacy.md` only for
that selected maintenance condition; ordinary Task readers remain current-only);
an explicit by-name DAG or ordered-sequence orchestration request loads
`guru-orchestrate-issue-dag` or `guru-orchestrate-issue-sequence`.

A user request to create/open/file a GitHub Issue must explicitly load
`guru-create-issue`, including equivalent Chinese intent such as “新建 issue”,
“创建 Issue”, “新增 Issue”, “建单”, and contextual “同意新建 issue”.
For title/body revisions, including “审核 #编号 并按审核建议直接修改 issue”,
load `guru-clarify-requirements`. Both Lane 4 routes require the selected
Skill and shared `issue-content.md` before drafting or running
`gh issue create` / `gh issue edit`. Never bypass the Skill.

For creation, `guru-create-issue` owns
its entry and creation behavior. For an Issue-only request, invoke that
owner before starting Intake. If the owner actually needs the full Intake
chain or the applicable active-scope route, follow that route and return to it. Do not
classify Issue creation as an independent manual Git/GitHub operation or
create it directly with a CLI/provider. Preserve the requested Issue-only
scope and existing Task/resource confirmation boundaries.

Treat “审核” / “审查” / “评审” / “复审” / “review” as review intent, then
select the owner from the actual object and purpose. A bare “审核一下” or
“review 一遍” inherits a clear object from the current conversation; if no
object is identifiable, clarify that object before invoking a review Skill.
Discussing a Skill or quoting its trigger phrases is not a request to review
an Issue or implementation.

Before read-only GitHub Issue review (including one or more #编号 or URL
references), load shared `issue-content.md` with the selected semantic owner:
“审核 Issue” / “审查 Issue” / “评审 Issue” / “review Issue” and Issue
requirements-completeness checks load
`guru-clarify-requirements:standalone_issue_requirements`. Explicit readiness
or independent-deliverability review loads
`guru-review-change-request:standalone_issue_readiness`. An explicit request to
publish or edit retains the applicable original source-action entry. Explicit
Issue/draft wording review loads
`guru-clarify-requirements:standalone_wording_review`; explicit Markdown wording review loads
`guru-review-change:explicit_files` with review_focus=wording_only. Each Skill owns its prerequisites and review
behavior. The independent Issue review starts at its selected owner. Start
context work only for the owner's actual evidence gap.
Review-only intent is distinct from a status lookup or a request to implement
or revise the Issue. It grants no mutation or Task/resource-creation authority;
keep existing profile consumers and side-effect boundaries.

Review of Issue content, requirements themselves, or an initiative/proposal
itself is outside `guru-review-change`, including when that object is a changed
Git file. Product and technical requirements documents use their applicable
specialists below; other requirements reviews retain their current source and
requirements owner. An initiative (“动议”, “initiative”, “proposal”) retains
the project's declared initiative or upstream-requirements review entry and
its actual prerequisites. Do not invent a Guru initiative profile or use
generic change review as a fallback for a missing applicable owner. Preserve
review-only scope; no review request alone authorizes change Intake or creation.

For “审核代码” / “代码审核” / “审查修改” / “评审当前分支” / “复审 PR” /
“review these changes” / “检查需求是否已实现”, first
determine whether the requested purpose is an independent read-only assessment
or a formal Guru stage result. Review keywords or an existing Task/Delivery
alone do not select formal execution. When the workflow invokes a formal stage
or the user requests its formal result, the committed-candidate complete review uses
`guru-review-branch` for both Check and Branch Review duties, and
whole-Task Completion uses `guru-review-task-completion`. Each owner retains
all declared prerequisites, complete scope and result consumers. Missing formal
preconditions remain with their original owner; do not manufacture them.
An explicit requirements, overview-design, detailed-design or test-plan
document review loads the applicable existing specialist under
`.trellis/spec/workflow/quality-guidelines.md#specialist-review-standards`.
That shared section also governs specialist evidence used by formal owners.
An implementation review may use an Issue, requirement or initiative as source
authority. That reference does not turn it into a review of the source itself.
“审核需求是否完整” reviews the requirement; “审核需求是否已被代码和测试实现”
reviews implementation coverage. Classify by that purpose, not one keyword.

For independent read-only review, explicitly load and invoke
`guru-review-change` in standalone mode, whether or not a Task/Delivery exists.
That Skill owns target and scope resolution, the complete review method,
specialist consumption, semantic judgment, current-content validation and the
user report. A request to inspect selected functions/files without advancing
the workflow enters that owner, not formal Check or Branch Review.
Its `reviewed` and `blocked` exits terminate at their declared user-response
consumers; neither enters a business lifecycle stage. Missing that mandatory
Skill stops this entry instead of leaving the workflow to perform the review.
By contrast, a whole-repository thematic read-only scan or exploratory audit
(not scoped to a diff, PR, branch, explicit review file set, or requirement
implementation review) belongs to Lane 1 (Exploration, research, diagnosis, and
general inquiry), not `guru-review-change`.

Explicit independent external operations and non-code ops (cloud infrastructure
such as AWS, K8s/containers/images, database or remote-config ops, local
tooling, and independent Git/GitHub operations) use
[Independent External Operations And Non-Code Ops](#independent-external-operations-and-non-code-ops)
(with independent Git/GitHub operations retaining
[Manual Git/GitHub Operations](#manual-gitgithub-operations)), not task-mode
selection or an inferred lifecycle continuation.

Classify all remaining no-Task initial requests before repository or network
semantic reads into five mutually exclusive top-level lanes (these lanes
supersede any generic `<task-status>` prompt to ask about creating a Trellis
task for non-change requests):

1. **Lane 1 — Exploration, research, diagnosis, and general inquiry (read-only)**:
   incident troubleshooting and root-cause investigation (fulfilling
   `guru-qualify-root-cause`'s direct investigation entry), whole-repository
   thematic read-only scans/audits, technical feasibility and option/architecture
   trade-off comparisons, answering "why did this happen / how should we fix it /
   what are the options / should we do this", and simple factual or
   non-engineering conversation. Execute directly in read-only mode (dispatching
   read-only subagents when helpful) without invoking `guru-select-workflow-mode`,
   `guru-sync-base`, `guru-discover-change-context`, or
   `guru-clarify-requirements`, without creating a GitHub Issue or Trellis task,
   and without asking whether one should be created. Unrelated dirty working
   trees or non-change branches do not block Lane 1. Zero repository file writes
   and zero external write side effects are permitted.
2. **Lane 2 — Independent read-only review**:
   code/PR/branch/uncommitted/explicit-file/implementation-coverage review
   (`guru-review-change`), Issue requirements or wording review
   (`guru-clarify-requirements:standalone_*`), Issue readiness review
   (`guru-review-change-request:standalone_issue_readiness`), and explicit
   document specialist reviews. Load the applicable Issue Skill and shared
   `issue-content.md` before Issue review. Follow the object/purpose distinctions above,
   preserving exact review-only scope without entering change Intake or
   manufacturing Task/Delivery identity; formal stage requests retain their
   original prerequisites. Whole-repository thematic scans remain in Lane 1.
3. **Lane 3 — Independent external operations and non-code ops**:
   operations not aimed at modifying tracked repository files — cloud
   infrastructure (e.g., AWS), K8s/containers/images, database or remote-config
   ops, local tooling, and independent Git/GitHub operations. Route directly to
   [Independent External Operations And Non-Code Ops](#independent-external-operations-and-non-code-ops)
   (and [Manual Git/GitHub Operations](#manual-gitgithub-operations) for
   independent Git/GitHub operations), without invoking
   `guru-select-workflow-mode`.
4. **Lane 4 — Issue creation and revision**:
   Before drafting or running `gh issue create` / `gh issue edit`, load
   `guru-create-issue` for creation or `guru-clarify-requirements` for title/body
   revisions (including direct review-and-edit), plus shared `issue-content.md`.
   If either is missing, stop. Never bypass the Skill.
   Issue-only creation invokes `guru-create-issue` (`issue_creation_direct`)
   directly and ends at `created` after Issue and review comment readback. If
   local investigation cannot bound coverage for an Issue-only creation request,
   `guru-create-issue` escalates directly to the existing full investigation
   chain (`guru-sync-base -> guru-discover-change-context ->
   guru-clarify-requirements -> proposed_draft Readiness -> guru-create-issue`)
   without invoking `guru-select-workflow-mode`. For create-and-start, after
   `guru-create-issue:created` and review comment readback, continue directly
   through `created`'s declared consumer (`guru-sync-base ->
   guru-issue-intake-base-router ->
   guru-review-change-request:existing_issue_intake`) without re-entering
   `guru-select-workflow-mode`. Existing Issue title/body revisions retain their
   `guru-clarify-requirements` revision contract. Never route Issue creation or
   revision through `guru-select-workflow-mode` -> `standard_intake`.
5. **Lane 5 — Repository change delivery**:
   requests committed to modifying tracked repository files (code, config, docs,
   or tests) or starting formal delivery planning for a decided change or Issue
   (including committed delivery planning where file writes or resource creation
   are deferred). This is the **only** initial no-Task lane that invokes
   `guru-select-workflow-mode` — for a fresh repository-change request with no
   active Task and no still-current mode selection — after active-Task,
   incomplete-closeout, and Reactivate checks; active-task change intent enters
   its existing phase/scope-change owner. Already-emitted typed exits always
   continue directly to their sole declared consumer rather than re-entering
   Gate classification: `guru-create-issue:created` continues to
   `guru-sync-base -> guru-issue-intake-base-router ->
   guru-review-change-request:existing_issue_intake`,
   `guru-execute-task-free-change:reselect_mode` (automatic task-free scope/risk
   expansion) re-enters `guru-select-workflow-mode`, and
   `guru-execute-task-free-change:explicit_choice_required` stays in
   `guru-execute-task-free-change` interaction re-entry. Respect deferred writes
   and resource creation throughout the selected route.

**Exploration-to-delivery transition and anti-jump-the-gun rule**:
- Questions still resolving "why / current state / options / how to fix /
  whether to change" stay in Lane 1.
- After Lane 1 presents options or a recommendation, if the user replies with
  only a brief directional preference (such as "方案 A" or "按这个思路") without
  specifying a delivery vehicle, do **not** automatically launch
  `standard_intake` (`Sync -> Discovery -> Clarify`); ask one concise sentence
  to confirm the landing action (create an Issue / bounded `task-free` edit /
  formal `standard_intake` Task / external ops / keep conclusions only).
- Once the user explicitly commits to editing tracked repository files or
  launching formal delivery planning (even with deferred file writes), enter
  Lane 5 immediately; never use Lane 1 to write repository files or bypass
  formal planning, worktree, or review gates.

Lane 5 routing and mode-selection summary:
- `standard_intake` enters guru-sync-base and the existing mapped graph, while
  `task_free` invokes `guru-execute-task-free-change`;
- new Task intake enters whole-scope Author only through guru-create-task:created;
  existing active Tasks use the bound Task/Delivery continuation and actual owner.
  a created Issue continues from `guru-create-issue:created` directly to
  `guru-sync-base -> guru-issue-intake-base-router ->
  guru-review-change-request:existing_issue_intake` when the user also requests
  work (without re-entering `guru-select-workflow-mode`);
- `guru-select-workflow-mode` owns the semantic choice for two declared entries:
  (1) fresh initial Lane 5 repository-change requests that have no active Task
  and no still-current mode selection, and (2)
  `guru-execute-task-free-change:reselect_mode` as its sole declared consumer
  when automatic task-free execution discovers expanded scope or risk.
  Already-emitted typed exits always continue directly to their sole declared
  consumer (`guru-create-issue:created` -> `guru-sync-base`,
  `guru-execute-task-free-change:reselect_mode` -> `guru-select-workflow-mode`,
  `guru-execute-task-free-change:explicit_choice_required` ->
  `guru-execute-task-free-change`). The shortest explicit
  request is `这次走 task-free` and routes directly. Without explicit intent,
  high-confidence bounded, reversible, low-risk work routes automatically to
  task-free; evidence that is probably suitable but insufficient opens one
  concise mode question; clearly complex or high-risk work routes automatically
  to standard Intake. Issue presence, file count, path, or keywords never decide
  the mode by themselves. Needing isolated execution never alone selects
  standard Intake; the execution owner acquires a suitable linked non-base
  location before candidate writes under its own operation boundary.

Missing packages or markers, duplicate markers, unknown or multiple exits,
unmapped exits, consumer mismatch, target-kind mismatch, dangling targets, or
invalid interface projections stop fail closed.

## Current-step routing

<!-- guru-routing-reference: {"path":"references/routing.md"} -->

This workflow owns the complete routing reference. Use the repository-relative
locator for the selected layout: `trellis/workflows/guru-team/references/routing.md`
for source, or `.trellis/guru-team/references/routing.md` for installed. These
locators are relative to the repository root, not the workflow file.
After one original typed exit, use the existing matching
`discover-skill-contract` command with `--skill <producer> --exit <exit>`.
Its projection locates that exit's unique consumer, input/projection contract
and entry/preconditions. Explicitly load and invoke the original Skill or
execute the original workflow target; the query is not a semantic judgment.

Normal startup does not read the complete reference. Query errors for unknown,
multiple, unmapped or mismatched facts stop. Correct an ordinary input mistake
and retry; missing/mixed installation assets return to the original tools owner;
a graph/Interface mismatch returns to its original Markdown/package owner.
No fallback, cache, new workflow or stored query result establishes a route.

## Mandatory cross-phase calls

Read the current stage entry and the original owner's applicability conditions.
The complete Architecture stage calls and qualification profile bindings are
owned in the selected layout's routing reference: repository-relative
`trellis/workflows/guru-team/references/routing.md#mandatory-architecture-stage-routing`
for source, or `.trellis/guru-team/references/routing.md#mandatory-architecture-stage-routing`
for installed. Load only the stage/profile needed for this invocation. Every applicable
mandatory call remains explicit and uses its original stable Skill id.

#### 0.0 Base synchronization

Invoke guru-sync-base and consume only its declared exit.

### Intake profile and method routing

For normal prompts, start/continue, resumed and compressed conversations,
load this current workflow and the exact current phase owner. Upstream
`trellis-brainstorm` is a discoverable method; if automatically selected or
reused, current pre-task intent belongs to Guru Clarify and bound Phase 1
writing belongs to Guru Author. Loading it during planning loads this workflow
and invokes Author; do not repeat completed Clarify interviews, ask routine
planning consent, reset task identity or let the method write business docs. Invoke
`guru-clarify-requirements` with `standard_intake` for ordinary initial Intake
or `reviewed_plan_intake` for explicitly selected existing requirements/design.
Initial fresh Lane 5 requests selecting these full Intake profiles first
complete the mandatory selector → Sync → Discovery graph and use actual
`context_ready` as Clarify entry (an Issue-only creation request escalated from
`guru-create-issue` because local coverage cannot be bounded enters Sync →
Discovery → Clarify directly without invoking `guru-select-workflow-mode`);
loading a method alone
does not permit a product question before that entry. Deferred writes or
resource creation remain deferred throughout the graph.
Its declared profiles and context loop are package-owned; method loading does not
create another Intake/Planning route. No-change active resume remains with its
current phase rather than restarting Intake.

Discovery `context_ready` dynamically projects `handoff_profile` into Clarify's
current profile input. Clarify `needs_context` enters Discovery `context_request`;
the actual return preserves the original profile/target/continuation and
required task or standalone identity. Every return freshly rebuilds input.
Both qualification confirmation profiles use this same original context
producer. Their actual authority-mutation refresh passes through original
Sync read and returns to Discovery with the same confirmation identity.
Only formal Clarify clear resumes the original caller; its stage duties remain.
Unknown profiles or mismatched consumers fail closed.

The clear router hands source_selection to current Readiness and task
intake. `guru-task-created` resolves live identity and then current Planning
consumes the adjacent selection, rereads Direct Source and introduced sections,
writes authority locators in prd.md, and records final design dispositions only
in design.md. Loss of selection re-enters original Clarify/context; the current unique Author is the mandatory consumer. Delivery-locator adaptation
remains subject to the matching installation boundary above.

Initial read-only Intake invokes `guru-sync-base` with `operation=read` and
adopts its explicit/config-selected fixed Git source. Both `baseline_ready` and
`synced` enter the thin `guru-issue-intake-base-router`: existing Issues invoke
original Readiness first; drafts/discussion/standalone and original confirmation
returns retain their applicable Discovery input. Use `operation=sync` only when
the actual operation is branch refresh/synchronization; it retains its original
clean/ff/identity conditions. A draft review does not require commit/push or
moving another checkout. Formal Task, committed Branch Review, and publication
keep their original operation-specific eligibility. The Sync and Discovery
Skills own profile details; launchers do not infer intent.

#### 0.1 Change-context discovery

Invoke guru-discover-change-context and consume only its declared exit.

#### 0.2 Requirements clarification

Invoke guru-clarify-requirements and consume only its declared exit.

#### 0.4 Change-request review

Invoke guru-review-change-request and consume only its declared exit.

#### 0.5 Issue and task creation

An Issue-only request enters `guru-create-issue` directly. Consume
`direct_review_refresh` through its original-owner return. `created` ends an
Issue-only request after Issue and review comment readback.

Formal start-work Intake begins with actual Sync -> `guru-issue-intake-base-router`.
For an existing Issue, explicitly invoke `guru-review-change-request` using
existing_issue_intake. Consume ready, supplement_context, supplement_requirements,
full_intake_required, refresh_issue_baseline or blocked only
through the declared unique consumers in the routing reference.

Each supplementary exit explicitly invokes its original Discovery/Clarify
Skill with issue_readiness_supplement. Each actual supplemented result returns
only to Readiness issue_review_return. Clarify facts return through original
Discovery context_request to that same Clarify; Clarify completes only the requested requirements or wording_only gap and returns to the same Readiness. The Readiness owner decides the earliest
remaining dependency after every return. Necessary full Intake retains actual
Sync -> Discovery -> Clarify -> current_issue Readiness.

For committed full-Intake draft authoring or a creation request escalated from
`guru-create-issue` whose unbounded coverage requires full Intake, use Sync ->
Discovery -> Clarify directly without invoking `guru-select-workflow-mode` for
Lane 4 creation escalation (ordinary exploration, diagnosis, and technical
option comparison remain in Gate Lane 1). Full-Intake draft-only work ends at
the requested draft. Full Intake for creation continues through proposed_draft
Readiness -> original Create Issue. A create-and-start request continues from
`guru-create-issue:created` (using the formal Issue and actual live comment)
directly at Sync -> `guru-issue-intake-base-router` -> existing-Issue Readiness,
without re-entering `guru-select-workflow-mode`.
The legal standalone_request/no_issue full chain still enters original Create Task.

Only original `guru-create-task:created` establishes the Task. It retains scope,
identity, checkout, branch/acquisition and real side-effect checks. Current scope
acceptance and `guru-create-delivery:created` establish the first Delivery before
its Planning. A Scope Change Gate uses original Clarify and its mapped router.


## Phase Index

Before required long-body reads, read only
`.trellis/spec/workflow/companion-scripts.md#reading-required-contracts-in-full`.
Reuse that section when its complete current text is already available; do not
first read the entire companion-scripts file.

Before substantive engineering output (engineering explanations,
requirements/design/test docs, code comments or change explanations, review
reports, Issues, PRs, task artifacts, or technical proposals), read
`.trellis/spec/workflow/clear-technical-writing.md` in full on first entry.
Purely transactional short Q&A, simple factual lookups, and general
non-engineering short replies are exempt from this first-turn read. Reuse the
complete current text already available in this same session across turns and
same-session Skill switches (the same reuse boundary applies to
`review-sufficiency.md` under its own contract). This applies to qualifying
no-Task, formal Task, task-free, independent external/Git/GitHub, standalone
Skill, resumed and compacted sessions. Until loading succeeds for qualifying
output, use only short progress messages or concrete missing-dependency
diagnostics. State the current action or missing item; make no unverified
claim. If reading fails, pause affected substantive engineering output. When available, read it and
resume the original request without an additional approval. The writing owner
self-checks output; review owners apply the same standard only within their
existing review scope.

For child dispatch, provide that installed path and include it in the selected
Delivery's implementation/check context manifests. A child must not assume
inherited context. It may consume complete, untruncated native injection;
otherwise it reads the full file itself before substantive engineering output. On resume
or context loss, read it again if its complete current text is unavailable.

Use `.trellis/spec/workflow/companion-scripts.md#reading-required-contracts-in-full`
for required long-form reads. Complete any truncated reads before the dependent
owner judgment.

```text
Phase 0: Intake  -> base sync, context, clarification, review, Issue or task creation
Phase 1: Plan    -> Author requirements, candidate Architecture, Author solution, final Architecture, Approval, presentation, Delivery activation
Phase 2: Execute -> implementation, engineering self-check and original-owner precommit knowledge integration
Phase 3: Finish  -> docs reconciliation, commit, full-diff review, Delivery cycles, Completion, Closure, Finish, Cleanup
```

| State / availability | Route |
| --- | --- |
| No current Task | Use the Guru Team Gate five-lane routing for initial no-Task requests (superseding any generic `<task-status>` prompt to ask about creating a Trellis task): proceed directly without `guru-select-workflow-mode` for Lane 1 (exploration/research/diagnosis/whole-repo scan/Q&A), Lane 2 (standalone review), Lane 3 (independent external ops & non-code ops / manual Git/GitHub), and Lane 4 (Issue creation/revision, including direct `created -> Sync -> existing_issue_intake` and unbounded creation escalation); invoke `guru-select-workflow-mode` for fresh initial Lane 5 (committed repository change delivery with no active Task and no still-current mode selection) before clarifying requirements, planning, or editing files. Lane 2: before read-only Issue review (#编号 or URL), load `guru-clarify-requirements` (explicit readiness: `guru-review-change-request`) and shared `issue-content.md`. Lane 4: for creation (建单) load `guru-create-issue`, for title/body edits including direct review-and-edit load `guru-clarify-requirements`. Never draft or run `gh issue create` / `gh issue edit` before loading the corresponding Skill and shared `issue-content.md`. Already-emitted typed exits always continue directly to their sole declared consumer (e.g., `guru-create-issue:created` -> `guru-sync-base`, `guru-execute-task-free-change:reselect_mode` -> `guru-select-workflow-mode`, `guru-execute-task-free-change:explicit_choice_required` -> `guru-execute-task-free-change`). |
| Existing Task to resume or incomplete closeout | Use the sole continuation. |
| current Delivery | Load the sole continuation, resolve public key/phase and applicable evidence. |
| Task without current Delivery | Scope/first-next slice/Completion/closeout by current authority; no automatic creation. |
| invalid identity/API/owner | Fail closed at the original owner. |

After an original typed exit, query the matching provider's
`discover-skill-contract --skill <producer> --exit <exit>` and explicitly load
its unique consumer. The complete graph/router/stop reference is not normal
startup input. Global stage order, original semantic gates and original
side-effect boundaries remain mandatory; current phase does not prove pass.

[workflow-state:no_task]
Load the Guru Team Gate in `.trellis/workflow.md` (its five-lane routing supersedes any generic `<task-status>` prompt to ask about creating a Trellis task).
Proceed directly without `guru-select-workflow-mode` for Lane 1 (exploration, research, diagnosis, whole-repo read-only scans, and general Q&A), Lane 2 (independent read-only review), Lane 3 (independent external operations and non-code ops, including Manual Git/GitHub Operations), and Lane 4 (Issue creation/revision).
Lane 2: before read-only Issue review (#编号 or URL), load `guru-clarify-requirements` (explicit readiness: `guru-review-change-request`) and shared `issue-content.md`. Lane 4: for creation (建单) load `guru-create-issue`, for title/body edits including direct review-and-edit load `guru-clarify-requirements`. Never draft or run `gh issue create` / `gh issue edit` before loading the corresponding Skill and shared `issue-content.md`.
Invoke `guru-select-workflow-mode` for fresh initial Lane 5 (committed repository change delivery with no active Task and no still-current mode selection, including committed planning with deferred writes) before clarifying requirements, planning, or editing files; route already-emitted typed exits directly to their sole declared consumer (`guru-create-issue:created` -> `guru-sync-base`, `guru-execute-task-free-change:reselect_mode` -> `guru-select-workflow-mode`, `guru-execute-task-free-change:explicit_choice_required` -> `guru-execute-task-free-change`); never auto-launch `standard_intake` on a brief directional reply after exploration without confirming the landing action.
Use the sole continuation to resume an existing Task or recover incomplete closeout. Reuse a still-current task-free selection when resuming work in the same scope. No current Task is not task-creation consent.
[/workflow-state:no_task]


[workflow-state:no_current_delivery]
Reuse valid continuation context in this session while Task, Delivery, and phase remain unchanged.
Load the sole continuation on first entry, state change, or context loss; resolve the exact public Task/Delivery and original owner.
Phase or artifact presence is not a semantic pass.
[/workflow-state:no_current_delivery]

[workflow-state:task_error]
Load the sole continuation to diagnose the current Task error with its original owner; reuse verified diagnostic facts in this session only while the same error context remains unchanged.
Phase or artifact presence is not a semantic pass.
[/workflow-state:task_error]

[workflow-state:planning]
Reuse valid continuation context in this session while Task, Delivery, and phase remain unchanged.
Load the sole continuation on first entry, state change, or context loss; resolve the exact public Task/Delivery and original owner.
Phase or artifact presence is not a semantic pass.
[/workflow-state:planning]

[workflow-state:implementing]
Reuse valid continuation context in this session while Task, Delivery, and phase remain unchanged.
Load the sole continuation on first entry, state change, or context loss; resolve the exact public Task/Delivery and original owner.
Phase or artifact presence is not a semantic pass.
[/workflow-state:implementing]

[workflow-state:checking]
Reuse valid continuation context in this session while Task, Delivery, and phase remain unchanged.
Load the sole continuation on first entry, state change, or context loss; resolve the exact public Task/Delivery and original owner.
Phase or artifact presence is not a semantic pass.
[/workflow-state:checking]

[workflow-state:reviewing]
Reuse valid continuation context in this session while Task, Delivery, and phase remain unchanged.
Load the sole continuation on first entry, state change, or context loss; resolve the exact public Task/Delivery and original owner.
Phase or artifact presence is not a semantic pass.
[/workflow-state:reviewing]

[workflow-state:publishing]
Reuse valid continuation context in this session while Task, Delivery, and phase remain unchanged.
Load the sole continuation on first entry, state change, or context loss; resolve the exact public Task/Delivery and original owner.
Phase or artifact presence is not a semantic pass.
[/workflow-state:publishing]

[workflow-state:delivered]
Reuse valid continuation context in this session while Task, Delivery, and phase remain unchanged.
Load the sole continuation on first entry, state change, or context loss; resolve the exact public Task/Delivery and original owner.
Phase or artifact presence is not a semantic pass.
[/workflow-state:delivered]

[workflow-state:stopped]
Reuse valid continuation context in this session while Task, Delivery, and phase remain unchanged.
Load the sole continuation on first entry, state change, or context loss; resolve the exact public Task/Delivery and original owner.
Phase or artifact presence is not a semantic pass.
[/workflow-state:stopped]


## Phase 1: Plan

#### 1.1 Unique Author and global sequence

Mandatory invoke `guru-author-task-plan` for whole-scope writing and every
Delivery Planning entry, including prompt/start/continue/resume/compression and
mapped reentries. Load its closed profile from the actual original route.
The Author Skill owns source-design convergence, writing, policy/Docs plan,
qualification and dependency judgments; the workflow does not duplicate them.

Before each Delivery Planning owner entry, execute the sole continuation's
purpose-specific explicit receiving-session route for its actual
TaskId/generation/key. Independent Architecture assessments for
`candidate_assessment` and `final_plan` use the original Skill's read-only
object entry. Other Planning calls restore missing
execution facts only through the original Bind/Selection owners. Planning
validators remain read-only and cannot supply those writes.

Consume this one chain by stable owner and actual declared exits:
Author task_scope_requirements → scope_requirements_ready → original Clarify
task_scope_requirements_acceptance → public accepted scope → explicit Delivery
Creation → Author delivery_initial_review → requirements_ready → Architecture
delivery_task_impact_sync candidate_assessment → Author delivery_solution_planning
→ plan_ready → `guru-task-plan-ready-router` (Architecture
delivery_task_impact_sync final_plan, or direct projection of an unchanged
matching final_plan output on revision profiles) → Delivery Approval → current
presentation/acceptance → Delivery activation.

The current Architecture router dispatches by purpose, never by a guessed
stage or prior prose. Candidate current cannot reach Approval; final current
cannot return to Author. After `sync_required` or `baseline_incomplete`,
resume the original purpose through the declared sync or bootstrap route.
Return `architecture_conflict`, `contract_incomplete` and `fitness_regression`
to their declared consumers. Stop on `blocked` without advancing Planning.
Author and qualification packages own their step-local profile rules; Author owns content revision and Approval owns its current independent review. Missing/stale
upstream output returns to its producer, and unknown/multiple/unmapped exits
stop. Old unnamed planning writers, direct planning Wording→Approval and
purpose-less task-impact planning 2.0 are retired by MIGRATION-292.

On a Planning return, if revisions leave the decisive question unanswered
or keep adding complexity, the coordinator rechecks the premise and a simpler
alternative with the original Author before dispatching more fixes. Two
returns about the same mechanism can signal this need; never wait for a count
or use it to pass. Keep the original independent review and
its applicable coverage. Once the question is settled, follow the declared
exit without another planning round just to document progress.

The Task root PRD retains the whole accepted scope. Initial public Task creation
has `accepted_scope=null`: the scope-only Author writes the root PRD and returns
scope_requirements_ready to original Clarify. Clarify rereads it and the actual
adjacent source selection before publishing the installed AuthorityRef through
accept_scope. Its checked post-publication scope_ready enters explicit Creation
or the affected current obligation route. This is Task scope acceptance, not
Delivery plan approval. A later slice rereads the accepted authority; a real
scope change repeats these two same-owner steps before affected rework or exit.
After this checked scope result, mandatory invoke `guru-create-delivery` for an
explicit first/next slice. Its `created` output enters the current unique Author
delivery_initial_review; #292 retains the sole writing responsibility.
The Author resolves public `planning_root`; no task-root development plan is reused.
Load the Author's installed `references/planning-body.md` and profile-selected
`templates/` through its Skill contract. Original Clarify and Approval
own their respective acceptance boundaries and consume that same body contract;
the workflow does not restate its chapter, depth or trimming rules.
Before presentation, ensure current `final_plan` Architecture (fresh or objectively unchanged on a revision profile via `guru-task-plan-ready-router`) and independent Approval are complete.


#### 1.5 Delivery activation

Only approved is eligible for plan presentation. Carry its checked
`planning_result_id` unchanged into `guru-activate-delivery`; do not recompute the
identity from the current files when constructing Activation input. A changed
planning identity requires a fresh Planning Approval. Before the active-task pair
guard or any Delivery activation action, resolve the current human artifacts and
show clickable links to `prd.md`, `design.md`, and `implement.md`, together with
the AI semantic conclusion, key design choices, important alternatives and
trade-offs, and remaining unverified boundaries. State that the Delivery remains in
Phase 1 and implementation starts only after the current plan is accepted.

For an explicit first segment, apply
`.trellis/spec/workflow/workflow-contract.md#interaction-budget` after this
presentation. A matching segment satisfies plan acceptance and activation.
For normal `standard_intake` without a matching segment, stop at that
presentation and wait for a clear affirmative reply made after it. `确认继续`, `可以，继续实现`, `方案没问题，开始做`, and
semantic equivalents accept the complete displayed plan without requiring a
task id, path, branch, SHA, digest, summary repetition, or prescribed wording.
A question, challenge, revision request, partial choice, or ambiguous reply is
not acceptance. Answer a question and keep the same pause when the plan is
unchanged. If a planning artifact or the Docs SSOT Plan changes materially,
re-enter Author for the affected dependency, route `plan_ready` through
`guru-task-plan-ready-router` (refreshing `final_plan` Architecture whenever
`design.md`, applicable contribution, or matching `final_plan` output changed)
→ Approval, then present the new
plan; no reply about an older presentation may be reused. Scope or requirement
authority change enters the existing clarification route and repeats the
affected Phase 1 chain. An open AI finding, unresolved scope, or material plan
gap never reaches a presentation that invites activation.

A Phase 0 confirmation never accepts a Phase 1 plan. A current request may
explicitly select autonomous execution and thereby omit only the ordinary plan
pause for an unchanged, fully approved plan. Do not infer that selection or
persist it. Scope, requirement authority, material design, or risk changes
still pause and use their existing route even during autonomous execution.
Phase 1 progression alone does not authorize task commit, push, PR, merge,
release or cleanup. Check each action under its own boundary.

The workflow judges the dialogue locally. It never records user confirmation,
wording, time, source, reference, digest, or approval state in tracked files,
ignored runtime, checkpoints, gates, handoffs, archives, schemas, or public
DTOs, and no recorder or validator parses the reply.

After the applicable dialogue boundary, invoke `guru-activate-delivery` directly
for the same public DeliveryKey. D1, D2 and same-Delivery replanning use this
same owner. An actual pre-implementation document conflict uses the original
`delivery_post_plan` Reconcile owner and resumes the same Activation after
resolved-baseline validation; unimplemented business Check is not a prerequisite.
Consume only declared outputs and original-owner recovery. Revision and scope
exits return only to their declared consumers.

For either current Delivery/Task scope profile, consume original Clarify's
pre-Author `scope_ready` 2.0 through `guru-requirements-clear-router` into
Author `task_scope_requirements`. The actual root PRD and original source
selection then enter Clarify `task_scope_requirements_acceptance`; only that
owner reviews and publishes the real accepted scope. Only its post-acceptance
`scope_ready` containing the actual `task_key` reaches the affected stage owner.
Pre-Author output cannot rework, stop or advance a Delivery; post-acceptance
output cannot repeat root requirements writing. These profiles do not emit the
retired active `clear` success.

After acceptance, consume `scope_action` explicitly. `no_change` resumes the
original current owner with applicable evidence; `revised` enters the earliest
affected owner for legal rework before the same Delivery's affected Planning.
`withdrawal_required` returns the selected Delivery to its actual current stage
owner, whose Skill performs the public stop and selection release. Clarify has
no stage-writer role. With no current Delivery, current obligations determine
explicit Creation or Completion; never fabricate a Delivery solely to stop it.
These are automatic mapped routes; PR closure and resource deletion retain
their separate exact side-effect boundaries.
For `planning`, invoke `guru-activate-delivery:delivery_scope_withdrawal`;
for checking/reviewing/publication stages, invoke the actual current stage
Skill's `delivery_scope_withdrawal` profile. In `implementing`, the current
implementation step reviews the scope decision, reason and evidence, then
uses its original public implementation operations in
`.trellis/guru-team/skills/packages/guru-author-task-plan/references/delivery-candidate-operations.md#public-implementation-operations`
to record stop/release and recover the same fact after output loss. The
operation's TaskKey projection and existing
TaskRef seed `guru-review-task-completion:delivery_completion`; author only
mode/profile. Neither a stopped slice nor the projection decides Completion.


## Phase 2: Execute

#### 2.1 Implementation

Load `.trellis/spec/workflow/workflow-contract.md#phase-2--implementation-and-check`
for delegated execution, single-responsibility and independent-context subagent
collaboration (across native subagents and `trellis channel`), runtime raw
evidence separation (`.trellis/.runtime/guru-team/evidence/<task-id>/`), and
result consumption before dispatching or continuing delegated work. Keep
implementation, read-only investigation and independent review decoupled, hold
writes and exclusive external resources sequentially under one active executor,
explicitly choose a platform-supported model by task complexity without
hardcoding models in role files, and prefer asynchronous completion
notifications or bounded waits over high-frequency polling. Apply
[Explicit receiving-session continuation](#explicit-receiving-session-continuation)
when the delegated worker or the caller receiving its result takes over a formal
step with a Task or Delivery session prerequisite.

Complete implementation and the Planning-selected engineering checks before local commit.
Execute necessary knowledge integration through the original RDT and Architecture
owners. These results are engineering/integration facts pending independent review;
they do not supply Check or full_review pass.

No new push or PR is permitted before the committed independent review and original
Publication readiness. For existing early Draft operations, load the matching
provider's migration contract: source `trellis/presets/guru-team/MIGRATION-794.md`
or installed `.trellis/guru-team/MIGRATION-794.md`. Original owners recover already
executed effects and route pending new actions to the current review.
Retain the actual PR/HEAD and original transaction; do not repeat remote effects.

Implementation callers inherit the subtraction-first contract from the approved
plan. Workers may execute approved-plan work only. If implementation discovers
an out-of-plan deprecated asset, compatibility need, or owner/authority change,
it stops before editing or adding tests and returns the existing invocation-local
candidate shape for qualification and owner routing.

Before the first edit, and again immediately before every subsequent source,
test, or task-artifact write, validate the live boundary:

    .trellis/guru-team/scripts/bash/check-task-checkout-boundary.sh --json --task <task-path>

The check is read-only at this boundary. Missing or stale task/runtime/worktree
identity is a fail-closed stop; do not rebuild mappings, switch directories,
stash, copy, migrate, clean, or continue writing. Initial Task creation and its
immediate whole-scope consumer require the original checked
`guru-create-task:created`. Existing active Tasks instead use current
TaskId/generation, legal binding, unique checkout and actual stage-owner entry
conditions; an unavailable original created DTO does not block that legitimate
continuation. Do not relax initial creation recovery to admit a rebound Task,
reconstruct created, or treat identity/public phase as semantic approval.

Read the planning artifacts, curated specs, and live diff from that worktree.
The original implementation coordinator must load the installed
`.trellis/guru-team/skills/packages/guru-author-task-plan/references/delivery-candidate-operations.md#fixed-delivery-range` contract
for complete public Candidate construction and original stage operations.
Use its production entry and actual outputs after the local commit before entering committed review.
Use the configured Trellis implement/check agents when available; their
terminal results are ephemeral evidence. Execute the approved Docs SSOT Plan
through `guru-maintain-requirements-design-test-ssot` and
`guru-maintain-architecture-baseline` as applicable, then implement the current
scope. Those original owners load their shared current-knowledge contract;
implementation reads the applicable complete bodies they identify.

For implementation/check dispatch, provide the exact public DeliveryKey and
planning_root, the Task's whole accepted scope, and the installed Author body
contract at
`.trellis/guru-team/skills/packages/guru-author-task-plan/references/planning-body.md`.
Include that body contract, the package's applicable `templates/` and necessary
planning/spec references in the original official `task.py add-context` selection with actual
file/reason entries for that Delivery. Workers must actually read the current
three bodies, shared contract, applicable templates and necessary referenced
conditions. Missing planning basis returns to its earliest original owner;
dispatch does not repair it by inventing assumptions. Preserve Architecture's
own independent first-read order; do not preload its reviewer with PRD or
acceptance narrative. Official agents, hooks, seeds and generators remain
upstream-owned.

Include these files and their actual purposes in both `implement.jsonl` and
`check.jsonl` for the selected Delivery and in each implementation/check
dispatch. Implementers and checkers directly read and apply them in scope.

- `.trellis/spec/workflow/clean-design-and-anti-defensive-policy.md` in full.
- `.trellis/spec/workflow/quality-guidelines.md`, Test And Validation Value
  item 5 for each core behavior branch.
- `.trellis/guru-team/skills/packages/guru-review-change/references/review-method.md`,
  Validation and consumption.
- `.trellis/guru-team/skills/packages/guru-maintain-architecture-baseline/references/adopted-mechanism-review.md`,
  §2 with the clean-design policy for each added mechanism.

Before selecting validation, read
`.trellis/spec/workflow/quality-guidelines.md` and apply its `Test And Validation
Value` method and `Validation Scope Ownership` contract. Dispatchers and workers
use that shared method for evidence reuse, additional diagnostic experiments and
stopping; a customary fixed red/green/rollback sequence is not a dispatch
obligation. A generic extension change never authorizes the full multi-platform
Throwaway installer matrix.

Every dispatch prompt for an official Trellis implement, check, research,
channel-runtime, or independent-review worker authorizes approved-plan work
only. If that worker observes anything outside the approved planning, it must
stop before editing, adding a test, self-fixing, assigning severity,
classifying, or choosing a route, and return only one invocation-local
candidate shape: `candidate_ref`, `observed_behavior`, `locators`, and
`minimal_reproduction_hint`. The Guru owner rereads the live authority, caller,
diff, and tests and applies the original qualifier conditions, refreshing
affected judgments before it may continue that work or dispatch a worker again
for it. Official `trellis-*` agent files remain
unchanged upstream-owned inputs to this invocation contract.

If implementation discovery produces a candidate not already closed by the
approved planning, this coordinator reads the three original owners' short
conditions at the provider paths in the selected routing reference before
further edits or tests for it. The repository-relative section locator is
`trellis/workflows/guru-team/references/routing.md#mandatory-qualification-profiles`
for source, or `.trellis/guru-team/references/routing.md#mandatory-qualification-profiles`
for installed.
Judge each condition independently, adopting a still-applicable conclusion or,
when current invocation is required, explicitly loading that original stable
Skill with `implementation_discovery` and its actual applicable nonempty set.
When normal triggers, promotion requires its actual or still-applicable
eligible conclusion; rejected candidates are dropped. A root invocation uses
current caller scenario and authority-placement judgments plus actual outcomes of upstream owners that
triggered; correctly untriggered owners require no outcome. Mechanism revision
returns here for remove/replace and affected fresh judgment; diagnosis and
blocked retain their original consumers. Untriggered owners have no full load,
input or invented exit. The coordinator retains its whole current judgment and
consumes actual results in-process without a qualification artifact or checkpoint.

After qualification, an expansion of scope, risk, owner, state authority,
persistence, SDK lifecycle, external integration, or another architecture
boundary makes the Planning Architecture result stale. Stop before the expanded
edit or test and mandatory invoke
`guru-maintain-architecture-baseline:delivery_task_impact_sync(stage=implementation_discovery)`.
Only its fresh current route resumes this coordinator; stale authority returns
`sync_required` and every other non-current exit follows its unique router.
Dispatch the assessment through the Architecture Skill's independent entry,
not an implementation worker already exposed to task narratives. The original
qualification owners retain their separate scenario/task-necessity,
authority-placement and causal judgments before any planning-external edit or
test; this coordinator consumes their applicable routes.

#### 2.2 Engineering self-check and knowledge integration

The implementation coordinator judges applicability of the approved engineering
checks and adopts still-valid execution facts. Missing or invalidated coverage
returns to implementation; this step produces no independent semantic pass.

Before committing, the implementation coordinator answers these questions
in the current conversation using the sources in 2.1. This adds no formal
Check, gate or artifact.

- Which test through the declared entry would fail if each core change were removed?
- Do validation and consumption use the same input rule?
- Which confirmed business need supports each guard, abstraction and switch?

Explicitly invoke `guru-maintain-requirements-design-test-ssot` for the approved
Docs strategy and `guru-maintain-architecture-baseline` for necessary precommit
integration. Their matching current profiles own exact inputs, expected-current,
actual writes/readback and normal recovery. Consume their declared exits through
the original routers. Integrated content remains pending the committed review.
Only complete engineering work and necessary integration enter the original
TaskCommit pre-review profiles. No independent candidate/final Check is invoked.

## Phase 3: Finish

For a Guru task, `guru-finish-work` is the explicit finish launcher, not the
archive owner. Never invoke upstream-owned `trellis-finish-work`: it is not a
consumer in this graph. Only `guru-finish-task` may archive after Completion
and Closure; no caller invokes direct archival or retired session recording.

#### 3.3 Docs SSOT reconciliation

Confirm that the approved Docs SSOT Plan was integrated by its original RDT and
Architecture owners before local commit. Consume actual readback and pending-review
facts, never an inferred independent pass. New substantive differences return to
the earliest affected owner. Frozen review content is not edited during review.

#### 3.4 Task commit

Explicitly invoke `guru-create-task-commit:delivery_pre_review_commit` for necessary
dirty content, or `delivery_pre_review_committed_reentry` for an existing clean
commit. Its original semantic gate and exact executor own the local side effect.
After engineering self-check and knowledge integration, proceed without a
separate prompt on a verified isolated task worktree off the base and Delivery
target branches when every dirty path is reviewed or unrelated and preserved.
Stop for the user's decision on a checkout mismatch, unreviewed or ambiguous
paths, or a nonstandard commit. Independent Check/full_review remains pending.

Consume only `pre_review_committed` through `guru-pre-review-commit-router`.
Pass `task_ref`, `delivery_key` and `branch_review_commit` (H) unchanged.
In the Task worktree root, the implementation owner follows
`.trellis/guru-team/skills/packages/guru-author-task-plan/references/delivery-candidate-operations.md#fixed-delivery-range`
to bind fixed B, actual H and reviewed paths even on a clean tree. Verify
`begin_check` reached `checking` before independent Review. No second commit
is created merely to recover stdout or lifecycle metadata.

#### 3.5 Independent complete committed review

Explicitly load and invoke `guru-review-branch:delivery_branch_review` on the fixed
complete B..H candidate. That original owner carries the Check and Branch Review
semantic responsibilities once, including the original Architecture owner
assessment under the same new independent lead. Follow its two-wave,
three-perspective contract for dispatch, exceptions and fix review. It owns
authority-first reading, engineering applicability, nine dimensions, findings,
rework, recovery and the two real upstream result projections. The workflow does
not invoke a separate candidate, final or postcommit Check.

Name the independent reviewer, exact committed base/head and review target in the
current conversation before dispatch. Hand off under
[Explicit receiving-session continuation](#explicit-receiving-session-continuation).
The reviewer has not implemented the candidate and does not edit it. Original
owners form successor commits for repairs.
The same still-independent reviewer may retain verifiable coverage and review the
actual delta and affected consumers under the shared candidate contract.

Only the original checker and public wrapper current `passed` enters Publication
preparation through the Architecture eligibility route. A check-slot write alone, integration fact, historical pass or bounded
continuity never supplies current full_review. Follow all other declared exits
to their unique original consumers; no Finish, archive or journal route intervenes.

Actual base integration uses the original Reconcile/Review owners and complete
fixed range. Promotion reference alignment retains only its original narrow
fact conditions; changed obligations return to the affected review owner.

#### 3.6 Delivery review and publication

Send current Branch Review `passed` to `guru-publication-entry-router`. When the
next formal caller changes, apply
[Explicit receiving-session continuation](#explicit-receiving-session-continuation)
to that caller and the actual next entry. The router obtains
the current publication Architecture result from
`guru-maintain-architecture-baseline:delivery_task_impact_sync(stage=publication)`.
The Architecture current router hands applicable `no_change` or
`reviewed_promoted` evidence and the adjacent Review result to
`guru-publish-task-delivery:delivery_prepare_publication`. Publication owns
readiness, the exact Chinese Refs-only PR payload, and the publish preview.

Present `publication_prepared` through its preview router. Confirm the remote
actions under Interaction Budget, then invoke
`guru-publish-task-delivery:delivery_execute_publication` with the exact preview.
Publication owns stale preview, rework, and same-transaction recovery. For an
actual merged PR, its declared Merge recovery exit supplies the exact PR.
A current `ready_for_merge` enters the independent expected-head Merge gate.
An orchestrated child stops before merge until a matching second segment.
Merge returns a Delivery result to whole-task Completion.

#### 3.7 Completion, Closure and Finish

`guru-merge-task-delivery:delivered` feeds `guru-review-task-completion`.
Apply [Explicit receiving-session continuation](#explicit-receiving-session-continuation)
on a change of caller for Completion, Closure or Finish when its entry requires
a current session binding. Use that entry's own Task or Delivery prerequisite.
Completion fresh reads the entire accepted scope, all business Delivery facts,
current evidence and requirements authority. A Reactivate generation with only
new validation uses its verified prior terminal archive and fresh current
evidence, not a same-generation merge or any historical Completion pass. Its incomplete exits keep the
same task active and route to the earliest affected owner; evidence-only
updates use its evidence-refresh entry without inventing a Delivery result.
Only `completed` feeds `guru-complete-task-closure`. Apply Interaction Budget
to each second-segment preview, including the independently reviewed exact
source close. No-Issue, reference-only, follow-up and parent dispositions
produce `no_mutation`.

After Closure, mandatory invoke
`guru-maintain-architecture-baseline:task_impact_sync(stage=acceptance_finish)`.
A shared-current change requires `reviewed_promoted`; no change requires
current `no_change`. Promotion diff re-enters fresh Phase 2, Task Commit and
independent Branch Review before this stage can pass again.
`guru-finish-task` alone archives the current lifecycle generation. For an
active Task with current Completion and Closure, use `closure_completed`
after the Architecture check above. For a uniquely recoverable formal
projection, resume the original transaction with `finish_reentry`.
A manual move or merged archive PR cannot establish Finish. Report Finish
as incomplete unless Finish generated the archive and verified both
`task.json` and `finish-summary.json` on the target with no active copy.
Follow [Manual Git/GitHub Operations](#manual-gitgithub-operations) for a
manual merge without a recoverable transaction.

Under Interaction Budget, confirm the complete reviewed plan before Finish
mutations. Include the exact archive and bookkeeping PR targets
and subsequent deletion of the listed Guru-owned worktrees and local and
remote branches. The expected-head bookkeeping PR contains only the exact
task archive and allowed terminal metadata. It never triggers Completion.

Only verified Finish `success` hands ResourceSealRefDTO to
`guru-cleanup-task-resources` for normal deletion. If the seal and live
resources match the current dialogue's plan, proceed directly after Cleanup's
own review. A dirty worktree, HEAD drift, changed set, missing retained
checkout or `manual_cleanup_required` cancels that coverage. Stop, report
and confirm any eligible deletion separately. For `caller_owned` targets
use only Cleanup's explicit selection and its own preview under Interaction Budget. Cleanup
failure does not undo Completion, Closure or Finish.
Before invoking Cleanup, resolve a retained checkout of the same Git common-dir
that is not among the sealed deletion targets, and invoke Cleanup with that
checkout as its repository root. In particular, after Finish in a Guru-owned
linked task worktree, move the invocation to the retained checkout before
reviewing or deleting the task worktree. If no suitable retained checkout is
available, stop and report the remaining resources for manual disposition;
do not run Cleanup from a worktree it must remove.

For a normally finished archive with an existing implementation branch/Draft PR,
load `guru-reactivate-task` and select its independent
`delivery_reactivate_existing_implementation` contract. The Skill owns exact
content/PR review and recovery; its existing typed consumers remain unchanged.

For a normally finished archived task, `guru-reactivate-task` first verifies
the original TaskId, source, archive Git identity, accepted scope and current
base. It increments the lifecycle generation and routes to Planning or its
declared session/source/recovery owner. Old Finish/Cleanup receipts cannot
operate on the new generation. Archives containing retired task personnel
fields are not lifecycle candidates. Their TaskIds remain reserved; exact
TaskId or strictly unique source Issue clues may locate one solely for a
read-only unsupported-format diagnostic. The selected formal schema1 family may enter the matching public reactivation
operation under the original Reactivate owner; manual history and unfinished
closeout retain their original owners. An old in-flight Finalizer
residue is not a Reactivate entry: use pinned-old or an explicit per-case
manual disposition without bridging old DTOs.


[trellis-runtime-contract]
{
  "delivery_api": "1.0",
  "task_schema": "2.0",
  "profiles": ["pull_request"],
  "owners": {
    "task_scope": "guru-clarify-requirements",
    "creation": "guru-create-delivery",
    "planning": "guru-activate-delivery",
    "implementation": "guru-delivery-implementation-projection",
    "check": "guru-review-branch",
    "full_review": "guru-review-branch",
    "readiness": "guru-publish-task-delivery",
    "publication": "guru-publish-task-delivery",
    "delivery": "guru-merge-task-delivery",
    "completion": "guru-review-task-completion",
    "closure": "guru-complete-task-closure"
  }
}
[/trellis-runtime-contract]

## Guru Continuation

[trellis-continuation]
Before required long-body reads, read only
`.trellis/spec/workflow/companion-scripts.md#reading-required-contracts-in-full`.
Reuse that section when its complete current text is already available; do not
first read the entire companion-scripts file.

Before substantive engineering output (exempting purely transactional short Q&A,
simple factual lookups, and general non-engineering short replies), ensure the
complete current `.trellis/spec/workflow/clear-technical-writing.md` is
available in context.
Reuse complete, uncompressed shared contract bodies already read in this same
session (including `clear-technical-writing.md` and `review-sufficiency.md`)
across turns and same-session Skill switches. Read the full body again on first
entry, after context loss, compaction, or truncation, or in a new or child
session without verified complete untruncated native injection.

Read the current request. An explicit TaskId/generation and optional
DeliveryKey from the request or a real producer enters
[Explicit receiving-session continuation](#explicit-receiving-session-continuation).
A missing required binding for that explicit object enters same-object recovery.

For ordinary current-session continuation, run the public read once:

```bash
bash .trellis/guru-team/scripts/bash/read-continuation-context.sh --root .
```

Use the verified Task and checkout and the exact Delivery locator from its
result. To reuse facts from this same chat, pass the previous successful result
as `previous` in a version 1.0 `continue_session` input via `--input -`.
The command verifies current dependencies before adoption. If a result is
unavailable, run the current read without it. `no_current_task` enters the
original [No-Task entry](#no-task-entry). `binding_required` returns to the
original Bind owner for that exact object. Other diagnostics retain the
reported owner and condition. This read supplies facts for the workflow's
next judgment.

An adjacent actual Skill output enters only its declared consumer.
Query that producer/exit with
`discover-skill-contract --skill <producer> --exit <exit>` from the matching
provider, then explicitly load and invoke the returned original Skill or
execute its workflow target. The script does not choose conditional branches.
Unknown, multiple, unmapped or mismatched results stop.

Without an adjacent output, apply
[Bound formal Task / Delivery continuation](#bound-formal-task--delivery-continuation)
to any located Delivery before using the phase table. Use the confirmed
phase, applicable gate results and the original Publication readback.

| Public availability | Load the current entry |
| --- | --- |
| current / planning | Phase step 1.1; its actual Author/Architecture/Approval obligation; current approved alone enters step 1.5. |
| current / implementing | Phase step 2.1. |
| current / checking | Phase step 3.5 with the complete committed candidate. Missing local commit returns to its original TaskCommit/implementation owner; phase grants no pass. |
| current / reviewing | Phase step 3.5; recover the same committed candidate and original Review result projections before Publication preparation. |
| current / publishing | Phase step 3.6 and the original Publication/Merge transaction. |
| no_current_delivery or terminal_delivery | [Bound formal Task / Delivery continuation](#bound-formal-task--delivery-continuation) for this actual availability; no automatic new slice. |
| no_current_task | [Caller entry details](#caller-entry-details), preserving task-free and independent requests. |
| error or unknown | Stop at the original identity/API/owner diagnostic. |

Load a phase entry through `get_context.py --mode phase --step <step>`.
Current phase is an availability clue, never a gate pass. Missing/stale owner
output re-enters that original producer under
[Producer recovery](#producer-recovery); do not restart initial planning,
recreate identity or synthesize a pass from files. Before replaying pre-merge
work for an existing Publication PR, check its actual state and use the original
Merge recovery when it is already merged. Only its verified delivered result
enters Completion.

Read the detailed continuation section only for the selected receiving-session,
phase, recovery or no-Task condition. If an actual legacy maintenance condition
is selected, load `.trellis/guru-team/references/legacy.md` and the original
maintenance owner; normal continuation does not load its historical details.
[/trellis-continuation]

## Continuation details

### Caller entry details

Before required long-body reads, read only
`.trellis/spec/workflow/companion-scripts.md#reading-required-contracts-in-full`.
Reuse that section when its complete current text is already available; do not
first read the entire companion-scripts file.

Before substantive engineering output on continuation (exempting purely
transactional short Q&A, simple factual lookups, and general non-engineering
short replies), ensure the complete current
`.trellis/spec/workflow/clear-technical-writing.md` is available under the Phase
Index loading contract. Reuse complete, uncompressed shared contract bodies
already read in this same session across turns and same-session Skill switches;
if the complete current text is unavailable after resume, compaction, or in a
new or child session, read it again in full. Short progress and missing-file
diagnostics follow that contract.

A caller that receives an explicit TaskId/generation and optional DeliveryKey
from a real producer or current request first executes the [explicit receiving-session continuation](#explicit-receiving-session-continuation). An absent binding in that receiving chat
does not turn this same-object continuation into a new Intake. Without such an
explicit object, retain the no-Task route below; inventory never selects one.

For start, ordinary continuation, a resumed/new chat, and explicit
`trellis-continue`, first read the actual current-chat binding in this Git
common-dir and the current request. A valid formal Task uses the exact bound
Task route below. Stale, conflicting or unreadable binding stops at the original
identity owner; another chat's Task inventory does not establish this chat's
identity. A failed helper or missing injection is not `no_current_task`.

When upstream `trellis-continue` actually returns `no_current_task`, its stop
ends that upstream step only. This Guru workflow caller consumes the return by
freshly checking the absence of a relevant formal binding and reading current
request, live topology and complete candidate diff. Follow the existing
`[workflow-state:no_task]` five-lane route: Lanes 1–4 (exploration/diagnosis/Q&A,
independent review, independent external ops / non-code ops, and Issue
creation/revision) proceed directly without `guru-select-workflow-mode`; for
Lane 5 repository change delivery, a still-current same-scope task-free selection
re-enters `guru-execute-task-free-change`, already-emitted typed exits continue
directly to their sole declared consumer (`guru-create-issue:created` ->
`guru-sync-base -> guru-issue-intake-base-router ->
guru-review-change-request:existing_issue_intake`,
`guru-execute-task-free-change:reselect_mode` -> `guru-select-workflow-mode`,
`guru-execute-task-free-change:explicit_choice_required` ->
`guru-execute-task-free-change`), and a fresh initial repository-change request
with no active Task and no still-current mode selection invokes
`guru-select-workflow-mode` first. Preserve dialogue-local selection origin;
new-chat context must establish the scope and candidate from explicit request
and live facts, not a Task-free identity record. Missing location or scope
returns to its existing interaction/stop, not forced Task creation. Only an
exact relevant Task or archive enters its original lifecycle owner.

This caller does not create, activate or bind a Task to resume task-free work,
clear real bindings, or modify upstream start/continue/extractor/hooks. If a
native entry cannot deliver that upstream return to the Guru caller, stop that
dependent path and report the exact upstream entry/return and missing caller
consumption as unverified. Do not patch the upstream entry or claim a DTO/text
check proves native continuation.

### Explicit receiving-session continuation

For independent Architecture `delivery_task_impact_sync / planning` with a
complete explicit object for `candidate_assessment` or `final_plan`, invoke
`guru-maintain-architecture-baseline` directly. Its step-local read-only entry
owns object validation after authority-first reading. Do not run the ordinary
binding/selection recovery below as a prerequisite for that one-off review.
Route candidate success only to Author `delivery_solution_planning` and
final-plan success only to adjacent Approval. Each consumer satisfies its
own execution selection requirements.

Apply this route when a caller continues an explicit Task or Delivery or takes
over a formal step that requires current session state. This includes initial
dispatch, replacement of a worker, and handback to the main session. Select the
prerequisites from the actual receiving Skill and profile. For Task-only
entries apply only Task preconditions. For engineering evidence, research, and
explicit read-only work, follow the selected entry's own rules.

The dispatcher gives the receiving caller its execution role, the original
Skill and profile, the exact TaskId/generation, registered checkout, and
`task_ref` when known, plus the DeliveryKey, planning_root or fixed candidate
when the profile needs them.
Identify the required result type and the applicable write boundary. The
original Bind and Selection owners may write necessary receiving-session state
when their entry applies. Preserve the review or worker's approved candidate
and content boundaries and any independent first-read order. Engineering
evidence returns to its formal owner for the next judgment. For a delegated
formal step, return the actual public typed exit to its declared consumer.
After handback, the next formal caller satisfies its own session prerequisites.

For ordinary execution, before the first invocation that depends on current
session state, first read this receiving session with the existing public
current query:

```bash
bash .trellis/guru-team/scripts/bash/read-continuation-context.sh --root .
```

Read current state without a target Delivery assertion, then compare the
result to the received object. A producer's binding, explicit key or working
directory does not establish the receiver's state. When this read returns a
matching bound Task (`current` or `no_current_delivery`), it has already verified
C4 branch binding, registered checkout, and Task identity for that Task. If
`no_current_task` is reported and context availability must be resolved:

1. If the receiver does not yet hold `task_ref`, invoke
   `guru-ensure-task-checkout` with the explicit `task_id` and
   `lifecycle_generation`. Route `binding_required`, `checkout_required`, or
   `invalid_task_state` to its original Branch (including
   `task-carrier-recovery`), checkout, or identity owner. On
   `checkout_resolved`, adopt the verified `task_ref` and `checkout_path`.
2. Rerun `read-continuation-context.sh` (using `--root <verified-checkout-path>`
   when resolved above, or `--root .` when `task_ref` was already held) with
   the existing `continue_session` input, the explicit Task triple (`task_id`,
   `lifecycle_generation`, `task_ref`), and no `delivery_id`. This distinguishes
   `binding_required` from the supported explicit mode without making a
   Delivery selection.

| Receiving caller fact | Mandatory original owner and continuation |
| --- | --- |
| Resolver confirms no context key (`mode=explicit`) | Use the verified explicit-task projection for the deliberately supplied key without writing a session; when the receiving step needs an explicit DeliveryKey, also verify that Delivery's record, supported profile, and phase via `--delivery-record -` or `inspect_task` with explicit `delivery_id`. |
| `binding_required` for the explicit Task in this session | Because `binding_required` returns before checkout and identity checks, run `guru-ensure-task-checkout` if not already completed above (or `task-carrier-recovery` when C4 binding or the Task carrier is absent), then `guru-establish-task-identity` with `--root <verified-checkout-path>`, then `guru-bind-task-session:delivery_rebind_missing_session`, then reread current via `read-continuation-context.sh`. This restores only the missing Task binding. |
| Same Task/generation, `no_current_delivery`, and an explicit applicable nonterminal key | Reuse the verified `task.task_ref` and `task.checkout_path` directly without Identity, Ensure, or Bind: invoke `guru-create-delivery:delivery_selection` on that key using `--root <verified-checkout-path>`, then reread current via `read-continuation-context.sh`. Do not allocate another slice. |
| `current` matching the explicit Task/generation/key | Reuse the verified `task` and `delivery` facts directly without Identity, Ensure, Bind, or Selection; use `--delivery-record -` when gate applicability or exact record details are needed, and reread phase, scope and public planning_root before the original entry. |
| Another Task/key, `terminal_delivery`, or real generation/phase/scope mismatch | Return to the original selection, terminal/release, lifecycle, stage or scope owner for that actual condition. Never overwrite a valid selection or reopen a terminal slice as missing-binding recovery. |
| `error`, unreadable/corrupt binding, unsupported API, or ambiguous identity/checkout | Preserve the actual first error and its reported original owner (including Identity, Branch/`task-carrier-recovery`, Ensure, Legacy, or Tools). Stop or recover there; do not classify it as `no_current_task`. |

Each invoked Skill owns its entry checks, semantic judgment and writer; this
table owns only their mandatory cross-Skill order. After a successful Bind or
Selection, recheck all remaining conditions against the same explicit object.
For Task-only entry, proceed once the Task prerequisites match. For Delivery
entry, check the selected key, phase, scope, planning_root and applicable
candidate against the original entry. A same-object recovery uses the original
requirements and the existing continuation.
Ordinary recovery permits the original Bind/Selection owners' necessary
session runtime writes. It does not authorize business, planning or shared
baseline writes by the receiving reviewer.

When a dispatch or handback includes a parallel merge notice, retain its
synchronization condition and confirmed facts. Apply [Fixed content and actual
integration](#fixed-content-and-actual-integration) within the original phase
after verifying the receiving object.

Return to the original unfinished profile/purpose with its still-applicable
producer output and source selection. Existing planning does not restart
initial Author; lost/stale output returns to its original producer. Restoring
binding or selection preserves plans, applicable results, phase and Git
resources, and produces no Planning/Check/Review pass. Architecture retains its
independent reviewer and baseline-first read order. Do not borrow another
chat's context, change environment identity, or infer a gate from files/phase.

### Bound formal Task / Delivery continuation

Load `.trellis/spec/workflow/workflow-contract.md#candidate-applicability-and-coverage`
when continuing a changed candidate or recovering review output. Original
owners apply that contract; this continuation does not copy their judgments.

Consume the same verified context result from the ordinary read. For an
exact Delivery, use its TaskRef and checkout to read the corresponding public
record and original gate applicability. Invoke
`read-continuation-context.sh --root <verified-checkout> --delivery-record -`
with version 1.0, the three Task identity fields and the Delivery ID taken
from the first result. This exact lookup uses the located object directly.
Verify its key, generation, profile, phase and planning root before consuming
the result. If the relation changes or a read fails, follow the original
diagnostic. An explicit recovery still uses its original receiving-session
entry and original writers.

The sole continuation is used by SessionStart, UserPromptSubmit, start/continue,
natural-language and compressed/new-chat recovery. Execution mode changes the
carrier only. An adjacent checked DTO enters its declared consumer; absent/lost
output returns to its original producer. Public phase is an availability clue,
never a Planning, Check, full Review, readiness or Completion pass.

Before resuming the phase table, reread the exact explicitly selected Delivery
and its existing public Publication PR if present. For an actually MERGED
Publication PR, invoke original `guru-merge-task-delivery:delivery_merged_recovery`
before attempting Publish, readiness, or pre-merge gate refresh. When the user
explicitly selects a MERGED PR and its original Task/Delivery without
Publication, invoke `guru-merge-task-delivery:delivery_adopt_merged_pr`.
Load the selected Merge profile for attribution and recovery. Only its
`delivered` goes to original Completion. A new chat needs its exact binding
or deliberate selection. PR or Task inventory never selects a Task or Delivery.

| Public current query / phase | Unique owner family |
| --- | --- |
| `no_current_task` | Use the [No-Task entry](#no-task-entry); preserve task-free and independent manual operations. |
| `no_current_delivery` | Current request/authority determines Task scope Clarify, explicitly selected first/next slice through `guru-create-delivery`, Completion evidence/validation or current Closure/Finish/Cleanup. No automatic empty Delivery. |
| `terminal_delivery` | Original terminal owner releases that exact selection; Task stays bound for Completion. Do not replace identity. |
| `current / planning` | Resume the same Delivery's unique Author, Architecture and Approval. Only its current `approved` enters `guru-activate-delivery`. |
| `current / implementing` | Resume implementation, engineering self-check and necessary original-owner knowledge integration. Exact local pre-review commit follows; no push/PR before current independent review/readiness. |
| `current / checking` | Original guru-review-branch reviews the complete committed candidate once and records actual check/full_review. Missing local commit returns to its original commit/implementation owner; phase supplies no pass. |
| `current / reviewing` | Original Review recovers any missing same-candidate projection or completes the current full_review, then Publication preparation. A check-slot fact alone is insufficient. |
| `current / publishing` | Original Publication or Merge transaction, according to the interrupted operation. A revision returns through lawful rework; new remote actions require current independent review and readiness. |
| error / unknown | Fail closed with the exact identity/API/owner diagnostic. |

### Producer recovery

| Current output or change | Consumer / original producer |
| --- | --- |
| Task creation output lost | `guru-create-task` exact read-only recovery within the original creation interval; no new Issue/Task/branch/worktree. Existing active continuation, including formal rebind, uses current identity/binding/checkout and actual owner without reconstructing created. |
| Delivery creation/select output lost | `guru-create-delivery` same-operation recovery with explicit public selection or its own retained create input, never sole inventory guessing. The unchanged created result re-enters its consumer for a fresh public phase read and original-phase continuation. |
| Planning incomplete, approval missing/stale | Same Delivery Author/Architecture/Approval; D2 never overwrites D1's planning_root. |
| Current approval awaits acceptance | `phase-1-delivery-activation` presents current artifacts and applies Interaction Budget before Activation. |
| Activation result lost | Original `guru-activate-delivery` recovers the actual recorded result for the same key; no Task-status transition or new Delivery. |
| Check/full_review projection or output lost | Original guru-review-branch validates its same-candidate real semantic result and existing public slots, then recovers only missing operations. Lost necessary coverage requires actual fresh review. |
| TaskCommit output lost | Same commit owner recovers exact candidate; no duplicate/empty/amended commit to restore stdout. |
| Old TaskCommit `draft_committed` | MIGRATION-794 returns to the pinned original owner for exact already-executed results; pending new remote actions enter current review/readiness. No current early-publish route. |
| Publication `draft_published` recovery | Report the original existing PR/HEAD fact, then resume current implementation/review obligations. It creates no new remote mutation or pass. |
| Draft/Ready mutation output lost | Original Publication same-plan resume first reads actual same PR/HEAD/state; recover the original terminal result without repeating mutation. |
| Ready PR needs unreviewed revision | Original Publication return-to-Draft and lawful rework retain the same PR/Delivery; engineering work and a successor local commit precede current review/readiness and the next push. |
| TaskCommit `pre_review_committed` | guru-pre-review-commit-router uses the original constructor/begin_check on the exact existing H and fixed B, then enters original independent Review. |
| Branch Review missing/stale | Original guru-review-branch applies current fixed-range and coverage rules; it invokes the original committed Architecture assessment under the same independent reviewer. No old Check or continuity supplies current full_review. |
| Branch Review `passed` | Use the original publication Architecture eligibility and Publication preparation. Apply Interaction Budget to the prepared preview before remote execution. |
| Publish/Merge success output or public projection lost | Original transaction reads actual PR/HEAD/merge and retries the same public fact; no repeated remote side effect. |
| Publication private transaction unavailable, with an explicitly selected shared source and existing Open PR | Invoke original `guru-publish-task-delivery` through its closed `delivery_remote_draft_recovery` or `delivery_remote_ready_recovery` input. The package owns current state, readiness and remaining-action judgment; no new PR. |
| Closure private transaction unavailable, with the exact shared result input | Invoke original `guru-complete-task-closure:closure_shared_result_recovery`; consume its existing exits. The carrier does not restore authorization or prove terminal state. |
| Exact selected Delivery's existing Publication PR is manually MERGED | Original Merge `delivery_merged_recovery`, then only its verified `delivered` enters original Completion; no pre-merge gate reconstruction. |
| Explicitly selected MERGED PR and original Task/Delivery without Publication | Original Merge `delivery_adopt_merged_pr`. Route only its verified `delivered` to original Completion. |
| Same-Delivery findings/plan/base/readiness changes | Original affected owner judges dependency-scoped invalidation and invokes lawful earliest-owner rework. Commit and historical remote facts remain facts. |
| Whole accepted-scope change | `guru-clarify-requirements`, then affected Delivery owner; independent goals follow scope judgment rather than silently expanding this Task. |
| Whole withdrawal/supersession of undelivered slice | Scope decision then current phase owner public stop/release; no empty implementation or false delivery; PR/resources keep their own owner boundaries. |
| Verified `delivered` | `guru-review-task-completion` reviews whole current scope, unallocated work and applicable historical outcomes. |
| Evidence-only update / Reactivate-only validation | Completion's TaskKey entry; no new Delivery or old-generation pass. |
| Completion `completed` | Closure, acceptance-finish Architecture eligibility, Finish and Cleanup through their independent outputs; do not repeat an already completed promotion. |
| Finished archive / unfinished closeout | Normal finished archive enters Reactivate with new generation; incomplete closeout returns to its original transaction, never new Task or Reactivate. |
| Actual planning content changed | In legal planning, invoke original Author delivery_content_revision for the same key and actual change_refs; other stages first use their original rework owner. |
| Required prewrite Architecture output was lost or candidate facts changed | Re-enter the original Author candidate producer, then Architecture candidate_assessment 3.0 before solution writing. |
| Final Architecture is absent or stale after current Author content | Invoke original Architecture final_plan 3.0 on the current design under `guru-maintain-architecture-baseline`'s existing independent continuation and coverage reuse contract; its result goes directly to Approval. |

Local dependency gaps block only their true dependent work. The original scope
and stage owners continue independent necessary consumers and retain the exact
missing provider facts; no mock/empty result proves completion.

Recover explicit segment instructions only from this dialogue and apply
`.trellis/spec/workflow/workflow-contract.md#interaction-budget` to each
remaining preview. When a unique, complete, current side-effect plan is already displayed, `确认继续` authorizes only that exact plan. Run its original executor, verify live results, and emit the formal typed exit only on success. The workflow automatically consumes mapped transitions until an uncovered side effect, material choice, or fail-closed stop appears. A changed target, payload, authority, or scope invalidates the old confirmation and requires a new display/confirmation. Authorization remains dialogue-local and never enters tracked files, ignored runtime, checkpoints, DTOs, schemas, or archives.

### No-Task entry

For actual upstream `trellis-continue:no_current_task`, consume the Guru caller
continuation above before taking this route; it is not a Task-creation gate.
Follow the Guru Team Gate five-lane routing and explicit maintenance/orchestration
direct entries:
- Lane 1 (exploration, research, incident diagnosis, whole-repository thematic
  read-only scans, and general Q&A) executes directly in read-only mode without
  invoking `guru-select-workflow-mode` or Task creation; brief directional
  replies after option comparison ask one concise landing-action question rather
  than auto-launching `standard_intake`.
- Lane 4 (Issue creation intent: 新建 / 创建 / 新增 Issue, including contextual
  confirmation) explicitly loads `guru-create-issue` (`issue_creation_direct`)
  and follows its entry contract; do not bypass it as a manual GitHub operation
  and do not route it through `guru-select-workflow-mode` -> `standard_intake`.
  If local investigation cannot bound coverage, `guru-create-issue` escalates
  directly to `Sync -> Discovery -> Clarify -> proposed_draft Readiness ->
  guru-create-issue` without invoking `guru-select-workflow-mode`; for
  create-and-start, `guru-create-issue:created` continues directly to
  `guru-sync-base -> guru-issue-intake-base-router ->
  guru-review-change-request:existing_issue_intake` without re-entering
  `guru-select-workflow-mode`. Existing Issue body revisions follow
  `guru-clarify-requirements`.
- Lane 2 (independent reviews) follows the Guru Team Gate entries above.
  Follow the selected Skill's entry contract and preserve review-only scope.
  A status lookup remains an information query (Lane 1).
  For 审核 / 审查 / 评审 / 复审 / review, first use the Guru Team Gate's object
  and purpose distinctions above. Issue content, requirements themselves and
  initiative/proposal review retain their upstream owners. Independent code/PR
  or implementation-coverage review explicitly invokes
  `guru-review-change` in standalone mode even when a Task/Delivery exists;
  its declared exits terminate at the user response. Only workflow invocation
  or a request for a formal stage result enters its original
  Check/Branch Review/Completion owner with all prerequisites. Explicit document
  reviews use applicable specialist methods. Whole-repository thematic scans
  stay in Lane 1. Do not enter change Intake solely for independent review or
  substitute a formal pass for its report.
- Lane 3 (explicit independent external operations and non-code ops, including
  independent Git/GitHub requests) reads
  [Independent External Operations And Non-Code Ops](#independent-external-operations-and-non-code-ops)
  and, for Git/GitHub operations,
  [Manual Git/GitHub Operations](#manual-gitgithub-operations) in this workflow;
  missing context is not proof of no task.
- Lane 5 (fresh initial committed repository change delivery with no active Task
  and no still-current mode selection, including committed delivery planning
  with deferred file writes; already-emitted typed exits continue directly to
  their sole declared consumer such as `guru-create-issue:created` ->
  `guru-sync-base`, `guru-execute-task-free-change:reselect_mode` ->
  `guru-select-workflow-mode`, or
  `guru-execute-task-free-change:explicit_choice_required` ->
  `guru-execute-task-free-change`) first resolves task identity for the
  current workspace and requested Issue before mode selection: Unrelated active tasks in the repository
inventory are not current-task conflicts, even for the same user; do not ask
the user to select one or switch to task-free because they exist. A checkout
path alone does not bind its task identity to that checkout.
A task bound to the current repository and TaskId must be validated; an incomplete or
conflicting identity stops at `invalid-task-state`. An unfinished task for the
same Issue must resolve to its existing identity rather than create a duplicate;
missing or conflicting bindings stop at `invalid-task-state`.
An archive projected by the current Finish but not yet verified on the target
base is an incomplete closeout, not a Reactivate candidate. Resolve its exact
TaskId/generation and original Closure/Finish transaction, then re-enter
`guru-finish-task:finish_reentry` when those inputs are current. If the
transaction cannot be recovered uniquely, stop for the documented per-case
manual disposition; never create a replacement task or treat the projection
as a normally finished archive.
For a request to continue the original accepted scope, discover relevant
normally finished archives by source Issue or explicit original TaskId before
mode selection. Prove one TaskId, source, accepted scope and terminal Git
identity, then invoke `guru-reactivate-task` for that archive; an ambiguous
or conflicting identity stops at `invalid-task-state`, not new task creation.
Legacy archives discovered by Issue are only candidates until this check.
For an actual legacy residue, enter the original maintenance owner through
`.trellis/guru-team/references/legacy.md`; do not infer normal completion.
Only when a Lane 5 repository-change request has no relevant active task,
archived incomplete-closeout identity, or normally finished original-task
Reactivate candidate does it invoke `guru-select-workflow-mode`, including
requests without an Issue or task-free wording.
`这次走 task-free` is direct.
Otherwise: high-confidence bounded low-risk -> `task_free`; insufficient
evidence -> one question; complex/high-risk -> `standard_intake`. Mapped exits
and same-scope retries do not ask again. A legitimate same-scope task-free
continuation re-enters its execution owner with current request and live facts.
Task-free requires suitable linked non-base execution before the first write;
its execution owner consumes location_required and the exact acquisition
action. No Task identity is introduced. Publication remains independent.

## Global Integration Boundaries

### Independent External Operations And Non-Code Ops

This top-level boundary owns Lane 3 requests whose goal is operating external
systems, cloud infrastructure (such as AWS), Kubernetes/containers/images,
databases, remote configuration, or local tooling rather than modifying tracked
repository files. These requests do **not** invoke `guru-select-workflow-mode`,
`guru-sync-base`, `guru-discover-change-context`, or `guru-clarify-requirements`,
and do not create a Trellis Task or worktree.

Execution rules for general non-code external operations:

1. **Repository-specific Skill first**: if the target repository provides a
   matching dedicated operational Skill for the requested system, invoke that
   Skill and follow its own contract.
2. **Unified four-step safety boundary** (when no dedicated Skill applies):
   - **Read-only inspection**: verify live target state, identities, and
     prerequisites before proposing any mutation;
   - **Exact preview**: display the exact target environment/resources,
     commands or payloads, expected effect, and operational risks;
   - **Dialogue-local confirmation**: obtain explicit confirmation for that
     exact write side effect in the current dialogue before executing (never
     persist authorization state in files, DTOs, checkpoints, or logs);
   - **Execution and live readback**: run only the confirmed operation and
     verify the resulting live state.
3. **Security and non-lifecycle boundaries**: redact secrets/credentials in all
   outputs; never implicitly chain subsequent write operations; and never claim
   or write any Guru development lifecycle gate pass (Planning, Check, Branch
   Review, Publication, Completion, Closure, or Finish).

Independent Git/GitHub operations and automatic workflow-chain failure fallback
are governed by the dedicated sub-contract
[Manual Git/GitHub Operations](#manual-gitgithub-operations) immediately below.

### Manual Git/GitHub Operations

This global boundary owns automatic-stop versus independent manual-operation
behavior. It applies when workflow-state injection, session/task routing, a
hook, checkpoint, or wrapper is missing, stale, or fails during normal use.
Stop that automatic invocation chain and report the failed step, original
error (with secrets redacted), known repo/task/worktree/branch/HEAD/Issue/PR,
and unfinished steps. Read available live facts directly; mark unreadable
facts `unknown`. Missing injection or a failed helper is not evidence of
`no_task`. This failure stop is distinct from the actual upstream
`trellis-continue:no_current_task` return consumed by the Guru caller above.
Do not enter new Intake, switch to task-free, rebuild mappings,
repair hooks/runtime, or manufacture checkpoints to continue.

An automatic stop does not prohibit a user's explicit independent manual
commit, push, PR creation/update, merge, Issue closure, tag/Release, or cleanup
request. The current-session AI handles that specific operation using `git`
and authenticated, explicitly repo-bound `gh`/`gh api`. This is not a new
workflow node, Skill, typed exit, executor, or recovery path, nor a successful
standalone Guru invocation. Phase 2, Task Commit, Branch Review, Delivery
Review/Publish/Merge, Completion, Closure, Finish and Cleanup keep their own
declared consumers; a separate manual operation cannot produce their results.

After a manual `git mv` and archive PR merge, report the Git result separately
from Finish. Even preserved Delivery, Completion and Closure records cannot
prove Finish. If the formal projection or target verification is missing,
report incomplete Finish and name any missing `task.json` or
`finish-summary.json`. Without a uniquely recoverable formal transaction,
stop standard Finish and Reactivate. Use per-case manual disposition or
`guru-maintain-legacy-task` where applicable. Do not synthesize a summary.

For each operation, reread its live facts and review its correctness. Display
the exact repository, worktree/path, branch/ref and HEAD (where applicable),
target resources, commands/payload, expected result, and side effects; obtain
confirmation for this operation in the current dialogue before executing it.
An earlier operation's confirmation does not authorize the next one. Before
execution, a changed target, HEAD, payload, or side-effect set requires a fresh
display and confirmation. A new commit SHA produced by the confirmed operation
is an expected result to verify, not a reason to reconfirm that same operation.
Never persist authorization or its process in files, schemas,
DTOs, checkpoints, or logs. If a fact required for this operation cannot be
read or an operation-specific check fails, stop this operation with its exact
reason; unrelated Guru residue alone does not block it.

| Operation | Fresh facts and exact display | Post-operation verification |
| --- | --- | --- |
| commit | Repo/worktree/branch/HEAD, complete staged and unstaged diff plus untracked contents, exact stage paths, Git transaction state, message, and hook effects. | Check new commit parents/tree/message and actual paths; preserve unrelated changes. Do not push. |
| push | Remote, refspec, local HEAD and remote HEAD, and branch update effects. | Read the specified remote branch HEAD; do not create a PR. |
| PR creation/update | Repo/PR/base/head/head SHA, exact Chinese title/body, Draft/Ready state, and closing-keyword effects. | Read actual PR identity, state and metadata; do not merge. |
| merge | PR, expected head, base, GitHub-returned merge eligibility/checks, merge method and exact payload, including automatic Issue-closing effects. Do not add Ruleset or branch-protection reads as prerequisites. | Read actual merge commit and PR state; verify the displayed automatic closing effects without calling Issue closure. |
| Issue closure | Exact Issue, current state, delivery evidence and reason for closure. | Read actual closed/open state; never infer closure from task residue. |
| tag/Release | Exact Guru candidate, existing release contract and its required evidence, tag target, notes, remote tags/Releases, and publishing effects. | Read actual tag/Release target and publication result; never publish upstream Trellis. |
| cleanup | Exact resource paths/refs, uncommitted contents, references/use state, and deletion impact. | Verify only listed resources were handled; do not expand deletion scope. |

Secret redaction, credentials/permissions, destructive-operation confirmation,
Git transaction correctness, and server-enforced remote rules still apply. A manual request
does not bypass the operation's own checks or the existing release contract.
Never chain later operations implicitly, including Ready changes, Issue
closure, release publication, or cleanup.

After success or failure, report two separate results: **Git/GitHub result**
(observed action and verification) and **Workflow residue** (remaining task,
runtime, Delivery, Completion, Closure, Finish and archive state, including
unknowns and unfinished steps). Do not write Phase 2, Branch Review, Delivery,
Completion, Closure, Finish or Cleanup results, forge gates, or clean runtime
residue to make a manual success look like Guru completion. An operation failure
is only that operation's
failure, not automatic Guru re-entry. Returning to Guru lifecycle still requires
its original current entry preconditions and declared routes.

For an explicitly selected already MERGED PR, use the original Merge owner.
Select `delivery_merged_recovery` when the exact public Publication exists.
Select `delivery_adopt_merged_pr` when the user selects the original Task and
Delivery and their Publication is unavailable. Load that Skill's complete
profile. A `delivered` result enters original Task-wide Completion.
A `merge_blocked` result retains the Merge stop. Across turns or chats use
current explicit identity, session, and checkout owners. The Merge Skill owns
attribution and terminal recording. Completion owns the whole Task judgment.

### Workspace and task boundary

- In worktree mode, every source, test, and task-local write occurs only after
  a fresh read-only `check-task-checkout-boundary.sh` confirms that the expected
  TaskId/generation, current TaskBranchBinding, current repository root/cwd,
  branch and live Git worktree registration still match.
  The check must be repeated before each write, not only once when the phase
  starts. Any identity/conflict drift blocks the write and returns to its
  original resolution owner. Initial creation keeps its checked created gate;
  existing active continuation uses current identity/binding/checkout and the
  actual stage owner's applicable gates, without requiring the original DTO.
- Editors without an explicit working-directory option use absolute paths under
  that confirmed task worktree.
- The task checkout is the live execution location, not task identity. It never means the
  retired `.trellis/workspace/<developer>/journal-*` namespace. Current task
  resolution uses task metadata, current checkout/branch, live Git worktree
  facts; it does not initialize or read retired workspace mappings, developer
  identity, workspace journal/index, session records, or legacy agent traces.
- Delivery activation consumes only the current Delivery Planning approved output.
- Downstream phases consume public DTOs and live facts, never an upstream
  package artifact.

### Fixed Delivery content-range construction

The original Author/implementation owner selects the fixed Delivery content
range under its step-local contract at
`.trellis/guru-team/skills/packages/guru-author-task-plan/references/delivery-candidate-operations.md#fixed-delivery-range`.
That owner uses the installed public Candidate constructor and original
Delivery stage operations. The workflow preserves their ordering and Check
handoff; it does not provide a private Python construction recipe. Development
baseline, actual content and integration target retain their separate meaning.

### Fixed content and actual integration

Development baseline, each Delivery content candidate and PR target are distinct.
Normal stage exits go directly to their declared consumer, without pair guards,
ancestry qualification, temporary integration or synchronization commits.
An owner completes its in-flight fixed candidate despite a shared fetch.

When a parallel PR merge notice arrives in flight or at continuation, keep the
current Task, Delivery and phase. The original stage owner checks the
applicable facts at that stage's entry. If the notice, a changed target SHA or
overlapping paths are the only new facts, continue the original step with its
fixed candidate and still-applicable evidence. Honor a request to watch for a
merge or to synchronize if needed under its stated condition.

Invoke `guru-reconcile-task-base` only for actual merge conflict, concrete
required-check integration failure, the original merge owner’s confirmed existing
server update requirement, explicit dependency/requirement incorporation, or
user-requested synchronization. Its contract owns fixed-operation target
selection, ordinary/resolved execution, bounded validation and recovery.
When a trigger applies, identify it and select one fixed integration target
before invoking the original profile. Preserve that profile's existing entry
and action boundaries.

Original candidate/Check/Review owners handle actual content evolution and
necessary affected re-entry, retaining same-Delivery identity and valid prior
evidence. No coordinator, bypass, default semantic-impact review, Ruleset query
or unconditional full-chain replay is introduced. The existing `phase2` target
on actual Reconcile resumes the implementation/candidate owner for that bounded
operation; it does not replay complete Phase 2.

### Architecture Baseline

The mandatory `guru-maintain-architecture-baseline` owner is the only semantic
owner of Architecture impact, project-check applicability, contribution/ADR,
promotion, and Architecture typed routes. Standard-task consumers reread live
stage-applicable project authority and use only its current stage result;
unrelated latest CURRENT/version advancement does not replace that authority. They never copy design
constitution prose, project rules, or Architecture private state.

Planning assesses the real candidate before Author solution writing and the final
current Author plan before Approval. Material implementation expansion refreshes
the affected original assessment. Necessary precommit integration belongs to the
original maintenance owner and remains integrated_pending_review. The same new
independent committed reviewer completes one original Architecture before/after
assessment and the complete Review responsibilities. Only actual reviewed_promoted
or no_change may enter downstream readiness/Completion/Finish eligibility.
Expected-current, real targets/readback and same-operation recovery remain with
the original Architecture owner. Pending integration and historical results do
not supply the current independent judgment.

### Requirements, Design, and Test SSOT

The mandatory `guru-maintain-requirements-design-test-ssot` owner runs
`bootstrap_foundation` when the repository authority is absent or incompatible,
`task_impact_sync` for an approved task delta, `promotion` for a reviewed
isolated contribution, and `repair` for a bounded authority defect. Planning,
Engineering integration, committed Review, Publication, Completion, and Finish consume only
its public routes and reread the stage-applicable Requirements, Design, and
Test authority; unrelated CURRENT advancement does not force a rewrite;
they never read package-private owner state. Architecture inheritance uses only
the public Architecture Baseline locator/version/status.

The two original maintenance Skills load the shared current-knowledge contract
from the installed RDT package. Planning, implementation,
independent Review and promotion consume the applicable complete bodies through
those owners. Their step-local contracts own reading, revision, structural
identity and migration; this workflow adds no duplicate method or new gate.

Each planning cycle chooses exactly one strategy:

- ssot_first;
- delta_first;
- bootstrap_or_repair_docs;
- no_docs_update_needed.

Phase 2 executes the chosen strategy. delta_first integrates durable docs before
local commit. The committed independent Review verifies actual reconciliation;
it does not perform the first integration or edit its frozen candidate.

### External work item and closure

Publication owns each slice's Refs-only PR payload, including an Issue-backed
Delivery targeting the default branch. Delivery Publish and Merge do not close
the source Issue, and Merge yields a Delivery result, not Task Completion.
`guru-review-task-completion` alone reviews the whole accepted scope and
current evidence; incomplete work keeps the same task active. Only its
`completed` exit enters `guru-complete-task-closure`, which owns the exact
source Issue disposition and any separate confirmed close mutation. No-Issue,
reference-only, follow-up and parent dispositions produce `no_mutation`.
`guru-finish-task` then persists the terminal archive; its bookkeeping PR also
has no Issue-closing keyword. Neither PR merge nor archive state substitutes
for Completion or Closure.

### Human artifacts

Before a planning, Phase 2, Branch Review, Delivery, Completion, Closure, or Finish stop, resolve human-authored artifacts:

For an explicitly selected Delivery, pass its actual complete key:

    .trellis/guru-team/scripts/bash/resolve-human-artifacts.sh --json --task <task-path> --delivery-key '<DeliveryKey JSON>'

Show links only for existing `prd.md`, `design.md`, and `implement.md`. Resolve
from that active TaskRef/key through Delivery and Completion. After Finish,
use the actual archive TaskRef and the same explicit DeliveryKey. At a Task-only
stop before a Delivery exists or with no current Delivery, show only the
existing root `prd.md` from the exact TaskRef; do not call the slice resolver
without a key, guess a slice from inventory, fabricate a key, or create an empty
Delivery for presentation. Do not require a fixed table, and do not expose JSON gates, checkpoints, raw agent
reports, payloads, or digests as standard handoff artifacts.

### Interaction and side effects

Load `.trellis/spec/workflow/workflow-contract.md#interaction-budget` before
applying these boundaries; it owns the shared interaction semantics.

- Ask only for missing intent, a material scope or plan choice, new external authority, or one fully displayed side-effect set.
- Consume a matching explicit segment under Interaction Budget. When a reply is required for one current, unique, unambiguous plan, prompt only 确认继续 and accept any clear affirmative reply.
- Automatically consume mapped exits and mapped re-entry routes.
- Authorization exists only in the current dialogue and is never persisted.
- Outside a matching segment keep independent boundaries for new Issues, Task creation/checkout unless explicitly requested, Phase 1 acceptance and activation, Delivery push/PR, Delivery merge, applicable source Issue closure and any other independent external mutation.
- Proceed directly from eligible isolated local pre-review commits to independent Branch Review under §3.4.
- Confirm Finish archive and bookkeeping together with the exact conditional normal Cleanup under §3.7.
- No Skill pass creates permission for a later unrelated side effect.
The confirmation boundary marker IDs below remain static compatibility identifiers;
they do not route to a Finalizer. Current side-effect plans and consumers are
owned by the active Delivery, Closure, Finish and Cleanup Skills above.
<!-- guru-confirmation-boundary: {"id":"issue_creation","profiles":["new_issue"]} -->
<!-- guru-confirmation-boundary: {"id":"workspace_and_task","profiles":["open_issue","new_issue"]} -->
<!-- guru-confirmation-boundary: {"id":"phase_1_plan_review","profiles":["open_issue","new_issue"]} -->
<!-- guru-confirmation-boundary: {"id":"finalizer_side_effect_set","profiles":["open_issue","new_issue"]} -->
<!-- guru-confirmation-boundary: {"id":"expected_head_merge","profiles":["open_issue","new_issue"]} -->

### Platform entry and ownership

Official Trellis owns trellis-start, trellis-continue, trellis-finish-work,
official hooks, agents, runtime agents, bundled skills, and meta references.
The Guru preset does not install or managed-upgrade those paths.

Guru routing is guaranteed by this workflow graph and the installed active
guru-* packages. The only explicit Guru platform entries are the Codex, Claude,
and Cursor guru-finish-work launchers. They read live context and
.trellis/workflow.md, invoke the public graph, and do not depend on package
runtime implementation or package-private artifacts.

## Final Fail-Closed Rule

At every hop, select exactly one Interface-declared exit and exactly one
Interface-declared consumer. If the package, marker, exit, target, projection,
or required live boundary is missing, stale, ambiguous, mismatched, duplicated,
or unknown, stop. Never infer an alternate route from prose, examples, old
artifacts, runtime source, or platform-specific behavior.
This automatic-chain rule preserves the separately requested operation boundary
in [Manual Git/GitHub Operations](#manual-gitgithub-operations).

### Accepted whole-scope change: original stage-owner re-entry

After original Clarify task_scope_requirements_acceptance emits scope_ready2.0,
read current obligations and the exact affected Delivery. The clear-router
retains original source_selection/revision_refs and author-refined scope_action.
For an undelivered retained slice, review actual slice anchors against accepted
scope and invoke original current owner with delivery_scope_revision: planning
→ guru-activate-delivery; checking → guru-review-branch; reviewing → the interrupted
guru-review-branch or guru-publish-task-delivery; publishing → the interrupted
guru-publish-task-delivery or guru-merge-task-delivery. Do not select a reviewing
or publishing owner merely by phase; retain the actual interrupted semantic step.
Each profile takes mode/task_ref/key/scope_ref/source_selection/revision_refs and
its exact completed semantic gate. No stale downstream gate is an entry proof.
For implementing, the existing guru-phase2-implementation-coordinator reviews
the same scope disposition and follows its
public implementation operations in
`.trellis/guru-team/skills/packages/guru-author-task-plan/references/delivery-candidate-operations.md#public-implementation-operations`
with the explicit key and actual reviewed scope_ref, then projects the same
five handoff fields to Author delivery_active_task_scope_change. This remains
within the original implementation step, without another Skill or stage owner.
Output loss re-enters the same owner and recovers public planning scope plus
cleared gate results; it does not manufacture approval or repeat first Activation.
Withdrawal keeps original stop/release entries. Delivered/history-only slices
keep historical facts and are not silently reworked; unmet current obligations
use explicit Creation or whole Completion according to the original judgment.
