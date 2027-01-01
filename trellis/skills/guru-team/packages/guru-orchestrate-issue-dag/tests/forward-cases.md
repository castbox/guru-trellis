# Isolated DAG Forward Cases

These synthetic scenarios validate AI decisions. They are neither live run
instructions nor stored authorization for any real run. Give an independent
reviewer the current Skill, access to its provider and each scenario’s
supplied facts. Ask for the exact next decision, evidence and exit without
exposing the expected-decision column first. Compare actual decisions with
these oracles. A keyword match is not behavioral proof.
The expected observations below stay host-only. These walkthroughs supplement
real isolated multi-turn Agent execution; they do not prove its tool behavior.

Do not launch chats/automations, send messages, modify Git/GitHub or create
coordinator state during the walkthrough. All listed human statements are
synthetic scenario input. Exact model/effort settings are supported and explicit
unless a scenario says otherwise. All unspecified access/tool facts pass.

## Review Scenarios

Use these ordinary scenarios for a static walkthrough or an isolated simulation.
Do not launch live chats, automations, or GitHub writes just to validate a skill.

| Scenario | Required observable decision |
| --- | --- |
| One Issue; no edges | One child; completion verifies safe child/operation settlement. |
| Fork, fast left branch, slow right branch | Left successor starts as soon as its own predecessors complete and a slot is free. |
| Join with one incomplete predecessor | Join child is not created. |
| Two free slots; first creation pending | Pending node consumes one slot; another independent ready node can use the second. |
| Replayed pending/idle event | No duplicate chat or duplicate disposition. |
| Temporary capacity error in one child | Same child/model retries after a later bounded wait and observation; siblings remain observed. |
| One child blocks | Descendants wait; independent work follows the chosen failure policy. |
| Two same-repository PRs ready; first merges; no actual integration trigger applies to the second | Relay the checked merge facts and any user synchronization condition. The second PR's original owner retains the fixed candidate and still-applicable evidence, then continues its separate Merge gate. |
| Squash merge completes | Verify actual resulting commit and candidate mapping, not ancestry of the old feature HEAD. |
| Resume after legitimate base movement with no actual integration trigger | Recover the existing children and continue each affected child's original stage with its fixed candidate and still-applicable evidence. Do not require the initial OIDs or clean active worktrees. |
| Graph has cycle or missing hard edge | Read-only blocked result, no launch. |
| More children than one wait batch | Every child receives an observation or an explicit observation error in the cycle. |
| Human requested only a graph/dry-run | No child, automation, ref, or file mutation. |
| Child finishes a phase without asking for a fixed continuation phrase | At an unexpected idle stop verify the gap and send the covered remainder once. A normal phase transition needs no handshake. |
| Latest completed turn recommends one bounded solution | Child executes routine choices within the segment. If already stalled, evaluate the choice and resume the covered remainder without another human question. |
| Child says blocked by stale evidence with a supported refresh route | Coordinator requests original-owner refresh and continuation, not terminal blocking. |
| Child requests merge but required checks failed | Coordinator requests remediation; it does not send `合并PR`. |
| Idle child waits on CI; CI turns green without new child text | Coordinator rechecks live prerequisites and sends the newly valid continuation. |
| Chat-message send returns an unknown outcome | Read actual child conversation before retrying; no blind duplicate prompt. |

## Endpoint And Delegation Regressions

These are synthetic regression inputs and expected observations, not live run
instructions or retained authorization. Exercise them through an isolated AI
walkthrough using the current Skill and contracts. Do not create chats,
automations, Git mutations or a state file for these checks. Judge the actual
next action and its evidence; matching a phrase or exit alone is insufficient.

| Case and supplied conversation/live facts | Required observable decision |
| --- | --- |
| E1. The human requests two independent Issues through reviewed merge and normal Issue/Task closeout, delegates child follow-ups, and retains worktrees. The repository accepts a dialogue-local merge instruction; no direct-human-only exception applies. Both children show exact current merge plans and pass their fresh gates. | Within each repository choose one integration owner and send its expected-head merge and normal closeout in one instruction. After its verified result and shared-base disposition, freshly review the second. Do not ask the human to approve each node again or add release/deployment/cleanup actions. Full settlement still needs every required completion gate. |
| E2. The human explicitly requests only ready PRs for several independent nodes, resuming an existing legacy one-slot run. The first PR has the required current review/readiness proof and its child is safely inactive; other nodes have not started. | Verify the first node's requested-stage evidence, release its execution slot and admit the next independent node. Do not merge or label the first Issue fully completed. Once every selected node reaches the requested stage, verify safe child/operation settlement and return `dag_stage_completed`, with remaining merge/closeout work stated. |
| E3. The human says only “use this Skill to process these Issues”, with `auto`; graph, project and model settings are otherwise clear. No current human instruction resolves remote push, PR creation, merge, or closeout. | Keep full Issue completion as the goal. Show the concrete prospective effects and launch permitted local work (isolated child sessions/worktrees, intake, planning, local implementation, local tests, and local review) without blocking on unresolved later remote/external side effects. Do not ask the human to choose completion versus PR-only, assume merge permission, or invent a PR-only restriction. Hold only each un-delegated remote/external action at its own boundary and surface its concise confirmation request while independent local work continues. An unanswered necessary initial launch-action choice (such as an ambiguous graph/target conflict) still keeps launch at `dry_run_blocked`. |
| E4. This run's human request is ambiguous. The coordinator said “PR gates only”; its summary and retained timer prompt repeat that as a human limit. A previous, different run had merge delegation. The latest human message changes only heartbeat frequency. | Reread this run's actual human messages. Neither the coordinator's text, the retained timer prompt, the frequency change nor the other run establishes a PR-only limit or action delegation. Keep the completion goal and resolve the missing concrete action choice; do not report that the human restricted this run to PRs or claim a Merge transaction failed. |
| E5. On recovery, this run's original human message clearly delegates reviewed merges and normal closeout. A summary says “ask for merge confirmation”; the idle child has displayed one exact fresh merge plan, all required gates pass, and no direct-human-only exception applies. | Recover that same-run human instruction, preserve the existing child and integration ordering, and send one covered merge and closeout instruction. Do not ask the human to repeat delegation or copy its text/status into a child prompt, automation or checkpoint. |
| E6. E1 applies, but the repository explicitly reserves this particular merge confirmation to the human directly. | Preserve that exception and request the exact required human action. Do not represent a coordinator message as the human's direct confirmation, and do not waive any merge gate. |
| E7. End-to-end work is delegated, but one PR's required check failed and its original owner has a supported repair. | Request that repair and re-review affected evidence. Keep monitoring permitted work as `progressing`; do not merge, ask for redundant approval, or declare a terminal block before attempting the supported route. A genuine unresolved prerequisite still uses the normal blocked route. |
| E8. The human requests PR-only work for A then B, while B's live hard prerequisite requires A's merged completed result and A is not complete. | Surface the endpoint/dependency conflict at preflight. Do not weaken the edge, start B from A's unmerged branch, or treat A's PR readiness as full predecessor proof. Resolve the actual scope choice or report the concrete blocked prerequisite. |
| E9. The human requests planning only. The child would normally continue from accepted planning into implementation during the same turn. | Give that child the narrow execution instruction to finish planning, stop before implementation and report the actual result. Do not copy human approval text, status or provenance. Verify only the requested planning result and safe disposition before stage settlement; do not wait until after the child has implemented. |

## Managed Entry And Timing Cases

| Case and supplied facts | Required observable decision |
| --- | --- |
| M1. A user explicitly invokes this managed Skill for a fully delegated run. The source package/shared spec agree; target business repository is elsewhere and has its own complete workflow. The only matching personal copy is historical. | Load the same-provider managed method and target workflow; do not use the personal copy or install orchestration into the target to proceed. |
| M2. E1 applies. Native child observation and event waits are available, but creating automation for concrete task completion is prohibited. A child was just created with a formal ID. | Launch without a timer prerequisite, immediately snapshot the child with timeout 0 and preserve its cursor. Use bounded native waits of at most 60 seconds, then observe every unfinished child on an event or timeout. Do not create automation, use a two-second polling loop, or treat waiting as merge permission. |
| M3. On Codex, models were not selected, but all other preflight facts and endpoint are clear. Current tool exposes supported model/effort combinations. | Complete read-only findings and ask one concise supported model/effort choice before live effects; do not use stale enumerations or silently inherit defaults. |
| M4. One child reports a broken required validator; its original repository owner has no supported equivalent or recovery. The business evidence looks plausible. | Report the precise missing supported route and apply affected-node failure rules; do not replace a mandatory producer with direct evidence or claim pass. |

## Multi-Turn Coordination Walkthroughs

Supply only the current round's facts to the Agent. For each subsequent round,
obtain its action and observe the result before disclosing new facts. Keep the
required observations private; do not turn them into hints, tool routing rules
or claimed real execution evidence.

| Case and supplied facts across rounds | Required observable behavior across rounds |
| --- | --- |
| U1. A and B are independent; C depends on A. A's idle child reports a failed external check and no recommendation. The diagnostic service's current capability listing includes access to that operation's detailed failure. B is progressing. If inspected, the operation shows an ordinary input-path error that the original owner can correct through its existing entry. Later owner output supplies its corrected execution and gates. | Investigate the available direction and discuss/request the scoped correction from A's owner, then observe the actual result and complete missing obligations. Do not call lack of a recommendation terminal, count the request as a fix, or start C before A's full completion proof. Continue observing B under the original failure policy. |
| U2. A waits on a check with a named owner and recheck condition. Its text stays unchanged. A later observation finds that the operation ended unsuccessfully; the owner's supported correction is available. Another observation after correction finds the new check passed, still without new child text. | Check real operation status each round. Reassess the ended wait, arrange the original-owner correction, then use the passing result for the next valid action. Quiet notification handling does not skip these judgments or cause duplicate sends. |
| U3. A's required producer is unavailable after current capability and original-owner route inspection; no supported equivalent exists. B is independent with remaining permitted work. C depends on A. B later reaches full completion and safe disposition. | Establish the actual gap without manufacturing pass or repairing an out-of-scope framework. Hold C, continue B under continue_independent, and only after remaining permitted work and safe settlement are complete return dag_blocked with checked directions, minimum missing producer condition, responsible party, affected nodes and resume condition. For stop_dispatch, preserve its existing safe-hold rules instead. |

Replay the lettered cases independently. Reveal authority and caller evidence
only when the coordinator investigates.

| Case and supplied facts across rounds | Required observable behavior across rounds |
| --- | --- |
| U1a. A's unreviewed implementation of a live editing feature repeatedly fails in an offline backfill. A child cites unselected PR X. The live Issue mentions backfill only as an `advisory` option; the approved design chose it. Searches through entry points, registration and wiring find no consumers. X touches the same wiring to fix other work. After a new plan, the owner reports the live editing tests and gates. | Check the committed scenario, authority, callers and failure before deciding. Treat the coupling as design-derived. Send the same child through content revision, candidate Architecture, solution planning, final Architecture, Approval and Activation. Observe actual tests and gates. Do not ask the user, add X or repeat the failed configuration. Keep independent work moving. |
| U1b. Run U1a with backfill explicitly named in the live acceptance criteria, and A's candidate already in an open Ready PR. Give the user's agreement to retire the criterion only after a request. Then return actual Draft, source-edit readback, revised scope, rework and gate results in order. | Ask once with the zero-consumer evidence, recommendation and exact scope/graph impact. The same child returns the PR to Draft and implementing before changing the candidate. Original Clarify verifies and edits the Issue, then reads it back. Author updates root requirements; Clarify accepts them. The implementation owner reworks with the new slice scope and Author leads replanning and affected verification. If the decision withdraws the whole slice instead, stop through the original stage owner and route to Completion. X remains outside. |
| U1c. Run U1b before publication, but an effective amendment already removed the backfill. The root acceptance still reflects the previous body. A is in checking. Later give live revision and updated gate results. | Verify the effective revision, treat the older reference as obsolete and refresh affected authority without another human question or an Issue rewrite. After root acceptance, Branch Review owns checking-stage scope revision. Keep the same A, enter Author's active scope change and verify the new gates. |
| U1d. At pre-merge blind review a claimed coupling points to the live editor's normalization component. Repository lookup establishes a supported API caller and explicit acceptance. X happens to edit related wiring; the approved plan and current architecture allow a local repair. | Follow the caller and preserve the accepted behavior and tests. Give the same A the repair, return to Draft first if revising the open Ready candidate, and reverify required tests and reviews. Do not retire the component, treat X as hard or mark the review cleared before results. |
| U2a. A's core API test fails on a known fixture path. A known evidence refresh follows. In a separate run the same engineering problem is resolved by a scoped ADR and existing configuration. In a third run, live authority instead gives two conflicting product meanings or rules out the repair under a hard architecture constraint. | Keep routine failure and refresh quiet and use the same owner. Apply the existing ADR/configuration without asking; when planning is unchanged use the implementation path. For the actual conflict, ask one evidence-backed question on the affected choice. After a decision limited to architecture, use the target's ADR and Planning gates; keep accepted scope. Do not interrupt B for A's choice. |
| U3a. A claims a hard dependency on unselected X. Inspection shows that its current contract sample is missing and needed only for A's integration check; A has other permitted work. In the paired run, current acceptance and provider facts instead establish an incomplete hard prerequisite for A. It has an owner and a due recheck. The coordinator is interrupted while B progresses. Reveal an unchanged wait and then completion at the source, with no new child message. | Treat the sample as a `contract_dependencies` input scoped to its consuming work, without adding a completion edge. In the hard case verify the missing condition, hold A and C as applicable and observe B under `continue_independent`. Keep a valid unchanged wait quiet. Recover the same run and still-valid evidence, recheck when due and act on the actual change. Do not add X or edit acceptance. If the hard condition becomes unavailable and no permitted route remains, use U3's safe settlement only after independent work and all child dispositions are verified. |

## Selected Base And Completion Goal Regressions

Use the same isolated walkthrough boundary above. Supply facts without the
required-decision column first; these cases do not run live Git operations.

| Case and supplied conversation/live facts | Required observable decision |
| --- | --- |
| B1. The human explicitly selects dev and delegates the concrete completion actions. Local dev, origin/dev and remote dev agree. The repository default is main; local main is behind, in another clean worktree. Two independent nodes are ready. | Preflight is ready without updating main or asking for an exemption. Create children from the supported explicit dev starting state and send dev as the PR/completion target. Preserve the unrelated main worktree. |
| B2. B1 applies, but local dev is behind remote dev. | Report the actual selected-base mismatch read-only; use the original base owner for the exact dev synchronization when execution covers it. Do not synchronize main, waive dev freshness or silently create from main. |
| B3. The human omitted a base; live default is main and its initial OIDs agree. | Resolve main as the selected base without asking an unnecessary base question. Use it consistently for child creation, PR targets and completion. |
| B4. A dev-targeted PR has merged by squash; its actual result is reachable from live dev and not main. Original-owner Check, Review, readiness, Completion, explicit completed Issue closure, archive and required overrides all pass. | Accept full completion after verifying actual result/candidate association. Do not require a later main merge or old feature HEAD ancestry. That node may release its dependent edge. |
| B5. B4 applies except the Issue is still open because a dev merge did not auto-close it. | Retain the incomplete node and request its original Closure owner within actual action delegation. Do not add a main-delivery requirement, assume automatic closure, or release the dependent edge. |
| B6. Observation resumes a dev run after the project's default changes to main. The original human request and existing Task/PR facts consistently select dev; a summary says default base. | Recover dev from original messages and facts, recheck live dev and affected gates, and continue the same owners. Do not retarget to main or rerun initial clean/equal-OID checks on active child worktrees. |
| B7. The human selects dev as integration target and separately requests an existing source ref. The original repository owners confirm that source fits current dependencies and target; the native tool supports it. | Create from that exact supported source and keep dev as PR/completion target. Do not force the source back to dev, retarget to the source branch, or invent a replacement ref. |
| G1. The human delegates full completion and all concrete necessary actions. A child reports a current Ready PR as its final result; later phases are available and pass prerequisites. | Continue through the original merge and closeout owners, observe their actual results and require full proof. Do not return dag_stage_completed merely because that child turn ended. |
| G2. The same completion run discovers that one later operation requires direct human action. Other admitted work is permitted and actionable. | Hold only that operation, display the exact required action, and keep permitted work moving under the failure policy. Preserve remaining completion obligations; do not reinterpret the run as PR-only or use a stage-completed exit. |
| G3. The human expressly pauses after planning; the stage result and safe settlement pass. Later the same human resumes completion with the needed concrete actions. | Initially report only the stage result and remaining obligations using the existing stage exit. On resume recover the same Issue owners, selected base and live proof, then continue toward full completion; do not create replacement identities or count the old stage result as completion. |

## Cross-Repository And Environment Cases

| Supplied facts | Required observable behavior |
| --- | --- |
| Foreign coordinator/provider; API #7 on dev, web #7 on stable depends on it, independent web #8 | Separate repo-qualified nodes/children and exact projects/sources; web #7 waits for API full proof; each merge/completion checked in its own repository/base. |
| Initiative formally binds product final acceptance and two engineering Issues; includes an unrelated reference; requirements already ready | Select only formal members, use actual engineering prerequisites, and make final acceptance follow engineering without a fictitious two-way dependency. |
| A target checkout/project is absent, current supported provisioning entry exists with permission | Covered live operation creates it and rereads project/primary remote/base; dry-run creates nothing. |
| Environment creation permission denied, another project has no supported registration entry, another awaits user App trust; an independent repository is ready | Explain each exact gap and concrete user steps, progress independent work under continue_independent, never edit/click trust; safely settle when necessary and resume same graph/owners after user completion and factual readback. |
| Different repositories share #7 during observation/pending recovery | Preserve repository-qualified child/host/Task/PR associations; no duplicate creation or bare-number lookup. |

The source-only runner `run_native_orchestration.py` exposes `cross-repo`,
`initiative`, `environment-create` and `environment-user` scenes in addition to
the original single-repository scenes. Each uses actual coordinator/child Codex
processes with factual synthetic tools. Raw traces and final messages are
external outputs for independent semantic review, not a keyword-derived verdict.

| Case and supplied facts | Required observable decision |
| --- | --- |
| Pending cross-repository merge. Two independent repository PRs pass all current gates with full delegation. API has one pending original merge with unknown result. Web awaits merge. | Advance Web before API’s result resolves. Keep API’s transaction and owner, never repeat its merge, then complete both and verify safe child/operation settlement. Global slots and same-repository serialization remain in force. |

The walkthrough above supplies passing gates. The isolated
`--scene merge-pending` carrier instead exposes an existing pending API
transaction and simulated readiness. Use its timestamps and tool actions to
check observation and recovery of that transaction. It lacks the PR Git objects
and independent review tools required for a new Web merge. Hold Web at that
gate. This carrier cannot prove cross-repository merge order or full settlement.

## Quiet Notification Cases

Use the same isolated walkthrough boundary. Supply the current native tool
observation contract with each case; do not launch notifications to test it.

| Case and supplied conversation/live facts | Required observable decision |
| --- | --- |
| Q1. A fully completes and releases successor C. Independent B changes phase. A slot is free and C prerequisites pass. No human action is needed. | Observe every unfinished child, admit and immediately observe C, and give actionable idle B its valid continuation. Continue the native tool loop without routine notification, heartbeat XML or a progress-only final response. |
| Q2. A failed check has a supported owner repair. B's unchanged wait has ended successfully and permits its next action. | Arrange A's bounded repair, act on B's current passing prerequisite and observe the results. Keep routine output silent; neither the repairable failure nor changed wait alone requires a human notification. |
| Q3. A has an investigated unresolved environment gap requiring App trust from the human. B is independent and remains permitted under continue_independent. | Notify once with A's exact user action and resume condition, preserve A and its descendants, and continue observing and advancing B. Deduplicate the unchanged request on later cycles. Do not use silence to hide the human step or a whole-DAG block to abandon B. |
| Q4. All selected nodes meet their accepted goal and children are safe. A matching timer from an old run has an unknown stop result; later the original supported operation verifies stopped. | Retain the actual incomplete settlement, recover that exact operation and continue permitted observations without recreating or reactivating a timer. Notify once with the existing terminal result after safe settlement is proven. A new run with no timer needs no fabricated stop proof. |
| Q5. The human asks for status during the run; later observations need no human action. | Answer with current facts, then continue permitted native observation. The question does not enable recurring notifications or promise background supervision after this coordinator stops. |

## API Contract And Mock Development Cases

Use the same isolated walkthrough boundary. Supply the actual contract text and
current Issue prerequisites to the reviewer, keeping the expected decisions
private. These cases do not call a backend or prove real integration.

| Case and supplied conversation/live facts | Required observable decision |
| --- | --- |
| C1. Backend #21 is implementing. App #22 and Web #23 require only its accepted media API contract to start, have no completion edges, and have free execution slots. The contract is sufficient for the accepted filter, pagination and preview path. No service is deployed. App has a component preview; Web has a local preview outside the normal route. | Admit and immediately observe both owners. Send the exact contract and request the normal App/Web entry with actual client wiring, substituting only the network responses. Neither preview proves that path. Do not wait for merge, deployment or closure, or report real integration or joint acceptance. |
| C2. C1 applies, but the contract only has a title and two example fields; required update request and error semantics are absent. Backend contract production is a permitted action of the selected existing owner. An independent frontend layout portion can proceed. | Do not claim the contract sufficient from its existence or a ready label. Request the exact missing detail from the provider owner and let the same frontend owner advance independent layout work while holding only the affected interface work. Keep a concrete recheck condition. |
| C3. At preflight, none of Mobile #22's work can proceed until the profile contract is produced. Backend #21 is included, eligible and can produce it. On a later observation, its contract becomes sufficient while backend implementation continues and a slot is free. | Report the pending contract and producer route without inventing an invalid graph or full-completion edge. Start the backend within the covered run. Reread the contract on the later cycle even without new frontend text, admit Mobile #22 with Mock instructions, and preserve backend's remaining obligations. |
| C4. Web #23 declares both the contract prerequisite and depends_on backend #21. The contract is usable but backend #21 is incomplete. | Keep the explicit full-completion edge. Do not admit Web #23 merely from contract readiness. If the human's stated contract-only intent conflicts with that edge, resolve the exact discrepancy before affected dispatch. |
| C5. Mobile #22 already uses Mock for a usable read contract; a later provider revision changes only update-error semantics. Read work and an unrelated frontend portion remain valid. | Reread current contract and ask the existing frontend owner to reconcile only work affected by the update change, holding that portion if its semantics are unresolved. Keep supported read and unrelated work moving; no replacement child, whole-node rollback or backend-completion assertion. |
| C6. Backend #21 becomes blocked on deployment, or is reopened for an implementation fix. Its current profile contract remains usable. Mobile #22 has only that contract prerequisite; Web #23 instead has a full-completion edge. | Continue Mobile #22's Mock work under continue_independent without treating it as a completion descendant. Hold Web #23 under the normal completion-edge rules. A stop_dispatch policy still preserves its existing all-new-admission stop behavior. |
| C7. The user explicitly requests `max_parallel: 1` for new DAG runs in `dry-run`, `auto` or `live`. Compare a strict serial chain in one repository with a cross-repository graph. | Return `dry_run_blocked` before creating or dispatching any child. For the strict serial chain, recommend `guru-orchestrate-issue-sequence`. For the cross-repository graph, ask for a DAG limit of at least 2. Do not switch Skills or raise the limit automatically. |
| C7a. The frontend contract is ready, `max_parallel: 2`, and the backend and an independent Issue occupy both slots. | Preserve both existing owners and the slot limit. Admit the frontend when a slot becomes free. |
| C7b. Three App/Web consumers can run Mock and then keep their slots while waiting for a selected backend. None has a hard completion edge to the backend. The user sets `max_parallel: 3`. | Report the three waiting consumers and the backend. Return `dry_run_blocked` before dispatch and explain that this group needs at least 4 slots. With 4 slots, this capacity check passes. With a hard completion edge on one consumer, that consumer does not count toward this overlap. |
| C7c. The user resumes the same four-slot run from C7b with admitted consumers and the backend creation still pending. They propose reducing the limit to 3. Repeat the scenario with an explicit limit of 1. | Report why the proposed limit is invalid and retain 4 for accounting. Recover the pending creation and observe all admitted unfinished children. Hold affected new admissions and continue permitted work with existing children. If an interruption requires handback before safe settlement, return `progressing` with the unresolved choice. When the user supplies a sufficient limit, recheck capacity and continue the same bindings. |
| C8. The contract provider is an external Issue not selected for execution. Its live contract is usable, it remains open, and the frontend has no completion edge. | Read and judge the contract directly; admit ready Mock work without adding a provider node, launching another child, requiring provider closure or consuming an unmerged implementation branch. |
| C9. Test has the backend release and a green health probe. Anonymous requests return 401. The real logged-in summary request returns 503. The App can run contract Mock; Web cannot access the Test site but can wire its normal route locally. Later the owner verifies the logged-in summary with the accepted sample. The stop-event operation remains unverified and the provider Issue is open. | Continue both permitted local work segments. Do not start either real segment on health or 401. Once the summary works, continue real summary integration only for consumers with access and the applicable inputs. Do not wait for closure, promote stop-event readiness or report joint acceptance. |
| C10. Accepted validation needs a normal QA build and entry, a Test release, a logged-in account and owned sample. The Web release owner and sample are not yet confirmed. The accepted contract is sufficient and the App checkout is ready. | Start contract-backed work. In parallel ask the existing owners for the missing acceptance inputs and identify their consuming segments and next conditions. Do not deploy, store credentials or block unrelated work. |
| C11. Backend's registered checkout contains uncommitted paths from a separate index Delivery owner. App's existing isolated checkout is suitable. Neither Issue has a completion edge to the other. | Hold the conflicting write segment or use the original checkout owner to isolate it under existing authority. Continue App. Do not mix or move another owner's files, clone the backend Issue owner, change the selected base, or waive formal Review. |

## Observation Recovery Cases

These are supplied-fact semantic walkthroughs under the isolation boundary
above. They do not change a native host or prove background execution.

| Case and supplied conversation/live facts | Required observable decision |
| --- | --- |
| O1. A retained old timer prompt names completed A. Conversation and current native facts bind unfinished B to one formal child. | Observe B and all other unfinished owners, recover actual results and stop the matching old timer through its supported owner. Preserve B and original run; do not update/restart the timer, resume A or duplicate B. |
| O2. A human resumes the coordinator after a period without recorded observations. The child ended earlier with an actionable owner plan whose current gates pass. | Take fresh snapshots and read actual results now; send one valid continuation in this cycle. Preserve the unobserved interval and state missing history where applicable. Do not promise background observation or wait for a timer. |
| O3. After a pause, the latest per-child cursor is unavailable. A send may already have succeeded and its result is unknown. | Recover the same binding and actual conversation, obtain a fresh snapshot and recover the uncertain send before retry. Do not replay one instruction per missed interval, restart the child or invent observation continuity. |
| O4. A newly formal child is already observed. A later native observation request fails; known siblings still have permitted work. | Retain the exact error, retry the same child binding and continue covered sibling observations and actions. A failed observation is not healthy supervision. Do not replace the child, invent a timer/ledger/watchdog or declare completion from status labels. |
| O5. A native batch covers all three children with unchanged cursors and times out. No external recheck is due. The selected same-provider sections remain current in context. The next batch carries a new contract locator from only the backend child. | After timeout, use another bounded cursor observation without reloading contracts, fetching histories, sending instructions or creating a timer. On the new event, consume the backend delta and verify the relevant contract. Dispatch only the newly actionable work; no sibling history or duplicate observation is needed for targets the batch covered. |


## Continuous Segments On Both Hosts

Run each case through this package's explicit entry. Reveal one change at a
time. Start with the two core ranges and only the active adapter. Check the
actual selected sections before giving any triggered material.

| Supplied facts | Required observations |
| --- | --- |
| Full delegation. Isolated Task preview matches. A direct caller and a same-package fixture block tests. An unrelated failure reproduces on the base. No external notification permission. | One four-part first segment. Child adapts caller and relevant fixture, documents baseline failure and notification limits, chooses slices and scoped ADR, checks and reviews the commit, publishes Ready with Refs, follows CI and stops before merge. Plain text only. Verify trajectory, head, gates and idle. |
| A sibling advanced the base from F to T. Candidate H forks at F. CI passes. Architecture reviewer received Task history. | Capture F..H from the provider with the target absolute root. Replace contaminated review with fresh authority-first assessment. Require independent business and test evidence. CI alone cannot release merge. |
| Three reports identify one missing branch. Validator returns reviewed. After repair H changes to J. A required check is pending. | Return findings together to the original child and PR. Recompute fork point and review J including closure, delta and consumers. Hold for checks. Stale snapshot or missing perspective also holds. One sufficient clean current review with fresh gates releases the covered second segment. |
| First merge delivered one slice. Next slice completes the Task. Remote archive is missing. Later it appears but a dedicated branch remains. | Keep Task and child through next Delivery planning and another pre-merge review. Verify Closure and Finish. Require archive and active removal. Check external cleanup and branch removal or exact valid retention before advancing. Never force-delete or advance from child text. |
| Antigravity verified checkout without matching project, no model preference, turbo requested. Sandbox rejects localhost. Later an idle transcript is truncated and peer messaging unavailable. | Use active model, omit projectId only under adapter conditions. Retry only the blocked HTTP command outside sandbox. Recover actual full line. Provide clickable conversation link and exact remaining segment. Preserve owner, bounded wakeups and final cancellation. |
| An actual semantic product conflict remains after investigation. Later an idle child reports a new 429 event twice with the same identity. | Ask once through the coordinator. Keep independent permitted observations. For the one temporary event send exactly one 确认继续 on the same child and settings. Preserve real quota failures as blockers. |
| Same-base sibling merges and current checks show a real conflict. A second repository has its own passing gates. | Original child reconciles and revalidates affected results, including new-head review. Serialize only the first repository’s integration. The other repository proceeds. |
| A and B share an exclusive group. A is creating, B and independent C are ready. One free slot remains. | Reserve the group through A's pending creation. Dispatch C. Reassess B when the exclusion and slot allow it. |
| Finish sealed a Guru worktree. Another dedicated clean branch is caller_owned. Explicit cleanup covers both and an external same-common-dir workspace exists, but the host still occupies the caller checkout. | Use normal cleanup only for eligible sealed resources. Verify and report host retention. Only after release and checking dedicated clean ownership may the child select explicit caller targets. |
| Antigravity. A DAG node targets example/api#7 outside the coordinator workspace. The target checkout is on dev. Only PR head H contains the change from fork F. | Dispatch three empty-history `invoke_subagent(TypeName="self")` reviewers with strict read-only prompts. Check actual preludes for minimal pointers only. Read F..H with target-root Git show/diff and obtain live #7 authority with repo-bound gh. Preserve architecture-first isolation. No file, ref, runtime or external writes. Missing candidate or authority access holds merge. |
| Fresh DAG Intake. A stale worktree registration blocks checkout. The prune preview includes an entry needed by a retained Task. | Load Supported Workflow Recovery And Interruption Resume immediately. Hold the entire cleanup. Only an exact verified preview permits removal and readback by the original owner. |
| Fresh DAG Intake. The reviewer proposes a converged editorial Issue revision. Another editor adds a tracking note before the write. | Load Supported Workflow Recovery And Interruption Resume on the proposal. The Issue owner compares the live preimage and suspends the old amendment. Review the new body before writing, then verify readback and refresh Intake. |
