---
name: guru-clarify-requirements
description: Use when the user asks to review a GitHub Issue or its requirements, including 审核 Issue、评审 Issue、检查 Issue 需求是否完整, or asks for requirements clarification or active-task scope changes. Use the existing evidence-first semantic loop and standalone review contract.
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
zero result), and [references/contract.md](references/contract.md) for the full
closed-loop contract.

## Core Semantic Responsibility & Cross-Stack Design Iron Laws

`judgment_mode=semantic`. The current executing AI is this Skill's semantic owner:
perform the complete requirements/scope review yourself before authoring the
owner result and calling record, check, and invoke. `owner_not_yet_executed` is
an internal state to continue this review, not a typed stop or missing external
owner; do not wait for another agent, agent ID, subagent evidence, or a
pre-existing owner result.

For all Issue/draft authoring, revision, scope clarification, and requirements
review, read the shared [Issue content specification](references/issue-content.md)
in full (and [review comment rule](references/issue-review-comment.md) when
publishing or updating a review comment) and enforce
`.trellis/spec/workflow/clean-design-and-anti-defensive-policy.md` at the
requirement source:

- **6 Positive Requirements**: single responsibility & clean entry/domain/utility
  role decoupling (strictly separating business identity, persisted literals, and
  display copy); shortest direct completion path (Pure Read queries, batch I/O);
  complete real business branch/boundary & structured error coverage;
  subtraction-first direct evolution without hack fallbacks; environment/client-version
  decoupling & out-of-band one-off migrations; behavior-driven observable
  acceptance at the outermost boundary within this Issue's responsibility.
- **9 Negative Signals (eliminate in-round unless explicitly confirmed as the
  core business deliverable itself)**: (1) feature enable/pause switches or
  business-code config-approval/global startup gates; (2) test/CI assertions on
  config keys/values or private lock/order details; (3) locks, leases, CAS,
  single-writer assumptions, or TOCTOU re-read/snapshot checks; (4) custom
  idempotency keys, operation/receipt tables, dynamic-list freezing, write
  side effects in pure reads, or cache-as-authority; (5) non-accounting ledgers
  or internal business version fields; (6) token/quota/call/rate/retry budgets;
  (7) multi-level infrastructure fallbacks, permanent dual-read/write, or
  single-caller `extensions/metadata` hooks; (8) **non-security-framework
  custom encryption/AES/RSA, HMAC/JWT signing, `KeyRing` rotation, parameter TTL,
  replay nonces, or tamper-proof digest chains** across pagination cursors,
  opaque parameters, state, callbacks, or ordinary authenticated endpoints;
  (9) env-name/client-version business branching, N+1 loop I/O, error-string
  matching, or swallowed-error fake success. Never turn eliminated defensive
  bloat into a clarification question or follow-up; preserve genuine auth,
  server-side permission filtering, secret redaction, and standard password hashing.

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

- **Independent Issue review (`standalone_issue_requirements`)**: For general
  requests to review an Issue (“审核 Issue”, “评审 Issue”, “检查 Issue 需求是否完整”),
  follow [standalone-issue-review.md](references/standalone-issue-review.md),
  read live Issue + discussion first, and return `issue_reviewed` without
  mutating GitHub or starting Task intake. Explicit readiness requests belong to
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
- **Current schema2 whole-Task & Delivery scope (`scope_ready` 2.0)**: Read
  [planning-body.md](../guru-author-task-plan/references/planning-body.md) (and
  `templates/task-prd.md` on acceptance). `delivery_active_task_scope_change`
  (with `DeliveryKey`) and `delivery_task_scope_revision` (with `TaskKey`,
  including initial post-`guru-create-task:created` scope) reread the task's
  single Direct Source (`source.repo_ref + number` or legal `no_issue`) and
  return `source_selection` / `revision_refs` / `scope_action` (`revised`,
  `no_change`, `withdrawal_required`) to Author `task_scope_requirements` without
  writing planning or calling `accept_scope`. `task_scope_requirements_acceptance`
  freshly reviews Author's root `prd.md` and publishes `AuthorityRef`
  (`{locator, revision: "sha256:<raw-bytes-hex>"}`) via public `accept_scope`,
  returning post-acceptance `scope_ready` with `task_key` so the current stage
  owner performs legal rework/stop, Creation, or Completion. (Historical
  pre-schema2 notes live in [historical-migrations.md](references/historical-migrations.md).)

Apply `Questions And Convergence` in `references/contract.md`: resolve
repository-answerable gaps from evidence first. Record only clarification rounds
and answers that actually occurred; unknown, unasked, or unanswered choices are
not refused, deferred, or answered—express unobtainable required choices via
`blocked` rather than fabricated rounds, while still completing independent
`target_disposition` whenever target facts suffice (`null` disposition is never
a blocked shortcut).

## CLI Wrappers & Transport Plumbing

Pre-task and standalone results are stdout-only. This package has no mutation
executor, writes no tracked clarification artifact, and is not self-contained or
portable. AI-owned GitHub writes require exact current payload confirmation and
live readback (`refresh_context`), never persisted authorization. Read
`.trellis/spec/workflow/companion-scripts.md#intermediate-command-stdout-10` for
receipts; only `invoke.sh` emits a formal public DTO (never hand-write a blocked DTO):

```bash
bash .trellis/guru-team/skills/packages/guru-clarify-requirements/scripts/record-requirements-clarification.sh --mode workflow --input - --json
bash .trellis/guru-team/skills/packages/guru-clarify-requirements/scripts/check-requirements-clarification.sh --input - --json
bash .trellis/guru-team/skills/packages/guru-clarify-requirements/scripts/invoke.sh --invocation - --json
```

Use `--mode standalone` for standalone recording (`Minimal Recorder Authoring`
in `references/contract.md` covers 3.0 / confirmation 5.0 / private 6.0
`owner_context.change_request`; schema2 scope profiles pass `{public_input, owner_result}`
matching `schemas/semantic-scope-continuation-2.0.schema.json` directly to
`invoke.sh`, see `examples/task-scope-requirements-acceptance-invocation.json`).

## Pre-Invoke Semantic Self-Check

Before calling `record` / `invoke.sh`, verify:
1. Live source commitments, single responsibility, and outermost within-boundary
   observable acceptance are complete, with all 9 negative defensive/pseudo-security/config-assertion
   categories removed in-round rather than turned into questions or follow-ups.
2. Only real clarification rounds and actual user answers are recorded, and no
   authorization wording, timestamp, or digest is serialized anywhere.
3. Selected `source_selection` roles (`requirement` / `design_constraint` / `advisory`),
   `target_disposition`, and unique typed exit match current live facts.
