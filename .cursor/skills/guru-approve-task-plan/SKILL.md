---
name: guru-approve-task-plan
description: Review whether current formal Delivery planning is sufficient to implement, including 审核规划是否可实施, through the existing semantic approval loop and four typed exits. Standalone product or system-design document review uses its applicable specialist; retain Approval prerequisites.
---

# Guru Approve Task Plan

Before reviewing this owner's object, read `review-sufficiency.md` and
`clean-design-and-anti-defensive-policy.md` in full from the complete Guru
provider (`trellis/presets/guru-team/spec/workflow` in source, or
`.trellis/spec/workflow` after installation; target projects need not install
Trellis to receive external review). Before substantive output, read
`.trellis/spec/workflow/clear-technical-writing.md` in full (using only brief
progress or missing-path diagnostics until loaded). Read
`.trellis/spec/workflow/quality-guidelines.md#specialist-review-standards`, the
bounded `.trellis/spec/workflow/quality-guidelines.md#test-and-validation-value`
section (through `## Validation Scope Ownership`),
`.trellis/spec/workflow/workflow-contract.md#interaction-budget`,
`.trellis/spec/workflow/causal-completion-semantics.md`,
`.trellis/spec/workflow/subtraction-first-compatibility.md`,
[references/contract.md](references/contract.md), and Author's installed
`references/planning-body.md` plus `templates/delivery-{prd,design,implement}.md`.

## Core Eight-Dimension Approval Gate & Cross-Stack Design Iron Laws

`judgment_mode=semantic`. Read live Direct Source (`source.repo_ref + number` or
legal `no_issue`), whole-Task `accepted_scope`, and the selected Delivery's
`planning_root/{prd,design,implement}.md`. Review all eight dimensions
(`requirement_authority`, `scope_boundary`, `design_adequacy`,
`implementation_plan`, `acceptance_verifiability`, `docs_ssot`, `provenance`,
`unusual_scenarios`), trace scenarios -> requirements -> design landing points ->
steps -> validation -> observable acceptance, verify `design.md` §3's sole
source-design disposition matrix commitment by commitment plus `implement.md`'s
unique Delivery Policy and Docs SSOT Plan, and enforce
`.trellis/spec/workflow/clean-design-and-anti-defensive-policy.md`:

- **6 Positive Requirements & Maintainability Gate**: single responsibility &
  clean entry/domain/utility decoupling (separating business identity, persisted
  literals, and display copy); shortest direct completion path (Pure Read queries,
  batch I/O); complete supported business branch/boundary & structured error
  coverage; subtraction-first direct deletion/evolution without hack fallbacks
  (treating the 3000-line limit on every touched non-generated code file as a
  mandatory mechanical-split or decoupling review trigger); environment/client-version
  decoupling & out-of-band one-off migrations; behavior-driven validation &
  closed-loop delivery.
- **9 Negative Signals (reject via `revision_required` unless explicitly
  confirmed as the core business deliverable itself; require a named direct consumer
  for every field/mechanism)**: (1) feature enable/pause switches or business-code
  config-approval/global startup gates; (2) test/CI assertions on config
  keys/values or private locks/order; (3) concurrency locks/leases/CAS/single-writer
  assumptions or TOCTOU re-reads/snapshots; (4) custom idempotency keys/operation/receipt
  tables, dynamic-list freezing, write side effects in pure reads, or
  cache-as-authority; (5) non-accounting ledgers or internal business versions;
  (6) token/quota/call/rate/retry budgets; (7) multi-level infrastructure
  fallbacks, permanent dual-read/write, or single-caller `extensions/metadata`
  hooks; (8) **non-security-framework custom encryption, HMAC/JWT signing,
  `KeyRing` rotation, parameter TTL, replay nonces, or tamper-proof digest
  chains** on cursors, parameters, state, callbacks, or ordinary authenticated
  endpoints; (9) env/client-version business branching, N+1 loop I/O, or
  error-string matching. Preserve genuine auth, server-side permission filtering,
  secret redaction, and password hashing.

Before returning `approved`, consume a current
`guru-maintain-architecture-baseline:delivery_task_impact_sync(stage=planning, planning_purpose=final_plan)`
`baseline_current` result from the adjacent upstream invocation (or, on a
revision profile routed via `guru-task-plan-ready-router` to
`delivery_revision_reentry`, the matching current `final_plan` `baseline_current`
output whose `design.md` and applicable contribution bytes remain unchanged) and
reread its project-owned Architecture Baseline, design-constitution authority,
and Architecture change-contract authority. That result proves the
contract-selected Architecture AI owner already completed its semantic authoring
and formal invocation: do not search for a second external owner, do not copy the Architecture owner's reasoning,
and remember that Planning cannot approve a missing or stale Architecture result
(`no_architecture_impact` creates no contribution or ADR burden).

## Qualification Applicability

Before any scenario, negative test, proposed mechanism, or incident/protection
claim participates in acceptance, tests, findings, or revision actions, first
read the short
[normal](../guru-qualify-normal-scenario/references/applicability.md),
[solution](../guru-qualify-solution-mechanism/references/applicability.md), and
[root](../guru-qualify-root-cause/references/applicability.md) conditions before
loading any qualifier body. Judge each independently, adopt still-applicable
conclusions, and explicitly load/invoke only triggered owners with real nonempty
sets under `planning_scenario_set` (input 2.0, loading
[explicit-target contract](../guru-qualify-normal-scenario/references/contract.md#explicit-taskdelivery-target)
and supplying `target.delivery_key` after receiving-session checks; root
consumes current scenario/authority judgments and only actually triggered
upstream outcomes; untriggered owners emit no input or skipped result). Rejected
normal candidates never become scope questions, tests, or work;
`mechanism_revision_required` removes/replaces only the task-introduced mechanism
and re-enters; root `diagnosis_required` pauses unsupported repair for bounded
investigation; `blocked` stops.

## Receiving Session, Checkpoint Plumbing & Typed Exits

Execute `Explicit receiving-session continuation` first (restoring missing Task
binding via Identity/Ensure/Bind and missing Delivery selection via
`guru-create-delivery:delivery_selection`; only confirmed no-context uses
explicit-task projection) and reread key/generation, phase, scope, and
`planning_root`. Approval never writes planning or `record_gate`, and never
records dialogue authorization anywhere (`phase-1-delivery-activation` separately
owns plan presentation and activation).

After semantic authoring, run `record-planning-approval.sh` ->
`check-planning-approval.sh` -> `invoke.sh` (`delivery-1.0` private checkpoint,
retired upon valid output; see `references/contract.md` and
`.trellis/spec/workflow/companion-scripts.md#intermediate-command-stdout-10`) to
emit one exit: `approved` (carrying `planning_result_id` to Activation),
`revision_required` (concrete `revision_actions` to Author `approval_revision`),
`clarify_scope`, or `blocked`. (Legacy control retirement uses
`references/legacy-maintenance.md`; migration history lives in
[historical-migrations.md](references/historical-migrations.md).)

## Pre-Invoke Semantic Self-Check

Before calling `record` / `invoke.sh`, verify:
1. All eight dimensions, `design.md` §3's sole disposition matrix, `implement.md`
   Delivery Policy / Docs SSOT Plan, and adjacent `final_plan` Architecture
   freshness are verified against live files.
2. Zero unrequested defensive mechanisms, config switches, config key/value test
   assertions, or non-security-framework crypto/signing/`KeyRing` designs remain,
   and no user authorization state is persisted.
