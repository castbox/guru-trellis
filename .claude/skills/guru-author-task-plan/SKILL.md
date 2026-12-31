---
name: guru-author-task-plan
description: Author current task planning through source-design convergence, whole-Task requirements and eight independent Delivery planning profiles.
---

# Author Task Plan

Before substantive output, read `.trellis/spec/workflow/clear-technical-writing.md`
in full (using only brief progress or missing-path diagnostics until loaded) and
`.trellis/spec/workflow/clean-design-and-anti-defensive-policy.md`. Read
`.trellis/spec/workflow/workflow-contract.md#interaction-budget` before asking
any choice or confirmation, [the authoring contract](references/authoring.md),
[the shared planning-body contract](references/planning-body.md), and the
applicable templates in the [profile load table](references/authoring.md#profile-specific-body-loading)
before any planning write (never treat links or seed files as completed prose).
For a Delivery, read [fixed range selection](references/delivery-candidate-operations.md#fixed-delivery-range)
before recording B. After TaskCommit, the implementation owner follows that
same reference to construct the Candidate and enter `checking`.

## Core Planning Responsibility & Cross-Stack Design Iron Laws

`judgment_mode=semantic`. This is the sole planning writer:
`task_scope_requirements` writes only whole-Task root `prd.md`; eight
`delivery_<profile>` entries write that selected Delivery's `planning_root`
(`prd.md`, `design.md`, `implement.md` and official context JSONL). Architecture
owns independent assessment; Approval owns semantic approval (`trellis-brainstorm`
may supply an exploration method, never a second writer).

Across candidate formation and `prd.md / design.md / implement.md` authoring,
enforce `.trellis/spec/workflow/clean-design-and-anti-defensive-policy.md` and
[adopted-mechanism-review.md](../guru-maintain-architecture-baseline/references/adopted-mechanism-review.md):

- **6 Positive Anchors**: single responsibility & clean entry/domain/utility
  decoupling (separating business identity, persisted literals, and display copy);
  shortest direct completion path (single atomic boundary, Pure Read queries,
  batch I/O); complete supported business branch/boundary & structured error
  coverage; subtraction-first direct evolution without hack fallbacks;
  env/client-version & out-of-band one-off migration decoupling; behavior-driven
  validation & closed-loop delivery slices.
- **9 Negative Signals & 4-Layer Boundary**: never author into candidates,
  `prd.md`, `design.md`, or `implement.md` any unrequested feature switches/config
  gates, config key/value or private-lock test assertions, locks/leases/CAS/TOCTOU
  re-reads, custom idempotency/receipt tables or write-in-read/cache-as-authority,
  non-accounting ledgers/internal business versions, token/quota/call/rate/retry
  budgets, multi-level fallbacks/permanent dual-read-write/speculative hooks,
  **non-security-framework custom encryption, HMAC/JWT signing, `KeyRing`
  rotation, parameter TTL, replay nonces, or tamper-proof digest chains** (on
  cursors, parameters, state, callbacks, or ordinary authenticated endpoints),
  or env/version branching, N+1 I/O, and error-string matching. Allow a listed
  mechanism only when explicitly user-confirmed as the core business deliverable
  itself (never for generic technical rationale); preserve genuine auth,
  server-side permission/ownership filtering, secret redaction, standard password
  hashing, inherent protocol `timeout/cancel`, and existing bounded LLM API call retries.

## Qualification Applicability

For Delivery profiles at this Skill's candidate boundary, first read the short
[normal](../guru-qualify-normal-scenario/references/applicability.md),
[solution](../guru-qualify-solution-mechanism/references/applicability.md), and
[root](../guru-qualify-root-cause/references/applicability.md) conditions before
loading any qualifier body. Judge each independently, adopt still-applicable
conclusions, and explicitly load/invoke only triggered owners with real nonempty
sets under `author_candidate_set` (input 2.0, loading
[explicit-target contract](../guru-qualify-normal-scenario/references/contract.md#explicit-taskdelivery-target)
and [file-set identity](../guru-qualify-normal-scenario/references/contract.md#file-set-identity)
only when a current invocation is required, supplying `target.delivery_key` after
receiving-session checks; root consumes current scenario/authority judgments and
only actually triggered upstream outcomes; untriggered owners emit no input or
skipped result). `task_scope_requirements` never calls `requirements_scope_set`
itself—return genuine whole-scope disputes via `clarify_scope` to
`guru-clarify-requirements`.

## Receiving Session, Invocation & Typed Exits

For each Delivery profile, execute the workflow's `Explicit receiving-session
continuation` first (restoring missing Task binding via Identity/Ensure/Bind and
missing Delivery selection via `guru-create-delivery:delivery_selection`; only
confirmed no-context uses explicit-task projection) and reread key/generation,
phase, scope, and `planning_root` before writing or invoking. Complete forward
writing, semantic review, and any real choice confirmation, then invoke
`scripts/invoke.sh --root <checkout> --input <json|-> --owner-result <json>`
(creating no persistent Author checkpoint or authorization record):

- `scope_requirements_ready`: `guru-task-scope-requirements-ready-router` -> Clarify `task_scope_requirements_acceptance`.
- `requirements_ready`: `guru-task-plan-requirements-ready-router` -> Architecture `candidate_assessment`.
- `plan_ready`: `guru-task-plan-ready-router` -> direct `guru-approve-task-plan:delivery_revision_reentry` when matching `final_plan` `baseline_current` and `design.md`/contribution bytes are objectively unchanged on revision profiles, otherwise Architecture `final_plan`.
- `clarify_scope`: `guru-task-plan-clarify-scope-router` -> Clarify for unresolved requirement choice.
- `blocked`: stop at `task-plan-author-blocked` with concrete missing refs.

## Pre-Invoke Semantic Self-Check

Before calling `scripts/invoke.sh`, verify for the target profile and exit:
1. **Stage-bounded artifacts**:
   - `scope_requirements_ready` (`task_scope_requirements`): whole-Task root
     `prd.md` and concrete source locators are complete (no Delivery, `design.md`,
     `implement.md`, or context JSONL required).
   - `requirements_ready` (`delivery_initial_review` / requirements revisions):
     selected Delivery `prd.md`, applicable context, and `candidate` are complete
     without demanding unstarted `design.md` or `implement.md`.
   - `plan_ready`: `design.md` §3 uniquely accounts for normative source design
     commitments, and `implement.md`'s unique Delivery Policy, unique Docs SSOT
     Plan, and official `task.py add-context` JSONL entries match `scope_ref`.
   - `clarify_scope` / `blocked`: supply exact `scope_question_refs` or
     `missing_refs` without claiming completed planning.
2. **4-layer design boundary & dialogue privacy**: Every authored body obeys
   `clean-design-and-anti-defensive-policy.md` (unrequested 9 negative categories
   absent; confirmed core business deliverables, genuine auth/permission/redaction/password
   hashing, and inherent protocol `timeout/cancel` + existing bounded LLM retries
   preserved), and no user authorization state is persisted.
