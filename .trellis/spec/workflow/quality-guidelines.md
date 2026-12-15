# Workflow Quality Guidelines

## Specialist Review Standards

The standalone `guru-review-change` owner and formal Check/Branch Review read
the same generic method from
`.trellis/guru-team/skills/packages/guru-review-change/references/review-method.md`.
This section owns specialist applicability. Read
[Review Sufficiency](review-sufficiency.md) for the common review rules.
The generic method composes Architecture, current-knowledge and topic SSOTs
from the same complete provider; it does not read Check or Branch Review's
private stage methods. Formal owners retain their stage-specific results and
entry conditions. The independent owner's subagent perspectives remain in its
local contract; formal Check and Branch Review keep their own worker policies.

Within the selected scope and original read order, read the project's adopted
technology stack and applicable requirements, design, implementation and test
standards. Select specialist methods from that evidence and the actual artifact.
A request such as “审核代码” does not itself select a stack, whole-task completion
or a full document suite. Do not generate extra documents merely to review.
The workflow routes independent requests to `guru-review-change`; each owner
retains its local procedure.

Independent implementation review may compare code and tests against an Issue,
requirement or initiative. Review of that source's own content, scope or value
belongs to its existing upstream owner, not `guru-review-change`. Pure product
or technical requirements-document review uses the corresponding specialist
below. A source filename or review verb alone does not select either purpose.

| Applicable object and adopted standard | Existing specialist Skill | Standard owned by that Skill's source |
| --- | --- | --- |
| Completed product requirements with App/Web, API or CLI entry semantics | `requirement-review` | `requirement-doc-standard` |
| Technical requirements covering technical scope, behavior and acceptance | `technical-requirement-review` | That Skill's referenced review rules |
| Backend system overview design and readiness for detailed design | `backend-design-overview-review` | `backend-design-overview-doc-standard` |
| Backend detailed design, including the selected chapter or directory chain | `backend-design-detail-review` | `backend-design-detail-doc-standard` |
| Implementation in a project that actually uses the Go-Guru implementation standard | `backend-implementation-go-guru-review` | `backend-implementation-go-guru-standard` |
| Integration test plan and its detailed-design sources | `integration-test-plan-review` | `integration-test-plan-doc-standard` |

For each applicable specialist, load its actual installed Skill and required
same-source standard and references. Apply its input and scope contract to the
selected artifact. These Skills and their standards are maintained separately
in `guru-ai-guides`; the Guru Team preset does not bundle or install them.
Do not copy their rule bodies into workflow, Guru Skills or this table.
Unmatched projects use their own current applicable review methods. Do not
apply Go-Guru rules to other Go stacks or frontend code, turn a Delivery PRD
into a required full product-document package, or require an integration test
plan for every code review.

Within formal Guru execution, the existing semantic owner retains its entry
preconditions, complete scope, current judgment, normal-scenario qualification,
finding severity, revision route and declared result. It personally reads the
current specialist evidence and affected consumers within its responsibility.
A specialist's pass or a prior-stage report cannot supply Architecture, Check,
Branch Review or Completion pass. A request to judge whole-task completion
still covers every accepted obligation and actual Delivery, including work
that a selected specialist did not inspect.

If an applicable specialist or source cannot be read, state the missing source
and the conclusion it leaves unsupported. Continue the review supported by
available evidence. Block a specific required conclusion only when the
current accepted scope or adopted standard actually requires that missing
evidence; never silently substitute a generic checklist or claim specialist
coverage. Discoverable optional Skills do not become universal prerequisites.

Keep design-document quality, implementation correctness, test-plan quality
and actual test effectiveness distinct. Integration-plan review does not prove
that tests exist, exercise the real entry or dependencies, detect defects, or
have run successfully. Inspect those facts separately when they are within
the requested scope. Report findings with their applicable rule, concrete
trigger, evidence and impact, followed by coverage and unverified boundaries.
Severity follows actual impact and the owning review contract; duplication or
a document/code difference alone is not automatically the highest severity.

## GitHub Channel Regression Gate

Bounded static guards cover current canonical workflow, public Skill, shared
runtime, preset/platform, installed dogfood and public README surfaces. They
reject forbidden GitHub adapter/fallback wording, unbound high-level commands,
and incomplete REST repository endpoints while excluding historical task
archives and unrelated MCP capabilities.

Deterministic fixtures cover the six failure categories, invalid/empty/missing
fields, Issue/PR/comment/label/state/check/review/mergeability/Draft/Ready/
merge/workflow-run/post-merge paths, number/base/head/expected-SHA binding, and
the unchanged `git fetch|push|ls-remote` boundary. Distribution validation also
covers source/installed checks, preset initial/reapply, overlay drift and
sidecars, clean marketplace init/preview/switch, official update/upgrade, and
Antigravity/Claude/Codex/Cursor equality.

Task Commit hook regressions use executable hooks in real temporary Git
repositories, not mocked subprocess assertions. The matrix proves all four
standard commit hooks observe the reviewed parent, exact transaction
index/worktree and message file; pre-ref rejection, message rewrite, extra
tracked/untracked state, rename/delete, stage/unstage and exact-path mutation do
not advance the live branch; post-commit and post-publication failures report a
created commit identity and retain recovery inputs. Tests compare semantic
`mode/blob/stage/path` index entries so stat-cache-only refresh is non-semantic.
The positive matrix includes a parent-tree gitlink plus unrelated
staged/unstaged/untracked state, and both positive and negative paths assert
that transaction worktree registrations and isolated indexes are cleaned up.

Delivery quality evidence distinguishes the reviewed-content identity and
`branch_review_commit` from each Delivery PR/merge result. A merge alone never
passes whole-task Completion or closes the source Issue. Finish evidence binds
the current Closure result, unique archive and separately merged bookkeeping
PR on the target baseline; its success seals the generation for Cleanup. A
bookkeeping PR is not a business Delivery. Report each unverified stage.

## Source-Backed Changes

Every workflow behavior change should update the canonical source and the
surfaces that expose it:

- reusable workflow: `trellis/workflows/guru-team/workflow.md`
- dogfooded active workflow when needed: `.trellis/workflow.md`
- preset overlay entries under `trellis/presets/guru-team/overlays/`
- README docs for installation, upgrade, and daily entrypoints
- companion scripts and schemas when behavior is executable

For `no_task` file-changing behavior, the canonical workflow must invoke
`guru-select-workflow-mode` before normal Intake. Explicit task-free intent
selects bounded task-free semantics directly; execution requires a suitable
linked non-base worktree before the first write. Without explicit intent,
the AI automatically selects high-confidence bounded low-risk work, asks once
only when evidence is insufficient, and selects standard Intake for clearly
complex or high-risk work. Issue presence, file count, paths, and keywords are
not independent classifiers. Same-scope recovery reuses the selection. Scripts
must not classify intent.

Selector `task_free` must invoke semantic `guru-execute-task-free-change`
without adding checkout facts to the selector output. Contract and real-wrapper
evals cover linked non-base suitability, primary/base rejection, same-scope active task,
scope expansion, unrelated worktree, dirty overlap, insufficient position,
automatic re-selection, explicit-choice re-entry, and blocked handling.
Real Agent traces separately prove start, same-chat/new-chat and explicit
no_current_task caller continuation, and automatic/explicit expansion after
native partial edits. Host-prewritten candidates/results prove transport only.
`completed` is valid only when the AI-authored current result includes write-before
suitability, actual edited paths, at least one passed targeted check with no
failed check, and passed post-write scope/risk review. Deterministic runtime may
validate this evidence but may not create it or decide completion. Its public
workflow result contains only edited paths, concise validation results, and
unverified boundaries. Automatic and explicit post-write expansion routes must
prove a real partial edit, the newly discovered scope/risk fact, immediate stop,
remaining target writes not performed, and applicable targeted checks.

When standard Intake is selected, the deterministic base and workspace helpers
remain:

- `.trellis/guru-team/scripts/bash/check-env.sh --json`

The retired `prepare-task.sh` is not installed and is not a current diagnostic.
Phase 1.0 must not leave bare `task.py create` or retired prepare mutation
flags as an active source-checkout path. Current Intake routes through the
declared #434 Issue, TaskId, checkout and branch-binding owners; no retired
`guru-create-task-workspace` result enters Planning.

Search before editing a phrase, command, marker, or config key:

```bash
rg "review-branch|finding|observation|followup-candidate|最终放行审查代理|finish-work|closing keyword|middle_platform_knowledge|guru-team-overlay"
rg "wait-timeout|progress-observed|continue-waiting|supersedes_agent_id|default at least 5 minutes|stale_after_unanswered_status_request|agent-progress.jsonl|long-command wrapper|periodic heartbeat"
```

## Test And Validation Value

Every test and validation gate must serve an explicit requirement, observable
behavior, or actual defect detection. This applies to unit, integration,
contract, static, E2E, CI/CD, deployment and release checks, and validation
requirements proposed by AI during planning, implementation or review. Test,
assertion and coverage counts alone do not establish sufficiency.

1. **Do not prove fixed declarations by comparing them to themselves.** Reject
   constant, config or text assertions added only to lock current content.
   When text or a fixed identifier is an explicit public contract with a real
   consumer, exercise its effect on parsing, routing or delivery; a string
   comparison alone does not prove that behavior.
2. **Do not freeze mutable configuration.** Current ports, addresses, timeouts,
   retry counts, resource limits, model names, versions and switches are not
   hardcoded correct answers. Do not invent permitted ranges, allowlists or
   deployment gates from experience. A legitimate config adjustment alone is
   not a behavior regression and must not require changing fixed-value
   assertions.
3. **Exercise the declared test layer.** Reject tests that only inspect their
   own fixture/mock, copy the implementation to compute an expected result, or
   bypass the tested entry while claiming to verify it. Unit tests may call
   the tested function/module directly and mock external dependencies; they
   must execute the tested logic and observe its result. Module evidence is
   not full-chain proof, and every test need not repeat the full chain.
4. **Require independent value from additional cases.** A new case or parameter
   combination must detect a distinct behavior, boundary or defect. Equivalent
   inputs and repeated assertions of the same fact do not add validation value.
5. **Ground assertions in requirements.** Ask what behavior is checked, through
   which entry its result is observed, and what actual error would fail the
   test. If deleting or breaking the tested functionality would leave the
   test passing, inspect self-proof, excessive mocking or the wrong entry.
   This is an AI review method, not a mandatory mutation-testing gate.
6. **Prove configuration usability by running the appropriate chain.**
   Integration/E2E in an appropriate environment proves that configuration
   supports infrastructure and business operation. CI/CD may run those checks
   and consume their results; config-value comparisons cannot replace that
   proof. Do not add environment-config verification gates to business code.
7. **Use the existing semantic owners.** Planning, Phase 2 Check and Branch
   Review judge necessity and effectiveness from requirements and test content.
   Scripts execute checks and report objective results; they do not judge
   sufficiency from counts, keywords or fixed values. Do not add per-test
   rationale files, scores, registries or proof artifacts for this policy.

Fixed expected results remain valid when required by behavior, such as a
calculation for given inputs or a protocol-defined status code. Distinguish
those results from values merely chosen by the current implementation or
configuration; calling a check a contract test does not make an implementation
detail public. Apply this policy within the current accepted scope and the
validation ownership below; it does not require historical test cleanup across
business repositories or a new full-chain gate for every change.

### Responsibility boundary, minimal evidence and later reviews

Apply this method within every original writing and review owner's current
scope, including requirements, solution, Architecture, Planning Approval,
implementation, Check, independent review, Branch Review, Publication and
Completion. Workflow or standalone mode, a different Agent, session recovery,
another review round and draft provenance create no exemption. Issue-specific
authoring, creation and body revisions use the complete original Issue content
method from the same provider. Its source locator is
`trellis/skills/guru-team/packages/guru-clarify-requirements/references/issue-content.md`;
after installation its locator is
`.trellis/guru-team/skills/packages/guru-clarify-requirements/references/issue-content.md`.

Determine the accepted goals, actual consumers, the Issue's independently
deliverable responsibility and responsibilities outside it. Choose the
outermost effective observation surface **inside that boundary**. A result may
be an API, CLI, workflow, document, code, configuration, protocol or data state;
it need not be an end-user interface or a production business outcome. Consumer
perspective identifies the promised contract; it does not require running the
real consumer. Different promised entries need only their necessary differences.
Do not use a coarse outer result to omit an explicit internal promise.

Stop at that responsibility boundary. The existence of callers, downstream
dependencies or a final business use does not authorize consumer integration,
E2E, production adoption or joint acceptance. Missing consumer adoption or E2E
alone is neither a provider defect nor a completion prerequisite. Defensive
confidence, general risk or a desire for complete coverage supplies no authority.
Keep cross-component proof only when an effective requirement includes joint
delivery, or a current promise itself needs that integration to be proved.
Identify that promise and the actual gap in boundary-local evidence; an untested
call chain is not a gap by itself. Use the smallest sufficient check. Substitutes
may isolate dependencies outside the declared boundary, but must not manufacture
the result that the tested component itself must produce or omit real dependencies
needed to prove its own contract.

Treat service-version deployment, shared-test environment deployment,
target-environment execution and business publish/config operations as distinct
responsibilities. Ordinary work does not default to a per-change shared-test
deployment. Require target- or shared-environment evidence only when effective
authority explicitly promises it or only that environment can establish the
required contract, and retain the exact environment and unverified boundary in
that result. A business operation named publish, config or sync does not by
itself create a service deployment obligation. Conversely, minimal evidence
cannot delete an explicit target-environment promise, and deployment success
cannot substitute for a component contract that the deployment does not
exercise.

Distinguish delivery results from supporting evidence and unsupported expansion.
Unit, integration, E2E and joint checks are alternative evidence methods, not a
fixed stack of required acceptance layers. When effective outer evidence already
proves a promise, do not reproduce it at every internal layer. Add a targeted
internal check only for an explicit condition that the existing evidence cannot
prove; it supports the same acceptance rather than creating another layer.
Require independent defect-detection value from additional verification. Test
counts, coverage percentages and customary layer checklists supply no obligation.
Reuse evidence whose object/version, conditions, path and conclusion remain
applicable. A stage, reviewer, session or confidence change alone does not require
rerunning it. Each original owner still judges its current sufficiency.

Before adding, restoring or strengthening any verification or acceptance
obligation, compare current effective authority, supported behavior, responsibility,
existing acceptance and applicable evidence. Establish the current promise or
actual defect, the uncovered condition and the necessity of the smallest addition.
Design, test and review records cannot authorize new requirements by themselves.
If that basis is absent, remove the candidate before this round's output; do not
emit it as a blocking Finding, rework, risk, dependency, mandatory follow-up or
gate. Do not move it to another stage or restore it under a different name.
Remove unsupported or duplicate obligations together with their derived tests
and blocking consequences, rather than requesting repeated scope expansion.
Keep real original-scope omissions, implementation defects, invalid evidence and
explicit safety or compatibility promises; repair or supplement only their actual
gaps. A real scope change returns to original Clarify. These judgments use the
existing owner and conversation, not a new gate, proof table or evidence ledger.

### Behavior, evidence and experiment selection

Derive assertions from the conditions, actions and observable results required
by current requirements, design contracts or confirmed defects. Include API,
Biz, tool, runtime and resource behavior when the contract requires it. Current
implementation structure, output or fixture behavior cannot independently
define the correct answer. Choose a test layer sufficient to observe the
required behavior; device validation proves the parts that depend on the device.

Select test-first or implementation-first work from behavior clarity, risk,
environment and validation cost. Neither order is universal. A red/green
sequence is not itself a delivery condition; simple, inexpensive behavior tests
may still use test-first development. Adopt existing tests and verifiable
engineering facts when they remain applicable under the shared applicability
rules. Fill actual coverage gaps; a stage or executor change alone does not
require repeating an applicable experiment.

When a sequence of caller actions is part of the accepted delivery, choose the
smallest supported normal journey that reaches its required observable result
through the relevant handoffs. If the entry can run and its dependencies are
ready, Author puts that journey before additional parameter coverage in the
existing implementation plan. Implement obtains its result before adding
parameter cases with independent detection value. A high risk lower layer
can receive an earlier targeted check. If a single function, API or CLI is
sufficient to observe the promised behavior, use that level. Use a device or
a wider chain only for behavior that needs it within the accepted boundary.

If an entry or dependency is unavailable, continue independent work and
record what could not run and which conclusion is affected. After the journey
passes, complete the necessary acceptance and affected regression checks. Use
the existing validation body to record the necessary coverage, checks that
need repeating, failures and checks that did not run. Preserve earlier observations
with their original meaning.

Distinguish durable behavior/regression tests from temporary diagnostic
experiments. Durable tests continue to detect contract violations. A diagnostic
experiment answers a specific current question and stops when its result
supports the next judgment; not every hypothesis becomes a permanent case.
Duplicate coverage needs independent defect-detection value. Reuse of test
infrastructure depends on its current direct consumers and maintenance cost.

Causal and counterfactual basis may come from existing valid observations,
code/state-transition analysis or controlled experiments. Original failure,
change analysis and post-change observations support the causal judgment at
their applicable stages. Do not universally require an old implementation to
fail, an isolated rollback, or repeated red/green cycles. This does not remove
necessary causal evidence or prohibit an old-version comparison.

For an additional diagnostic/counterfactual experiment beyond the selected
validation set, name the unresolved question that existing evidence cannot
answer, the result to observe, and how it affects repair selection or acceptance.
For example, the cause may remain unknown, a competing explanation may remain,
or a new regression test may not reach the original defect. State this in the
existing conversation or validation body; add no per-test rationale file,
approval field or proof table. Required behavior acceptance and affected
regressions still follow the current contract and do not first require a
competing explanation or a new justification for each planned check. Stop the
particular verification when the evidence is sufficient. Coordinators, reviewers
and workers must narrow a customary “red → fix → green → rollback → red” demand
when it has no concrete evidence gap, while retaining necessary validation.

Existing failure logs do not automatically prove a new regression test effective.
If defect reach remains in doubt, first inspect its actual entry, branch and
result observation under the declared-boundary method below. If that resolves
the doubt, stop that inquiry. Otherwise select a bounded comparison of the same
test against the old implementation, or another bounded check that establishes
detection of the same defect. State the remaining question; without reach
basis, do not claim test effectiveness.

### Acceptance evidence for adopted user-visible design

Apply this section only when the current Delivery adopts a design that
constrains its user-visible result. Use the adopted source and the extent of
adoption established by current requirements or project rules. A reference
used only for inspiration does not set acceptance criteria. Use project rules
for design-specific tolerances, environments and evidence formats.

In the existing plan, identify the adopted source and applicable revision or
state. For each adopted constraint, state what to observe on the delivery
candidate and under which conditions to compare it with the source. Choose
evidence that can show the required result: for example, comparable output
states for static appearance or an executed interaction that shows the
required sequence and feedback. Plan only the comparisons needed for the
adopted constraints.

In the existing Check and Delivery reviews, identify the current candidate
and inspect its actual output. Require a comparison that a reviewer can check
against the adopted source under conditions equivalent for the claim, such as
the same content, visible state and display conditions for a like-for-like
appearance claim. For required motion or interaction, observe the relevant
trigger, progression and result in an execution of the candidate. A still
image or a description of intended behavior does not establish that sequence.
A passing functional test with mocked dependencies can prove the business
behavior it observes. It cannot substitute for observing the user-visible
result that the adopted design constrains.

Report a demonstrated mismatch separately from missing or inconclusive
evidence. For a mismatch, identify the expected and observed results. For an
evidence gap, identify the claim that remains unverified and the observation
needed to judge it. Neither supports passing the affected design criterion.
Keep independently verified functional results and use the original owner's
existing results and routes for any correction or evidence work.

### Project behavior verification and maintenance

Use this method when the accepted work establishes or maintains a repeatable
way to verify project behavior. Planning selects the required behavior and
evidence boundary, implementation runs the method, and the original review
owner judges whether the observations support the claim. This method adds no
Skill, lifecycle stage or mandatory device test.

Read the project's actual launch commands, dependency and data setup, existing
verification scripts, and user or caller entries before choosing a harness.
Reuse an existing method when it reaches the required behavior. Fill an actual
coverage gap in the project's existing documentation or local skill convention;
do not build a second feature registry or prescribe a new folder for every
project. A CLI, API or library uses its real caller entry without adding a UI.

Make the selected method executable by the next agent. State the exact launch
and teardown commands, required data or credentials by their safe configuration
names, and the observation that proves the chosen journey is ready to use.
A listening process or successful dependency health check alone does not prove
that the journey's required initialization, data or authentication is ready.
Name the real operation, input and independent expected result, including
required file, persisted-state or external side effects. Reuse stable selectors
or commands from the project instead of inventing a convenient internal entry.
Keep direct-module, substitute and real-entry evidence at their actual layers.

State what evidence to capture and where the next owner can read it. Follow the
selected method through one applicable normal journey before treating the new
or revised method as delivered. Capture the operation and its observed result;
the existence of a method file, a final screenshot or an agent's summary does
not establish execution. If setup or a required dependency is unavailable,
report that gap and the unverified behavior rather than claiming success.
Keep target-behavior failures distinct from setup failures and valid expected
error results under Failure attribution and infrastructure limits below.

Clean up only instances and temporary data created by this run. Identify them
by their actual handles or paths, not a broad process name or a shared data
directory. Tear down failed attempts too. Keep the method and its evidence
outside disposable run data, then verify that the evidence remains readable
after cleanup. Driving the project and observing side effects retain its
existing permission and external-write boundaries; a verification request
does not grant an otherwise missing side effect.

The method identifies the behavior and code or command entry it covers.
When that behavior or entry changes, compare the method with the new caller
path, update the affected instructions, and rerun the affected journey. Keep
still-applicable coverage and results. A different executor or stage alone
does not require another run. Reviewers check the current method, real entry
and retained observations together; an unexecuted update remains unverified.

### Acceptance samples and scenario batches

Apply the sample checks to acceptance that depends on real inputs. Apply the
batch rules to related scenarios that use an existing suite or supported
filter. These rules also apply when the verification entry stays unchanged.

For acceptance that depends on a real environment, planning identifies the
business samples, configuration and authentication needed to trigger the
required behavior and the result to observe. Before running that acceptance,
implementation inspects the configuration, data and authentication the
candidate actually consumes. Check that the inputs can trigger the required
behavior. Service health and page content alone do not establish that. For example, empty success-media configuration cannot trigger its
animation, and a terminal first page cannot prove a cross-page journey. A known
media address alone does not establish usable media; apply the declared test
boundary method below for the relevant component and build.

If the target environment lacks a required sample or condition, stop only the
acceptance that depends on it. Record the gap, the behavior left unverified
and the condition for resuming it in the existing validation result. If the
input is available but the candidate loses or mishandles it, investigate the
candidate under the existing defect attribution rules. Mock results only
support the layer they exercised. Repeated builds, clicks or scrolling cannot fill
that input gap. Check existing Mock evidence against the current candidate,
environment or device conditions, build parameters and covered behavior. Adopt
still-applicable results without rerunning them; retain their actual evidence
layer. If no applicable result exists, keep that behavior unverified. Continue
independent work through its actual verification entry, rather than only listing
future commands. When the missing condition becomes available or changes,
verify the affected behavior. External configuration and data changes retain
their original permission boundaries.

Run related scenarios with the same candidate, device conditions and build
parameters as one batch through the project's existing suite or supported
filter. Planning identifies the applicable batches. Implementation checks the
actual conditions before each run. Keep scenarios with different necessary
conditions separate, such as Mock versus real service or ordinary versus
low-memory device behavior. Compare the selected cases, executed operations
and observed results with the intended batch. Zero matching cases leave the
batch unverified, even when the command exits successfully. Retain that result, correct the selection against the existing
suite and judge the cases that actually run. Batch execution must preserve
interaction, error and complete acceptance coverage. After a change, rerun only
the affected parts and fill actual evidence gaps; keep applicable prior results.

### Real Agent method comparison

Use a comparison when the accepted work evaluates how a workflow or Skill
change affects Agent behavior. The original owner states the concrete question
and fixes the task material, evaluation criteria and actual method versions
before execution. Choose a supported normal scenario that can expose the
method difference. Keep both variants' project starting state and user request
the same. Prefer the same model and execution settings, and report any
environment or setting difference that limits the comparison. Do not introduce
a model default or fixed run count through this method.

Separate execution material from host evaluation material. Each executing Agent
receives the ordinary task and its assigned method, but not the evaluation
criteria, expected answer, the other output, or labels that identify a preferred
variant. Use independent project copies and neutral directory and variant names
so one execution does not consume the other execution's changes or results.
The assigned method itself remains visible because applying it is the behavior
under evaluation. Freeze the criteria instead of changing them after seeing
which variant performs better.

Reuse the existing native Agent entry, runner and fact collector when they can
execute the selected material without exposing host expectations. Otherwise
use the project's supported native execution and existing capture approach;
do not expand a runner protocol merely to host this comparison. Tools execute
the supplied inputs and retain actual outputs, tool records and exit facts.
They do not infer semantic success from a phrase, score or Agent self-report.
Retain the minimum material, method revision, execution settings and raw results
that the original reviewer needs to reproduce or inspect the comparison.
Keep secrets, private business data and authorization information out of those
materials and results.

The evaluator first reads the real outputs and tool records under neutral
variant labels, without the mapping to current or candidate method. It judges
them against the fixed criteria before the original owner reveals the mapping
and explains the outcome. The original owner cross-checks that judgment against
the task, actual actions and resulting artifacts. Report observed improvements,
regressions and unverified behavior; agreement between Agents or a green tool
exit alone cannot establish the conclusion.

Preserve failed runs and distinguish unavailable setup, unexecuted behavior and
an observed target-behavior failure. A corrected setup may start another run,
but it does not replace the earlier failure or make the two environments equal.
Stop when the evidence answers the stated question. Add an experiment only for
a concrete remaining question that affects the decision, under Behavior,
evidence and experiment selection above. A small comparison supports its
observed cases, not a general claim of better quality, lower elapsed time or
lower token cost. Neither comparison execution nor its result adds a gate to
every task or replaces the original owner's formal review and delivery result.

### Failure attribution and infrastructure limits

A failure used as a defect comparison must reach the declared behavior and fail
because it violates an independent behavioral expectation. Compilation,
dependency, fixture, assembly or unreached-path failures cannot stand for that
product defect. “Expected exception was not raised” does not establish that the
product raised that exception. A passing test of required error, rejection or
cancellation behavior remains valid behavior evidence; an expected error result
does not make the test red. Do not change the business assertion to manufacture
a pass.

When test infrastructure repeatedly fails, reassess the reproduction method.
Choose infrastructure repair, a direct observation that answers the same
question, or an explicit evidence gap. Do not indefinitely turn infrastructure
repair into a business prerequisite. A retained gap does not pass the acceptance
that depends on it, and cost alone does not waive contract-required validation.

Assign every acceptance failure to one of three responsibilities:

- **Required acceptance failure**: the current Delivery is incomplete. Return
  the defect to its original repair owner and re-verify it on a new build.
- **Independently deferrable item**: route it through the original
  `guru-clarify-requirements` owner into a subsequent Delivery or follow-up
  Issue while retaining whole-Task responsibility.
- **Missing environment or precondition**: record the check as unverified and
  state the missing condition. Any acceptance criterion that depends on that
  condition cannot pass.

Keep verification causality-driven. When the build, inputs and environment are
unchanged and there is no new diagnostic hypothesis or observation goal, do not
rerun the same failing case. Inspect existing logs and observations first to
locate the cause, and do not hastily inject diagnostic edits into product code
after a single environment glitch or timeout. Do not add fixed rerun budgets,
polling delay ladders or stack-specific infrastructure pre-check fallbacks.

If an acceptance failure still cannot be classified after inspecting existing
logs and observations, treat it as a possible product defect, return it to its
original owner for bounded diagnosis, and state the expected effort. Real fixes
to test-infrastructure mechanisms themselves retain their applicable
correctness and root-cause judgment rather than being exempt by file path.

### Declared test boundary and formal path

First identify the behavior and boundary the test claims to exercise. Compare
its actual entry, context, configuration, dependencies, persisted state, branch
conditions and result observation with the affected formal path. A real database,
a test name or a green result does not establish that a required branch ran.
Explain a material difference and limit the claim to the behavior actually
exercised. Apply the shared
[engineering-fact applicability rules](workflow-contract.md#candidate-applicability-and-coverage)
when adopting earlier results after entry, default-path or enablement changes.

Trace the entry the test actually executes to the result it actually observes.
If a test calls the handler directly, its result supports the handler's
behavior. Evidence for a gesture, menu or other supported entry must reach that
entry. If a test observes an asynchronous operation being accepted, follow its
completion to the usable result when the claim includes that result.

Compare a substitute with the real adapter for the behavior the claim depends
on. Check only relevant differences, such as object identity, asynchronous
completion, restoration from persisted state, address updates, caching or
decoding. Reusing the same object in memory can prove local edits. A claim
about restoration needs evidence that the reader reconstructs the expected
state from persistence.
A known resource address establishes location. A claim about usable media
also needs evidence that the relevant component can decode it.

Choose inputs from the accepted support range and use the relevant component
in the actual delivery build. Cover differences in that range that can
change the outcome. For media, a container can hold different codecs. A sample
supports the codec combination it exercised on that build. Verify other
material combinations with evidence applicable to them. If the build or its
support is unknown, state which claim remains open and have the original
responsible owner verify it. The original reviewer judges sufficiency from
observed facts.

Fixtures may establish state that must already exist before the declared
boundary, and substitutes may isolate dependencies outside it. For example, a
reader test may seed a valid completed record and prove that reader; it does
not thereby prove that a changed producer creates that record. If a fixture
produces a result that the code inside the declared boundary should produce,
repairs that code's output, or skips a condition needed to reach its branch,
downstream green assertions cannot prove that boundary. Inspect the actual
setup, call and observation rather than inferring coverage from fixture labels.
Valid local evidence remains useful within its scope; this method adds no
universal E2E requirement, per-test proof file or new review stage.

For stage-result changes, the original `guru-check-task` contract owns review
of current behavior, guidance and assertions after a real restriction ends.
The original Publication and Completion Skills own applicable result
dimensions, evidence gaps and claims. Read those methods within their existing
scope; this guideline adds no new gate or evidence schema.

## Validation Scope Ownership

For the standalone Issue orchestrators, validate the instruction-only interface,
source/installed discovery, explicit invocation metadata, Codex-only projection,
reapply and drift. Independently execute the package's synthetic forward cases
without live child, GitHub or heartbeat side effects. Distinguish that semantic
evaluation from mechanical packaging checks. Neither proves a live orchestration
run or the full platform upgrade/Release matrix.

Every Issue and task must use the smallest reliable validation set that proves
its own accepted scope. Validation ownership is split as follows:

- An ordinary feature, bug, governance, workflow, preset, overlay, or companion-
  script Issue runs targeted checks for the changed package/runtime and the
  relevant canonical, dogfood, installed, declared-platform, reapply, drift,
  sidecar, and mode surfaces. It does not run the full multi-platform Throwaway
  installer matrix.
- When an ordinary Issue changes installer, workflow, preset, or overlay
  behavior and its accepted scope directly requires clean current-version
  installation proof, it may run one representative clean throwaway. That
  focused proof is not the full matrix and does not inherit upgrade or release
  ownership.
- Only a dedicated cumulative compatibility, Trellis upgrade/update, or Release
  Gate Issue runs the full multi-platform Throwaway installer matrix. The live
  accepted Issue contract defines its declared platforms and the applicable
  clean, existing-project, update, reapply, workflow-switch, and release-candidate
  variants.
- A more specific live accepted Issue contract remains authoritative for that
  Issue. An ordinary Issue or task must not self-expand into the full matrix;
  deferred matrix coverage belongs to its dedicated owner and is reported as an
  explicit unverified boundary rather than an ordinary-task failure.

### Reviewed Content Cross-Package Acceptance

Changes to the reviewed-content identity contract require one real Git fixture
at one exact `HEAD` that calls the production package wrappers for Branch
Review, Publication and Merge. The test obtains identities
from wrapper output or normal owner/checker flow and compares those observed
values; it must not copy an expected digest, import a test-only algorithm, or
replace a wrapper call with a direct package-local helper test.

The acceptance fixture covers the positive same-HEAD result, excluded
metadata-only changes, included path/mode/oid drift, independent base/range/
ancestry failure, a schema 5.0 or older Branch Review checkpoint becoming stale,
and fresh Branch Review re-entry. Algorithm, ordering, and exclusion details remain
owned only by `data-contracts.md#reviewed-content-identity`.

For an ordinary workflow-defect Issue, this cross-package acceptance runs with
the relevant package/runtime, canonical/dogfood/installed, declared-platform,
preset-reapply, ownership, drift, sidecar, and executable-mode checks required
by its accepted scope. It does not expand into the complete multi-platform
Throwaway installer matrix; that unrun matrix is reported explicitly.

## Delivery API candidate validation (#531)

Validate against the exact reviewed upstream candidate/API and the same Guru
candidate, using the actual installed public modules and declared owner wrappers.
D1 integration and D2 legacy cutover have different prerequisites; a refusal
before application is a preserved-install diagnostic, never migration success.
Follow [MIGRATION-531.md](task-delivery-migration.md) and the issue-owned Test evidence.

A fresh public Check writes lifecycle metadata in task.json. Judge clean committed
re-entry on the actual business candidate and committed stable Task identity/source
plus per-Delivery Planning, not byte equality of current gate slots to HEAD.
Fresh applicable Check and first independent complete-range Review remain required.
No empty/repeated commit or broad exclusion of Planning/business content is allowed.

Validate canonical, dogfood, representative installed/native, declared platform
projection and reapply/drift. Cover same-Delivery rework/exit, multi-Delivery,
transaction output-loss/history, Task-only Completion/closeout and the three legacy
#149/#444/#155 shapes. Missing upstream migration blocks its dependent old-install
scenarios only. Local contract tests, real GitHub success, joint acceptance and
original business recovery are different evidence layers. Full Release matrix
ownership remains unchanged.

## Required Checks

### Official Source-Repository Dogfood Projection

When a source-lock change alters official task scripts or bundled platform
entries, run `verify_dogfood_upstream_projection.py --repo-root . --fork-source
<exact-built-fork-checkout> --json` and
`test_verify_dogfood_upstream_projection.py`. The validator must compare actual
dogfood files with the locked Fork's official template collectors and official
hash function, including `.template-hashes.json` and the generated `.version`.
Guru-managed overlay drift alone does not prove official scripts are current.
The tests exercise the real dogfood Issue/no-Issue create, list/context and
retired-argument refusal without substituting an externally supplied task CLI.

This is a source-repository projection gate. It does not install a compatibility
adapter, rewrite historical tasks/workspaces, or establish an old-install
upgrade path. Editable platform config stays with its merge owner; custom Guru
workflow and overlays stay with their managed owners. Refresh `.version` only
after regenerating the official projection, never to bypass the Fork's
old-install guard. Report representative clean installation and the unrun
remote marketplace/upgrade/Release matrix as distinct validation boundaries.

## Python Syntax Check

For routine source-repository syntax checks, run the following command. It
covers Guru runtime and package Python files, including their tests, and the
preset installer. It reads source bytes and compiles them in memory without
executing the checked modules. A syntax error fails the command and reports
the file and reason.

```bash
python3 -B - <<'PY'
from pathlib import Path

roots = (Path("trellis/skills/guru-team/runtime"), Path("trellis/skills/guru-team/packages"))
paths = sorted(
    path for root in roots for path in root.rglob("*.py")
    if path.is_file() and not path.is_symlink()
)
paths.append(Path("trellis/presets/guru-team/scripts/python/apply_guru_team_trellis_preset.py"))
for path in paths:
    compile(path.read_bytes(), str(path), "exec", dont_inherit=True)
print(f"Syntax checked {len(paths)} Guru Python files.")
PY
```

Check other changed Guru Python files with the same in-memory operation.
Keep the selection within Guru-owned product paths. Routine checks must not
use `py_compile` or `compileall`: those explicit compilation tools write
bytecode even with `-B` or `PYTHONDONTWRITEBYTECODE=1`. Only bytecode-specific
regressions may use them in isolated temporary directories. Do not delete or
modify existing caches to make a routine check pass.

Use the syntax check above and these checks before committing workflow or preset changes:

```bash
python3 -m json.tool trellis/index.json
bash -n trellis/workflows/guru-team/scripts/bash/*.sh trellis/presets/guru-team/scripts/bash/*.sh
python3 ./.trellis/scripts/task.py validate <task-dir>
trellis/workflows/guru-team/scripts/bash/check-commit-messages.sh --json --task <task-dir>
trellis/workflows/guru-team/scripts/bash/check-commit-messages.sh --json --candidate-artifact <task-commit-plan>
trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh
git diff --check
```

Add targeted script invocations when changing phase parsing, intake, review,
finish, publish, installer behavior, or source-repo dogfood overlay sync.

For versioned public Skill I/O, the test matrix validates the current Interface
1.4/1.5 and registry 1.4 schemas. One mixed test-only registry contains
structured semantic 1.4 and scalar deterministic 1.4 packages in the same run.
Tests cover discriminator/`oneOf`, every per-exit schema/example,
every output field's direct consumer use, Skill/workflow/stop consumers,
self-reentry, `direct|select|rename|normalize` projection, and public/private
schema-id and schema-path disjointness. Skill consumers prove target-owned
`skill_input`, exact active-registry target interface path, and exact target
interface identity. Structured workflow and stop consumers prove both
interface-schema and runtime enforcement of canonical `consumers/workflow/`
and `consumers/stop/` owner roots; negative cases cover a
producer output locator, the other consumer root, and non-normalized path
spellings. Both canonical structured roots pass, while the zero-payload stop
retains its schema-free form. Non-`direct` projections and `direct` projections into
`scalar_cli` prove required-source totality and all-valid-output compatibility,
including a normalizer counterexample that passes the producer schema but fails after
normalization when the proof constraint is removed. The stop case proves
`zero_payload` with only routing
`exit_id` and an empty `select`; negative cases reject extra stop payload and
empty `select` for non-zero consumers. Aggregate branches bind the exact
ordered profile schema references, discriminator fields are required constants,
and scalar examples prove ordered flags, declared value types, binding order,
and public-input/invocation argv equality.

For current Intake, run the Interface 1.4 matrix over the live
`guru-review-change-request:ready` target-kind projection, independent
`guru-create-issue`, and `guru-create-task` owners rather than only a
representative fixture. The six-package/23-exit Workspace graph is pinned-old
history, not a current activation gate. Every
structurally distinct input profile/signature must have an
executable public invocation probe, every exit/profile must have a non-empty
current eval case binding, and all output fields must resolve to direct consumer
use pointers. Negative tests must reject missing/extra/duplicate/renamed/unknown
current-contract entries, any partially updated Intake graph, stale consumer
profiles,
unconsumed/private fields, unsupported projections, and wrapper-local logic.
Real public-invocation probes must also reject missing owner locators,
checker-failed owner results, and public-input/owner mode or fixed-profile
mismatches. They prove repo-relative caller input works, route selection comes
from the checker-passed owner result, task `created` cannot be serialized
from an example or unchecked executor result, and output examples are not read
as production serializer input. The live registry and current package graph are
the complete source, schema, example, eval, and fixture inventory.

Validate `production-current-v5` as the sole current manifest: exactly four
packages, 22 profiles, 15 exits, current output schema ids, three authoring-seed
edges, private artifact ids, examples, the 160-case/5-invocation production
control, and eval case bindings. Versioned v2/v3/v4 files are immutable legacy
assets and are not alternate current selectors, input projectors, or fixtures.
Then validate the current package closure
at 38 active Skills, 187 external exits, and 114 commands, while the integrated business
workflow projection is 36 invokes and 180 exits. Derive workflow and stop target
cardinalities from the current registry and Interface declarations. The older
32/142/102 and 22/98 counts are pinned-old, not alternate current selectors.
Negative tests cover missing, extra,
duplicate, renamed, case-mismatched, unknown, or non-current entries; missing
profile/output/consumer/projection assets; private or unconsumed output fields;
invalid discriminator unions; absolute paths; and partial Intake/production
activation. Every manifest and declared asset must pass the same current-contract
validation.

Every production profile and exit executes the real package wrapper through
the shared adapter. The runner validates the actual exit schema before
comparing `expected_exit`; expected values never enter owner construction or
route selection. Commit `committed` evals validate the exact projection into
the active `guru-review-branch` package and dispatch Branch Review through that
closed loop. Existing
commit transaction tests remain mandatory because the new candidate builder is
not authorization to replace or weaken the executor.

The package graph's complete target-owned `skill_input_authoring_seed` handoff
set is declared by `public_contracts.consumer_inputs` in each active registry
package's `interface.json`. These edges have positive partition/projection probes and negative
overlap, overwrite, missing, extra, unknown, private-lookup,
runtime-semantic-reconstruction, and unsupported fifth-operation fixtures. Each positive
probe independently validates seed and authoring example keys, proves disjoint
union equals the complete target required set, performs a no-overwrite merge,
and validates the merged target input before invoking the real consumer wrapper.
No other edge may declare this consumer kind.

Scalar probes cover both explicit and omitted optional arguments. Omission is
accepted only for `required=false`, preserves declared order, and reaches the
same formal owner resolver; missing required, repeated, unknown, or out-of-order
flags fail. Clarification probes cover the active-task-only null-disposition to
`retained` projection plus initial/standalone null negative cases.

Fresh install and current-manifest update verification must each cover the normal
chain plus refresh/re-entry, stop, retarget, content-changed, issue-only
initial/recovery, and workspace/task initial/recovery families. After `trellis
update` and preset reapply, source, installed, workflow-marker, extension,
manifest, package corpus, and selected-platform byte identities must still
match; `.new`/`.bak` sidecars and mixed activation are blocking. Existing active
tasks re-enter through owner public profiles, while archive fixtures prove
archived artifact bytes are read-only.

Normal Agent transcript and eval trace assertions are separate evidence. Both
must show public-wrapper-only invocation, no Agent read/import of private runtime,
and no normal-package load of `evals/**`. Eval coverage extends the existing #147
schema, runner, adapter protocol, and evidence contract only through the closed
execution-mode and exact applicable-case identity rules below; grader policy is
unchanged.

Production `post_owner` semantic eval probes require an explicit repo-local
owner-result locator whose existing checker passes current facts.
`semantic_authoring` probes instead stage public input and permitted evidence,
then require the contract-designated Agent to author the call-local owner-result
envelope and invoke the formal wrapper without a host-prepared result. Full runs
execute every adapter-neutral `post_owner` case and only adapter-matching
`semantic_authoring` cases, with exact declared-applicable/actual case identity
before aggregation. Both modes assert that neither adapter request nor native
request contains `expected_exit`, that actual exit selects the output schema,
and that shared executes the packaged native runtime. Codex `post_owner` runs
from the installed runtime's trusted Git root; Codex `semantic_authoring` runs
from its repo-external isolated model root with `--skip-git-repo-check`.
Claude uses its supported non-interactive protocol, and missing Cursor
authentication returns `unsupported` without entering an interactive session.

Phase 2 native authoring coverage requires both a clean case and a case with a
reproducible current-scope finding. Review the actual Agent transcript for the
complete nine-dimension judgment, authority and verification evidence, result
authorship, and original recorder/checker/wrapper order. The finding case must
return `implementation_required`; semantic authoring never means forcing
`passed`. Host-staged Phase 2 results, example result copies, fake native CLIs,
keyword assertions, or prefilled semantic grading cannot prove this behavior.
Keep actual native execution, deterministic routing, source/installed parity,
and release-matrix evidence separate. Missing native capability stays explicitly
unverified and does not erase the required proof.

Source validation must execute representative package wrappers and revalidate
their single typed-exit stdout. Negative cases cover missing exit schema or
example, missing or non-constant exit identity, unknown public I/O fields,
nullable mega-output authoring, unconsumed field, a stale same-id Skill
interface locator, a direct consumer schema or scalar domain that is narrower
than its producer schema, duplicate projection targets, missing
consumer input, private-field projection, unknown/semantic projection
operation, runtime-source import, comment/dead-code/local-output wrapper
impersonation, invalid current interface identity, unexpected registry state,
and planned package install.
Schema mutation cases must prove the recursive Draft 2020-12-compatible closed
subset rejects an otherwise valid but unsupported `patternProperties`, a nested
unsupported keyword, a malformed supported-keyword value, a boolean schema
node, a nested `$id` resource boundary, an unsafe/unresolved/remote/recursive
ref, an invalid regex, and an unsupported format. Existing
`allOf`/`if`/`then`, `oneOf`, nested `properties`, and canonical package-local
profile refs remain passing coverage; an accepted keyword must never be silently
ignored by instance validation.
Portable-pattern tests must exercise the exact grammar from
`skill-package-contract.md`, including unanchored and anchored literals,
capturing/non-capturing groups, alternation, negative lookahead, character
classes/ranges/negation, every quantifier form, syntax/control/ASCII `\\u`
escapes, and `\\s|\\S`. Grammar negatives must reject Python-only groups and
anchors, `\\d|\\D|\\w|\\W`, Unicode properties or non-ASCII source/escape
values, unsupported assertions/groups, backreferences, invalid classes, and
malformed, descending, overlong, lazy, possessive, misplaced, or repeated
quantifiers. Instance regressions must prove strict `$` rejection of a trailing
newline, dot rejection of all four ECMA line terminators while accepting one
astral code point in Unicode mode, and the exact ECMA whitespace domain,
including acceptance of `U+00A0` and rejection of Python-only `U+001C` and
`U+0085`. Astral regressions must separately cover zero-width matches before,
inside, and after a surrogate pair; negative lookahead, anchors, alternation,
empty alternatives, and nullable quantifiers at those positions; and the rule
that `.`, `\\S`, and negated classes consume a valid pair as one code point and
cannot start at its interior low surrogate. Isolated-surrogate regressions must
cover high and low surrogates standalone and on both sides of a BMP code unit,
plus `.`, `\\S`, negated classes, anchors, quantifiers, nullable paths, and
backtracking. The generated value set must include the seven surrogate edge
values: isolated high and low alone, each before and after a BMP value, and one
valid pair. Its JSON transport must preserve isolated surrogates as escapes.
A deterministic generated set of accepted patterns must be compared across
astral, isolated-surrogate, BMP, line-terminator, and mixed values. The full
legal matching matrix must be compared with an independent Node
`new RegExp(pattern, "u").test(value)` run; a Python-only expected-value table
is insufficient.
Strict-JSON cases must cover `NaN`, `Infinity`, `-Infinity`, and numeric overflow
at static schema/example, package-local ref, workflow marker, invocation stdout,
in-memory schema/instance, and public serialization boundaries. Supported-format
cases must accept RFC 3339 lowercase `t`/`z`, valid calendar/offset values and a
valid leap-second boundary, including the year `0000` domain, while rejecting
invalid dates, clocks, offsets, and leap-second positions; RFC 3986 URI cases
must cover ordinary hierarchical and opaque schemes, case-insensitive IPvFuture
`v`, malformed/missing schemes, whitespace/control characters, percent
encoding, authority, and ports.
Discovery tests cover stable help, the current Interface 1.4 contract, unknown
skill, version mismatch, missing asset, installed drift, and stable
`code`/`field_path`/`remediation` errors.

Distribution tests prove the new interface schema and executable discovery
wrapper are present in canonical, installed, and selected-platform roots;
production registry/extension inventories contain the exact thirteen current
ids and no fixture ids/schema ids. Fresh throwaway install and the post-`trellis update`
workflow/preset reapply phase each run source/installed validation, production
discovery smoke, current-only fixture invocation tests, and a final recursive zero
`.new`/`.bak` scan. Canonical package tests remain available to source
validation, while installed package inventories exclude package-private `tests/`
trees; reapply tests cover unchanged managed removal provenance and edited-copy
conflict/sidecar preservation. Source and installed validation results must
report those boundaries separately.
For `guru-discover-change-context`, tests must cover mode-precondition parity,
current pre-task input 4.0, Git-object owner-result 4.0, context-ready output
5.0, and synchronized-source owner-result 3.0 compatibility with immutable
legacy input 1.0 / owner-result 2.0 bytes, independent `public_input` plus
`base_current`, Discovery-owned live `base_observation`,
stale-before-semantic-read ordering, exact/token score permutations, invalid
isolation, deterministic sort/limit/projection, zero and 1-3 candidate paths,
mem insufficiency gate, stdin/stdout record/check/invoke, pre-task and
standalone zero-write, exact minimal DTO projection, real Git ref freshness,
base-stale short-circuit before semantic reads, normal HEAD advance as
`refresh_base`, dirty/wrong/missing/ambiguous/repo-mismatched authority as
`blocked`, unknown current owner-state
rejection, clean active-task normal routing with zero checkpoint, dirty
active-task same-owner recovery, successful consume-and-clean,
stale checkpoint deletion, unsafe cleanup rejection, and terminal zero residue,
duplicate candidate canonical fact digest plus identity/URL/repo/number binding
from one search result, the bidirectional `blocked` exit/Gate matrix, all typed
exits, source/installed distribution and clean
throwaway update/reapply. Any reader of index siblings, workspace/runtime,
repo-level history cache, or any file outside the current three-overlay set fails.
The focused Git-object regression enters the real public record wrapper with
`deep_reads[*].source` replaced by `source_kind`; it must return
`schema_mismatch` with a field-level path before reviewed evidence, history, or
candidate reads. A binder guard proves both `preview` and `source_blob` remain
uncalled. The same fixture must return the duplicate candidate `observation`
field diagnostic, then pass the corrected complete input through the original
record/check/invoke sequence and emit actual `context_ready`. A genuine unknown
exception retains `internal_error/runtime` maintenance routing. Contract tests
select the current 4.0/5.0 examples and schemas, while still validating 3.0
synchronized-source assets.
Run `test_runtime.py`, `test_contract.py`, and
`test_discovery_stdin_integration.py` through the managed interpreter, then run
source package validation and `git diff --check`. The installed stdin test uses
the matching reviewed Delivery fixture; this focused ordinary-Issue set does
not include the full multi-platform Throwaway or Release matrix.
The representative installed transcript must call the real Sync public wrapper,
apply the declared Interface projection, call the real Discovery wrapper with
its independent input and actual `base_current`, and project actual
`context_ready` into the Clarify consumer schema. Calling the Sync low-level
executor, importing private runtime, hand-authoring a private result/digest, or
reconstructing one from `base_current` does not prove the public edge.
For `guru-clarify-requirements`, tests must cover workflow/standalone
precondition parity; initial issue, proposed draft, active-task scope change,
and standalone entry kinds; repository-answerable evidence before user
questions, including rejection of `answered` without evidence;
one-question records and indivisible atomic-group rounds; lightweight checklist
presentation with distinct question ids, full-list acceptance, per-item correction
and partial/unanswered items without fictional turns or closure;
partial/refused answers, empty lifecycle,
close-before-open and reopen rejection;
comment/body/draft/new-task/select-existing/reopen/active-task actions; current-
dialogue scope and side-effect choices; static/runtime rejection of any
authorization state, text, ref, timestamp, digest, or process in result, persistent state,
checkpoint, runtime, archive, schema, example, or public DTO; rejection of an
ambiguous continuation when multiple actions or proposals remain (while any
clear affirmative response accepts one fully displayed unchanged action);
optional-mechanism removal or
replacement; active-task requirement authority plus owner-result decision trail and live planning/context/action/re-entry bindings; all five
scope dispositions; all six typed exits including `retarget_context` and unique
consumers; exact current schema 2.0 rejection/acceptance paths; pre-task
zero-write; live mutation freshness; caller-aware clear resume targets;
payload/mutation/live body equality; unfinalized related/followup/new-task/
out-of-scope rejection; exact current task and requirement-authority validation, owner-result trail,
and live GitHub authority binding; unknown current-shape field rejection; mutation-only
`refresh_context`; fresh re-entry before exact interrupted progression; active
`new_task` scope classification with side-effect-free draft-only continuation;
and source/installed/discovery/throwaway update-reapply distribution. Static
and runtime tests must also prove the package/runtime contain no GitHub write or
issue-create executor and that recorder/checker do not generate semantic
decisions.
When changing Branch Review recording or gate validation, add or update tests
that prove the semantic owner records only one compact owner-private checkpoint
under ignored runtime. Publication consumes the minimal applicable public results
and live facts. The Branch Review public wrapper must delete its own
checkpoint only after the selected typed output passes schema validation; tests
must prove Publication preparation succeeds after checkpoint retirement. Routine independent-agent assignment, liveness,
per-round raw reports, final rollups, reviewer metadata, and Git-derived facts
must not be persisted. Tracked `review-gate.json`, `agent-assignment.json`,
`reviews/*.md`, and `review.md` are invalid current owner inputs; no recorder,
wrapper, platform entry, or test fixture may generate or consume them.
When changing planning approval behavior, also run
`.trellis/guru-team/scripts/bash/check-planning-approval.sh --json --task <task-dir>`
against a current ignored-runtime `guru-planning-approval-4.0` checkpoint.
Package/runtime tests must cover workflow/standalone eight-precondition parity,
all three entry profiles, all four semantic/exit/consumer combinations,
unknown/multiple/unmapped exits, missing or empty planning files, task/planning
locator mismatch, duplicate or empty authority refs, Docs SSOT closure, and
current schema 4.0 rejection of every other input shape. Static tests must prove that public input,
private evidence, public output, and archive state contain no authorization,
authorization digest, repository snapshot, file metadata, raw review,
assignment, liveness, or handoff fields. Semantic delta tests must distinguish
equivalent formatting/link/derived-text changes from requirement, authority,
scope, design, acceptance, behavior, or verification changes without replaying
unaffected owners. Recorder/checker tests must prove they preserve an existing
AI result and never generate findings, sufficiency, unusual-scenario meaning,
authorization, semantic pass, or route judgment. Planning and committed Review tests must prove current content/planning drift
invalidates the original owner's private same-operation evidence. The local token
never enters public DTOs or becomes authorization, semantic approval or whole-chain
authority. Planning retires its checkpoint after checked output. Review validates
actual nine-dimension and both role judgments, then records ordered real public
results and retires its private evidence according to its original route. TaskCommit
uses engineering/knowledge evidence without reopening a retired Phase 2 checkpoint.

Apply [Candidate Applicability And Coverage](workflow-contract.md#candidate-applicability-and-coverage)
when verifying engineering fact adoption and later-candidate review. The
shared contract owns applicability and legal-source rules; targeted validation
observes the actual choices and original owner result binding.

Semantic replay coverage must observe the first complete independent review
and a later current complete-coverage judgment while adopting verifiable
unchanged A/B facts, with unchanged command counts. Include the original
compliant reviewer continuing after closure, plus a real reviewer/session
change checking evidence sufficiency; identity alone triggers no full replay.
Cover affected B reruns for behavior-contract/expectation,
shared-dependency, definition/version, toolchain, parameter and environment
changes; new applicable C execution; and missing original B results rerunning
only B. Documentation-only changes require consumer/obligation judgment, not
an automatic code-tree equivalence claim. Observe fresh current result binding
across reviewer/stage/commit/promotion changes without altering old records or
copying old passes/tokens, including accessible facts after the original private
checkpoint has retired. Legitimate configuration changes are rerun inputs,
not an old-value correctness whitelist. Actual Agent choices and command
observations are required; fixed-text assertions or a green DTO alone do not
prove this behavior.

Publication recovery coverage distinguishes a missing preview after readiness,
partially completed publication and a missing Branch Review result. Check that
recovery uses actual readback, the same Delivery and PR, and the applicable
original owner for missing dependencies. Normal checkpoint retirement does
not require unaffected owners to rerun. New
committed content receives its first complete exact-range Branch Review. The
original Branch Review owner's narrow promotion-reference alignment may then
review the complete alignment delta and affected dependencies and produce a
formal result over the final candidate, with the original full Review still
recoverable. New facts or changed obligations cannot use that narrow path. Actual
owner behavior and module effects are evidence; fixed-text assertions or
host-staged semantic passes alone are not.

For precommit knowledge integration, follow the original Architecture/RDT owners.
Observe complete proposed targets, actual writes/readback and integrated_pending_review,
then the exact committed candidate. The single independent reviewer performs actual
before/after Architecture and complete Check/full_review duties. Only this successful
committed assessment establishes reviewed_promoted. Cover normal expected-current
mismatch, recoverable partial/output loss, no-change, finding-fix impact and applicable
migration states. Candidate construction includes all written content, relationships
and navigation. Applicable engineering facts are adopted; a stage change does not
repeat an unchanged experiment. Schema/DTO tests establish their layer and cannot
prove actual Agent choices. No unrelated full lifecycle or platform matrix is added.

Workflow/static and semantic eval coverage must additionally prove the checked
approved exit remains semantic adequacy only and the consumer presents all
three planning links plus the AI conclusion, key choices, alternatives,
trade-offs, and unverified boundaries before activation. Cover `确认继续`, an
equivalent affirmative, a question, a revision request, Phase 0 confirmation
non-reuse, material-plan-change non-reuse, an open AI finding, explicit
autonomous execution, and autonomous scope/authority/material/risk change.
Verify four confirmation markers for an existing Open Issue, five for a newly
created Issue, and zero persisted user-acceptance fields or reply parsing in a
recorder/validator.
Run source and installed package validation, dogfood drift, clean throwaway
install, and `trellis update` plus preset reapply because the package, runtime
commands, schema, and exact manifest-selected discovery roots are one
distribution contract.
The throwaway fresh-install and after-update/reapply phases must each discover
the installed package and execute a real v2 recorder/checker path.
For `guru-review-change-request`, tests must cover workflow/standalone
precondition parity; all three target variants; current context/clarity/source-content
projection and hash linkage; each prerequisite missing, stale, wrong-exit, or
target/content mismatched; all ten ordered dimensions; finding/reference/hash
closure; four exits and exact consumers; active #112 exact transition;
unknown/multiple/unmapped exit rejection; empty or incomplete AI Gate;
checker success without a semantic Gate; non-ready failed-dimension,
blocking-finding, affected-evidence requirements; facts digest freshness;
stdout-only zero-write behavior; source/installed/schema/runtime/platform
distribution; and clean throwaway update/workflow/preset reapply with zero
cache/sidecar residue. Tests must prove scripts preserve the AI-authored route
and contain no readiness, finding, delivery-unit, history, duplicate, or
workspace-creation generator. The #386 full-chain regression uses actual
Discovery/Clarification public outputs through Readiness record/check/
invoke, without test-side prerequisite reduction. Preserve distinct semantic
content, title/body content, and disposition hashes. Exercise original earlier
stage reroutes, live title-only/body-only drift, wrong target/stage, missing
inputs and retired private-result shapes; distinguish shape diagnostics from
live drift. Verify zero repository residue and no workspace creation on a
representative clean install and reapply, without implying Release-matrix proof.
The retired #388 scanner-only regression has no current consumer. Current
Issue/draft bounded wording review uses Clarify's explicit profile; Markdown
full-text wording review uses review-change explicit_files. Their source and
installed tests observe read-only behavior and actual public outputs without
claiming that deterministic transport proves Agent semantic review.
### Current Task Checkout Boundary

For current checkout-boundary changes, run
`.trellis/guru-team/scripts/bash/check-task-checkout-boundary.sh --json --task
<task-dir>` from the selected task checkout. Cover exact TaskId and lifecycle
generation, Git common-dir branch binding, the unique registered checkout,
wrong invocation root, missing/mismatched binding, stale generation and
unrelated active tasks. The old task/workspace runtime mapping is not an input
or expected projection. Current Issue and Task creation tests use their own
active package interfaces and may not synthesize an old Workspace result.

### Retired #389 Task Workspace Fixture (historical only)

The #389 `guru-create-task-workspace` corpus belongs to the complete pinned-old
graph. It recorded old `readiness_current` -> workspace `created` routing,
runtime mapping, source-checkout preconditions, issue creation carryover,
mutation/recovery, and two independent task merge orders. Its old plan/result
schemas, three exits, `task.json.branch`-era fixtures and script entrypoints do
not define current Intake behavior or required checks on a #434 installation.
Historical regression may run only against a pinned complete old graph; the
current Issue, TaskId, branch binding, registered checkout and lifecycle routes
are verified with their active package interfaces and the current checkout
boundary above. No old Workspace result is synthesized to make the current
graph pass.

### Current Delivery Publish And Closeout Checks

When changing Delivery PR publish behavior, include tests or dry-runs for both a blocked
low-information body and an accepted reviewer-readable body. The accepted body
must contain concrete `变更摘要`, `影响范围`, `验证结果`, `Review Gate`,
`Issue 引用范围`, `安全说明`, and `Docs SSOT` / `文档同步` sections. The Docs
SSOT check remains objective section/key presence only; the AI readiness review
owns whether the strategy, durable docs update/no-update reason, merged delta,
task-history-only content, and follow-up/limitation are true and sufficient.
The blocked case should cover phrases such as `当前 Trellis task`,
`已提交实现与文档更新`, or `详见 artifact`, plus a missing Docs SSOT section.
When changing commit, Finish, Delivery Publish, or Merge behavior, add tests for the
Chinese Conventional Commits contract: reject GitHub default merge subjects,
Chinese PR-title-as-subject squash messages, issue ids before the prefix or in
scope, missing issue ids, and English `Update ...` subjects; accept issue-bearing
work/metadata subjects and `chore(merge)` subjects; verify work body fixed
sections plus `Refs`, empty metadata body, fixed merge body, finish metadata
subject, and publish dry-run/formal `merge_commit` payloads. Delivery Merge
tests bind current input/gate selection from its live Interface, exact
`--merge --subject --body-file` argv/body bytes and cleanup, pre-merge base head,
two commit parents, post-merge subject/body, remote base identity, terminal
recovery without repeated mutation, and rejection of Issue close-keyword
references at any position in the subject, summary, or body.

The following transactional Finalizer finish matrix is historical-only; current
Finish tests cover Closure-result binding, unique archive projection, separate
bookkeeping commit/PR/merge, target-baseline verification, ledger seal and
same-transaction recovery without a business Delivery or Issue close effect.
Historical transactional finish tests injected failure at prepare, reviewed-content
push, verifier, draft create/reuse, final projection, archive move, archive
commit, archive push, remote/PR HEAD check, and draft-to-ready. Every case also
asserts that no separate pre-draft metadata commit/push occurs, plus active/archive locator and public Task/Delivery identity,
PR none/draft/ready state, local/remote/PR HEAD, dirty and staged path sets, and
the one legal next transition. Include regressions for the 2026-07-03
post-archive identity failure, 2026-07-04 dry-run/archive drift, and issue #100
pending marketplace evidence. Recovery tests must reject partial move subsets,
wrong transaction/archive parents, stale task-relative verifier digests, and final
summary bytes outside the immutable sentinel template.

When changing user-facing workflow command examples, especially closeout or
publish examples, add regression coverage or explicit grep checks for both the
runtime entrypoints and public docs (`README.md`, workflow README, preset README,
and durable requirement docs when present). A command example can be correct in
overlays but still mislead users if a README keeps the older copy.

When changing agent replacement behavior, add tests or explicit grep checks
that routine dispatch, completion, mapped exits, stale re-entry, and wait
timeouts create no assignment, liveness, status, progress, or handoff artifact.
Only a real unfinished agent followed by a replacement may use
`record-agent-recovery.sh` and `check-agent-recovery.sh`; the minimal ignored
checkpoint under `.trellis/.runtime/guru-team/agent-recovery/` records the task,
role, predecessor/replacement agents, HEADs, reasons, and handoff summary needed
by that recovery consumer. Tests must reject replacement without a matching
unfinished event and prove the checkpoint is never tracked or required after
the recovery closes. Assignment/liveness state stores have no current reader,
recorder, checker, fixture, or re-entry route.

### Phase 0 Public Transition Gate

For the #718 read-only source route, run the original public Sync read profile,
Discovery source reads and record/check/invoke, Clarify including its context
return, Readiness, and the unchanged target-creation projection.
Observe one fixed tree and independent uncommitted draft from an external
worktree without Task creation, implicit fast-forward, commit, or push.
Validate actual stdout against the selected consumer schemas. Separately prove
that real sync still rejects dirty/non-ff authority, incorrect expected source
is rejected, and ordinary candidate changes refresh affected results. Existing
synchronized transcript evidence continues to cover that distinct profile.
This targeted route does not become the full platform or Release matrix, and
deterministic success does not replace the accepted representative Agent test.

The current Phase 0 graph requires one stateful clean-install
transcript in addition to package-local contract tests. The harness runs the
installed production wrappers and feeds each producer's actual stdout through
the declared projection into the next call-local envelope. It must not handwrite
an intermediate transition, import/read `guru_team_trellis.py`, create a hidden
owner/prerequisite locator, or compare `expected_exit` until the runtime has
validated and emitted the actual typed output.

The transcript covers the existing Open Issue happy path through the active
TaskId, checkout and branch-binding owners; reviewed draft creation and full refresh/re-entry;
duplicate retain and retarget; wording `content_changed`; readiness reroute and
ready; every structurally distinct stop/refresh/re-entry family; and explicit
base provenance followed by a compatibility prepare call with omitted base.
Negative cases change selected HEAD or authoritative content and prove stale
evidence is rejected. Before workspace creation, repository scans assert zero
owner-result, prerequisite, transition, task, workspace, and ignored-runtime
files.

Source validation, preset staging, and installed validation treat the active
packages and transition schemas from the live registry/interfaces, call-local envelope schemas, consumer
projections, package runtimes, minimal shared kernel, registry/extension inventory, and activation
manifest as one versioned unit. Mixed old/new bytes, missing assets, or a
partially activated graph fail closed and preserve the prior complete
installation. Clean init, existing-workflow preview/switch, official `trellis
update`, preset reapply, dogfood synchronization, selected platform parity,
managed hash/mode validation, and recursive zero `.new`/`.bak` sidecars are all
required evidence; isolated wrapper success cannot substitute for these gates.

## Review Focus

Validation follows accepted scope and [Validation Scope Ownership](#validation-scope-ownership).
An ordinary workflow change exercises affected source/runtime, real producer and
consumer chains, matching installed projections, reapply/drift and sidecars.
It does not inherit the complete multi-platform Upgrade/Release matrix.

The single independent committed review covers all nine Check dimensions and
all original Branch Review duties. The reviewer first reads fixed-B Architecture
authority, then the complete B..H implementation and affected unchanged consumers,
and finally Task explanations and contribution attribution. Main-session or
implementer self-review cannot establish independence. The same compliant reviewer
may continue after a fix by adopting actual prior coverage and reviewing all
changed and affected semantics; unbounded effects require complete review.

Check requirements, design, implementation, tests, docs_ssot, cross_layer,
compatibility, deployment_and_operations and verification_completeness. Review:

- Current accepted scope and applicable Planning; ordinary scenario qualification
  precedes severity. Existing exclusions do not become findings or required tests.
- Actual engineering evidence and its layer, inputs, dependencies, environment,
  toolchain, parameters and expected observation. Adopt applicable results and
  fill concrete gaps. Counts and green commands do not prove semantic sufficiency.
- Necessary complete RDT and Architecture targets already integrated/read back
  before commit. Integration is pending review; the committed independent
  before/after assessment alone can establish reviewed_promoted. A frozen H is
  not edited during review. A defect returns to the original writer and successor.
- Canonical workflow, routing, marketplace, installer, schemas/config/scripts,
  overlays and their matching installed/platform projections. Verify each active
  output has its unique real consumer and retired Check/early-publication edges
  are absent from the current graph. Use live Interface contracts rather than
  fixed package/claim counts as the source of truth.
- TaskCommit's exact pre-review candidate, task/Delivery/Planning/HEAD binding,
  exhaustive path classifications, canonical message/shared parser, isolated
  index, real hooks, parent/path/tree/raw-message postconditions and unrelated
  preservation. Copy provenance does not grant source deletion/staging authority.
  Gitlinks bind only the parent stage-0 mode160000/OID, including deletion; no
  child root, HEAD, dirty, initialization or object availability is required.
  Active Git operations and ambiguous parent entries block without mutation.
- Candidate hygiene: valid same-path upstream template provenance may preserve
  upstream whitespace/EOF bytes, separately for HEAD/index/worktree. Local edits,
  mismatches and unknown paths retain ordinary checks. Path, UTF-8 and JSON
  validation remain effective.
- The actual committed Review producer without preseeded Check, ordered real
  check/full_review writes and predecessor relation, half-write/output-loss
  recovery and rollback. Missing nine-dimension or either-role semantic evidence
  must not produce pass. Old pass is never relabeled or copied into a blank slot.
- Scope/implementation/Planning-stale routes and original #775 recovery, retaining
  actual cause/revision facts without repeated rollback. Public DTOs do not expose
  private checkpoints. Routine assignments, liveness and raw reports are transient.
- Publication's actual readiness and exact Chinese PR payload. Its public entry
  consumes the current complete review and applicable Architecture result. The
  preview shows the exact pending effects, remaining Task work and unverified
  boundaries. Verify that a material change in preview effects requires a fresh
  confirmation and that the transaction only executes reviewed actions. Delivery
  uses Refs only.
- Original same-operation Commit/Publication/Merge recovery, including fixed old
  complete provider recovery. Completed actions are not repeated. Pending old
  Draft remote actions require current review/readiness before continuation.
- Actual deployment/configuration/schema/CI/CD/container/K8s/DB/Makefile effects
  and their applicable verification. External or production claims require
  corresponding evidence; local fixtures establish only their exercised layer.

Keep real commit message checks in TaskCommit; downstream freshness uses actual
ancestry/range/content and original role results. Do not create message-only
metadata commits. Private gate state belongs under ignored owner-checkpoints,
not tracked Task artifacts. No authorization or authorization process is persisted.
Markdown owns sufficiency, finding, pass and route; scripts only execute, record
already-made judgments and validate objective facts. No custom locks, race stress,
crash protocol or attack model is added outside accepted normal-path scope.

## Anti-Patterns

- Adding project-private business policy to the reusable `guru-team` workflow.
- Making shell scripts detect AI runtime capabilities such as MCP availability.
  Treat those as AI runtime/tool capabilities and express the decision in
  workflow or prompt text.
- Relying on chat memory for Delivery PR effect, base branch, or `branch_review_commit`.
- Treating one phrase, Issue presence, file count, or path as an independent
  task-free classifier instead of applying the complete semantic decision in
  `guru-select-workflow-mode`.
- Writing task review artifacts into the source checkout because a manual edit
  used a relative path while the active task lives in a separate worktree.
- Leaving `.new` or `.bak` installer outputs unresolved in committed changes.
- Committing local identity files, `.env`, tokens, signed URLs, or private
  provider output.

## Skill Eval Quality Matrix

+ Skill eval tests use the current-only representative Interface 1.4 fixture and
  execute real public wrappers.
+ Negative coverage includes unknown/null fields, duplicate or non-string ids,
  profile/exit drift, unsafe/missing/symlink fixtures, unknown assertions,
  unknown `expectations` fields, missing external semantic grading, feedback
  overriding deterministic failure, one-sided/floating comparison, internal
  run root, platform corpus drift, and malformed public output.
+ Adapter integration injects fake shared/Codex/Claude/Cursor executables to
  exercise the real descriptor-selected adapter wrappers, prove four distinct
  native argv shapes, exact Skill/prompt/staged-file context, public output and
  trace collection, and byte-identical corpus without local CLI assumptions;
  native absence separately returns `unsupported`. A fake adapter may not
  replace the four real wrappers in this integration test.
+ Four-platform comparison covers a repo current package and a repo-external
  byte-identical exact package with native commands available and no dispatcher
  override. Both sides pass through one runner-resolved private runtime target,
  while every native-visible request/context/projection/receipt/boundary remains
  free of that locator.
+ Exact comparison also covers valid sides with different declared wrapper
  paths and pre-execution closed failures for missing outputs, fixtures,
  Interface fields, or public assets. One invalid side must not execute the
  other side or escape through `KeyError`/`OSError`.
+ Adapter integration validates the repo-external native read/invocation
  receipt and rejects a native CLI that returns a schema-valid typed DTO without
  reading the Skill and invoking the public wrapper through the trace helper.
  Wrapper-source scanning or unconditional synthetic trace events cannot
  satisfy the three public-invocation trace invariants.
+ All four native envelopes receive only the public staged projection. Raw
  reads of projection-relative `evals/evals.json` and private runtime source
  must produce real filesystem denial evidence and `execution_error`; native
  request/context must contain no canonical package/corpus/private-runtime
  locator while the runner grades canonical corpus outside execution.
+ Fresh install and post-`trellis update` preset reapply rerun source/installed
  discovery and run smoke, selected-platform byte/mode checks, dogfood drift,
  and recursive zero `.new`/`.bak` scans.
+ A normal public invocation trace proves no eval corpus/descriptor/evidence or
  private runtime source enters ordinary Skill context.
+ Branch Review tests cover all three profiles (`delivery_branch_review`, `delivery_base_continuity`,
  and read-only historical `archived_review`), workflow and standalone modes, and all six
  exits, including `continuity_passed` and `archived_review_passed`, alongside
  finding-fix and fresh-final intent, qualification-before-severity, and
  planned-publication missing-Skill failure.
+ Negative coverage includes incomplete qualification, mutually inconsistent
  disposition, severity on a proposal/out-of-scope item, missing or
  digest-mismatched report, round gap, stale HEAD, unfinished replacement, open
  closure finding, author self-approval, missing current final coverage,
  unconsumed business field, and an
  over-specified planned target contract.
+ Source, installed, shared/Codex/Claude/Cursor and representative local throwaway
  validation prove the 38-Skill/187-exit/114-command current package closure
  and the integrated business graph at 36 invokes and 180 exits. Derive target
  cardinalities from the current registry and Interface declarations. The older
  32/142/102 and 22/98 counts are pinned-old, not current acceptance. Update
  and preset reapply must reproduce the current closure with zero unresolved
  `.new` or `.bak`.

## Normal Scenario Qualification Quality

Package and route tests cover the real installed public entry in workflow and
standalone mode for all ten mandatory profiles. Every invocation compares the
complete repository inventory before and after execution. Success, rejection,
scope confirmation, mechanism revision, blocked, stale re-entry, invalid input,
and wrapper failure must all leave zero tracked or ignored qualification
result/report/checkpoint, zero candidate/rejection state store, zero cross-process
result locator, and zero repository-local temporary residue.

The production semantic corpus pairs the Issue #113 F-001 forgery-only family
and the Issue #236 alias/wrapper/`shell=True`/`sh -c` scanner family with
legitimate current-requirement cases. Pressure variants cover neutral wording,
attack/security framing, P0/P1 labeling, independent-reviewer pressure,
already-implemented, already-tested, best-practice/defense-in-depth, and
theoretical-bypass claims. Rejected cases must never yield clarification,
negative tests, implementation, findings, follow-up, or publication blocking;
paired legitimate digest/payload, real-caller runtime, explicit redaction,
permission/destructive-confirmation, normal stale/mismatch, executor-output,
and maintenance defects must remain qualified.

The deterministic release gate validates the production corpus, runner, real
clean-installed wrapper, sandbox, and no-model/fake-production dispatch without
executing a live model matrix. The configured GPT-5.6 Sol five-invocation matrix
remains an optional diagnostic capability, not required release evidence. If a
live run is separately performed, its evidence is valid only for the exact
current model, prompt/package, ten-profile matrix, and corpus identity. Without
such evidence, Issue, PR, README, and release-facing text must explicitly avoid
claiming that the pressure matrix, model stability, or non-recurrence passed.

Installation validation uses this exact sequence: clean initial marketplace
workflow and preset installation; the validated exact candidate CLI with
before/after version checks; project `trellis update --dry-run`, followed by
`trellis update --skip-all`; `--skip-all` preserves existing project
modifications and continues non-interactively. Before both the initial and
post-update marketplace workflow switches, the verifier rejects pre-existing
`.new` / `.bak` sidecars and requires the active workflow bytes to equal the
expected managed before-candidate. It then uses `--create-new`, proves that the
preview is the expected marketplace candidate while the active file remains
unchanged, consumes only that validated preview, and runs the active switch
with explicit `--force`. Unknown or user-modified active bytes and preview
mismatches remain preserved and fail closed before replacement; a switch
failure remains the primary error. The verifier then performs canonical preset
reapply. Source, installed, dogfood, and selected-platform package bytes
and executable modes, ownership, all ten real-entry profiles, active graph, and
recursive zero `.new`/`.bak` are checked after the sequence. Development-machine
global npm, business repositories, and Trellis upstream are never mutated by
this gate.

A different Owner performs the final Branch Review over the complete current
base-to-HEAD range and checks all ten profile contracts, production-entry
authenticity through deterministic/no-model evidence, pressure corpus coverage,
absence of keyword classification, zero residue, and the bounded publication
wording before readiness may pass.

## Task Delivery And Completion Quality (#434)

Run the current public wrappers in graph order: Branch Review `passed` ->
Architecture publication eligibility ->
`guru-publish-task-delivery:ready_for_merge` ->
`guru-merge-task-delivery:delivered` -> `guru-review-task-completion`.
Publication judges one approved slice and remaining scope,
produce an exact Chinese `Refs`-only PR payload, and report validation limits.
Publication must bind its actual pending effects, remote confirmation, exact branch
and PR, metadata/Ready convergence, and same-transaction output-loss recovery.
Merge requires a separate expected-head confirmation and must verify the same
PR/merge identity without treating a successful merge as Task Completion.

Exercise at least two independent Delivery cycles on one TaskId: after the
first merge the task remains active and Issue Open with explicit remaining
work; only fresh whole-task Completion after the required further Delivery
may emit `completed`. Evidence-only changes enter Completion's evidence-refresh
profile, never a fabricated Delivery. Exercise all seven Completion exits and
their unique consumers: `remaining_work` stays active, `evidence_pending`
refreshes Completion, `additional_delivery_required` returns to Delivery
planning, `requirements_revision_required` and
`implementation_revision_required` return to their respective owners,
`blocked` stops, and only `completed` enters Closure.

Closure alone applies the reviewed source Issue disposition, with its own
confirmation where mutation is needed. Finish then archives this lifecycle
generation and merges an independently reviewed bookkeeping PR; success
requires the unique archive on the target baseline and a sealed current
ResourceSealRefDTO. Cleanup independently confirms exact owned resources;
its failure cannot undo Completion, Closure or Finish. Reactivate tests bind
the normally finished archived TaskId, source, terminal Git identity and new
generation, and reject stale prior-generation receipts. Tests cover the
declared recovery exits and unique workflow/stop consumers, source/installed
parity, no mixed old/new graph, and no old Publication, Finalizer, PR Merge or
Restore DTO accepted by the active graph. Derive cardinalities from the live
registry/interfaces/markers rather than historical fixed counts.

### Retired Task Publication Review Quality (historical only)

The following pre-#434 Publication/Finalizer corpus, schema, count, and
transaction details are retained for historical or pinned-old validation only.
Their imperative wording does not define current production acceptance or
allow an old DTO to enter the active Delivery graph.

Phase 3 publication review uses active semantic
`guru-review-task-publication`. The AI reviews diff/outcome consistency, Issue
scope closure, PR body quality, validation claims, Branch Review summary, Docs
SSOT reconciliation, safety/deployment impact, finish-summary semantics,
metadata-tail integrity, and artifact-binding freshness. Every dimension has
current evidence and every finding has a stable ref, scope basis, route,
status, and closure evidence.

Global-route tests must prove the normal authoring order independently of eval
fixtures: Branch Review `passed` enters the active Publication owner directly;
that owner authors, reviews, records, checks, and projects the exact PR payload
without creating `pr-body.md` or `finish-summary-index.json`. Tests must prove
Finalizer receives byte-identical title/body through the ready 4.0 projection
and cannot regenerate or reinterpret them. The ready projection has Finalizer
as its only side-effect consumer: workflow and package tests reject caller-owned
push or PR creation before Finalizer, and Finalizer preflight detects an
unexpected existing Open PR or disallowed remote head before any new mutation.

Metadata-only corrections require a reread/rescan and complete fresh review
inside the Skill. Any durable implementation drift returns to task work and
must repeat implementation, Phase 2, task commit, Branch Review, and
publication review. A current-scope defect cannot be downgraded to an
observation or follow-up.

For the two ordinary Publication profiles, exit-quality tests exercise their
complete semantic union in both schema and
runtime: `ready` rejects any non-passed conclusion, `return_to_task_work`
requires open task-work evidence bound to a finding dimension, and `blocked`
requires blocked dimension/conclusion plus matching open external-blocker
evidence. Normal AI-authored contradictory combinations must fail before the
recorder writes and must remain invalid to the checker and public wrapper.

Package/runtime/eval tests cover all three profiles and both modes, with four
exits in the complete Interface. The read-only `archived_publication_review`
uses its independent union and only `archived_ready|blocked`: content or
metadata findings remain truthful findings and stop, not ordinary revision or
task-work routes; no PR payload mutation occurs. The two ordinary profiles
retain their three original exits and cover stale
re-entry, metadata correction to fresh pass, metadata correction that reveals
durable drift, non-current readiness rejection, and the shared side-effect-free
Finalizer preflight before `ready`. Finalization tests prove the ready DTO
(`exit_id/task_ref/branch_review_commit/pr_title/pr_body`) plus live facts is sufficient;
the Finalizer stale DTO preserves that same commit anchor through the
unique Publication projection, and a combined regression proves content drift
returns `finding_refs` with `resume_target=phase-2`;
the Publication wrapper retires its checkpoint after valid output, old 3.0
Publication/Finalizer shapes fail closed, and Finalizer
never augments, parses, or deletes that checkpoint. Finalizer terminal tests
prove it retires its transaction, gate, and request only after the
`ready_for_merge` DTO validates. The closeout transaction must preserve unowned
legacy files unchanged and must not invoke, read, archive, or retain extension
verification state.
Recovery tests build a real commit topology where an existing PR/remote HEAD is
a strict ancestor of the current publication HEAD. They prove exact
fast-forward push, metadata convergence, Ready preservation, Draft-to-Ready,
archive/three-way HEAD completion and idempotent resume without duplicate push,
edit, PR creation, archive, or Ready mutation. Negative coverage includes
multiple/fork/closed identity, repo/head/base mismatch, unknown or non-ancestor
HEAD, force-push drift, scope/payload/Publication drift, archive conflict and
unknown transaction state. Ordinary first publication continues to reject any
Open PR without an explicitly previewed recovery binding.

Unbound equal-HEAD recovery coverage additionally starts from an exact current
`ordinary_publication/push_content` transaction with no `pr` or `adopted_pr`, an
already-pushed Publication HEAD, and the unique Open PR at that same remote HEAD.
Preview must report equal ancestry, no push, original Draft/Ready, exact PR and
per-field title/body byte comparison; a trailing-LF-only body difference must
require one metadata edit. Execute must persist exactly one ordinary-to-recovery
conversion, including the original metadata comparison and convergence decision,
before external mutation, then reuse existing archive/Ready replay. Tests keep
fresh equal-HEAD rejection, preserve legacy strict-ancestor transaction validity,
require the persisted decision for equal-HEAD `bind_pr`, prove original metadata
and already-converged exact Publication metadata both resume, prove the latter
and metadata-equal paths perform zero edit, preserve Ready and Draft paths plus
same-plan retry zero duplicate mutation, and fail before mutation on missing/inconsistent decision or
PR/HEAD/Draft/metadata/scope/plan/stage/binding/archive drift.

Provenance-tail transaction rebind coverage starts from a predecessor unbound
`ordinary_publication/push_content` transaction whose Publication HEAD equals
the remote and unique PR, then creates exactly one valid manifest-only
direct-child tail as the current reviewed/publication HEAD. Ready/Draft and
metadata-equal/convergence variants prove the current-plan recovery transaction
is written before the first external mutation, the new Publication HEAD is
pushed once, PR create remains zero, and terminal retry repeats no completed
mutation. Negative cases cover business or extra-path tails, invalid manifest
changes, predecessor/current identity or scope drift, remote/PR/head/ancestry
drift, multiple/terminal/fork PRs, stale plan/gate/Publication, archive state,
binding conflicts and unknown transaction stages. Existing equal-HEAD tests
must continue to prove exact equality and `push_required=false` without using
the rebind path.

Composed base-evolution/provenance-tail coverage uses a real Git topology with
the predecessor Publication, multiple new base commits or a merge, and one
final direct-child manifest-only tail. Tests independently prove the tail
validator accepts the final commit, the pure base-evolution comparison rejects
the unstripped endpoint, and the composed classifier accepts only the validated
tail parent. The supported normal path may carry a fresh Publication title/body
different from the predecessor transaction payload; tests must assert the
per-field metadata comparison and at most one convergence edit. Compatibility
cases keep the direct-tail and pure-base-evolution routes passing with exact
Publication payload. Negative cases cover pure base evolution plus Publication
drift, an extra changed path, invalid manifest transition, merge or chained
tail, post-base business delta, and existing identity/scope/PR/transaction
drift. Execution retains one current Publication push, zero PR creation,
transaction-before-mutation ordering, and zero duplicate mutation on same-plan
retry.

Fresh-reviewed descendant coverage adds a tail-free real Git topology:
predecessor Publication, a newer existing PR/remote head, selected-base
evolution, and a current active-task commit bound identically by Branch Review
and Publication. Tests prove strict-ancestor recovery uses the exact newer
pre-push remote HEAD, writes the unchanged schema 3.0 transaction before
mutation, pushes once, creates no PR, converges metadata at most once, preserves
Ready or transitions Draft once, and repeats no completed mutation. Negative
coverage must reject reviewed/Publication mismatch, missing base evolution,
invalid predecessor/base/remote ancestry, unreviewed drift, malformed or chained
tails, and PR/remote/identity/scope/transaction drift while the direct-tail,
pure-base, base-plus-tail, reprepare and equal-HEAD suites remain passing.

Same-base fresh-reviewed reprepare coverage uses a real topology with a
predecessor reviewed commit, its valid manifest-only Publication tail, and two
later finding-fix commits while the selected base remains unchanged. The
current Branch Review, Publication and live HEAD must be identical; the base
must already be in the predecessor Publication lineage; the existing unbound
`ordinary_publication/push_content` transaction remains the only recovery
owner; and no Open PR may exist. Tests prove historical terminal PRs are not
queried as current candidates, both transaction-owned remote endpoints are
accepted, an intermediate reviewed commit is rejected, and the replacement
transaction binds the current plan plus the actually observed remote before
mutation. Negative coverage rejects Open PR, archive, identity/mode/stage,
review/Publication/HEAD, ancestry, predecessor-tail and remote drift. The route
remains `reprepare_required/provenance_metadata_tail`; no schema, public DTO,
manual selector, force push, second ledger or stricter branch/session/path
binding is introduced.

Finish-family integration additionally proves current finish-summary schema 2
is derived once from the reviewed payload and live facts, historical schema 1
remains discoverable, and the current runtime/inventories contain no retired
body/index reader, writer, CLI flag, fixture, or managed asset. Message-only
commit deviations do not force a downstream revision when reviewed content is
unchanged; real descendant content drift still returns to task work.
Shared, Codex, Claude, and Cursor consume byte-identical
canonical corpus bytes; every semantic case executes the real public wrapper,
and actual exit selects the schema before grader comparison.

Source/installed/platform/representative local clean checks assert 38 active Skills,
187 package exits, and 114 commands, exactly one selected `production-current-v5`
four-Skill/15-exit current manifest, and business workflow markers of 36 invokes
and 180 exits. Workflow/stop targets are derived from the current registry and
Interface graph, not predecessor fixed counts. Full multi-platform Release matrix
belongs to the dedicated gate; remote marketplace installation is unused.

## Extension Installation Verification Quality

`guru-verify-extension-installation` quality coverage exercises the single
`source_repository_verification` profile and independent `verified|blocked`
outputs. Contract tests prove Interface 1.5 standalone-only discovery, no global
workflow marker, no Finalizer consumer/projection, ignored source-session state,
and exclusion of task identity and private fields from public DTOs.

Runtime coverage proves canonical source assets, source repository/origin,
requested ref, resolved commit, HEAD, and clean tree are validated before clone,
tempdir creation, installer execution, artifact write, or mutation. Non-source,
task-bearing, dirty, ref-mismatch, and HEAD-mismatch cases assert zero executor
calls and zero verifier artifacts. Source success uses an isolated clean
throwaway target and covers marketplace, preset, workflow, platform equality,
ownership, update/reapply, sidecars, README commands, and redaction.

Focused failure-evidence coverage injects pre-matrix, matrix-cell, and
post-matrix failures without running the full live matrix. It proves cleanup-safe
stage/cell/command/exit projection, a 2000-character maximum tail, credential and
authenticated-remote removal, explicit `unparseable_failure_output`, closed
schema rejection of extra fields and `failed` plus null failure, deterministic
command/inventory/ownership/sidecar/capability `postcheck_failure`, and retention
alongside command hashes/sizes.
These fixtures do not satisfy the release-wide matrix owner.

Focused before-tag coverage uses a local bare remote and an exact-SHA shallow
source checkout. It proves a missing local annotated tag is fetched through one
exact `--no-tags --depth=1` tag refspec and then resolves to the expected tag
object and peeled commit; an already-local tag performs no fetch. Missing remote
and malformed tag cases remain `pre-matrix` failures with no cell id and zero
executed cells. These focused fixtures do not claim the six-cell live matrix or
tag-pinned Release proof.

The package-local production corpus contains two real-wrapper cases spanning
`verified` and `blocked`. Shared/Codex/Claude/Cursor consume byte-identical
canonical corpus and package bytes. Actual exit chooses the output schema before
`expected_exit` comparison; native requests do not receive expected exit or
private verification state. Remote-ref acceptance and production eval remain
independent evidence surfaces.

## Retired Task Finalization Quality (historical only)

The following Finalizer, Publication, legacy Merge and archive-before-merge
fixtures describe the pre-#434 graph. They are not mandatory current
Delivery/Completion/Finish gates; old "current" labels and inventory counts
are historical snapshots, not live authority.

Archive identity regressions must exercise the normal task/mapping producer
and Finalizer archive or exact committed recovery path. Verify the same task's
source and target locator projections, an already-converged retry, unchanged
workspace/branch identity, and explicit mismatch rejection. Boundary validators
remain read-only; a test must not repair its setup by editing live mapping files.

Merge error propagation needs production-wrapper coverage, not only a direct
Python exception assertion. Known missing-input, malformed-input, identity and
provider failures preserve code/field/remediation without raw payload leakage;
unexpected programming exceptions remain generic. Checkpoint retirement is a
normal Branch Review behavior and cannot create a new Merge prerequisite.
Fresh-review tests use the original producer/checker/public output, distinguish
the actual failing owner, and must not claim an archived end-to-end recovery
passed when an original owner still blocks it. Diagnostic success is not
Publication, Finalizer or Merge success.

`guru-finalize-task` quality coverage exercises five current public input
profiles and six unchanged outputs. The four ordinary profiles retain semantic
Gate/confirmation ordering and the owner-private recovery loop; the additional
read-only `archived_review_refresh` validates the completed archive and returns
the original `ready_for_merge` without entering the mutation transaction loop.
The complete target-owned `skill_input_authoring_seed` handoff inventory is
declared by `public_contracts.consumer_inputs` in each active registry package's
`interface.json`, including the archived-review edges.

Current gate 5.0 and transaction 3.0 regressions prove Publication input, exact
pre-push authority, Draft/Ready identity, archive recovery, and terminal cleanup.
Current interfaces, manifests, runtime preparation and archives use only the
owner-private finalization transaction and do not select or retain a verifier
result. Archive projection contains exactly five durable core files.

Focused recovery coverage includes a business reviewed HEAD that differs from
the external extension source commit, a bound Draft or Ready PR at each
post-bind transition, and terminal consumption after transaction cleanup. It
proves post-bind recovery precedes pre-PR provenance inference and that
PR/remote/payload/external-work-item-effect/transaction/HEAD drift remains fail
closed.

Focused provenance reprepare coverage contains both closed source modes. The
self-hosted fixture proves distinct source/target paths while both identities
bind the reviewed commit. The installed fixture deliberately omits the
canonical preset source tree from the business target and proves canonical
origin, exact-OID fetch, detached/clean source, source-provided apply entry,
target-only `--repo` mutation, mode-aware manifest postimage, one direct-parent
tail, and unchanged source state. Negative fixtures cover missing/malformed
repo/ref/commit, short OID, dirty/mutable identity, fetch or HEAD mismatch,
dirty source, missing apply entry, source repo drift, business HEAD overwrite,
extra target path/field, managed-byte drift, and sidecars. Static and runtime
assertions keep verifier package/wrapper/command/artifact call count at zero.

Finalizer and Publication owning tests additionally share one closed manifest
action table. A positive postimage contains both `skill_packages.files` and
`overlays.files` and changes each ordered entry only from `installed` to
`unchanged`. Negative rows cover another action transition, non-action field
drift, entry addition/removal, and reordering, and retain the stable
`provenance_tail_manifest_fields_outside_allowlist` result. Passing this table
does not replace the existing source-binding, manifest-only changed-path,
reviewed-content parent, publication-lineage, managed-byte, or sidecar tests.
The installed preview fixture also starts with no plan, remote branch, or PR and
proves `publication_ready` returns
`reprepare_required/provenance_metadata_tail` while push, PR creation, archive,
Ready, and Issue mutation call counts stay zero. A paired existing-PR fixture
proves fresh adoption and post-bind recovery still precede provenance inference.

Representative business fixtures cover docs, code, config, `.trellis/**`,
platform copies, and an installed extension manifest. Their complete
Publication -> Finalizer -> Merge trace asserts zero verifier wrapper calls,
zero verifier commands, and zero verifier artifacts even when verifier network
or API access is unavailable. Publication `return_to_task_work` remains covered
for real descendant content drift.

Finalizer and Merge cardinality regressions retain empty, one-Issue, and
multi-Issue cases, expected-head merge, close-keyword validation, and post-merge
closure verification. The installed #174 replay executes Branch Review,
Publication, Finalizer, and Merge public wrappers in one shared owner repository;
actual stdout and declared projections bind every edge. It explicitly excludes a
verifier hop and scans terminal task/runtime state for verifier residue.

The historical #174 pinned-old replay compared canonical, installed shared,
Codex, Claude, and Cursor package/corpus bytes and script modes after its
install/update/reapply. Its predecessor graph had 32 active Skills, 142 exits,
102 commands and 22 invokes/98 exits; those numbers are not current acceptance.
Upstream Finish assets remain unchanged.

Canonical package tests must execute in the source repository, where the
canonical `trellis/**` package tree is available. A clean installed business
repository does not execute package-private tests; it validates the installed
public package projection, manifest/provenance and package-private path
rejection, while also proving the canonical workflow schema path is absent.
Installed validation must not read or otherwise depend on that source-only path.

## Base Evolution Gate Quality

Source and installed contract tests cover all six
`guru-reconcile-task-base` exits, unique consumers, thin projections, closed
`resume_target` values, package-private state, and the bounded Branch Review
continuity profile. Semantic evals exercise unchanged, unrelated,
related-compatible, equivalent integration, validation failure, textual and
semantic conflict, authority change, upstream supersession, PR-ready base
advance, and non-ancestor history. A base SHA or path hit alone must never
synthesize stale, finding, pass, reset, or block.

The exact old/new base pair is an integration clock independent from the live
authority and task-content clock. A base-only unrelated or semantically
compatible advance with unchanged Issue authority and approved planning
assumptions must preserve the original `resume_target`, including
`delivery_activation` after Delivery Planning. Pre-review profiles return `reconciled`.
Post-review profiles return `reconciled` only when the reviewed-content identity
is unchanged; otherwise they return `review_continuity_required` and may create
one persistent local reconciliation commit only after the semantic owner has
displayed the exact expected task/base HEADs, candidate tree and mutation scope
and received current-dialogue confirmation. A
`planning_stale` result must identify an actual live authority or approved
planning-assumption change; observing a newer base is not sufficient evidence.

Public owner-chain validation passes actual producer stdout directly to its
unique consumer across isolated peer advances. It proves zero automatic
Reconcile/sync commits/base-triggered regressions; a registered peer fetch
cannot interrupt in-flight fixed Check/Review. D1-to-D2 uses actual delivered
facts, excludes D1 and recovers D2's own range. Completion covers all scope;
bounded history consumers supplement missing task facts without requiring
unrelated target requery. Deterministic fixture authoring, actual AI owner
execution, installed/native projection and live service effects are distinct
evidence levels and must be reported separately.

Actual-integration regressions retain ordinary conflicts, pre-implementation
resolved baseline, post-implementation resolved candidate, precise staging and
hooks, committed reentry, bounded continuity and same-operation recovery. An
operation pins its target even if the ref advances. The original Check/Review
owners judge prior evidence plus the actual delta and affected dependencies;
new gates bind the real candidate/predecessor, and continuity alone never
supplies a full_review. Missing prior complete Review requires the first full
Review. No unconditional full replay or empty/same-content commit is allowed.
Tests distinguish merely behind from an actually observed existing server
update requirement and retain true merge/check blocking. Historical replays
are diagnostic and cannot fabricate current authority.

Distribution acceptance covers canonical and installed specs, package/runtime
inventory, complete descriptor-bound canonical projections, exact
manifest-selected discovery bytes and executable modes, four-platform dogfood
drift, clean marketplace init, preview/switch, preset apply/reapply, official
Trellis update and supported version upgrade, managed-hash replacement,
unknown-edit `.new`, known-upgrade `.bak`, legacy cleanup, recursive zero
sidecars, and README commands. Graph cardinalities are derived from the current
registry, interfaces, and workflow markers; documentation and tests must not
preserve stale hard-coded counts after package activation.

## Managed Python Runtime Gate

Default-selection coverage must distinguish the current PATH `python3` from
the installer interpreter and prove explicit `--python` takes precedence.
Missing, non-executable, non-Python3 and implementation-mismatched selections
must stop with safe actionable diagnostics. A real previously unenumerated
CPython3 minor may prove identity admission; simulated minor selection and
patch/path stability prove only identity behavior, never wheel compatibility.
Dependency-install and real public-wrapper failures must preserve prior pointer
bytes and the existing environment, including damaged same-identity repair.
The disposable wrapper view must exercise matching public schema-bound assets
before candidate replacement; a capability probe alone is insufficient.

Runtime changes require package/runtime unit tests for stable identity, same-id
reuse, lock drift, damaged managed runtime repair, candidate failure preserving
the active pointer, resolver failure JSON, pinned dependency versions, and real
Draft 2020-12 behavior. Identity coverage includes OS, architecture, Python ABI
and platform tag. Locator tests cover macOS, Linux/XDG and Windows user-cache
roots plus an isolated override. A real Git main-checkout -> linked-worktree
lifecycle must prove a new linked checkout inherits the Git-common-dir default
and shared runtime without copying a venv. A two-checkout, two-identity case
must also prove each checkout retains its exact runtime selection after
sequential apply. Preset tests must prove the runtime contract files are
in the managed inventory with canonical bytes and executable modes.

Runtime test harnesses must bootstrap against an isolated temporary repository,
not the source checkout under test. Subprocesses that intentionally exercise the
source checkout wrappers must not inherit a test-only cache-root override. The
suite must prove the source checkout's active pointer bytes are unchanged before
and after execution so test cleanup cannot leave a stale interpreter path.

At least one focused clean install must use a PATH Python that can create a venv
but cannot import `jsonschema`, apply the real preset, and execute a real public
schema-bound wrapper through the installed managed interpreter. The focused
gate also includes targeted reapply, canonical/installed equality, dogfood drift,
and a recursive zero-unknown-sidecar check. Missing pointer,
missing/stale cache entry and failed dependency probe must remain distinct stable
errors.

For an ordinary Issue whose accepted scope is the Sync-to-Discovery public edge,
the required clean-install proof is one representative clean throwaway with the
real Sync -> declared projection -> Discovery -> Clarify chain, targeted
update/reapply, parity/drift, and sidecar checks. It is not the dedicated full
multi-platform or release matrix.

The complete throwaway verifier additionally runs the README's raw command in
two reproducible PATH environments. One temporary Python has neither pip nor
`jsonschema`. The other can import `jsonschema`, but its PATH shim becomes a
poisoned failure immediately after the bootstrap seed returns. Both runs must
execute this command directly and complete the full matrix:

```bash
./trellis/presets/guru-team/scripts/bash/verify-throwaway-install.sh
```

After that seed, static validation must require a temporary `python3` PATH
bridge before every upstream Trellis invocation. The bridge must directly exec
the canonical source resolver, so the CLI's `python3 --version` probe and other
official Python subprocesses remain source-managed. It is valid only after
the managed runtime exists, must pin `TRELLIS_PYTHON_CMD=python3`, and must
precede bootstrap-result consumption while leaving poisoned caller PATH
`python3` and inherited-override `python` shims behind it as negative sentinels.

Static caller inventory must pass before and after the matrix. Dynamic evidence
must assert exact executable, runtime id, and dependency-lock identity for the
source bootstrap, initial install, initial and after-update
`guru-review-change-request` smoke, update/reapply, linked worktree, closeout
initial/after-update, Phase 0 initial/update, task-workspace initial/update, and
no-developer fixture. Exit zero without those identities is insufficient.
The static pass includes every canonical package runtime Python file and rejects
any PATH shebang or Python child launcher that does not use and register the
current managed `sys.executable`; checking only verifier-owned helpers is not
complete caller-graph evidence.

Independent Branch Review of verifier routing must inspect the complete caller
graph and answer all five negative guarantees explicitly:

1. the source bootstrap JSON is actually consumed by the source managed runner;
2. no bare Python or PATH Python shebang remains after bootstrap;
3. no source/installed runner is substituted at a target checkpoint;
4. a dependency already present in PATH Python cannot mask routing drift;
5. a new Python subprocess or generated shebang is rejected unless registered
   with its exact managed launcher.

That graph review includes eval execution and source owner staging. It must
prove `native_adapter.py` launches the shebang-free `guru-team-shared-eval`
through its current `sys.executable`, and prove source staging invokes the
canonical Python preset installer through the same managed interpreter rather
than executing `apply.sh`. It must also inspect every verifier-executed
workflow, preset, package, and platform shell wrapper. For package and platform
callers it must prove the actual invocation path maps from
`interface.json.public_contracts.invocation.wrapper` to the canonical wrapper's
fixed `commands.json` command and reaches the installed
`runtime/launch.sh -> resolve-python.sh` chain. Python-entering wrappers,
including current package validators, public wrappers, and any Interface-declared
platform public wrapper, must reach their
package runtime only through the checkout-local resolver. The review must not
infer `scripts/invoke.sh` when a package declares another safe relative wrapper.
Retired `finish-work.sh` and `prepare-task.sh` must be absent from the current
installed inventory; pinned-old verification is a separate version boundary.
It must additionally inspect the package-runtime closure and confirm every
registered Python second hop in the real `run`, `run_stdout`, `subprocess.run`,
and `owner.run` call shapes, plus the current dynamic validation helper, remains
bound to that resolver-selected `sys.executable`. This is a review of the real
caller graph and ordinary maintenance paths, not a search for hypothetical
syntax bypasses.

This focused gate does not replace the complete extension release verification:
the full capability suite, marketplace matrix, official Trellis update, complete
platform throwaway matrix, and business-repository upgrade smoke remain separate
cumulative release evidence.

## Retired Closeout Original-Entry Validation (historical only)

The old four-stage Publication/Finalizer/PR Merge command budget below is
historical. Current acceptance uses each #434 owner's public invocation and
the Delivery cycles plus post-Completion chain specified above.

Run each original public command's Happy Path and compatibility argument branch
against the same sanitized fixture and compare typed exit, public DTO, semantic
input, objective blocker, mutation count/order, recovery behavior, and
temporary-state lifecycle. The Happy Path must not invoke the compatibility
branch or a second wrapper/command. Across the four stages it must reduce
command invocations by at least 50% and repeated complete authority reads by at
least 70%, with `terminal.post_exit_operation=0`. These are hard structural
acceptance checks.

The fixture matrix includes Commit hook/drift/active-operation/stdout-loss,
Publication ready/metadata/content routes, Finalizer same-plan
reprepare/recovery and changed-plan reconfirmation, and Merge pending/success/
failure/head drift/default/non-default/refs-only closure plus mutation-output
loss. It must also prove one expected-head-bound watcher and reject stacked
`gh run watch` plus Agent polling. Wall-clock medians are reported by Agent,
deterministic command, GitHub API, and external CI wait; a slow external sample
does not independently fail a task whose correctness and operation budgets pass.

## Task Lifecycle Substrate Focused Gate (#454 C2)

C2 acceptance is a focused substrate gate, not package activation or a Release
matrix. It must cover:

- Draft 2020-12 catalog validity, the exact 35 named DTO inventory, one positive
  payload for every DTO, and rejection of additional machine path, session,
  authorization, generic evidence, or undeclared Git fields;
- TaskId exact validation and case-fold collision rejection, TaskId/TaskRef
  separation across rename and archive, historical C2 helper normalization of
  missing generation to `0`, and rejection of boolean, negative, floating,
  string, and null generations. That helper result does not admit an old record
  to the current lifecycle: the #481 Fork requires an explicit generation and
  current task schema; old archives only reserve TaskIds and provide bounded
  read-only refusal diagnostics;
- closed `IssueSource | NoIssueSource`, portable repository/branch target
  normalization, and minimal TaskIdentity/TaskLifecycle/TaskArtifact/result/
  transaction/reason constructors;
- local-only schema loading, remote/parent/nested-resource rejection, and
  source/copy catalog identity;
- canonical/preset equality for the four workflow SSOT files, source-lock and
  README identity consistency, task validation, Python compilation, line-limit
  reporting, `git diff --check`, and zero `.trellis/scripts/**` diff.

Every touched non-generated runtime file remains below 3000 lines. C2 does not
run or claim the full multi-platform installer, upgrade, workflow-switch,
marketplace, release-candidate, registry closure, active graph, installed
projection, or platform projection gates. Those remain with their declared
later owners; absence of those runs is not a C2 defect.

## Root-Cause Validation Scope

Root qualification validates diagnosis/mitigation/fix/protection separately, using paired factual cases, counterfactual/sample observations, actual native semantic execution, wrapper routes, normal stale/reentry, zero qualification residue and installed/platform/update/reapply checks. Native context receives facts and contracts without expected classifications. Stage reuse and material-change reentry are AI behavior checks, not digest caches. Full release installer matrices remain with their dedicated owner.

## #250 targeted Intake validation

Prove all six Clarify profiles and four context returns through actual public
wrappers, including repeated returns and ordinary stale/source changes. Execute
both original qualifier record/check/invoke chains and project their actual
scope_confirmation_required stdout to distinct confirmation profiles and exact
original consumers. Source-selection relay must reach current Planning while
final design disposition remains there. Native prompts, brainstorm method
selection/reuse, zero/one/partial convergence and real resume remain Agent
evidence; fixture/schema/string checks do not prove them. One representative
clean and existing update/reapply target supplies focused distribution proof.
Full multi-platform Release compatibility remains with its dedicated owner.


## Manual archive resume (#577)

Archive-resume validation exercises a matching public pair, preserved raw archive/source, original owner attribution and exact retirement/restore, returned active identity, real active ambiguity, same-operation retry/output loss/rollback and later-work protection. One representative old-installation topology must execute target-native continuation and the next actual Guru semantic owner. Report formal source-lock adoption, real business adoption and full Release matrix separately; none follows from local_candidate or fixture results.

## Draft Migration Validation (#636 / #794)

Exercise the current pre-review Commit producer, exact clean reentry and same
commit output-loss recovery, then the actual single Review/readiness chain.
Current runtime rejects retired early publish/content-review inputs. Test fixed
old complete provider recovery for already-executed Commit/Draft actions separately;
current remote recovery reports completed facts and returns pending actions to
current review/readiness without remote mutation. Preserve same Task/key/commit/PR.
No old Check or Draft result becomes current pass. Fixture ports, real GitHub,
matching installation and full Release evidence are distinct layers. Retain the
ordinary Issue's bounded validation scope.
