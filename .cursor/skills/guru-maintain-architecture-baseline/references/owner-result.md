# Architecture result and invocation

Read after the AI judgment, before authoring `owner_result` or invoking the wrapper.
Use the selected profile and actual reviewed input. Never persist authorization.

After rereading the [live input locators](contract.md#public-and-owner-boundary), the AI-owned semantic result records the
reviewed impact kind and reason. Nonplanning and final-plan Architecture-impact results additionally bind
exactly one change path, the task-owned contribution, the current descriptors
reread from project authority, exactly one result for every descriptor
identity, and the stage-specific review state. The semantic result records the
current owner review; it never becomes a second project descriptor authority.
The deterministic runtime only validates this separation, identity/freshness
and committed-range binding, and route consistency.
A no-impact `baseline_current` projection includes its concise reviewed reason
so the direct stage consumer can audit the lightweight result without creating
a contribution or ADR. Every current projection also carries the producing
profile and `constitution_status=current`; the current authority locator must
resolve component-by-component to an existing regular repository file without
a symlink-backed component.

For `candidate_assessment` apply the [prewrite rules](planning.md#candidate-assessment)
without any contribution, promotion state or review claim.

## Result schema

Under `.trellis/guru-team/skills/packages/guru-maintain-architecture-baseline/schemas/` use
the matching result schema from the current provider.

| Input | Result |
| --- | --- |
| Task 2.0 | `semantic-result.schema.json` |
| Task 6.0 | `semantic-result-6.0.schema.json` |
| Delivery `delivery-1.0` (including Planning) | `semantic-result-delivery-1.0.schema.json` |
| Delivery `delivery-4.0` | `semantic-result-delivery-4.0.schema.json` |

## Nonplanning impact and promotion

For `baseline_current`, the owner result explicitly includes `baseline_identity`
and `constitution_identity`, including no-impact work. Read both from the
applicable authority: no-impact work retains the input baseline identity, and
the constitution identity equals `constitution.identity`. For promotion, use the after identity in [final integration](final-integration.md).

A current output exposes before_authority and the actual candidate only to the
unique current-router consumer. That original owner uses the candidate to bind
TaskCommit and implementation's committed candidate binding, or the matching current stage, and before_authority to retain the
original comparison authority for committed Review and subsequent eligibility.
Promotion projects post_candidate; impact projects its assessed candidate. Full
review contents, target bytes, checks and recovery intent remain private.

## Invocation and recovery

Follow the [wrapper sequence](../SKILL.md#invocation-plumbing--error-boundary).
Read [stable routes](contract.md#stable-routes) for stops, uncertainty and recovery.

`sync_required` has the sole workflow consumer
`guru-architecture-baseline-sync-router`. It uses only the closed DTO shape and
sync_kind to project the exact Task or Delivery promotion/repair/impact entry
to this same owner. It performs no second semantic assessment and infers no identity.
