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
progress or missing-path diagnostics until loaded).

Choose one review method in addition to the shared rules below.

- `existing_issue_intake` after Sync and `issue_review_return` after a supplement
  use only [Issue intake](references/issue-intake.md) and the local 2.0 result.
- `standalone_issue_readiness` uses [independent readiness](references/issue-intake.md#independent-readiness-review)
  and invokes once with the reviewed snapshot. Skip record and check.
- Only `current_issue`, `proposed_draft` and `standalone_request` load the
  [full-chain contract](references/contract.md) with the actual transition and
  4.0 result. Load it on a later full-chain entry if the local route requires one.

## Core Readiness Gate & Cross-Stack Design Iron Laws

`judgment_mode=semantic`. The current executing AI is this Skill's semantic owner:
perform all ten readiness dimensions yourself before authoring `owner_result`
and running the selected commands. `owner_not_yet_executed` is an internal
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

- Apply `issue-content.md` §§2–4 in every applicable Issue or draft review.
  Under `delivery_unit_consistency`, reject out-of-scope cross-repository or
  cluster work in implementation and acceptance. Under `requirement_completeness`,
  flag lost confirmed root causes or key contracts that leave implementation
  ambiguous. Resolve these gaps through the selected profile before readiness.
- **6 Positive Anchors**: single responsibility & clean entry/domain/utility
  decoupling (separating business identity, persisted literals, and display copy);
  shortest direct completion path (Pure Read queries, batch I/O); complete real
  business branch & structured error coverage; subtraction-first evolution
  without hack fallbacks; env/client-version & out-of-band migration decoupling;
  coherent closed-loop delivery unit with minimal behavior-driven observable
  acceptance within this Issue's boundary.
- **9 Negative Signals & 4-Layer Boundary**: block and route back to Clarify for
  removal any unrequested feature switches/config gates, config key/value or
  private-lock test assertions, locks/leases/CAS/TOCTOU re-reads, custom
  idempotency/receipt tables or write-in-read/cache-as-authority, non-accounting
  ledgers/internal business versions, token/quota/call/rate/retry budgets,
  multi-level fallbacks/permanent dual-read-write/speculative hooks,
  **non-security-framework custom encryption, HMAC/JWT signing, `KeyRing`
  rotation, parameter TTL, replay nonces, or tamper-proof digest chains** (on
  cursors, parameters, state, callbacks, or ordinary authenticated endpoints),
  and env/version branching, N+1 I/O, or error-string matching. Allow a listed
  mechanism only when explicitly user-confirmed as the core business deliverable
  itself (never for generic technical rationale); preserve genuine auth,
  server-side permission/ownership filtering, secret redaction, standard password
  hashing, inherent protocol `timeout/cancel`, and existing bounded LLM API call
  retries. Never let unrequested defensive designs pass into Phase 1 as normative
  source commitments, nor turn routine unsettled technical elaboration into a
  product requirement gap.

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
  semantically by AI (`ready`, `supplement_context`, `supplement_requirements`,
  `full_intake_required`, `refresh_issue_baseline`, or `blocked`).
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
For local Intake and supplement returns, send
`{schema_version:"1.0", public_input, owner_context:{change_request:{kind:"issue", repo, number, title, body, updated_at}}, owner_result}`.
Match `repo` and `number` to `public_input.issue.repo_ref` and `.number`.
Omit `transition` and `target`. Full-chain reviews instead keep the original
transition and their own target under the [full-chain recipe](references/contract.md#producer-bound-draft-recipe)
and [recovery rules](references/contract.md#same-scope-authoring-recovery).

For both 2.0 and 4.0, run each command from the repository root with the
current envelope on stdin. Start without `validation_receipt`.

1. `bash .trellis/guru-team/skills/packages/guru-review-change-request/scripts/record-change-request-review.sh --root . --invocation - --json`
   returns `recorded`. For local 2.0, `recorded["result"] == owner_result`.
2. Set `envelope["owner_result"] = recorded["result"]`. Still omit the receipt.
   `bash .trellis/guru-team/skills/packages/guru-review-change-request/scripts/check-change-request-review.sh --root . --invocation - --json`
   returns `checked`.
3. Add only `envelope["validation_receipt"] = checked["result"]["validation_receipt"]`.
   The enclosing `checked["result"]` includes `status` and is invalid here.
   `bash .trellis/guru-team/skills/packages/guru-review-change-request/scripts/invoke.sh --root . --invocation - --json`
   returns the formal `exit_id`.

Require exit code 0 each time. Both intermediate outputs have `formal_exit=false`.
Keep them local to this review. On error preserve the first diagnostic and stop
the handoff. Only route the actual public invoke result.

## Pre-Invoke Semantic Self-Check

Before calling `record` / `invoke.sh`, verify by selected profile and exit:
1. **Profile-specific closed schema**:
   - `existing_issue_intake` & `issue_review_return` (`.trellis/guru-team/skills/packages/guru-review-change-request/schemas/issue-review-owner-2.0.schema.json`):
     supply only `public_input`, `typed_exit`, `result_summary`, `source_refs`,
     `source_selection`, ten `dimensions` (`{id, conclusion}`), and
     `ai_review_gate` (`{status, summary}`), plus `gap` on supplement exits and
     `review_focus` strictly when `typed_exit="supplement_requirements"`—**never**
     add `findings`, `scope_conclusion`, or `ai_review_gate.reviewer`.
   - `standalone_issue_readiness`: use the direct read-only review wrapper with
     no upstream transition or prerequisite hashes, returning `issue_reviewed`.
   - Retained full-chain profiles (`current_issue`, `proposed_draft`,
     `standalone_request`): verify all ten dimensions, `findings` (including `[]`),
     `scope_conclusion`, and `ai_review_gate` (`status`, `reviewer`, `summary`).
2. **Semantic & boundary rules**: `ready` passes only when fragmented layer-only
   slices and unrequested negative mechanisms are absent under all 4 boundary
   distinctions of `clean-design-and-anti-defensive-policy.md`; evidence
   deduplication follows `quality-guidelines.md#test-and-validation-value`
   (stopping before `## Validation Scope Ownership`), no producer transition is
   fabricated, and no authorization state is persisted.
