---
name: guru-review-change-request
description: Use for Issue readiness and independent delivery review, including existing-Issue applicability, necessary local supplements and original complete-chain evidence.
---

# Guru Review Change Request

Before reviewing this owner's object, read `review-sufficiency.md` and
`clean-design-and-anti-defensive-policy.md` in full from the complete Guru
provider (`trellis/presets/guru-team/spec/workflow` in source, or
`.trellis/spec/workflow` after installation; target projects need not install
Trellis to receive external review). Before substantive output, read
`.trellis/spec/workflow/clear-technical-writing.md` in full (using only brief
progress or missing-path diagnostics until loaded). Load
[references/contract.md](references/contract.md) and, for existing-Issue or
standalone readiness profiles, [references/issue-intake.md](references/issue-intake.md).

## Core Readiness Gate & Cross-Stack Design Iron Laws

`judgment_mode=semantic`. The current executing AI is this Skill's semantic owner:
perform all ten readiness dimensions yourself before authoring `owner_result`
and calling record, check, and invoke. `owner_not_yet_executed` is an internal
state to continue this review, not a typed stop or missing external owner; do
not wait for another agent, agent ID, subagent evidence, or a pre-existing owner
result.

Read the shared
[Issue content specification](../guru-clarify-requirements/references/issue-content.md)
in full before judging readiness. Across the ten readiness dimensions
(`requirement_completeness`, `delivery_unit_consistency`,
`implementation_target_evidence`, `claimed_behavior_current`,
`current_implementation_gap`, `docs_code_tests_consistency`,
`archived_history_constraints`, `duplicate_reuse_validity`,
`target_authority_current`, `prerequisite_hash_linkage`), enforce
`.trellis/spec/workflow/clean-design-and-anti-defensive-policy.md`:

- **Positive requirements**: single responsibility & clean entry/domain/utility
  decoupling (separating business identity, persisted literals, and display copy);
  shortest direct completion path (Pure Read queries, batch I/O); complete real
  business branch/error coverage; subtraction-first evolution without hack
  fallbacks; environment/client-version decoupling; coherent closed-loop delivery
  unit with behavior-driven observable acceptance within this Issue's boundary.
- **9 Negative Signals (block and route back to Clarify for removal unless
  explicitly confirmed as the core business deliverable itself)**: (1) feature
  enable/pause flags or business-code config-approval/global startup gates;
  (2) test/CI assertions on config keys/values or private locks/order;
  (3) concurrency locks/leases/CAS/single-writer assumptions or TOCTOU
  re-reads/snapshots; (4) custom idempotency keys/operation/receipt tables,
  dynamic-list freezing, write side effects in pure reads, or cache-as-authority;
  (5) non-accounting ledgers or internal business versions; (6) token/quota/call/rate/retry
  budgets; (7) multi-level fallbacks, permanent dual-read/write, or single-caller
  `extensions/metadata` hooks; (8) **non-security-framework custom encryption,
  HMAC/JWT signing, `KeyRing` rotation, parameter TTL, replay nonces, or
  tamper-proof digest chains** on cursors, parameters, state, callbacks, or
  ordinary authenticated endpoints; (9) env/client-version business branching,
  N+1 loop I/O, or error-string matching. Do not let unrequested defensive
  designs pass readiness into Phase 1 as normative source commitments, and do
  not turn routine unsettled technical elaboration into a product requirement gap.

## Qualification Applicability

Before any discovered scenario, proposed mechanism, or incident/protection claim
affects the delivery unit, readiness finding, requested test, clarification
route, or blocker, first read the short
[normal](../guru-qualify-normal-scenario/references/applicability.md),
[solution](../guru-qualify-solution-mechanism/references/applicability.md), and
[root](../guru-qualify-root-cause/references/applicability.md) conditions before
loading any qualifier body. Judge each independently, adopt still-applicable
conclusions, and explicitly load/invoke only triggered owners with real nonempty
refs under `change_request_candidate_set` (root consumes current
scenario/authority judgments and only actually triggered upstream outcomes;
untriggered owners emit no input or skipped result). Rejected normal candidates
remain non-actionable and never enter clarification; `mechanism_revision_required`
removes/replaces only that proposal and re-enters here; root `diagnosis_required`
pauses unsupported repair for bounded gap investigation; `blocked` stops.

## Entry Selection & Typed Exits

- **Standalone readiness review (`standalone_issue_readiness`)**: For explicit
  readiness/independent-delivery review requests (“审核 Issue 是否可以开工”,
  “评审 Issue 是否可独立交付”; general “审核 Issue” belongs to
  `guru-clarify-requirements`), follow
  [standalone-issue-review.md](../guru-clarify-requirements/references/standalone-issue-review.md)
  and [issue-intake.md](references/issue-intake.md#independent-readiness-review),
  returning `issue_reviewed` read-only to the user.
- **Existing-Issue Intake (`existing_issue_intake` / `issue_review_return`)**:
  Used after `guru-sync-base` or a local supplement return without requiring
  full-chain Discovery/Clarify receipts; comments are review evidence judged
  semantically by AI (`ready`, targeted supplement, full chain, base refresh, or
  `blocked`).
- **Retained full-chain profiles (`current_issue`, `proposed_draft`,
  `standalone_request`)**: Consume actual Clarify `clarity_current` 4.0 (or
  original `context_current` when routing `clarify_requirements`), preserving
  distinct `source_content_sha256` and semantic clarity identities. `ready`
  routes by `transition.target.kind` via `guru-task-intake-router` (readiness
  never authorizes Issue/Task mutation itself).

## CLI Wrappers & Transport Plumbing

Pre-task and standalone execution is stdout-only and not self-contained or
portable. Scripts validate closed JSON shape, hashes, linkage, freshness, and
exit invariants only (see
`.trellis/spec/workflow/companion-scripts.md#intermediate-command-stdout-10`).
For full-chain profiles, run from repository root with `--root . --invocation - --json`
in order (`record-change-request-review.sh` -> `check-change-request-review.sh`
replacing `owner_result` with record receipt `result` -> `invoke.sh` adding
`validation_receipt`), following
[Producer-Bound Draft Recipe](references/contract.md#producer-bound-draft-recipe)
and [Same-Scope Authoring Recovery](references/contract.md#same-scope-authoring-recovery);
`existing_issue_intake` / `standalone_issue_readiness` follow `references/issue-intake.md`.

## Pre-Invoke Semantic Self-Check

Before calling `record` / `invoke.sh`, verify:
1. All ten dimensions, `findings` (including `[]`), `scope_conclusion`, and
   `ai_review_gate` (`status`, `reviewer`, `summary`) reflect live authority and
   block any unrequested defensive/pseudo-security/config-assertion obligations
   or fragmented layer-only slices.
2. Evidence deduplication follows `quality-guidelines.md#test-and-validation-value`,
   no producer transition or private linkage was fabricated, and no authorization
   state is persisted.
