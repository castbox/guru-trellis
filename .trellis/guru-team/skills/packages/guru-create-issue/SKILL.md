---
name: guru-create-issue
description: "Create, open or file a GitHub Issue（创建、新建、提 GitHub Issue、建单）. Load this Skill and issue-content.md before drafting or running gh issue create. Review, reread and recover the same Issue and review comment."
---

# Create Issue

Before substantive output, read `.trellis/spec/workflow/clear-technical-writing.md`
in full (reporting only the missing path if unavailable) and
`.trellis/spec/workflow/clean-design-and-anti-defensive-policy.md`. Read
`.trellis/spec/workflow/workflow-contract.md#interaction-budget` before any
confirmation, choice, or clarification.

## Core Semantic Gate & Cross-Stack Design Iron Laws

`judgment_mode=semantic`. Load this Skill when the user asks to create a GitHub
Issue or explicitly invokes it (quoting trigger phrases to discuss routing is
outside this entry). Select **Issue-only direct entry** by default, or **Complete
Intake entry** when consuming an actual `guru-review-change-request:ready`
(`target.kind="proposed_draft"`) transition or when unbounded coverage requires
full Intake.

For every entry, read the full shared
[Issue content specification](../guru-clarify-requirements/references/issue-content.md)
and [review comment rule](../guru-clarify-requirements/references/issue-review-comment.md)
before preparing or previewing the write. Review the complete final title, body,
acceptance criteria, and exact review comment against live sources and enforce
`.trellis/spec/workflow/clean-design-and-anti-defensive-policy.md` **before the
first GitHub write**:

- Apply `issue-content.md` §§2–4 to the final draft. Block out-of-scope
  cross-repository work or cluster operations in implementation or acceptance.
  Check the conversation and investigation for missing symptoms, code-level
  root-cause evidence or agreed design details. Resolve gaps before creation.
- **6 Positive Anchors**: single responsibility & clean entry/domain/utility
  decoupling (separating business identity, persisted literals, and display copy);
  shortest direct completion path (Pure Read queries, batch I/O); complete
  supported business branch & structured error coverage; subtraction-first
  evolution without hack fallbacks; env/client-version & out-of-band migration
  decoupling; minimal behavior-driven observable acceptance within this Issue's boundary.
- **9 Negative Signals & 4-Layer Boundary**: strip in-round any unrequested
  feature switches/config-approval gates, config key/value or private-lock test
  assertions, concurrency locks/leases/CAS/TOCTOU re-reads, custom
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
  retries. Never create first and patch later.

## Entry Profiles

- **Issue-only direct entry (`issue_creation_direct`)**: Verify the target
  repository via repo-bound `gh`, inspect related sources, and search live
  duplicate candidates using relevant terms and exact identifiers under
  `.trellis/spec/workflow/semantic-retrieval.md`. Route unresolved intent/scope
  gaps to Clarify and unresolved delivery/prerequisite gaps to Readiness (or
  enter full Intake if coverage cannot be bounded). If an earlier attempt may
  already have written, use that original attempt through the shared recovery
  path instead of re-preparing. Once `create_new` and full content/comment review
  pass, capture current UTC `reviewed_at` and run read-only preparation (see
  `.trellis/guru-team/skills/packages/guru-create-issue/examples/prepare-input-1.0.json`):
  `"$pkg/scripts/prepare-issue-creation.sh" --input -`. Preview the exact repo,
  full title/body, labels, and review comment for one dialogue-local write
  confirmation, then pass the receipt's unchanged `result` to `invoke.sh`.
  Waiting for confirmation may exceed the 60s freshness window: follow the
  selected entry's refresh exit when the wrapper reports it before GitHub access.
  On pre-GitHub `direct_review_refresh`: if `reviewed_time_not_current`, refresh
  live duplicate search and re-prepare the unchanged confirmed draft with fresh
  UTC `reviewed_at` when `create_new` still holds; if `reviewed_draft_stale` or
  disposition/visible write changed, refresh the affected review and preview for
  new confirmation.
- **Complete Intake entry (`issue_creation`)**: Consume current
  `guru-review-change-request:ready` (`proposed_draft`). Verify repo, title,
  body, labels, and duplicate disposition; capture UTC `reviewed_at` and fixed
  `reviewed_label_identity_sha256` over canonical
  `{"reviewed_target": target.identity_sha256, "labels": sorted_unique_casefolded_labels}`
  (see `.trellis/guru-team/skills/packages/guru-create-issue/examples/public-create-input.json`). Preview
  and confirm before `invoke.sh`; stale draft/time returns `refresh_review` to Sync/Intake.

## Execution, Freshness & Recovery Plumbing

From repository root (`pkg=.trellis/guru-team/skills/packages/guru-create-issue`),
pass reviewed input on stdin to `"$pkg/scripts/invoke.sh" --input -` (see
`.trellis/spec/workflow/companion-scripts.md#intermediate-command-stdout-10`; keep
any temporary stdin file outside the repo and delete after consumption).
`reviewed_at` must be ≤60s old on creation; creation waits until the next whole
second to match GitHub `createdAt` precision, creates the Issue (with hidden
attempt marker), rereads title/body, posts the exact review comment, and rereads
the comment by ID before emitting `created` (Issue-only requests stop here;
create-and-start enters fresh Sync and `existing_issue_intake` Readiness on the
formal Issue, reusing still-applicable investigation evidence). `blocked` stops
at `issue-creation-blocked`.

Fix pre-provider argument/JSON errors directly and retry. If writer output is
lost or provider effect is unknown, keep the original payload and original
`reviewed_at` unchanged and call `invoke.sh` with
`action=recover_created_issue_result` (which locates the Issue via attempt
marker/content/lower-bound time and posts only a verified missing comment; a
missing or ambiguous Issue, ambiguous comment, or mismatched original payload
stops recovery; `check-issue-creation-result` remains read-only; pre-comment
historical provider recovery uses `MIGRATION-819`).

## Pre-Invoke Semantic Self-Check

Before calling `prepare-issue-creation.sh` or `invoke.sh`, verify by action/exit:
1. **Pre-write `prepare` & creation `invoke` (`created`)**: Complete title, body,
   design notes, and acceptance satisfy `issue-content.md` and all 4 boundary
   distinctions of `clean-design-and-anti-defensive-policy.md` (unrequested 9
   negative signals stripped; confirmed core business deliverables, genuine
   auth/permission/redaction/password hashing, and inherent protocol
   `timeout/cancel` + existing bounded LLM retries preserved); live duplicate
   search is current (`reviewed_at` ≤60s) and `issue-review-comment.md` is accurate.
2. **Recovery & refresh/blocked routes**: `action=recover_created_issue_result`
   retains the original attempt's exact payload and original `reviewed_at`
   without re-stamping time or re-searching duplicates; refresh/blocked exits
   follow their declared preconditions; no user authorization state is serialized
   into JSON payloads or comments.
