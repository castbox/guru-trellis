---
name: guru-execute-task-free-change
description: Execute one bounded task-free change through AI-owned checkout suitability, editing, targeted validation, and risk-evolution review.
---

# Guru Execute Task-Free Change

Before substantive output, read `.trellis/spec/workflow/clear-technical-writing.md`
in full (using only brief progress or missing-path diagnostics until loaded) and
`.trellis/spec/workflow/clean-design-and-anti-defensive-policy.md`. Read
`.trellis/spec/workflow/workflow-contract.md#interaction-budget` before any
confirmation, choice, or clarification, and load
[references/contract.md](references/contract.md) before location selection or
editing.

## Core Bounded Execution Loop & Cross-Stack Design Iron Laws

`judgment_mode=semantic`. Invoke only after `guru-select-workflow-mode:task_free`.
The caller authors the current request summary, bounded target paths,
continuation identity, and whether selection was automatic or explicit; the
selector contributes only its existing `exit_id`, and checkout facts never enter
the selector DTO. The AI owns the complete semantic loop—read local
checkout/task/dirty facts (never querying branch protection), judge pre-write
suitability, perform only the bounded edit in a suitable linked non-base
worktree, run risk-matched targeted checks, and complete post-write scope/risk
review—while scripts only validate the AI-authored result and emit one typed exit.

Because `task_free` skips Phase 1 formal planning, enforce
`.trellis/spec/workflow/clean-design-and-anti-defensive-policy.md` symmetrically
at **both pre-write suitability and post-write risk review**:

- **6 Positive Anchors**: single responsibility & clean entry/domain/utility
  decoupling (separating business identity, persisted literals, and display copy);
  shortest direct completion path (Pure Read queries, batch I/O); complete
  supported branch/boundary & structured error coverage; subtraction-first clean
  deletion/evolution without hack fallbacks; env/client-version decoupling;
  behavior-driven targeted tests observing consumer outputs.
- **9 Negative Signals & 4-Layer Boundary**: forbid introducing in bounded edits
  or targeted tests any unrequested feature switches/config gates, config
  key/value or private-lock test assertions, locks/leases/CAS/TOCTOU re-reads,
  custom idempotency/receipt tables or write-in-read/cache-as-authority,
  non-accounting ledgers/internal business versions, token/quota/call/rate/retry
  budgets, multi-level fallbacks/permanent dual-read-write/speculative hooks,
  **non-security-framework custom encryption, HMAC/JWT signing, `KeyRing`
  rotation, parameter TTL, replay nonces, or tamper-proof digest chains** (on
  cursors, parameters, state, callbacks, or ordinary authenticated endpoints),
  and env/version branching, N+1 I/O, or error-string matching. Allow a listed
  mechanism only when explicitly user-confirmed as the core business deliverable
  itself (never for generic technical rationale); preserve genuine auth,
  server-side permission/ownership filtering, secret redaction, standard password
  hashing, inherent protocol `timeout/cancel`, and existing bounded LLM API call retries.

## Qualification Applicability

Before pre-write suitability (`task_free_pre_write`) and whenever execution
discovers a new behavior, scope, test, or risk candidate (stopping
further target writes immediately and using `task_free_evolution`), first read
the short
[normal](../guru-qualify-normal-scenario/references/applicability.md),
[solution](../guru-qualify-solution-mechanism/references/applicability.md), and
[root](../guru-qualify-root-cause/references/applicability.md) conditions before
loading any qualifier body. Judge each independently, adopt still-applicable
conclusions, and explicitly load/invoke only triggered owners with real nonempty
refs (root consumes current scenario/authority judgments and only actually
triggered upstream outcomes; untriggered owners emit no input or skipped result).
Rejected normal candidates never become questions, tests, edits, or expansion
routes; `mechanism_revision_required` removes/replaces only that mechanism and
re-enters; `scope_confirmation_required` routes to `guru-clarify-requirements`;
root `diagnosis_required` pauses unsupported repair for bounded investigation;
`blocked` stops.

## Checkout Suitability, Plumbing & Typed Exits

AI-generated worktree paths consume primary `worktree_root` via
`guru-select-workflow-mode/scripts/check-env.sh` before ordinary `git worktree add`
(explicit user locations and suitable existing linked non-base checkouts retain
their rules; read-only turns create no resources; preserve unrelated dirty/untracked
work). Neither mode selection nor any exit authorizes commit, push, PR, merge,
release, cleanup, Issue closure, or Task creation/binding. See
`.trellis/spec/workflow/companion-scripts.md#intermediate-command-stdout-10` for
receipts; only `invoke.sh` emits one formal exit:

- `completed`: requires `pre_write_review`, actual edited paths, passed targeted checks, `post_write_review`, and unverified boundaries.
- `reselect_mode` / `explicit_choice_required`: require partial-edit `evolution_evidence` with `stop_after_detection=true` and remaining writes unperformed.
- `location_required` / `resume_active_task` / `scope_change` / `blocked`: pre-write routes per `references/contract.md`.

## Pre-Invoke Semantic Self-Check

Before calling `record` / `invoke.sh`, verify for the selected exit:
1. **For `completed`**: Edits stay strictly within bounded targets on a suitable
   linked non-base worktree, obey all 4 boundary distinctions of
   `clean-design-and-anti-defensive-policy.md` at both pre-write and post-write
   reviews, pass behavior-driven targeted checks, and report unverified boundaries
   honestly.
2. **For pre-write or evolution exits**: `location_required`,
   `resume_active_task`, `scope_change`, and `blocked` perform zero target edits;
   `reselect_mode` and `explicit_choice_required` record partial-edit
   `evolution_evidence` (`stop_after_detection=true`) with remaining writes
   unperformed; no user authorization state is persisted anywhere.
