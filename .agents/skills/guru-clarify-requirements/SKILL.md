---
name: guru-clarify-requirements
description: "Review or revise one or more GitHub Issues（审核 Issue、评审 Issue、复审、修订、修改单个或多个 Issue、检查 Issue 需求是否完整，含 #编号、GitHub Issue URL、按审核建议直接修改 issue）. Load this Skill and issue-content.md before review, title/body revision or gh issue edit. Also use for requirements clarification or active-task scope changes."
---

# Guru Clarify Requirements

Before reviewing this owner's object, read `review-sufficiency.md` and
`clean-design-and-anti-defensive-policy.md` in full from the complete Guru
provider (`trellis/presets/guru-team/spec/workflow` in source, or
`.trellis/spec/workflow` after installation; target projects need not install
Trellis to receive external review). Before substantive output, read
`.trellis/spec/workflow/clear-technical-writing.md` in full (using only brief
progress or missing-path diagnostics until loaded). Read
`.trellis/spec/workflow/workflow-contract.md#interaction-budget` before asking
any choice or confirmation, `.trellis/spec/workflow/semantic-retrieval.md`
before repository/duplicate searches (never infer absence from a single-language
zero result).

## Choose the invocation

Run from the repository root. For **every** profile, `invoke.sh` accepts
`--invocation` (JSON file or `-` for stdin) and optional `--json` only.
Never pass `--root`, `--input` or `--owner-result` to this command.

```bash
bash .trellis/guru-team/skills/packages/guru-clarify-requirements/scripts/invoke.sh --invocation - --json
```

1. **Task scope, invoke directly.** Read [scope-continuation.md](references/scope-continuation.md).
   Use the verified Task worktree root (`Path.cwd()`), not the Task directory.
   Skip record/check. Send `{public_input, owner_result}` with identical inner
   and outer `public_input`. Before Author, `delivery_active_task_scope_change`
   and `delivery_task_scope_revision` omit `authority`. After Author,
   `task_scope_requirements_acceptance` preserves `source_selection` and
   `revision_refs`. Only for successful acceptance set `owner_result.authority` to
   `{locator:"<task_ref>/prd.md", revision:"sha256:<raw-bytes-hex>"}`.
   A `blocked` result may omit it. Check exit code 0 and `scope_ready` 2.0
   for success. Only acceptance returns `task_key` and binds `accepted_scope`
   to the reviewed root PRD.
2. **Independent read-only review, invoke directly.** For
   [standalone_issue_requirements](references/standalone-issue-review.md)
   and [standalone_wording_review](references/wording-review.md), skip
   record/check. Use the selected method's envelope. A completed review
   returns `issue_reviewed` or `reviewed`, respectively.
3. **Other current profiles, record → check → invoke.** Read the
   [full contract](references/contract.md) and the profile rules below.
   This includes `standalone_review` and `issue_readiness_supplement`.
   Use the [three commands](#cli-wrappers--transport-plumbing) in order.
   Only invoke returns a public exit.

On a command failure, preserve the first diagnostic and stop the handoff.
Follow the selected profile's recovery rules. Never infer success from a
partial result or use a private receipt as a public exit.

## Core Semantic Responsibility & Cross-Stack Design Iron Laws

`judgment_mode=semantic`. The current executing AI is this Skill's semantic owner:
perform the complete requirements/scope review yourself before authoring the
owner result and running the selected commands. `owner_not_yet_executed` is
an internal state to continue this review, not a typed stop or missing external
owner; do not wait for another agent, agent ID, subagent evidence, or a
pre-existing owner result.

For all Issue/draft authoring, revision, scope clarification, and requirements
review, read the shared [Issue content specification](references/issue-content.md)
in full (and [review comment rule](references/issue-review-comment.md) when
publishing or updating a review comment) and enforce
`.trellis/spec/workflow/clean-design-and-anti-defensive-policy.md` at the
requirement source:

- **6 Positive Anchors**: single responsibility & clean entry/domain/utility
  role decoupling (separating business identity, persisted literals, and display
  copy); shortest direct completion path (Pure Read queries, batch I/O); complete
  real business branch/boundary & structured error coverage; subtraction-first
  direct evolution without hack fallbacks; env/client-version & out-of-band
  one-off migration decoupling; behavior-driven observable acceptance at the
  outermost boundary within this Issue's responsibility.
- **9 Negative Signals & 4-Layer Boundary**: eliminate in-round (never turning
  into user questions or follow-ups) any unrequested feature switches/config
  gates, config key/value or private-lock test assertions, locks/leases/CAS/TOCTOU
  re-reads, custom idempotency/receipt tables or write-in-read/cache-as-authority,
  non-accounting ledgers/internal business versions, token/quota/call/rate/retry
  budgets, multi-level fallbacks/permanent dual-read-write/speculative hooks,
  **non-security-framework custom encryption, HMAC/JWT signing, `KeyRing`
  rotation, parameter TTL, replay nonces, or tamper-proof digest chains** (across
  cursors, parameters, state, callbacks, or ordinary authenticated endpoints),
  and env/version branching, N+1 I/O, or error-string matching. Allow a listed
  mechanism only when explicitly user-confirmed as the core business deliverable
  itself (never for generic technical rationale); preserve genuine auth,
  server-side permission/ownership filtering, secret redaction, standard password
  hashing, inherent protocol `timeout/cancel`, and existing bounded LLM API call retries.

## Qualification Applicability

At any candidate boundary where a newly observed scenario, proposed mechanism,
or diagnosis/mitigation/repair/protection behavior could affect scope proposals,
questions, findings, or authority actions, first read the short
[normal](../guru-qualify-normal-scenario/references/applicability.md),
[solution](../guru-qualify-solution-mechanism/references/applicability.md), and
[root](../guru-qualify-root-cause/references/applicability.md) conditions before
loading any qualifier body. Judge each independently, adopt still-applicable
conclusions, and explicitly load/invoke only triggered owners with real nonempty
refs under `requirements_scope_set` (root consumes current scenario/authority
judgments and only actually triggered upstream outcomes; untriggered owners emit
no input or skipped result). Rejected normal candidates are final and never
become user questions; `mechanism_revision_required` removes/replaces only that
mechanism and re-enters; root `diagnosis_required` pauses unsupported repair for
bounded gap investigation; `blocked` stops. `normal_scenario_scope_confirmation`
and `solution_mechanism_scope_confirmation` (input 2.0 / private 5.0) consume
only the qualifier's minimal `scope_confirmation_required` projection to ask the
exact authority choice and return to the original owner without re-qualifying.

## Intent Routing & Active Profiles

Apply `issue-content.md` §§2–4 to each Issue independently. In revisions,
remove out-of-scope and defensive additions and restore missing precise code
evidence and boundary branches without losing established details. Re-review
may pass with no changes. Never expand scope to produce a finding. For explicit
review-and-edit requests or converged first-segment sync, use the original
source-action contract (`issue_body_edit` for body edits) with Interaction
Budget confirmation and readback.
In read-only reviews, report gaps without editing.

- **Independent Issue review (`standalone_issue_requirements`)**: For general
  requests to review an Issue (“审核 Issue”, “评审 Issue”, “检查 Issue 需求是否完整”),
  follow [standalone-issue-review.md](references/standalone-issue-review.md),
  read live Issue + discussion first, and return `issue_reviewed` without
  mutating GitHub or starting Task intake. A request only to read Issue status is
  an information query, not this review. Explicit readiness requests belong to
  `guru-review-change-request`; explicit read-only Issue/draft wording requests
  use `standalone_wording_review` ([wording-review.md](references/wording-review.md));
  explicit Markdown files use `guru-review-change:explicit_files` (`wording_only`).
  Existing `standalone_review` continuations (including authorized review-comment
  publication) retain their original profile and Sync/Discovery prerequisites.
- **Initial Intake & local Readiness supplement**: Standard Intake requires
  `guru-discover-change-context:context_ready` first (even when `trellis-brainstorm`
  is loaded as an exploration method). For `issue_readiness_supplement`, read
  [issue-readiness-supplement.md](references/issue-readiness-supplement.md) and
  resolve only the named Readiness gap back to the same Issue/source/continuation.
- **Current schema2 whole-Task & Delivery scope (`scope_ready` 2.0) & source
  topology**: Read
  [scope judgment and allocation](references/scope-continuation.md#delivery-scope-revision)
  and its planning references. `delivery_active_task_scope_change`
  (with `DeliveryKey`) and `delivery_task_scope_revision` (with `TaskKey`,
  including initial post-`guru-create-task:created` scope) reread the task's
  single Direct Source (`source.repo_ref + number` or legal `no_issue`) and
  return `source_selection` / `revision_refs` / `scope_action` (`revised`,
  `no_change`, `withdrawal_required`) to Author `task_scope_requirements` without
  writing planning or calling `accept_scope`. A Coordination Issue changing
  without a Direct Source/scope change does not automatically change this task;
  external revisions to Direct Source use existing scope-change routes; Related
  Work affects this round only through explicit necessary dependency/evidence/completion
  use, while informational and out-of-scope Follow-up items add no obligations,
  and repository location or link direction never selects a source or topology.
  `task_scope_requirements_acceptance` freshly reviews Author's root `prd.md` and
  publishes `AuthorityRef` (`{locator, revision: "sha256:<raw-bytes-hex>"}`) via
  public `accept_scope`, returning post-acceptance `scope_ready` with `task_key`
  so the current stage owner performs legal rework/stop, Creation, or Completion.
  (Historical pre-schema2 notes live in [historical-migrations.md](references/historical-migrations.md).)

For clarification decisions apply
[Questions And Convergence](references/contract.md#questions-and-convergence).
Resolve
repository-answerable gaps from evidence first. Record only clarification rounds
and answers that actually occurred; unknown, unasked, or unanswered choices are
not refused, deferred, or answered—express unobtainable required choices via
`blocked` rather than fabricated rounds, while still completing independent
`target_disposition` on target-bearing profiles whenever target facts suffice
(`null` disposition is never a blocked shortcut).

## CLI Wrappers & Transport Plumbing

Pre-task and standalone results are stdout-only. Use the complete matching Guru
preset and the same freshness requirements in both modes. This package
has no mutation executor, writes no tracked clarification artifact, and
is not self-contained or portable. AI-owned GitHub writes require exact current
payload confirmation under Interaction Budget and
live readback (`refresh_context`), never persisted authorization. Read
`.trellis/spec/workflow/companion-scripts.md#intermediate-command-stdout-10` for
receipts. Only `invoke.sh` emits a formal public DTO. Never hand-write a blocked DTO.

For **three-step profiles only**, run each command with its own input.
Pass the recorded `result` to check in the profile's carrier. After check
succeeds, use the unchanged recorded result in the invoke envelope.

```bash
bash .trellis/guru-team/skills/packages/guru-clarify-requirements/scripts/record-requirements-clarification.sh --mode workflow --input - --json
bash .trellis/guru-team/skills/packages/guru-clarify-requirements/scripts/check-requirements-clarification.sh --input - --json
bash .trellis/guru-team/skills/packages/guru-clarify-requirements/scripts/invoke.sh --invocation - --json
```

Use `--mode standalone` for standalone recording. Follow
[Minimal Recorder Authoring](references/contract.md#minimal-recorder-authoring)
and [Public Handoff](references/contract.md#interface-110-public-handoff)
for 3.0 / confirmation 5.0 / private 6.0 `owner_context.change_request`.
For `issue_readiness_supplement` use its [local shape](references/issue-readiness-supplement.md).

## Pre-Invoke Semantic Self-Check

Before calling `record` / `invoke.sh`, verify for the selected profile and exit:
1. **Positive ready / scope-acceptance exits**: Live source commitments, single
   responsibility, and outermost within-boundary observable acceptance are
   complete and obey all 4 boundary distinctions of
   `clean-design-and-anti-defensive-policy.md` (unrequested 9 negative categories
   removed in-round; user-confirmed core business deliverables, genuine
   auth/permission/redaction/password hashing, and inherent protocol
   `timeout/cancel` + existing bounded LLM retries preserved).
2. **Non-ready & closed-schema profile boundaries**: `needs_context`,
   `awaiting_user`, `refresh_context`, `retarget_context`, `withdrawal_required`,
   scope-confirmation, and `blocked` exits record only real clarification rounds
   and actual answers without claiming completed acceptance; schema2 scope
   profiles omit `target_disposition`, standalone read-only profiles use their
   direct wrappers (`issue_reviewed` / wording output), target-bearing profiles
   set `target_disposition` whenever target facts suffice, and no authorization
   wording, timestamp, or digest is serialized anywhere.
