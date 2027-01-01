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
this owner's authority-first order. Read the [contract map](references/contract.md#reading-map) and read each required section before its step.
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

Read the full applicable methods below, in the [contract order](references/contract.md#reading-map).
All Delivery calls require [Delivery projection](references/contract.md#delivery-architecture-projection).

- For `review_refresh_required/branch_review`, `archived_review_passed/publication` or
  `archived_ready/acceptance_finish`, read [archive restrictions](references/archived-sources.md)
  before any action. Only `baseline_current` or `blocked` can result, without writes.
- For Planning, `implementation_discovery` or `branch_review` follow the
  [independent entry](references/contract.md#independent-assessment-entry).
  For a first assessment use a fresh independent subagent and check actual prelude and execution
  conditions before large reads. Judge authority first, then facts and consumers,
  before Task narratives. For dispatch gaps, later candidates, evidenced deviations
  or existing-decision corrections read the applicable [continuation rules](references/assessment-continuation.md).
- For both Delivery Planning purposes read [Planning](references/planning.md#planning-30),
  [explicit object](references/planning.md#explicit-object) and [freshness](references/planning.md#freshness).
  Use [candidate assessment](references/planning.md#candidate-assessment) before solution writing
  and [final plan](references/planning.md#final-plan) before Approval. Validate the explicit
  object read-only. Neither purpose probes writes nor restores missing selection.
  Read [Planning re-entry](references/planning.md#re-entry) on a non-current route.
- For nonplanning impact and promotion read [bindings](references/nonplanning.md#nonplanning-impact-and-promotion).
  For `publication` or `acceptance_finish` also read [eligibility](references/nonplanning.md#downstream-eligibility-entry).
- For promotion, bootstrap and repair read [integration and maintenance](references/final-integration.md).
  Precommit integration establishes only `integrated_pending_review`. Independent
  `branch_review` judges before/after over fixed `B..H` for `reviewed_promoted`.
  Publication and acceptance require `no_change` or `reviewed_promoted`.
  For historical validation use [migration notes](references/historical-migrations.md).
- For missing or stale facts, conflicts, regressions, uncertain exits or execution
  errors read [stable routes](references/contract.md#stable-routes) before deciding or recovering.
- After judgment, before authoring or invoking, read [result and invocation](references/owner-result.md).
- **Minimal branch-valid result**: Author the smallest result valid for the
  selected branch matching the Planning 3.0, nonplanning 6.0, or matching Delivery schema.
  Except for prewrite candidate assessment, a `no_architecture_impact` owner result uses `promotion_state=no_change` and omits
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
