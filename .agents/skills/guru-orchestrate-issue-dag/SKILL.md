---
name: guru-orchestrate-issue-dag
description: Explicitly coordinate a cross-repository GitHub Issue dependency graph across separate Codex or Antigravity conversations and isolated worktrees, with bounded parallel execution, native observation and live endpoint proof. Invoke by name for DAG, fan-out or fan-in orchestration. Discussing this Skill, drawing a graph or requesting a dry-run does not start execution. Single-Issue workflow stages retain their original owners.
---

# Guru Issue DAG Orchestrator

`judgment_mode=semantic`. This standalone Skill (supporting both **Codex**
and **Antigravity** hosts) owns a cross-repository Issue DAG. The coordinator
and Skill provider may be in other repositories. The coordinator reads live
evidence, schedules eligible nodes, judges progress and proves full Issue
completion. Explicit human stage limits only bound the current execution
segment. Each Issue runs in its own separate, user-visible conversation and
dedicated isolated worktree (Codex project worktree chat, or Antigravity
top-level conversation via `ConversationService/CreateConversation` with an
Issue-dedicated `git worktree`—not an in-turn `invoke_subagent` subagent) and
executes the target repository's complete current workflow. The coordinator does
not implement Issues or enter a single-Issue workflow phase.

## Load The Same-Provider Contracts

Resolve the complete Guru source or installation providing this Skill. Before
substantive output, fully read its `clear-technical-writing.md`. The source spec
root is `trellis/presets/guru-team/spec/workflow`; the installed root is
`.trellis/spec/workflow`. Until loading succeeds, give only a short progress or
missing-file diagnostic. After recovery, load it and continue without new approval.

Before preflight, live execution or recovery, have that same
provider's `issue-orchestration.md` and this package's
[complete DAG contract](references/dag-contract.md) fully loaded. Package-local references
come from `trellis/skills/guru-team/packages/guru-orchestrate-issue-dag` in source
or `.trellis/guru-team/skills/packages/guru-orchestrate-issue-dag` after installation.
A discovery projection is only an entry locator. Do not mix providers or use a
historical personal copy. The target repository may be elsewhere and need not
install these orchestration Skills.

Keep both complete current contracts available before judgment. Reuse already
read or fully injected text while it remains complete and current. Reread when
the provider version changes, text is lost or truncated, or recovery leaves
its identity or completeness uncertain; a new observation cycle alone does not
require another file read.

The shared method exclusively defines selected-base continuity, endpoint
interpretation, current-dialogue authority, overall completion responsibility, active unblocking, child operation,
native waiting, quiet notifications, continuation, merge/completion proof and supported recovery. Apply
it at startup, resume and child continuation alike. For node actions, use
the shared method’s `DAG Action Authorization And Handoff` section.
The local contract owns graph normalization, eligibility, slots, exclusion,
failure propagation, stage settlement and this Skill's public I/O.

Operate quietly by default under the shared method's `Quiet Notifications`
section. Keep routine progress inside active tool observation and continuation;
do not end supervision with a progress-only final response. Apply the shared
`Conversation Recovery Inputs` and `Observation After An Interruption` sections
when bindings change and whenever supervision resumes.

## Execute The DAG

1. Resolve explicit nodes or the initiative’s formally bound members under the
   local contract. Normalize repository-qualified identities and each repository’s
   project/base binding into one graph. Preserve single-repository shorthand.
   Normalize equivalent edge notation; `A -> B` means B waits for A's full completion.
   Keep contract-only prerequisites separate under the local contract's
   `Contract Readiness And Mock Development` section. Input order
   breaks ties among eligible nodes, never creates implicit edges. Clarify only
   actual ambiguous dependencies or choices before affected admission.
2. Perform the shared read-only preflight and AI Gate for the entire graph.
   Resolve each repository’s selected base, checkout readiness and the
   full-completion goal. Identify preparation for accepted validation under
   the local contract. Investigate missing checkout environments through the shared
   supported-capability method; hold affected nodes and descendants under the
   failure policy while independent ready work can proceed. Verify acyclicity, hard
   prerequisites, exclusions and any explicit execution-limit compatibility.
   A dry-run returns `dry_run_ready|dry_run_blocked` and stops. Auto/live consume
   ready preflight internally and launch only within current human instructions.
3. Establish the host-native observation loop in this conversation under the
   local `DAG Observation` profile (Codex `wait_threads` cursor waits, or
   Antigravity `ConversationService/GetConversation` + `transcript.jsonl` reads
   with bounded `schedule` wakeups). Before dispatch, verify the independent
   write boundary under the local contract. Reserve each slot before creating
   its separate child conversation. Preserve pending bindings and immediately
   observe each newly formal child (snapshot on Codex; `GetConversation` +
   bounded `schedule` on Antigravity). Fill available slots without creating
   blocked descendants or duplicate owners.
4. Apply the shared progress and active-unblocking method to changed results
   and due external checks. Follow owner actions to their actual results.
   Apply the shared `Confirmation While Independent Work Remains` section
   when a live owner proposal requires direct human confirmation.
   When an accepted contract is usable, advance the affected App/Web work
   through normal-entry contract Mock. When the target business path is callable,
   advance the affected real integration work. Neither action waits for backend
   Issue completion unless a hard edge independently requires it.
   Observe every admitted unfinished node; use the local failure policy for
   affected nodes while keeping other permitted work moving. One busy child,
   merge or repair cannot starve other observations.
5. Verify full completion before releasing any `depends_on` edge. A completion
   join waits for all predecessors; contract prerequisites use their own readiness
   condition. Refill a free slot immediately when an eligible node exists;
   do not impose a wave barrier. An earlier requested stage frees only the
   execution slot under local rules, never a hard dependency edge.
6. Recheck current live facts and semantic sufficiency, settle under the local
   contract, validate child/operation/observation facts with native tools, and
   return exactly one declared exit. Tool status never substitutes for AI judgment.

## Exits

The [public conversation contract](references/dag-contract.md#public-conversation-contract)
owns the minimal output and sole consumer for `dry_run_ready`,
`dry_run_blocked`, `auto_started`, `progressing`, `dag_blocked`,
`dag_stage_completed`, and `dag_completed`. Unknown or multiple exits stop.

Use [graph examples](references/examples.md) only as illustrative inputs.
Instruction-only execution creates no coordinator Task, script, status artifact,
schema, authorization record or persistent checkpoint. Child evidence and
semantic gates stay with the target repository's original owners.
