# Planning gate and recovery

## Context selection

Select business context for the installed official `task.py add-context
<task_ref> <implement|check> <file> <reason> --delivery <actual UUID>`.
Official scripts execute, while Author judges context relevance. Context JSONL
entries must name actual file/reason; no brainstorm second writer or hook patch.
Include the shared body contract and the applicable current templates when
they are necessary implement/check inputs. Select their actual installed file
paths and reasons through the same official add-context entry; do not copy
their rules into an official agent, generator or hook. Necessary planning
references and their associated conditions must actually be read, not merely
listed in JSONL.
An existing empty official context JSONL is a valid empty selection, including
byte-preserving migration. Require both regular files, validate every actual
entry, and let Author judge sufficiency; do not add entries solely to pass a
nonempty-file check or force a migrated clean candidate to be recommitted.

## Content and semantic preservation

Before returning the current plan, compare it with complete applicable sources.
Preserve confirmed requirements and source meaning, complete conditions,
negation, exceptions and sequence. Select one actual implementation path with
Architecture; define objective conditions for deterministic gates and observable
acceptance. Keep external quotations, advice and historical facts in their actual
source role. These are Author's existing content responsibilities, assessed again
by original Architecture and Approval within their own scope. Do not create seven
boolean fields, vocabulary classifications or another gate.

## Gate, typed exits and recovery

Review the complete current profile: source disposition, requirements,
mechanism/Architecture dependency, policy/Docs plan, official context, scope and
validation boundary. Apply the existing selection contract in planning-body.md:
compare the live selected scope_ref anchors with the design's in-slice commitments
and implement's Delivery Policy. Preserve whole-source conditions and exceptions
as applicable compatibility boundaries; reading them does not select additional
requirements for this Delivery. Correct wider body promises to match the actual
selection; only a real scope change returns to the original scope owner.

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
2. **Policy and privacy**: Apply all four policy boundaries to each body. No user
   authorization state is persisted.

## Invocation and exits

Invoke scripts/invoke.sh with the exact input and current
call-local owner result. The validator checks identity/files/minimal handoff;
it does not write planning, decide routes, or replace Approval. No persistent
Author checkpoint or authorization record is created.

The successful `delivery_initial_review` public invoke internally asks Creation
to validate and retire its matching pending operation before returning
`requirements_ready`. The caller consumes that stdout directly through the
original Architecture `candidate_assessment` consumer. It performs no separate
retirement call and does not import or read private ports or pending inputs.

requirements_ready.key/candidate -> Architecture candidate_assessment -> this
same key's solution_planning; plan_ready.key -> `guru-task-plan-ready-router`
(Architecture `final_plan` -> Approval, or direct projection of an objectively
unchanged matching `final_plan` output to Approval `delivery_revision_reentry`
on revision profiles). Run `final_plan` for initial planning and whenever
`design.md`, an applicable contribution or the matching `final_plan` output changed. Candidate assessment cannot substitute for final_plan.
clarify_scope -> original Clarify; blocked -> declared fail-closed stop.
scope_requirements_ready goes only to whole-scope Clarify, never Architecture.

## Recovery and re-entry

No-PRD, PRD-only, seed, design-only, partial or stale documents are normal
states to read and converge; document count does not establish readiness.
Source/scope changes go through Clarify/root requirements before affected
Delivery writing. Mechanism changes refresh candidate assessment; equivalent
wording refreshes dependent gates only. Informational Related Work alone does
not replan. Approval does not write planning; Activation alone writes the public
Planning acceptance after current presentation/acceptance. Lost semantic
outputs fresh re-enter their producers; historical commits/PR/merge facts
remain facts. Byte-equivalent Plan2 path migration does not force a new commit.
Ordinary implementation repair/evidence completion stays with its existing
Phase 2/Completion owner unless actual planning authority changed.
