# Issue Orchestration Method

## Core Execution Spine

The coordinator interprets scope, schedules work and judges evidence. One
visible top-level child per Issue executes the target workflow. Native tools,
repository CLIs, Git and repository-bound GitHub calls perform operations.
Decide transitions from original results, never a self-modifying state machine
or a child's declaration. Each package owns scheduling and its public exits.

### Provider And Scope

Load this method and `clear-technical-writing.md` from the same provider as the
selected package. In a complete source checkout the spec root is
`trellis/presets/guru-team/spec/workflow`; in a complete installation it is
`.trellis/spec/workflow`. Package roots are respectively
`trellis/skills/guru-team/packages` and `.trellis/guru-team/skills/packages`.
A platform projection locates that provider; it is not another semantic owner.
Do not combine personal historical copies with current managed packages.
If a personal discovery entry is a filesystem link, resolve its real path before
locating the containing provider. The target project or current working directory
does not establish which provider supplied the Skill.

Each target business repository may be elsewhere, independently of the
coordinator and provider. It supplies its own current
AGENTS.md, workflow, Skills, accepted Issue scope, and live Git/GitHub facts.
The coordinator does not install or replace its workflow. These Skills are
explicitly invoked, instruction-only standalone operations supporting **Codex**
and **Antigravity** hosts through their respective native child-session and
observation adapters below. They
are not mandatory phases of a single-Issue workflow and create no coordinator
Task, scheduler script, database, status file, checkpoint, or journal.

`judgment_mode=semantic`: perform the requested work, conduct the AI Review
Gate, consume only necessary current-dialogue confirmation, use native tools
to validate objective facts, and return one package-declared typed exit.
Native tool results do not prove semantic sufficiency or authorize a route.
No dummy recorder, JSON permission input, or persisted gate is required.

### Current Human Endpoint And Authority

**Action.** In this coordinator conversation,
an explicit human request to use DAG or Sequence to process, deliver, complete
or advance selected Issues in `live` or default/explicit `auto` delegates
both routine segments through full completion. Bind the selected `owner/repo#N` set and each
repository's `selected_base`. No “through closeout” wording or list of Git
verbs is needed. Apply the same rule when the human explicitly adds Issues
to this run. Completion overrides add gates only.

**Boundary.** Honor earlier endpoints (planning, local work, Ready PR or human review
before merge), reserved remote, merge or closeout decisions and retained
branches or worktrees. Trim the affected instructions accordingly. Verify only
the requested stage and report remaining work. A missing permission holds
that action without changing the goal.

Discussion, diagramming, dry-run, status or observation settings, and a stray
`auto` value never launch or expand execution. On resume, uncertainty or scope
change recover this run's original human messages and still-valid decisions.
Assistant summaries, child requests, other runs and timer prompts (even
`role=user`) cannot supply them. If recovery fails, hold affected writes and
report the precise gap. A segment specifies actions and stops only. Never
serialize permission, provenance or approval in inputs, outputs, prompts,
schemas, automation, archives or state.

Require a direct human decision to create another Issue, change an unselected
Issue, PR or repository, change business scope or acceptance, or resolve open
product or architecture choices. Also require one for tags, releases and
package publication unless explicitly required for acceptance. Deployments,
shared environment or business data writes and proposed deletion with unclear
ownership always require direct human decisions.
Preserve target rules expressly requiring the human and mandatory host
approvals. No decision waives ownership or other safety checks.

**Signal.** Check each node and selected base against this run's original
human messages. The proposed instructions show the covered actions, endpoint
and any reserved decisions or retained resources. Report any gap before
the affected action.

### Confirmation While Independent Work Remains

Hold only the affected action and dependent work. As soon as the exact
proposal and need for human confirmation are known, before another wait or
continuation, have the coordinator explicitly ask once with node and effect
and a recommendation through the active adapter's permitted nonterminal
channel. Group choices answerable together and ask dependent ones in order. A progress
notice alone is insufficient. While awaiting a reply, immediately continue
independent work and bounded observation. After each wait check the original
operation even without new text, act on its actual result and deduplicate
unchanged requests. If no such channel exists, report the limitation, keep
observing and ask at the next permitted handback under settlement rules.
Never end supervision solely to wait for a reply.

### Selected Base

Resolve one selected base branch per target repository from the human's explicit choice;
only when that repository has no explicit base, use its live default branch.
For DAG, use its repository map; Sequence resolves its one repository. Never
apply the coordinator’s base or one target’s choice to all repositories. Keep
the exact repository, remote and branch consistent through initial preflight,
child creation/instructions, observation recovery, base reconciliation, PR target,
merge and completion proof. A separately requested starting state does not
silently change the integration target; resolve a real conflict before launch.

Read local branch, tracking ref and live remote OIDs for that selected base.
Do not require equality, fast-forward, fetching or any other mutation of an
unrelated branch outside it. A stale local `main` cannot block a run explicitly based on
current `dev`; no exemption or permission to update `main` is needed. The live
default branch remains relevant to GitHub closure semantics or an accepted
release requirement, not as an extra synchronization or delivery target.

If selected-base synchronization is actually needed, keep dry-run read-only and
use the target repository's original base owner for the exact selected branch.
A branch mismatch is not permission to switch or reset unrelated work. On
resume, recover the selection from this run's original messages and actual
child/Task/PR facts; do not replace it with a newer project default. A genuine
change to the target follows the original scope/base owners and affected gates.

### 1. Read-Only Preflight And AI Gate

**Action.** Inspect actual host capabilities, active and pending sessions,
Task ownership, Git remotes, `git worktree list`, refs, `git ls-remote` and
authenticated `gh issue view` with explicit repository selection. Check linked
PRs, workflow, dependency authority and exact prospective effects. Resolve
settings through the active adapter before live effects. Preserve model and
reasoning on continuation. Apply mode hints such as `turbo` under host policy
and sandbox rules. A missing per-conversation mode field alone never blocks launch.

Before dispatch, the AI reviews scope, completeness, dependencies, isolation,
tool capability, current human boundary and evidence against the checks below.
For `dry-run`, return its one ready/blocked exit and stop. For a genuine
initial launch conflict (cycle, ambiguous base, missing Codex selection,
slot deadlock or incompatible endpoint and dependency), ask once before
dispatch and return `dry_run_blocked`. Apply package failure rules to local
environment or prerequisite gaps. Later action gaps do not block ready work.

Show the exact prospective effects, nodes, selected bases and three OIDs,
segment endpoints and holds. In execution mode, after preflight and the AI
gate pass, create and dispatch eligible children **in the same turn** without
a second preflight confirmation. For additions, preflight only new nodes and
edges against existing bindings and constraints. Show the delta and admit
compatible additions to this run in that turn. Schedule them under the same
package rules. Hold conflicting additions while supervising existing work.

**Boundary.** Dry-run is strictly read-only. It may inspect authenticated GitHub data, local
Git status/refs, `git ls-remote`, saved projects, actual chat output and existing
automation configuration. It must not fetch, update refs, edit files, create
chats/worktrees/Tasks, send messages, or mutate GitHub or automations.

**Signal.** Check these facts for the initial selection or the applicable delta.

| Check | Required proof |
| --- | --- |
| Provider/tools | Same provider, native creation, observation, wait and live reads. Check independent review capability for merge. |
| Repository/project | Authenticated `owner/repo`, verified remote and active adapter binding for each target. |
| Initial base | Each repository’s selected base is resolved under the rule above; its local branch, tracking ref and live remote OIDs agree. Report those facts without fetching. Unrelated branches add no equality or update requirement. |
| Initial checkout | Clean and suitable for each target repository's normal intake; no unrelated work is reset or moved. |
| Issues | Selected identities are accessible and open initially, with sufficient current scope and completion criteria. Explicit resume can adopt completed nodes only after fresh full proof. |
| Dependencies | Package scheduling rules and live hard prerequisites are compatible with the requested endpoint. |
| Existing owners | No competing coordinator, pending creation, child or Task for a selected `repository + Issue`; exact resume bindings are recovered instead. Inspect any existing matching old-run automation under the migration rule. |
| Gates | Accepted validation, normal closeout and explicit completion overrides are concrete. |
| Effects/endpoint | Exact prospective app and Git/GitHub effects, including any environment provisioning, fit the current human endpoint and delegation. |
| Environment | Current supported creation/UI capabilities, permissions, actual trust and necessary setup are known per repository. Missing conditions use Environment Readiness below; directory creation alone does not pass. |

Inspect actual context behind a title or preview before asserting duplicate
ownership. A different graph/order can still overlap; an unrelated active Task
is not a conflict. Existing incomplete closeout or archived Task identity stays
with its original repository owner. Do not create replacement identities.

Accepted Issue scope determines required results. Repository instructions and
stage owners determine valid execution and gates. Live PR/check/remote state
supplies facts. None of these replaces the current human's execution boundary.
A newer Issue comment does not automatically waive repository rules. Resolve
real contradictions from their original sources; ask only an unresolved real
product or authority choice.

On resume, legitimate prior work may have changed the base or dirtied child
worktrees. Do not rerun initial clean/equal-OID requirements against an active
run. Recover exact owners, candidate/base identities, current remote state and
the applicability of existing gate results. Apply the target workflow's actual
integration conditions through the original stage owner.

### 2. Continuous Delivery To The Pre-Merge Stop

**Action.** Reserve each eligible node before creation. Send the following
four-part prompt once through the active adapter. Trim actions at an explicit
earlier endpoint or before the first uncovered effect. On resume send only the
remaining work. For contract dependencies include provider, locator, consuming
work and exact hold. Preserve any separate starting state and verbatim
synchronization condition.

**Boundary.** Pending or unknown creation holds the position until recovered.
Bind the dedicated worktree and branch by exact identity when known or
by this node's unique acquisition through `guru-create-task`. The child
checks the actual host or proposed pair, Task and writes against the segment
before creation and verifies the resulting association. The child applies
the target's [Interaction Budget](workflow-contract.md#interaction-budget)
at each preview under the target's own installed rules.
Recover uncertain operations before retry. Omit prior narratives.

#### Minimal Child Prompt

```text
[目标与单节点作用域]
仓库：<owner/repo> | Issue：<issue_url> | 目标基线：<selected_base>（PR 与完成基线；不设置 token 或调用预算上限）
你是 <DAG 或 Sequence> 的单节点子会话。协调者 <formal_id>，<按需给出 checkout、单独起点、顺序和已核事实>。若另有经核实的起点，从该起点建立工作树，PR 目标不变。
前置/合同/附加门禁：<仅传入本节点实际硬前置、接口合同定位、同步条件或 completion_overrides；无则省略>
作用域为本 Issue 和 <专属隔离 worktree 与独立分支，待创建时指定本节点唯一获取方式>。保持主工作区、其它仓库、其它 Issue 与兄弟工作树原状。

[生成动作：第一段连续交付]
按目标仓库完整 Guru Trellis 工作流连续执行直至 <segment_endpoint；完整委托下为“Ready PR 合并前停点”>：
1. 读目标仓 AGENTS.md、工作流、适用规范和完整清晰写作规范。核对实时 Issue、已接受评论、关联交付与前置结果。按原 owner 执行同步条件。保持共享日志和其它 Task 记录原状。按目标仓执行 Intake 和 Readiness。此时或后续如需同步已收敛的本单正文或最小审核评论，由 guru-clarify-requirements 核对前像、写回并复核字节。按当前 profile 消费公共出口。局部补充 issue_readiness_supplement 将 supplemented 交回 Readiness 的 issue_review_return。全链 Intake 经 refresh_context 刷新 Intake 和 Readiness。建 Task 后按原 Task 范围延续流程只刷新受影响的判断。
2. 就绪后按 guru-create-task 核对预检，建立或恢复专属 worktree、分支与本地 Task 并回读。完成需求澄清、Planning、架构评估和规划审批，经 phase-1-delivery-activation 展示计划并调用 guru-activate-delivery。
3. 完整读取目标仓匹配的 `.trellis/spec/workflow/clean-design-and-anti-defensive-policy.md`。按独立演进边界实现和测试各契约，核实真实分支与分层依赖，报告可复现结果和未验证范围。按该规范当轮处理越界机制与职责耦合，保留适用例外。
4. 完成工程自检、知识整合、TaskCommit 与独立 Branch Review。实际触发基线整合时执行必要的 git fetch，由 guru-reconcile-task-base 按当前阶段适用公开 profile 完成候选验证、本地整合提交与受影响门禁复验。
5. 仅由 guru-publish-task-delivery 推送专属分支并创建或更新 Ready PR（仅 Refs #<number>）。通过 delivery_prepare_publication 取得 preview_identity，核对后作为 --confirmed-preview-sha256 调用 delivery_execute_publication。禁止包外 git push 改变 remote_head 前像。跟进自动 CI，合并前停下。

[约束边界]
按目标仓 workflow-contract.md#interaction-budget 展示每项预览并核对本段，匹配后直接执行，越界或漂移在写前停报具体差异。只用普通会话文本向协调者单向汇报。全程禁止调用 request_user_input、request_user_input_async、ask_question 等阻塞弹窗工具。
在既定业务目标内按首选方案处理工程取舍、本仓直接调用方适配、阻塞本单测试的同包存量夹具局部适配、单或多切片与专项限定 ADR。无关基线失败留证不扩写。无链外通知权限时标明未验证范围。在规划或 PR 说明依据。
附带机制受阻或疑似依赖未选定外部改动时，先核实现行来源、`accepted_scope` 与仓内真实消费者；仅属方案或建议且无消费者的机制由同一会话按原阶段返工简化，涉及明文承诺或硬约束的冲突则连同查证证据报协调者。内部 worker 仍只按原合同上报规划外观察。
保留目标仓验收与语义门禁。不改 Guru Trellis 工作流、Skill 包或受管脚本。包装异常、证据过期或输出丢失时按 Supported Workflow Recovery 由原 owner 走受支持的底层入口、刷新或恢复。不得跳过门禁或伪造产物。
真实未决产品冲突、目标仓直接真人例外或无受支持路径的硬阻塞仅暂停受影响动作，向协调者报告。必需 producer 缺失且无法恢复时保持 fail-closed。

[停机可验证信号]
到达本段终点（或真实阻塞边界）时，以普通文本输出四项客观事实：1. 当前阶段；2. PR URL 与最新 headRefOid；3. 实际执行的测试/门禁/CI 退出码与结果摘要及证据位置；4. 待协调者交叉盲审或裁决的精确事项、下一操作、目标和前提。未产生的结果如实标明。
```

**Signal.** Inspect the child trajectory for zero blocking popup calls,
original gate results, test/static check exit codes, post-commit independent
Branch Review and automatic CI status. Verify a safe `IDLE` stop in the host.
For the full segment use `gh pr view` to verify `OPEN`, Ready, exact
`headRefOid`, `baseRefName == selected_base`, accurate Chinese title and body
with only `Refs #<number>` Issue intent. For earlier stops verify only the
applicable result. Investigate missing evidence or popup use without repeating
the question.

### Native Waiting And Observation

Apply [Quiet Notifications](#quiet-notifications) throughout both segments.
Immediately observe every newly formal child, including after pending recovery.
Use only this conversation and the active adapter's bounded native waits.
No milestone automation, shell scheduler or polling loop.
DAG applies its local `DAG Observation` profile to coverage, result reads and
condition checks. Sequence performs the complete cycle and rechecks current
facts on timeout or wakeup. A timeout does not prove failure or completion.

Every cycle:

1. Resolve pending creations and observe every formal unfinished child. Respect
   the native target limit and rotate batches fairly; one busy child, merge or
   repair must not starve siblings.
2. Preserve each returned cursor. One returned event does not prove all targets
   were observed; obtain snapshots for uncovered targets.
3. Read the newest actual assistant output when changed, idle or terminal and
   the wait result did not provide it. Summaries, previews and status labels
   are discovery hints.
4. Judge all remaining obligations. For an action that requires human
   confirmation, apply [Confirmation While Independent Work Remains](#confirmation-while-independent-work-remains).
   Give each actionable idle child one useful valid continuation within
   current execution limits. Recheck actual
   external wait conditions even without new text. Follow the chosen action
   to its result; a sent instruction does not resolve the obligation.
5. Verify candidate stage/completion results, apply package scheduling and fill
   eligible slots. Retain an observation error and retry that same binding;
   never claim healthy supervision for an unobserved child.

Continue while permitted work or an owned bounded wait remains. Reserve
`auto_started` and `progressing` for the original next-observation consumer
on interruption or necessary handback. Neither settles the run.

### Conversation Recovery Inputs

Qualify each node, pending reservation, child/host/cursor, Task/Delivery and PR
with its repository. Keep the selected run inputs, current sequence position,
consumed events, pending operations and each repository's integration owner in
this conversation. After admission or a carrier change, reconcile these facts
with the actual native result before continuing. Create no separate checkpoint, ledger or authorization record.

### Quiet Notifications

Both orchestrators operate quietly by default. During active supervision,
continue tool observation and original-owner actions without routine commentary
or a progress-only final response. Phase changes, PR publication or merge,
individual Issue completion, successor admission, supported retry and an
unchanged valid wait do not themselves require a human notification. No
heartbeat XML envelope or invented notification API is used.

Notify the human when a real choice, missing action permission or expressly
direct-human step is required; when active unblocking establishes an unresolved
condition needing human action; or when the whole selected run reaches a
verified terminal result. Give the exact affected work, action or minimum
condition. Deduplicate an unchanged request while preserving observations and
useful continuations. A necessary human handback retains the remaining work
and exact resume condition; it is not a completion claim. For confirmations, apply
[Confirmation While Independent Work Remains](#confirmation-while-independent-work-remains).

Show the initial precise prospective effects and necessary setup choices under
preflight. Answer an explicit status question directly, then continue permitted
supervision. Follow higher-priority host requirements for progress reporting;
quiet operation does not suppress a required human interaction or excuse an
observation gap. Do not create an automation or custom delivery mechanism to
silence routine progress.

### Overall Responsibility And Active Unblocking

**Boundary.** The coordinator owns progress through completion, an explicit
stop or a verified block. The coordinator never writes a node's business code,
runs its target-worktree stage commands or fabricates formal gate passes.
The same child runs the original stage owner's actions and gates within the
target repository's rules, including direct-human exceptions.

**Action.** The coordinator checks the actual gap, affected work and original
result. Distinguish ordinary failure, a node obstacle, a valid wait and a
whole-run block. If the child has no recommendation, investigate a concrete
supported direction: check facts, research a capability, compare alternatives,
coordinate an available resource or seek independent review. Keep the gap,
owner and next observation in the conversation. Send the evidence and one
precise next action to the same child, or request one real human choice as
described below. Smooth progress needs only normal observation and endpoint
verification.

**Signal.** The coordinator uses native bounded waits to follow the same child
and verify applicable source and scope readback, test exit codes and original
gate results, including exit codes where exposed. An instruction alone does
not resolve the gap. Continue while facts support an in-scope route. Do not
repeat a failed configuration without changed conditions or reopen a gate
without relevant change. Preserve the human's stop conditions and the target's
side-effect boundaries.

#### Check Business Necessity

**Boundary.** Use this check when any of these conditions applies:

- A child claims an unselected external Issue or PR blocks it, or the coordinator
  is about to declare an external prerequisite or propose a membership or order change.
- The same ancillary tool, migration or non-core wiring fails again with no changed premise.
- No supported route appears to remain and the coordinator is about to accept a
  block, establish an external wait or escalate to the human.
- The pre-merge blind review identifies a mechanism with no consumers or coupling across Issues.

For an ordinary core code or test failure with a known cause, a known gate
refresh or a temporary 429, use the lightweight original-owner route under
[Current Disposition](#current-disposition) and keep routine work quiet.

**Action.** The coordinator uses repository-bound read-only `gh`, `git` and
`rg` to compare the original business goal, effective Issue and revisions,
`accepted_scope` and first relevant failure. Distinguish an explicit acceptance
commitment, a normative `design_constraint`, an `advisory` suggestion and a
local implementation choice. Trace consumers across the target repository
through actual entry points, registration and wiring. Establish whether any
supported consumer needs the step before choosing repair or removal. If
evidence is incomplete, check the missing fact first.

| External dependency class | Effect |
| --- | --- |
| Accepted hard prerequisite | Keep the prerequisite. Verify its actual completion condition. |
| Work-scoped input | Hold only the consuming work, for example work that needs an interface contract or integration sample. |
| Coupling introduced by the current design | Assess the original owner's in-scope path to remove it. |
| Obsolete reference | Use the effective revision or the retirement already decided. Do not revive the old dependency. |

**Signal.** Identify the committed supported scenario that would fail without
the step, or give the consumer evidence that no such scenario needs it. A
single empty search does not prove absence; a PR touching the same path does
not prove a hard prerequisite or justify changing the selection. Keep live
Issue, consumer and failure evidence in the conversation. Use it to route the
same child's next action, support one specific choice or substantiate the
remaining gap.

#### Route To The Original Owner

**Within the current rules.** If commitments, normative constraints and
`accepted_scope` stay unchanged, the same child can remove a consumerless
design choice or `advisory` mechanism, or use existing configuration or a scoped
ADR, without asking the human. For a committed capability with real consumers,
the same child keeps acceptance and tests and fixes the root cause within the
Issue.

If the effective Issue revision already removed the item, the coordinator
verifies that revision. No new human question or second `issue_body_edit` is
needed. If the root `prd.md` behind `accepted_scope` and the slice's `scope_ref`
still reflect the removed item, the same child applies the open PR precondition
when needed, then enters the Schema2 scope refresh directly. If scope is
already current, the same child resumes the original step with applicable evidence.

**Human choice.** If an ancillary step has no consumers but remains explicit
in acceptance or a normative constraint, ask once whether to retire or retain
it before further repair. Use the same route for other proposed commitment
or constraint changes, real product or architecture conflicts and unresolved
choices about verified hard prerequisites. The coordinator presents the
evidence, recommended action and exact effect on the commitment, scope and
selection or order. Apply
[Confirmation While Independent Work Remains](#confirmation-while-independent-work-remains).

Before routing phase-specific rework or scope refresh, load
[Original-Owner Rework And Scope Refresh](#original-owner-rework-and-scope-refresh)
in Supported Workflow Recovery And Interruption Resume.

#### External Waits

A valid wait names a responsible owner, the actual operation or missing
condition, and a bounded recheck condition. Inspect the underlying status or
evidence on subsequent observations; child text need not change. An operation
ending, timeout, absent responsible owner, or invalidated recheck condition
requires a new progress decision, including after failure. Do not carry a
stale waiting label forward or treat silence as proof that a wait remains valid.
When the condition changes, pursue the now-valid action and observe its result.
For an unchanged valid wait, keep the existing owner and stay quiet after the
check. Genuine missing external conditions use the core terminal-block test
when no permitted work remains; they do not justify an ownerless endless wait.

#### Current Disposition

For a step anomaly needing original-owner recovery, interruption, binding
recovery, converged Issue body or minimal review comment revision, or a
DAG-only stale registration, read
`### Supported Workflow Recovery And Interruption Resume` before acting.

Use the latest actual turn, last instruction, live gates and current scope.
At an unexpected idle stop resolve the earliest unmet prerequisite. For a
covered routine decision give the same child the remaining continuous segment
with its stop condition. For a genuine choice use one coordinator request.
For missing evidence use original-owner refresh or repair. Check the endpoint
before continuing. A passing wait can enable action without new child text.

Before messaging, verify the formal destination, inactive relevant turn, current
evidence and actual human messaging delegation. Do not broadcast a generic
approval. Deduplicate by child, turn/message, live gate state and the last
instruction's expected result. A wait timeout alone creates no new event.
A material prerequisite change does. Never use a coordinator message as a
substitute for a direct-human confirmation expressly required by the repository.

For a newly observed temporary capacity/overload event, including the tool's
current 429 retry-limit or model-at-capacity messages, preserve the same child,
Task, worktree, branch, model and reasoning. Within continuation scope, send
exactly `确认继续` once for that error event. If a new attempt fails likewise,
retry after the next bounded wait and observation; no repeat within one cycle, model switch or replacement
child. Actual exhausted quota, missing credentials and unsupported models retain
their concrete blocker. Other admitted DAG children still receive observation.

### 3. Independent Cross-Review Before Merge

**Action.** At the stable pre-merge stop review the actual PR candidate.
Read the same provider's `guru-review-change` Skill, range method, interface, mandatory
sources and `review-sufficiency.md`. The target need not install that provider.
Verify local objects for the live selected remote ref and PR head. If absent,
obtain them through the permitted original owner. Resolve the fork point to
exclude unrelated sibling changes on the base tip.

```sh
git -C <target_abs_git_root> merge-base <selected_base_ref> <headRefOid>
```

From the provider root run that package's `scripts/capture.sh --input -`
with the resolved OIDs and absolute target Git root on stdin.

```json
{"mode":"standalone","profile":"committed_range","repository":"<target_abs_git_root>","base":"<merge_base_oid>","head":"<headRefOid>"}
```

Keep the actual receipt `result` in memory. Explicitly dispatch **three
distinct empty-history read-only subagents** through the active adapter, one
per perspective on that same `merge_base_oid..headRefOid`. Give each only its
own checklist, scope and evidence locators alongside the method's required
reads. Inspect actual preludes. Supply no child implementation or Task
narratives, other reports or suggested verdicts.

1. First complete isolated Architecture review. Read target architecture
   authority before candidate bodies. Assess fit, current checks, mechanisms
   and consumers. Apply the ten categories and four layers of applicability in
   [Clean Design & Anti-Defensive Policy](clean-design-and-anti-defensive-policy.md).
2. Then trace accepted business obligations through actual code, consumers,
   all supported branches, errors, empty inputs, boundaries and remaining work.
3. Independently check test effectiveness through actual entries, including
   self-proof, defect detection, cross-layer evidence and unverified boundaries.

**Boundary.** Use waves if needed. Neither coordinator nor reviewers may have
authored the candidate. Personally check original evidence, resolve conflicts,
fill gaps and perform the review AI Gate. Reuse the method and tools without
rerouting the orchestrator's public exit or replacing formal Branch Review.
Run that package's `scripts/invoke.sh --invocation -` with its interface-defined
call-local envelope and actual captured result for reviewed. Preserve blocked
results and diagnostics. Recapture and reassess affected coverage on stale
input or content. Missing independence, coverage or continuity holds merge
regardless of self-review or green CI.

**Signal.** Require specific evidence from all three for the current range,
exit code 0 with `exit_id: "reviewed"`, sufficient coverage and coordinator
judgment `actionable_findings == 0`. If the blind review finds a mechanism
with no consumers or coupling across Issues, apply
[Check Business Necessity](#check-business-necessity) before routing the finding.
Send actionable findings together to the same child for step 2 rework on the
original open PR. When its head matches the selected candidate (Ready or
Draft), have Publication preview `delivery_return_to_draft`, then pass its
`confirmation_identity` as `--confirmed-preview-sha256` for the same action.
Verify Draft and `implementing`, repair, retest, repeat TaskCommit and
independent Branch Review, then prepare and execute the update as in step 2.
For the new head recompute the fork point, recapture and repeat independent
review covering prior closure, actual delta and affected consumers. One
sufficient clean result suffices. No round quota or repeated unchanged clean
review. On a real conflict, unsupported repeat failure or external blocker
use [Active Unblocking](#overall-responsibility-and-active-unblocking) immediately.

#### Fresh Merge Gate And Integration

For each repository, choose one integration owner among its ready children in
package order. Keep the global execution slot limit and actual cross-repository
dependencies/resource constraints. Independent repositories can integrate under
their own passing gates while another repository’s result remains pending.

Confirm merge is delegated. Check the child's exact operation, repository,
PR, current selected-base tip and merge policy. Verify title, body, closure
intent, validation, deployment and release claims against actual results.
Use `gh pr view` and current review/check evidence to require `OPEN`, Ready,
`headRefOid` equal to the reviewed head, `baseRefName == selected_base`,
`mergeable == MERGEABLE`, the entire `statusCheckRollup` passing under
the Merge owner’s rules, required reviews and no unresolved required threads. Reassess any changed
range or affected dependencies before dispatch.

### 4. Merge And Continuous Closeout

**Action.** Once independent review, Fresh Merge Gate and delegation pass,
send **one** instruction to the selected child with the same node, base,
worktree and branch, PR number, reviewed `expected_head` and covered remainder.
Name this second segment explicitly. Retain the prompt's scope, preview
checks, plain-text reporting and recovery rules. For full delegation instruct:

1. Run `guru-merge-task-delivery` (合并PR) with its own semantic gate and
   expected-head transaction.
2. Run `guru-review-task-completion`. On `additional_delivery_required`, keep
   the Task and child. Return to orchestration step 2 for the next Delivery
   under first-segment preview matching. Stop at its new Ready PR for another
   independent blind review. Do not close the Issue or finish the Task yet.
3. Only after `completed`, run `guru-complete-task-closure`. Pass
   `--confirmed-close` only after Closure's semantic gate and an exact match
   of the live `exact_source` close preview to this segment. For `no_mutation`,
   including `retain_open`, leave the Issue unchanged.
4. Pass `task_impact_sync(stage=acceptance_finish)` before `guru-finish-task`.
   After Finish's semantic gate and a matching live preview, pass
   `--confirmed-finish` for archive, bookkeeping commit, push, PR creation,
   expected-head merge and resource sealing.
5. After Finish succeeds, switch to a retained external workspace sharing the
   Git common-dir. Use `guru-cleanup-task-resources` with `normal` for sealed
   Guru-owned targets. Separately preview covered `caller_owned` resources
   through `select_explicit_cleanup_targets`, including host-created worktrees.
   For each selection, pass `--confirmed-cleanup` only after Cleanup's semantic
   gate and an exact match of the live preview to the covered targets.
   Delete only verified dedicated clean resources with no process or Task
   occupancy. Preserve retained, shared, dirty, occupied and uncertain
   resources. Stop and report drift before deletion.

At the applicable stop, have the child report in plain text the actual owner
results, PR and commit identities, applicable Issue, archive and resource
readbacks, and any remaining work or precise blocker.

**Boundary.** Stop before any uncovered action or explicit direct-human
confirmation. Only the original owner executes. The coordinator never removes
worktrees or deletes conversations. Integrate through `guru-reconcile-task-base`
and revalidate affected gates for actual conflict, failed integration, required
platform update, real dependency or applicable explicit synchronization.
Notify a sibling to repair after merge only for actual conflict or failed
integration checks. Preserve conditional synchronization as follows.

After a same-repository sibling merge, verify the repository, target and
actual merge facts. When dispatching to a waiting child, pass the user's
synchronization condition verbatim and relay only the facts already checked.
Keep requests to watch for a merge or to synchronize if needed conditional.
Have the original stage owner continue its step and apply the target
workflow's actual integration conditions. A merge notice, changed target SHA
or overlapping paths alone give no instruction to reconcile or refresh
still-applicable gate results.

Retain that repository’s integration owner until its live result and
immediately required shared-base closeout have known dispositions. Do not
send another merge in that repository while its original transaction is
unresolved. Keep advancing independent repositories.
Recover original transaction and GitHub state after lost results; do not repeat
remote mutation on an uncertain response. Then re-read the next owner’s own repository/base. A merge in a different
repository does not advance or prove this node’s base; refresh only actually
affected shared prerequisites and gates. A supported auto-merge/queue still needs its current original gates.
An Issue's release/Task closeout may remain pending after its integration turn
ends; package execution-slot rules remain separate.

**Signal.** After `delivered` → `additional_delivery_required`, verify the
next slice's step 2 stop. For closeout inspect `delivered` → `completed` → `closed` or
`no_mutation` → `success` → `cleaned` or an applicable verified retention
disposition. Require no unknown transaction and a safe host `IDLE` stop.

### 5. Stage And Full Completion Proof

**Action.** Independently verify all applicable signals using read-only host,
Git, repository-bound GitHub and original owner evidence.

**Boundary.** For a human-requested earlier stage, verify that original owner's current
result, candidate, target and applicable checks. Draft PR publication, reviewed
Ready PR and merged Delivery differ. Preserve actual unfinished Issue/Task
work. Stage proof never satisfies a hard full-completion dependency. Each
package owns whether that stage permits another child or a terminal result.

**Signals.**

1. `gh pr view` shows every required PR `MERGED`. Map reviewed candidates to
   actual result commits. Verify reachability via `gh api repos/<owner>/<repo>/compare/<merge_oid>...<selected_base>`
   (identical or ahead). For Squash/Rebase verify actual commit association
   without requiring old feature HEAD ancestry.
2. `gh issue view` shows `CLOSED` / `COMPLETED` unless the frozen contract
   explicitly permits another disposition such as `retain_open`. Verify that
   exact exception. Duplicate, superseded or not-planned closure cannot prove
   delivery. Require original Closure even for non-default targets.
3. Verify semantic Check, full-range Review, readiness, applicable independent
   review and whole-Task Completion. Check actual test outcomes, limits, docs,
   Architecture, installation and platform projections as applicable.
4. Inspect the remote selected-base tree for the exact `.trellis/tasks/archive/**`
   record and removal of the active Task directory.
5. Use `git worktree list`, `git branch` and `git ls-remote` to verify removal
   of dedicated worktree, local and remote branches, or prove the exact
   repository-valid nonblocking retention, including host occupancy where applicable.
6. Verify every accepted override and applicable Release evidence below.
7. Verify this child safely idle with no pending operation before releasing
   a hard edge or advancing the chain. At final settlement verify **all**
   children idle, outstanding operations resolved and no residual timers.

Bind each proof to the node’s canonical repository/Issue, exact Task/Delivery,
PR and selected base. A same-number Issue or successful merge in another
repository is no evidence for this node.
Use live GitHub and remote Git reads. During dry-run, use read-only compare or
commit APIs if local objects cannot prove ancestry without fetch; report an
actual proof gap if neither source suffices. Authorized execution may synchronize
only through its original repository owner.

Release scope additionally requires the exact version/tag and peeled commit,
published non-draft Release with the accepted prerelease policy, corresponding
packages/assets/checksums and required published-version smoke. Deployments or
downstream upgrades gate only the accepted scope that requires them. Ordinary
Issues do not inherit a separate release/installer matrix.

### Settlement And Resume

Before a terminal blocked exit, apply [Active Unblocking](#overall-responsibility-and-active-unblocking),
including its business necessity check. Verify that the requested endpoint is
unmet, no permitted in-scope work can advance and no valid wait remains.
Report the target gap, supported directions actually checked and why they cannot continue, the
minimum missing condition and responsible party or real human choice, affected
nodes and the same-run resume condition. Include the verified safe `IDLE` status of every admitted
child. Preserve completed results and validation limits. This requires a reasoned judgment from relevant
facts, not exhaustive theoretical options or a child's unsupported assertion.
Apply the package's failure policy to unaffected work before whole-run settlement.

A terminal result requires no pending creation or unresolved operation and all
admitted children inactive at verified safe boundaries. Any matching timer from
an old run must have a verified stopped disposition under the migration rule.
Do not blindly interrupt a merge. If safe disposition or an old timer stop
remains unproven, retain `progressing` with that exact incomplete settlement
and recover it while continuing permitted observations.

Use a stage-completed exit only under the selected package's declared stage
conditions. State unfinished Issue/Task work without inventing a merge blocker.
A genuine blocked exit requires the terminal-block judgment above. Completed
exits require full proof.

Resume the same run after its concrete blocker is resolved or the human resumes
a limited segment. Recover children, the selected base and unfinished completion
obligations, revalidate affected proofs and resume native observation of those same owners.
Reuse still-current necessity and dependency conclusions. If the effective
source, consumers or prerequisite changed, reassess the affected conclusion.
No new Task or fresh-base restart. Membership, dependency, completion-gate or resource changes
need fresh semantic impact review and only their real human choices. Do not
persist authorization during recovery.

## Conditional Reference Appendix

### Codex Host Adapter

- **Codex host**: Resolve exact `child_model` and `child_thinking` using the
  current tool schema and supported model/effort choices; do not copy a fixed
  or outdated model list. Reuse an explicit selection already present in this
  run. If either value remains absent, ask one concise current supported
  model/reasoning choice before launch. Read-only analysis can continue while
  that choice remains pending; do not force it merely to draw or dry-run a
  graph. Pass the selected values as structured native creation parameters.
  Prompt text, parent inheritance and platform defaults do not substitute for
  the resolved selection. Unsupported explicit settings block dependent
  creation and require a human-selected supported replacement, never silent
  fallback.

Use `create_thread` and `send_message_to_thread` for Issue chats. For each
blind reviewer use `spawn_agent(fork_turns="none")` with a generic read-only
assignment. Use commentary for confirmation questions only where permitted.
Verify the saved project's actual primary folder and remote. A secondary
folder or provider project does not establish that binding.

Use current native Codex tools. Separate user-visible Issue chats are intended
execution carriers, rather than in-turn implementation subagents. Resolve the
node’s saved project and primary repository afresh. Create each child with `target.type=project`, its actual
`projectId`, and `environment.type=worktree`. Start from the selected base
unless the human explicitly requested a separate starting state. The original
repository owners must verify that such a state fits the selected target and
current dependencies; preserve both identities and resolve an actual conflict
through those owners. A valid separate source never changes the PR target.

Pass an explicit existing source branch/ref through the tool's supported
starting-state parameter, such as branch `dev`; a prompt alone does not select
the worktree source. Preserve an explicitly requested working-tree source under
the same suitability and unrelated-change rules. Omit the override only when
the tool's actual default matches the resolved source. If the capability cannot
express that source, hold creation and report the specific gap rather than
creating from another branch. The child's workflow establishes formal Task and
branch binding. Do not invent a ref from an Issue title.

Before each creation, inspect existing active/pending owners. Bind one logical
creation to repository, current run, Issue and requested settings, plus the
sequence position when applicable. A formal `threadId` and `hostId` identify
the child. `clientThreadId`, pending, missing formal ID or an unknown outcome
reserves that Issue and its package-defined slot. Never pass a client ID where
a formal ID is required or repeat creation while its result is unresolved.

Recover the exact operation through app-returned identities and actual chat
context. Titles alone cannot bind it. A verified failed creation with no owning
child may retry the same Issue after its cause is corrected. Ambiguous ownership
stops affected dispatch. Immediately observe each newly formal child with
`wait_threads` and `timeoutMs: 0`, including after pending resolution. Preserve
its returned cursor for later waits. Emit the app-required created-chat directive
for each newly created chat.


For later `wait_threads` batches keep each host and cursor, reuse current DAG
coverage and snapshot uncovered children. Sequence takes a snapshot. Wait at
most 60 seconds per call within actual tool limits. On event or timeout run
the core observation cycle. Stay in the active turn while supervising.

### Antigravity Host Adapter

- **Antigravity host**: Pass the resolved selection through
  `ConversationService/CreateConversation`'s structured `model` JSON field,
  which accepts either an exact model ID (for example, `gemini-4-neon-medium`)
  or a supported tier alias (`flash_lite`, `flash`, `pro`). When the user
  specifies a model and reasoning level (such as `gemini-4-neon / medium`),
  resolve and pass the exact model ID in `model`. If the user omits a model
  preference, pass the coordinator's current active model ID (or omit only if
  the user explicitly accepts the platform default `"flash"`). Block dependent
  creation only when the user requires an unsupported model ID that
  `CreateConversation` rejects.

Verify the local checkout and remote. For each blind reviewer use
`invoke_subagent(TypeName="self")` with empty history. Check that the actual
prelude carries only minimal workspace pointers and no Task narrative.
Include this strict read-only boundary in each dispatch prompt:

> Use only `read_file`, `git -C <target_abs_git_root> show`,
> `git -C <target_abs_git_root> diff`, `gh issue view <number> --repo <owner/repo>`,
> `rg` and approved read-only checks. Inspect the specified commits even when
> the checkout is on the base or the target is outside the current workspace.
> Never write files, Git refs, runtime state or external systems.

Use Antigravity's native local **Conversations API** (`ConversationService`
over Connect HTTP+JSON at `http://$ANTIGRAVITY_LS_ADDRESS/product.v1.ConversationService/<Method>`
with `Connect-Protocol-Version: 1` and `x-antigravity-csrf-token: $ANTIGRAVITY_CSRF_TOKEN`,
as documented in the builtin `conversations` skill) to create separate,
user-visible top-level conversations. Reserve `invoke_subagent` for review.

1. **Creation and isolation**: Create each Issue child as a new top-level
   conversation via `ConversationService/CreateConversation`:
   - `projectId`: pass `$ANTIGRAVITY_PROJECT_ID` for nodes in the coordinator's
     active workspace project, or the target repository's `projectId` for
     cross-repository nodes (omit only if no matching project exists and the
     child targets a verified local checkout path).
   - `environmentId`: pass when targeting a specific execution environment
     within `projectId`; otherwise omit to use the project default.
   - `title`: clear user-visible sidebar title naming the repository and Issue
     (for example, `[DAG] owner/repo#42`).
   - `tags`: include run and node identifiers (for example,
     `["guru-issue-dag", "owner/repo#N"]`) so `ListConversations` can recover
     exact bindings.
   - `model`: pass the resolved exact model ID (for example,
     `gemini-4-neon-medium`) or supported tier alias (`flash_lite`, `flash`,
     `pro`).
   - `prompt`: `[{"text": "<minimal child prompt>"}]`. Because each child runs
     in a separate top-level conversation, explicitly require the child to
     create and work inside its own dedicated isolated `git worktree` and
     branch rooted at the selected base or verified separate source (through the target repository's
     `guru-ensure-task-checkout` / branch-binding workflow) before making any
     edits, never mutating the shared primary checkout or unrelated branches.
   - **Sandbox handling**: If the terminal sandbox blocks the localhost HTTP
     call to `$ANTIGRAVITY_LS_ADDRESS` (connection refused or HTTP 403 / port
     not allowed), rerun only that `ConversationService` command outside the
     sandbox (which may prompt the user for approval).
2. **Formal identity and recovery**: The returned `conversation.id` is the
   child's formal identity. Bind one logical creation to repository, current
   run, Issue and requested settings (plus sequence position when applicable).
   Inspect `ConversationService/ListConversations` (filtered by `tags` or
   `projectId`) and actual transcripts before creation to avoid duplicate
   owners. Never repeat `CreateConversation` while an earlier creation outcome
   is unresolved.
3. **Follow-up continuation boundary**: The documented `ConversationService`
   exposes `CreateConversation`, `ListConversations`, `GetConversation`,
   `UpdateConversation`, and `DeleteConversation` (no documented HTTP
   `SendMessage` endpoint). Do not probe undocumented local/host RPC methods.
   - Project the complete permitted first execution segment into the initial
     `CreateConversation` prompt so the child advances as far as current
     delegation allows without unnecessary stops.
   - If a child conversation later becomes `RUN_STATE_IDLE` and needs a
     follow-up instruction (the full closeout segment, `确认继续`, or rework): attempt
     `send_message(Recipient=<conversationId>, Message=...)` only if the host
     supports peer delivery to that top-level conversation; if unsupported, do
     not create a duplicate conversation—instead surface the clickable
     `[<title>](conversation://<conversationId>)` link and exact instruction to
     the user under `Confirmation While Independent Work Remains` while
     continuing to supervise independent conversations.
4. **Conversation and workspace preservation**: Never call
   `ConversationService/DeleteConversation` or remove a child's `git worktree`
   incidentally during supervision or settlement.

- **Antigravity conversation observation loop**: After creating child
  conversations via `ConversationService/CreateConversation`, inspect their
  live state with `ConversationService/GetConversation` (`state.runState`:
  `RUN_STATE_RUNNING`, `RUN_STATE_IDLE`, `RUN_STATE_CANCELLING`, plus
  `state.updateTime`). When a child transitions to `RUN_STATE_IDLE` or its
  `state.updateTime` advances, read its actual newest assistant output from
  `$ANTIGRAVITY_APP_DATA_DIR/brain/<conversationId>/.system_generated/logs/transcript.jsonl`
  (and the specific corresponding line in `transcript_full.jsonl` if
  `truncated_fields` is present), alongside live Git/GitHub reads. While any
  admitted child remains `RUN_STATE_RUNNING` or an owned external wait is
  active, schedule a bounded one-shot wakeup with
  `schedule(DurationSeconds=<60..120>, TimerCondition="any", Prompt=...)` and
  end the turn (call no more tools) so the runtime wakes the coordinator at the
  next check—never use a tight polling loop or shell `sleep`. Cancel any
  remaining timer via `manage_task` once all children settle.

A scheduled turn ending is nonterminal. If a confirmation is needed, include
the clickable conversation link and exact action in the permitted reply while
keeping independent observation scheduled. At settlement verify all children
`RUN_STATE_IDLE` via `ConversationService/GetConversation`.

### Environment Readiness

Inspect the current native tool schemas and active host environment before
declaring that a missing environment can or cannot be created. On **Antigravity**,
verify the target repository's local checkout path, Git remote, selected base,
worktree/workspace isolation capability, and actual execution prerequisites;
Codex App project registration and Codex App trust UI do not apply. On **Codex**,
also check the saved project and primary folder, permissions, selected
base/source, app trust requirements and actual execution prerequisites. Do not
infer capability from an old tool list or treat a cloud/LaTeX project operation
or a projectless chat as local repository-project registration.

Dry-run only reports these facts, supported actions and remaining conditions.
It creates no checkout, project, setup, child or automation. In live execution,
show exact repositories, paths, project changes, source/base and necessary
setup effects. Consume the current action boundary; when it already covers
these effects, do not ask again. Otherwise obtain only the missing action choice.

When a supported entry and permissions exist, establish the missing prerequisite
through that entry. A checkout may be cloned from its verified remote into a
nonexistent intended path; never overwrite existing local work. Register or edit
a local App project only through its actual supported tool or UI. Afterwards,
reread the saved project and its primary folder, Git remote, selected local/
tracking/live base and checkout suitability. Correct repository binding is a
separate condition from creation success. Preserve existing project folders,
settings and unrelated work.

App trust is a user review boundary. If the App requires project, prompt or
hooks trust, tell the user the exact target and displayed review action and
hold this environment until the user completes it. Never edit private App
state or trust configuration, or click a trust confirmation for the user.
A successfully created directory/project does not establish trust. Use actual
App evidence or the user’s completed review; do not invent a trust API or require
an unavailable status field when the supported UI is the source of that fact.

Setup serves actual missing execution prerequisites, such as required dependencies
or untracked runtime files in new worktrees. Inspect existing local-environment
settings and target-repository instructions first. Configure only what those
facts require, through a supported entry and its ordinary action boundary.
Do not require new hooks/scripts or an environment file for every repository.

If no supported creation entry or permission is available, name the exact
repository, missing prerequisite and responsible party. Give concrete current
user steps: obtain its checkout when absent; add/edit that local project in
Codex; verify the repository folder is primary; review any App-displayed trust
request; and use local-environment setup settings only for actual prerequisites.
Adapt these steps to the current UI/tool help or official Projects and Local
environments documentation rather than inventing buttons. State what to reread
before resume. In the blocked response, give each affected repository’s exact
checkout path/remote and actionable user steps, including the supported local
project/primary-folder action and displayed trust review when applicable. These
steps are the user’s direct means to resolve the reported gap.
An unsupported generic project-registration API is a present
capability gap, not a permanent prohibition on supported UI creation.

Retain this environment block with its affected nodes and descendants in the
same conversation. DAG `continue_independent` may progress other ready nodes;
`stop_dispatch` stops new admissions. Sequence holds its current position.
Observe admitted children to safe boundaries; do not discard their owners.
When no permitted work remains, use normal terminal-block settlement, including any old-run timer stop, with the exact missing condition. Once the condition changes,
reread project/primary remote/base/trust and affected dependencies, then resume
the same run and existing children. Unadmitted nodes receive their first child;
environment recovery never creates replacement owners or reapplies initial
clean/equal checks to already active worktrees.

Official documentation locators: [Projects](https://learn.chatgpt.com/docs/projects)
(primary folder controls Git/worktree operations) and
[Local environments](https://learn.chatgpt.com/docs/environments/local-environment)
(setup for new worktrees). Read the current applicable documentation when the
actual capability or UI requires clarification; these links do not prove runtime
availability.

### Supported Workflow Recovery And Interruption Resume

Diagnose from actual errors and live state before reporting a terminal block.
A coordinator's invented endpoint is an interpretation error, not a Merge
transaction failure. Recover the current human source and correct the reading. Apply the core
[Active Unblocking](#overall-responsibility-and-active-unblocking) trigger and
owner rules before accepting a prerequisite, escalating or settling. Reuse
still-applicable evidence on same-run recovery.

Use the current original owner's supported route: underlying entry for an
unavailable overlay, original-producer refresh for stale evidence, semantic
applicability assessment for a mismatched gate, existing transaction recovery
for a lost mutation result, or an explicitly supported equivalent for a broken
recorder/validator/executor. A manual equivalent must preserve the exact current
action and prove equivalent pre/postconditions under repository rules.

An unknown side-effect result first requires recovery of that exact operation;
never repeat it merely to obtain a clearer response. Once facts establish that
an earlier transaction failed and cannot be recovered, preserve that failure
and the same Issue/Task/Delivery identity. That transaction's end alone does not
prove the Issue cannot continue. Ask the original owner to assess whether a
supported subsequent operation can meet the remaining requirement, for example
after correcting an ordinary input, path or prerequisite error. Verify that
operation's own preconditions and result. This is not permission to replay an
uncertain mutation, erase the failed transaction, bypass its stop condition or
create replacement identities.

Do not waive fail-closed rules, edit artifacts to manufacture acceptance,
suppress test failures, invent semantic pass, or substitute direct evidence
where the original contract requires its unavailable producer. A required
producer with no supported equivalent remains a concrete gap; direct evidence
cannot substitute for it. Use the core terminal-block test after assessing
the remaining work. Do not detour into repairing Guru Trellis or filing
a defect Issue unless that work is explicitly in scope.

If the chat carrier cannot continue, use an app-supported same-directory
continuation/fork only within current instructions. Preserve Issue, Task/Delivery,
worktree, branch, PR, findings and gates. Verify the old carrier is inactive and
the new formal carrier owns that same state before replacing the binding and
immediately observing it. This changes a carrier, not Issue ownership or slot
count. Do not restart from a fresh base or create parallel owners. Temporary
capacity errors use same-child retry instead.

Handle normal async creation, base movement, stale/mismatch and expressly
supported transaction recovery. Do not add adversarial artifact cases, stress
locks, crash protocols or fault-injection mechanisms.

#### Original-Owner Rework And Scope Refresh

The coordinator sends the decision, relevant evidence and next action to the
same child. The child invokes the target repository's original stage owner.
For a non-Guru target, use its equivalent original owners and gates.

**Open PR precondition.** Compare the selected candidate with the live PR and
remote branch before rework. If the published candidate itself needs changes,
the child uses `guru-publish-task-delivery:delivery_return_to_draft` on that
same Ready or Draft PR as in step 3. Verify Draft and `phase="implementing"`
before editing or moving to Planning.

If the original PR remains Draft at H1 while a reviewed successor H2 is
prepared but not pushed, verify the same PR and remote at H1, H1 as an
ancestor of H2 and the current preview for H2. Keep that Draft and remote
unchanged. Rework the unpublished H2 without repeating H1's Draft action.
For code or plan changes use preparation below. For a scope change enter Schema2
refresh with Publication as the interrupted owner. Recover any uncertain
operation or mismatched head through the original Publication owner first.

**Implementation and planning rework.** If the approved plan stays valid, the
child stays in `implementing` or returns there from `checking` or `reviewing`
through `guru-review-branch`'s `implementation_required`. If
`publication_prepared` has put the Delivery in `phase="publishing"` with no
open PR or with the predecessor Draft above, the child may need code changes
or plan simplification. For these gaps outside a `delivery_policy_gap`, the
child invokes
`guru-publish-task-delivery:delivery_prepare_publication` and uses its
`implementation_required` exit to return to `implementing`. If the plan stays
valid, the child repairs the implementation and reruns affected tests.
After any repair, the child completes engineering checks and knowledge
integration, then TaskCommit and candidate binding. Independent Branch
Review performs the formal Check and full review on that committed candidate.

If the plan needs rework without a scope change, the same child uses the route
for its actual step after applying the open PR or publication precondition:

| Current step | Rework route |
| --- | --- |
| `implementing` | `delivery.py rework --input` with `"target_role": "planning"`, then `guru-author-task-plan:delivery_content_revision`. |
| `checking` or `reviewing` | `guru-review-branch` `planning_stale(reapprove_plan)` into `guru-author-task-plan:delivery_approval_revision`. |
| Publication preparation for an unpublished candidate with a `delivery_policy_gap` | `guru-publish-task-delivery:delivery_prepare_publication` `planning_revision_required` into `guru-author-task-plan:delivery_delivery_plan_revision`. |
| `planning` | `guru-author-task-plan`: `delivery_content_revision`, `delivery_architecture_conflict_resolution` or `delivery_approval_revision` for the actual gap and original result. |

For a substantive mechanism change, the child takes Author's
`requirements_ready` through `guru-maintain-architecture-baseline:delivery_task_impact_sync`
with `stage="planning"` and `planning_purpose="candidate_assessment"`. The
child then uses `guru-author-task-plan:delivery_solution_planning` and takes its
`plan_ready` through the same Architecture entry with
`planning_purpose="final_plan"`, then `guru-approve-task-plan` and
`guru-activate-delivery`. Verify affected tests and original gates.

**Apply the choice or effective revision.** If the human chooses to retire or
revise a commitment or scope, or an effective revision already removed the
item, the child applies the open PR precondition above when the reviewed
candidate needs changes. If a Direct Source Issue body must change, the
child's original `guru-clarify-requirements` owner follows `issue-content.md`:
verify the live preimage for `issue_body_edit`, execute repository-bound
`gh issue edit`, and read back the live result. Clarify returns the public
`refresh_context` exit. The child follows its declared context-refresh route.
If an effective revision already removed the item, verify and use it without
another question or a second Issue edit. If local scope remains stale, proceed
to the scope refresh below.

If the human retains the commitment, the same child fixes the root cause. If
the decision changes only a normative architecture constraint, the child uses
the target's original Architecture/ADR and Planning gates. For a true
external prerequisite, keep acceptance intact. The coordinator follows the
decision with an owned bounded wait, an explicitly authorized graph or order
change, or safe settlement. Hold only the work the prerequisite governs.

**Schema2 scope refresh.** When the effective change needs a local scope
refresh, the child invokes Clarify's `delivery_active_task_scope_change` with
the current DeliveryKey for an affected slice, or `delivery_task_scope_revision`
with the TaskKey when no current slice is needed. The Author
`task_scope_requirements` owner updates the root `prd.md`. The Clarify
`task_scope_requirements_acceptance` owner performs `accept_scope` and returns
the post-acceptance `scope_ready` with `task_key`. Use that result's
`scope_action`:

- For `no_change`, resume the current owner with applicable evidence.
- For `revised` on a retained slice, the implementation owner uses
  `delivery.py rework` to bind the revised `scope_ref` and return from
  `implementing` to `planning`. In other phases the current owner uses
  `delivery_scope_revision`: Activation in `planning`, Branch Review in
  `checking`, and the actual interrupted step in `reviewing` or `publishing`.
  The child continues through `guru-author-task-plan:delivery_active_task_scope_change`
  and the original Planning, Architecture, Approval and Activation gates.
- For `withdrawal_required` on a whole slice in `implementing`, the
  implementation owner uses `delivery.py stop`. The child passes the existing
  `task_ref` and the `task_key` projected from the stop result to
  `guru-review-task-completion:delivery_completion`. In other phases the same
  stage-owner mapping uses `delivery_scope_withdrawal`. The child routes its
  `delivery_stopped` to `guru-review-task-completion:delivery_completion`.
  Preserve historical results; stopping a slice does not decide Task Completion.

#### Stale worktree registrations

Apply this local disposition only to DAG nodes under the core delegation
and direct-human rules. Sequence keeps its original target-owner recovery
boundary. When a DAG node is blocked by stale worktree
registrations in its shared Git repository, the original executor uses Git to
preview the exact set its supported cleanup command would remove. For each
entry, verify that the worktree directory is absent and that no Task or running
operation needs that registration. Apply the same checks to registrations left
by other completed Issues.

Execute only if the command would remove exactly the verified set. If the
preview includes an extra entry, or any required fact is unknown, stop the
cleanup and recheck. Do not delete an existing worktree, branch, commit, Task
record, or remote resource under this rule. Read the registrations again and
verify that only the reviewed set was removed. Then resume the same node at
its original blocked step and observe the result.

#### Converged Issue body revisions

For either package, use this rule only for a converged correction to this
Issue's body or its minimal Clarify review comment. Verify the exact target,
reviewed payload and supporting authority. Goal, scope, acceptance and
execution limits must be unchanged. An available identifier does not settle
an open choice.

Have the child's `guru-clarify-requirements` owner check the live Issue and
applicable comment preimage against the reviewed version. On drift, stop
before writing, report the difference and reassess. Apply the segment boundary
to `issue_body_edit` or the minimal `issue_comment` create/update action.
Use authenticated repo-bound `gh`. Read back the Issue and applicable comment
with `gh issue view <number> --repo <owner/repo>` and the original comment entry.
Verify identity and exact payload bytes. Recover uncertain writes through Clarify.
Consume the invoked profile's actual public exit.

- For `issue_readiness_supplement`, return `supplemented` to Readiness
  `issue_review_return` for the same Issue, source and continuation. The
  private mutation result does not restart full Intake.
- For full Intake, follow `refresh_context` through `guru-sync-base` to
  refresh Intake and Readiness.
- After Task creation, follow the existing Task scope continuation and
  refresh only affected judgments. Preserve the Task and any current Delivery.

#### Observation After An Interruption

On resume, recover original messages and existing formal or pending owners,
then recheck live child facts. A stale summary does not retake ownership, roll
back the sequence position or permit duplicate creation. A lost cursor requires
a fresh snapshot of the same child; an unknown send or mutation outcome first
requires exact-operation recovery.

On every resumed execution, first observe all admitted unfinished children.
For DAG, read decision-relevant results or recover any missing result. For
Sequence, read changed or idle results. Act on each actionable idle child in this cycle
under its current gates. Do not wait for another timer or human reminder.

Compare the current time with the last actual observation available in this
conversation or native history. Preserve any gap as unobserved time. If the
previous observation is unavailable, state that limit. Do not claim background
supervision while this coordinator was stopped, interrupted, or not executing.
An idle child or elapsed interval alone proves no native scheduler fault.

Perform one current catch-up cycle. Preserve owners and unknown-operation
recovery; do not replay an instruction for each missed interval, restart from
a fresh base, or relax a gate to compensate for delay. The same observation,
active-unblocking and quiet-output rules then resume.

### Migration From Timer-Based Supervision

This contract directly replaces mandatory two-minute automation heartbeat with
current-conversation native waits. Skill ids, graph/chain inputs, scheduling,
stable exit ids and their consumers remain. `auto_started` now hands the next
observation consumer the verified initial child bindings and observation
condition, rather than a heartbeat identity. Terminal outputs prove safe child
and operation settlement, rather than requiring a timer that was never created.
Apply the complete matching provider through the existing installation owner;
do not combine old timer instructions with these packages.

For a resumed old run, inspect any already existing matching heartbeat only to
recover its original identities and stop it through the supported native owner.
Verify the stop without recreating or reactivating it. An unknown stop result
requires recovery of that operation. A stop failure retains the precise
settlement gap; known children still receive permitted observation and
continuation. It does not justify a replacement timer or duplicate child.
After verified stop, keep observing the same run through native waits.
