---
name: guru-create-issue
description: Create one reviewed Issue, reread its content and review comment, and recover the same objects.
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

- **Positive requirements**: single responsibility & clean entry/domain/utility
  decoupling (separating business identity, persisted literals, and display copy);
  shortest direct completion path (Pure Read queries, batch I/O); complete
  supported business branch/error coverage; subtraction-first evolution without
  hack fallbacks; environment/client-version decoupling; minimal behavior-driven
  observable acceptance within this Issue's own boundary.
- **9 Negative Signals (reject and strip in-round unless explicitly confirmed as
  the core business deliverable itself)**: feature enable/pause flags or
  business-code config-approval gates; test/CI assertions on config keys/values
  or private locks/order; concurrency locks/leases/CAS/single-writer assumptions
  or TOCTOU re-reads/snapshots; custom idempotency keys/operation/receipt tables,
  dynamic-list freezing, write side effects in pure reads, or cache-as-authority;
  non-accounting ledgers or internal business versions; token/quota/call/rate/retry
  budgets; multi-level fallbacks, permanent dual-read/write, or speculative
  `extensions/metadata` hooks; **non-security-framework custom encryption,
  HMAC/JWT signing, `KeyRing` rotation, parameter TTL, replay nonces, or
  tamper-proof digest chains** on cursors, parameters, state, callbacks, or
  ordinary authenticated endpoints; env/client-version business branching, N+1
  loop I/O, or error-string matching. Never create first and patch later; preserve
  genuine auth, server-side permission filtering, secret redaction, and password hashing.

## Entry Profiles

- **Issue-only direct entry (`issue_creation_direct`)**: Verify the target
  repository via repo-bound `gh`, inspect related sources, and search live
  duplicate candidates using relevant terms and exact identifiers under
  `.trellis/spec/workflow/semantic-retrieval.md`. Route unresolved intent/scope
  gaps to Clarify and unresolved delivery/prerequisite gaps to Readiness (or
  enter full Intake if coverage cannot be bounded). Once `create_new` and full
  content/comment review pass, capture current UTC `reviewed_at` and run
  read-only preparation (see [prepare-input-1.0.json](examples/prepare-input-1.0.json)):
  `"$pkg/scripts/prepare-issue-creation.sh" --input -`. Preview the exact repo,
  full title/body, labels, and review comment for one dialogue-local write
  confirmation, then pass the receipt's unchanged `result` to `invoke.sh`.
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
  (see [public-create-input.json](examples/public-create-input.json)). Preview
  and confirm before `invoke.sh`; stale draft/time returns `refresh_review` to Sync/Intake.

## Execution, Freshness & Recovery Plumbing

From repository root (`pkg=.trellis/guru-team/skills/packages/guru-create-issue`),
pass reviewed input on stdin to `"$pkg/scripts/invoke.sh" --input -` (see
`.trellis/spec/workflow/companion-scripts.md#intermediate-command-stdout-10`; keep
any temporary stdin file outside the repo and delete after consumption).
`reviewed_at` must be ≤60s old; creation waits until the next whole second to
match GitHub `createdAt` precision, creates the Issue (with hidden attempt
marker), rereads title/body, posts the exact review comment, and rereads the
comment by ID before emitting `created` (Issue-only requests stop here;
create-and-start enters Sync and `existing_issue_intake` Readiness on the formal
Issue). `blocked` stops at `issue-creation-blocked`.

Fix pre-provider argument/JSON errors directly and retry. If writer output is
lost or provider effect is unknown, keep the original payload and `reviewed_at`
and call `invoke.sh` with `action=recover_created_issue_result` (which locates
the Issue via attempt marker/content/lower-bound time and posts only a verified
missing comment; `check-issue-creation-result` remains read-only; pre-comment
historical provider recovery uses `MIGRATION-819`).

## Pre-Invoke Semantic Self-Check

Before previewing or invoking `invoke.sh`, verify:
1. Complete title, body, design notes, and acceptance satisfy `issue-content.md`
   and contain zero unrequested defensive mechanisms, config switches, config
   key/value assertions, or non-security-framework crypto/signing/KeyRing schemes.
2. Live duplicate search is current, `issue-review-comment.md` accurately states
   actual review coverage and open prerequisites, and no user authorization state
   is serialized into JSON payloads or comments.
