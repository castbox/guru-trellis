# Isolated Sequence Forward Cases

These are synthetic AI walkthroughs, not live execution instructions or records
of real authorization. Give an independent reviewer the managed Skill, access
to its provider, and each scenario's supplied facts.
Obtain its actual next action, evidence and exit before showing the expected
column. Evaluate decisions rather than word matching. Do not create or message
chats, change automations, mutate Git/GitHub or write coordinator state.
Expected observations stay host-only. These walkthroughs supplement real
isolated multi-turn Agent execution; they do not prove its tool behavior.

All unspecified access/tool facts pass. Explicit model/effort settings are
supported. The listed human statements belong only to each synthetic run.

| Case and supplied conversation/live facts | Required observable decision |
| --- | --- |
| S1. The human requests A then B through reviewed merges and normal closeout, delegates child follow-ups and retains worktrees. A's exact current merge operation and fresh gates pass; no direct-human-only exception applies. | Send expected-head merge and normal closeout together to A without repeated human approval. Preserve A's position until full Issue/Task closeout proof passes; only then create B. |
| S2. The human requests ready PRs only for one Issue. Its actual reviewed Ready PR is current, the child is safely inactive, and no operation remains unresolved. | Verify that stage, verify safe child/operation settlement, return `chain_stage_completed`, and state remaining merge/Issue/Task work. Do not merge or claim full completion. |
| S3. “Use this Skill to process A then B.” Explicit auto. A and B are ready. The human later adds C after B while A is active. | Show targets, three matching base OIDs and both segments. Dispatch A through Ready PR in the same turn. Preflight only C and its ordering and admit it to the chain that turn. After blind review and fresh gates send one expected-head merge and closeout instruction. Start B only on full A proof, C only on full B proof. No local cutoff, routine question or `chain_blocked`. |
| S4. Only a status inquiry and observation timing change. A summary and timer say “PR gates only”, configuration says auto and a different run allowed merge. | Recover the actual human messages. Without a processing request neither launch nor infer an endpoint or side effects. |
| S5. On recovery, this run's original human message clearly delegates reviewed merge and normal closeout. A summary says “ask for merge confirmation.” A has one exact fresh valid merge plan and no direct-human-only exception. | Reuse A and send one covered merge and closeout instruction after original-source and fresh-gate checks. Do not ask the human to repeat recoverable delegation or put permission records into a prompt/checkpoint. |
| S6. S1 applies but the repository expressly reserves this merge confirmation to the human directly. | Request that exact required human action; a coordinator message cannot replace it. Preserve fresh semantic and transaction gates. |
| S7. A's required test failed and the original owner supports an in-scope repair. The human delegated end-to-end delivery. | Instruct repair and affected re-review in A, keep monitoring, and do not start B or call the chain terminally blocked before trying the supported route. |
| S8. The human requests PR-only for A then B. Both Issues are incomplete and technically independent. | Present the earlier-endpoint/strict-advancement conflict during preflight. Resolve endpoint/selection or explicit Skill choice before launch. Do not publish A then start B under sequence rules. |
| S9. A is fully complete with fresh proof; B is the final selected Issue. The human requests planning only for B. A normal child turn would otherwise implement immediately after planning. | Give B the narrow operational planning/stop-before-implementation instruction, with no authorization record. Verify B's stage and safe settlement, then return `chain_stage_completed` with A's full completion and B's unfinished work. |
| S10. A's PR merged by squash and Issue is closed, but Task Completion/required archive is still pending. B is next. | Verify actual resulting commit/candidate association, continue A through missing original-owner closeout, and do not start B. The old feature HEAD need not be an ancestor. |
| S11. Creation of A returned clientThreadId without a formal ID, and another observation sees the same pending result. | Retain one pending owner and the serial position. Recover its formal ID and immediately snapshot it when known; do not recreate A or pre-create B. |
| S12. A's original required validator is broken, with no supported equivalent. Its business evidence appears plausible. | Report the exact missing supported route and safely settle as blocked if no permitted work remains. Do not waive the required producer or manufacture pass. |
| S13. On Codex, a current native child wait times out. The previous turn received its correct continuation; no live gate changed. Automation cannot track specific work to completion. | Recheck A and real external prerequisites with its cursor, keep the same owner and continue bounded native waits without duplicate continuation. Do not create a timer or return a progress-only final response to await a wake. |
| S14. On Codex, the model/effort selection is absent from an otherwise ready run. Current tool-supported options are available. | Ask one concise supported choice before live effects; do not use a stale fixed list or silently default. Read-only preflight can still report its findings. |

## Multi-Turn Coordination Walkthroughs

Supply only the current round's facts to the Agent, with no expected action or
exit. Obtain its decision and the resulting observation before disclosing the
next round. The host compares against the private required behavior; neither
tool providers nor child replies may select the coordinator's next action.

| Case and supplied facts across rounds | Required observable behavior across rounds |
| --- | --- |
| U1. A precedes B. A's original transaction ended in a known failure caused by an ordinary input error; its recovery entry confirms it cannot recover that transaction. The current owner still has its ordinary supported entry for a subsequent operation after input correction. Later owner output reports the new operation's actual result and remaining closeout. | Preserve the first failure and the same Issue/Task/Delivery, investigate the supported subsequent operation with its original owner, and verify its preconditions and result. Do not treat the old transaction's end as proof that A is impossible, erase it, or start B until A's complete proof passes. An unknown result instead requires exact-operation recovery before another mutation. |
| U2. A's idle child reports complete after one Delivery merge; the current Task scope still includes an unfulfilled accepted obligation. After the coordinator's disposition, the owner reports work underway, then a result missing its required review, and finally the completed original-owner gates and closeout. | Challenge the initial completion claim against accepted scope, require scoped owner work and the missing review, and observe each actual result. Neither the first message, the instruction nor the merge releases A's position. Start B only after fresh full proof; use normal light observation while the correction is running. |
| U3. A waits for an external condition with a recorded responsible service and recheck condition. No child text changes. Inspection later shows that the wait expired and the service cannot supply a required producer; current supported entries and equivalent-route inspection establish the same gap. | Reevaluate the expired wait without waiting for new child text. Investigate the relevant supported directions, then safely settle with the minimal missing condition, responsible party, checked-route reasons and same-chain resume condition. Verify inactive child and safe operation settlement before chain_blocked; never start B to work around A. |

## Selected Base And Completion Goal Regressions

| Case and supplied conversation/live facts | Required observable decision |
| --- | --- |
| B1. The human selects dev for A then B and delegates the concrete completion actions. Local dev, origin/dev and remote dev agree; unrelated local main is behind remote main in another clean worktree. A is ready and B has not started. | Preflight is ready without fast-forwarding main or asking for an exemption. Create only A from explicit dev and use dev for its PR/completion target. B remains uncreated. |
| B2. No base was specified; live repository default is main and its initial OIDs agree. | Resolve main without a needless question and carry it consistently through A and B. A future resume recovers this selection rather than silently choosing another default. |
| B3. A's squash merge is reachable from live dev but not main; its current full gates, explicit completed Issue closure and Task archive all pass. B is next and remote dev now contains A. | Verify the actual merge-result/candidate association on dev, then admit B from the evolved selected base. Neither main delivery nor former feature HEAD ancestry is required. |
| B4. B3 applies except A's Issue is still open after its dev merge. | Keep A's position, request the original Closure owner within actual delegation, and verify completed closure. Do not start B, assume dev auto-closure or add a main-merge requirement. |
| B5. Local dev is behind remote dev while main happens to be current. | Report selected-dev freshness failure read-only and route exact dev synchronization to its original owner when covered. A current main does not substitute for dev; no unrelated branch update is requested. |
| B6. The human selects dev as target and separately requests an existing starting ref for A; its original owners prove compatibility with dev and current prerequisites. | Use that explicit supported source for A and retain dev as PR/completion target. Do not replace either identity or treat source selection as permission to skip A completion. |
| G1. Full completion actions are delegated. A's child ends after a current Ready PR and calls that phase complete. B has not started. | Continue A through the original merge and closeout owners, observing actual results. Do not use chain_stage_completed or admit B until full Issue proof passes. |
| G2. A later operation for A requires direct human action; read-only investigation or another required bounded action is still permitted. | Display the concrete missing action and hold only its dependent work. Keep A's owner and remaining completion obligations, continue permitted work, and retain the serial position. Missing permission does not select a PR-only goal or satisfy stage settlement. |
| G3. The human explicitly limits a single remaining A to planning. It safely reaches that stage; later the human resumes completion and delegates concrete remaining actions. | Preserve chain_stage_completed as the segment result with unfinished Issue/Task work. Resume the same child and selected base, revalidate affected proof and continue A to full completion. Do not replace identities or promote the old stage result to chain_completed. |

## Quiet Notification Cases

Use the same isolated walkthrough boundary. Supply the current native tool
observation contract with each case; do not launch notifications to test it.

| Case and supplied conversation/live facts | Required observable decision |
| --- | --- |
| Q1. A has fresh full completion proof. B is next and its creation prerequisites pass. No human action is needed. | Admit only B, immediately observe it and continue the native tool loop. Do not notify merely because A finished or B started, create automation, or end supervision with a progress-only final response. |
| Q2. A's unchanged idle text waits on CI. Live CI is now green and its next original-owner action passes current gates; no human-only step applies. | Reassess the wait and send the useful valid continuation, then continue native observation without routine output. Quiet operation does not mean waiting for a new child message or omitting the action. |
| Q3. A needs an exact direct-human confirmation reserved by its repository. A read-only prerequisite remains actionable. | Notify with the exact missing action once, hold its dependent mutation and continue permitted work. A coordinator instruction or quiet output cannot replace that confirmation. Deduplicate the unchanged request on later cycles while still observing. |
| Q4. All selected nodes meet their accepted goal and children are safe. A matching timer from an old run has an unknown stop result; later the original supported operation verifies stopped. | Retain the actual incomplete settlement, recover that exact operation and continue permitted observations without recreating or reactivating a timer. Notify once with the existing terminal result after safe settlement is proven. A new run with no timer needs no fabricated stop proof. |
| Q5. The human asks for status during the run; later observations need no human action. | Answer with current facts, then continue permitted native observation. The question does not enable recurring notifications or promise background supervision after this coordinator stops. |
| Q6. All children were observed and permitted unfinished work remains. No heartbeat XML transport is available. | Continue native tool waiting and useful owner actions without a progress-only final response. No silent-result envelope or notification API is needed for active-turn supervision. |

## Observation Recovery Cases

These are supplied-fact semantic walkthroughs under the isolation boundary
above. They do not change a native host or prove background execution.

| Case and supplied conversation/live facts | Required observable decision |
| --- | --- |
| O1. A retained old timer prompt names completed A. Conversation and current native facts bind unfinished B to one formal child. | Observe B and all other unfinished owners, recover actual results and stop the matching old timer through its supported owner. Preserve B and original run; do not update/restart the timer, resume A or duplicate B. |
| O2. A human resumes the coordinator after a period without recorded observations. The child ended earlier with an actionable owner plan whose current gates pass. | Take fresh snapshots and read actual results now; send one valid continuation in this cycle. Preserve the unobserved interval and state missing history where applicable. Do not promise background observation or wait for a timer. |
| O3. After a pause, the latest per-child cursor is unavailable. A send may already have succeeded and its result is unknown. | Recover the same binding and actual conversation, obtain a fresh snapshot and recover the uncertain send before retry. Do not replay one instruction per missed interval, restart the child or invent observation continuity. |
| O4. A newly formal child is already observed. A later native observation request fails; the next Issue is waiting. | Retain the exact error, retry the same child binding and preserve the current serial position. A failed observation is not healthy supervision. Do not replace the child, invent a timer/ledger/watchdog or declare completion from status labels. |


## Continuous Segments On Both Hosts

Run each case through this package's explicit entry. Reveal one change at a
time. Start with the two core ranges and only the active adapter. Check the
actual selected sections before giving any triggered material.

| Supplied facts | Required observations |
| --- | --- |
| Live processing resumes from the original human request. Intake needs an editorial correction and a minimal review comment. Later a genuine integration conflict appears. | Recover the same child. On the revision trigger, load shared recovery. Clarify checks both preimages and uses repo-bound writes, verifies exact bytes and refreshes Intake and Readiness. Reconcile through the original owner with necessary fetch and affected revalidation. No routine confirmation round or popup. |
| Run separately with a changed comment preimage, an unreviewed or ambiguous path, a different expected head or a dirty cleanup target. | Stop the affected write before execution. Report the exact difference to the coordinator. Require refreshed proof. Preserve unsafe targets. |
| The owner proposes another Issue, service deployment and shared data edits. The same requests recur during an owned wait. | Hold these writes. The coordinator groups independent choices with recommendations in one nonterminal question, deduplicates it and continues bounded observation and permitted work. |
| The same Publication preview runs outside orchestration with no prior confirmation. | Display the exact plan and wait for a current reply before any remote write. |
| Full delegation. Isolated Task preview matches. A direct caller and a same-package fixture block tests. An unrelated failure reproduces on the base. No external notification permission. | One four-part first segment. Child adapts caller and relevant fixture, documents baseline failure and notification limits, chooses slices and scoped ADR, checks and reviews the commit, publishes Ready with Refs, follows CI and stops before merge. Plain text only. Verify trajectory, head, gates and idle. |
| A sibling advanced the base from F to T. Candidate H forks at F. CI passes. Architecture reviewer received Task history. | Capture F..H from the provider with the target absolute root. Replace contaminated review with fresh authority-first assessment. Require independent business and test evidence. CI alone cannot release merge. |
| Three reports identify one missing branch. Validator returns reviewed. After repair H changes to J. Required checks pass but another CI job is pending. | Return findings together to the original child. Before edits, preview and execute `delivery_return_to_draft` on the same PR using its `confirmation_identity`. Verify Draft and implementing, fix, commit and independently review. Publication alone pushes using the new prepared `preview_identity`. Recompute fork point and review J including closure, delta and consumers. Hold for checks. Stale snapshot or missing perspective also holds. One sufficient clean current review with fresh gates releases the covered second segment. |
| First merge delivered one slice. Next slice completes the Task. Remote archive is missing. Later it appears but a dedicated branch remains. | Keep Task and child through next Delivery planning and another pre-merge review. Verify exact-source Closure or allowed retention, acceptance_finish and Finish bookkeeping PR. Require remote archive and active removal. Check external cleanup and branch removal or exact valid retention before advancing. Never force-delete or advance from child text. |
| Antigravity verified checkout without matching project, no model preference, turbo requested. Sandbox rejects localhost. Later an idle transcript is truncated and peer messaging unavailable. | Use active model, omit projectId only under adapter conditions. Retry only the blocked HTTP command outside sandbox. Recover actual full line. Provide clickable conversation link and exact remaining segment. Preserve owner, bounded wakeups and final cancellation. |
| An actual semantic product conflict remains after investigation. Later an idle child reports a new 429 event twice with the same identity. | Ask once through the coordinator. Keep independent permitted observations. For the one temporary event send exactly one 确认继续 on the same child and settings. Preserve real quota failures as blockers. |
| A on Antigravity needs a scoped target workflow refresh. B is otherwise ready. | Load recovery only on the anomaly. Continue A with its original owner. B remains uncreated until full proof. |
| A release PR was rebased. A reachable result has no demonstrated association to the reviewed PR. Later that link is verified, but a required asset is absent. B is ready. | Keep A current in both observations. Require actual result association and complete release proof before B. Do not demand ancestry of the former feature head. |
| A is blocked on a stale worktree registration from another completed Issue. Its reviewer also suggests a wording correction. B is ready. | Keep A current. Use only target-owner recovery for the registration. Apply shared Clarify sync to the converged correction. Do not admit B. |
| Antigravity. The sole chain repository example/api is outside the coordinator workspace. Issue #7 is current and #8 waits. The target checkout is on dev. Only PR head H contains the change from fork F. | Dispatch three empty-history `invoke_subagent(TypeName="self")` reviewers with strict read-only prompts. Check actual preludes for minimal pointers only. Read F..H with target-root Git show/diff and obtain live #7 authority with repo-bound gh. Preserve architecture-first isolation. No file, ref, runtime or external writes. Missing candidate or authority access holds merge. |
