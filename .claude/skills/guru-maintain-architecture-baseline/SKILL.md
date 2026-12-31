---
name: guru-maintain-architecture-baseline
description: Maintain and assess the repository Architecture Baseline, including 审核任务架构影响, through existing bootstrap, task-impact, promotion and repair profiles. Backend overview/detail document review uses applicable specialist standards; retain this owner's profile prerequisites.
---

# Guru Maintain Architecture Baseline

- **Generate** — Compare the applicable constitution, owners and dependency directions with each independent change axis.
- **Boundary** — Keep scene semantics out of shared atoms. Retain real compatibility with an owner and exit condition.
- **Verify** — Check affected consumers against dependency and contract evidence. Verify each promoted target by readback.

Before reviewing this owner's object, read `review-sufficiency.md` and
`clean-design-and-anti-defensive-policy.md` in full from the complete Guru
provider (`trellis/presets/guru-team/spec/workflow` in source, or
`.trellis/spec/workflow` after installation; target projects need not install
Trellis to receive external review). Before substantive output, read
`.trellis/spec/workflow/clear-technical-writing.md` in full (using only brief
progress or missing-path diagnostics until loaded). Apply
`.trellis/spec/workflow/quality-guidelines.md#specialist-review-standards`,
`.trellis/spec/workflow/workflow-contract.md#candidate-applicability-and-coverage`,
and `.trellis/spec/workflow/workflow-contract.md#interaction-budget` within
this owner's authority-first order. Read the [contract map](references/contract.md#reading-map) and complete all required sections before acting.
Also read [references/adopted-mechanism-review.md](references/adopted-mechanism-review.md)
and `.trellis/guru-team/skills/packages/guru-maintain-requirements-design-test-ssot/references/current-knowledge.md`.

## Core Architecture Gate & Cross-Stack Design Iron Laws

`judgment_mode=semantic`. This Skill owns `bootstrap_foundation`, `promotion`,
`repair`, whole-Task `task_impact_sync(stage=acceptance_finish)`, and explicit
Delivery `delivery_bootstrap_foundation`, `delivery_promotion`, `delivery_repair`,
and `delivery_task_impact_sync` (`candidate_assessment`, `final_plan`,
`implementation_discovery`, `branch_review`, `publication`).

Apply the complete policy, constitution and adopted-mechanism review at
each assessment and promotion. Prefer `target_native`. Reject unsupported
mechanisms or route them for removal. A core deliverable exception requires
evidence that a simpler direct design cannot satisfy it.
When authoring or promoting baseline and domain documents, put universal
principles and absolute boundaries first. Keep history and named transitional
conditions or exceptions at the end or in separate historical or index files.

## Independent Assessment, Stage Profiles & Authoring Rules

- **Authority-first isolation**: The first assessment (`planning`,
  `implementation_discovery`, or `branch_review`) uses a fresh independent
  subagent with empty task history: `planning` (`--purpose planning
  --planning-purpose candidate_assessment|final_plan`) and `branch_review`
  (`--purpose branch_review --base-ref <B> --head-ref <H>`) check execution
  conditions via `guru-review-branch/scripts/inspect-review-execution.sh` before
  large reads, whereas `implementation_discovery` checks its actual native
  prelude and object locators directly before reading constitution / baseline /
  change-contract ahead of candidate facts (never preloading PRD or pass
  narratives; the caller never self-fills a reviewer pass). Both Planning purposes
  validate the explicit object read-only. Neither probes writes nor restores
  missing Task or Delivery selection. Existing conflicts and query failures
  stop the assessment. Other stages execute `Explicit receiving-session
  continuation` when required. Later candidates follow `Candidate Applicability And Coverage`.
- **Two-stage Delivery Planning (`schema_version="delivery-1.0"`, purpose-bound
  Planning 3.0)**: Every Delivery enters `delivery_task_impact_sync` twice:
  `candidate_assessment` consumes prewrite `design_facts`/`constraint_refs` (or
  `design_locator`), omits `promotion_state` / contribution fields, and routes
  `baseline_current` to Author `delivery_solution_planning`; `final_plan`
  consumes Author's `design_locator` and actual task-local contribution /
  necessary ADR and routes `baseline_current` directly to Approval (`candidate_assessment`
  never substitutes for `final_plan`).
- **Pre-commit promotion & post-commit review (`6.0 / delivery-4.0`)**:
  `delivery_promotion(stage=final_integration)` rereads live expected-current
  targets, writes complete definitions, reads back every write, and returns
  `baseline_current` (`promotion_state=integrated_pending_review`) for
  `TaskCommit` (routing `phase2` repair/bootstrap maintenance via call-local
  continuation when needed). The new independent committed reviewer performs
  Architecture before/after judgment once at `branch_review` over fixed `B..H`
  to establish `reviewed_promoted`; `publication` and `acceptance_finish` accept
  only `no_change` or `reviewed_promoted` (archived read-only sources
  `review_refresh_required` / `archived_review_passed` / `archived_ready` emit
  only `baseline_current` or `blocked` without writes). Historical migration
  notes live in [historical-migrations.md](references/historical-migrations.md).
- **Minimal branch-valid result**: Author the smallest result valid for the
  selected branch matching the Planning 3.0, nonplanning 6.0, or matching Delivery schema.
  In particular, a `no_architecture_impact` owner result uses `promotion_state=no_change` and omits
  `change_path`, contribution fields, project-check descriptor/result fields,
  and `review`; optional schema properties are not universally valid across
  semantic branches. Every `baseline_current` requires `authority_status=current`
  and an existing regular file at `constitution.authority_locator`.

## Invocation Plumbing & Error Boundary

Execute in order: validate caller/profile & public input -> apply authority-first
read order -> determine complete scope, risks, consumers, and current project
checks -> author complete `owner_result` -> submit `{public_input, owner_result}`
once via `scripts/invoke.sh --invocation -` (see
`.trellis/spec/workflow/companion-scripts.md#intermediate-command-stdout-10`) ->
consume one declared exit (`baseline_current`, `sync_required`,
`baseline_incomplete`, `architecture_conflict`, `contract_incomplete`,
`fitness_regression`, or `blocked`).

`owner_not_yet_executed` is an internal prompt to complete semantic authoring
and invocation, not a typed stop or routine confirmation request. On
deterministic schema, identity, freshness, consumer, or route validation failure,
report the exact error and stop the current invocation; any correction requires
fresh Skill re-entry with reread facts and a newly authored envelope—it is not a retry within the same semantic round.
Report missing capability only when the platform truly cannot provide the contract-required
AI review, reads, result authoring, or formal invocation.

## Pre-Invoke Semantic Self-Check

Before calling `scripts/invoke.sh --invocation -`, verify for the selected profile, stage, and exit:
1. **Independent assessment & 4-layer boundary**: On assessment profiles,
   authority-first isolation held, simpler direct paths were actively tested, and
   `clean-design-and-anti-defensive-policy.md`'s 4 boundary distinctions were
   enforced. Route violations through the applicable conflict or regression
   exit. Archived read-only entries emit only `baseline_current` or `blocked`
   without writes.
2. **Stage-accurate freshness & primacy layout**: `freshness_identity` matches
   exact `candidate` JSON or `design.md` bytes on `stage=planning` (and binds the
   caller's stage token on non-planning profiles); any written or promoted
   baseline/domain prose keeps universal principles at the top and historical or
   named qualifiers at the bottom; no user authorization is serialized anywhere.
