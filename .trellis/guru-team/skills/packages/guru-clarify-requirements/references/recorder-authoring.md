# Recorder inputs and commands

The recorder accepts the closed Schema 3.0 non-active or Schema 4.0 active semantic shape with only the derived
fields listed below omitted. It validates that shape before calculating values
and validates the complete selected-version result before returning it. Checker and
invoke require the complete result and independently recompute the same fields.
Supplied derived values are consistency assertions, never silently replaced.
No schema version, Skill id, decision, target, consumer or gate is defaulted.

## Minimal Recorder Authoring

The current public profiles and successor outputs are declared in the Interface. This table describes
only the transient private owner JSON consumed by record, not public input.

| Required semantic fields | Source |
| --- | --- |
| `schema_version`, `skill_id`, `generated_at`, `mode` | Explicit current result metadata; `3.0` for non-active profiles, `4.0` for active and `guru-clarify-requirements` |
| `typed_exit`, `consumer`, `invocation_context`, `reason`, `error` | Completed AI route and caller decision, with explicit nullable fields |
| `review_target`, `target_disposition`, `context_evidence` | Current reviewed facts and final target decision; null disposition only where already allowed |
| `confirmed_facts`, `repository_answerable_questions`, `clarification_rounds`, `open_questions`, `scope_proposals`, `affected_contracts` | AI-reviewed content and final proposal decisions; explicit arrays even when empty |
| `source_actions`, `mutation_results`, `active_task_evidence` | Explicit selected actions, preimages, external receipts and task evidence; no-action still requires the existing `none` row |
| `revision_refs` (4.0 only) | AI-selected changed source references; nonempty for scope_ready |
| `ai_review_gate` | Complete explicit AI judgment; missing gate/status/decision never means passed |

Before authoring a non-active 3.0 result, read the installed
`.trellis/guru-team/skills/packages/guru-clarify-requirements/schemas/requirements-clarification.schema.json`.
Its `invocationContext` definition owns `invocation_context.kind`; the public
input's `profile` is a different discriminator. For initial intake of an
existing Issue, use `initial_issue`; for a proposed draft, use `proposed_draft`.
When adapting the draft result example for an Issue, select that Issue kind
and replace the associated target facts and judgments. The retired public
profile `initial_change_request` is not a private kind.
For the pinned-old active 4.0 contract in [the historical scope section](contract.md#historical-active-task-scope-change--private-40--scope_ready-10), read the installed sibling
`requirements-clarification-active-task-4.0.schema.json`; current Delivery
scope profiles retain the [direct scope contract](scope-continuation.md#scope-acceptance-authoring).
All nested semantic fields remain required by their selected schema;
historical 3.0 remains immutable.
The exact fields that normal authoring may omit are:

| Omittable field | Deterministic derivation |
| --- | --- |
| `review_target.facts_sha256` | Facts digest of the remaining review-target fields |
| `target_disposition.disposition_digest` | Facts digest excluding this field and the upstream `duplicate_facts_sha256` |
| `scope_proposals[].proposal_digest` | Facts digest of the remaining proposal fields, including the AI decision |
| `source_actions[].payload_sha256` | Compact digest of the explicit payload object; null for null payload |
| `source_actions[].action_digest` | Compact digest of `action_id`, `kind`, `target`, `payload`, `preimage_sha256`, `payload_sha256` |
| `content_identity` (whole object) | The eight complete bindings below, after deriving the fields above |

Both encodings use UTF-8 JSON with sorted keys, compact separators, unescaped
Unicode and unchanged array order. Facts digests retain a trailing LF; compact
digests have no trailing LF. Target/proposal/disposition use their established
facts projections; action/content/result use the current compact encoding.
There is one rule per field, not a version reader or alternate accepted digest.

The eight `content_identity` fields are compact digests: `target_sha256` hashes
`review_target`; `disposition_sha256` hashes `target_disposition` (including its
upstream token); `context_sha256` hashes `context_evidence`; `scope_sha256`
hashes `scope_proposals`; `action_sha256` hashes `source_actions`;
`payload_sha256` hashes the ordered action payload list. `content_sha256`
hashes the object containing `confirmed_facts`, `repository_answerable_questions`,
`clarification_rounds`, `open_questions`, `affected_contracts`, and `reason`.
`result_sha256` hashes the whole completed result except `content_identity`.

Do not omit or recalculate upstream `duplicate_snapshot.facts_sha256`, its
candidate `facts_sha256`, or disposition `duplicate_facts_sha256`. Copy these
opaque values unchanged from Discovery. Invoke checks exact token and candidate
fact equality plus target/query/time/authority bindings, without implementing
Discovery's hash algorithm. Selected-issue facts, body/preimage checksums,
mutation receipts, authority checksums and decision-trail references
remain explicitly supplied evidence; this recorder does not select, reconstruct,
or execute them. Changed content with old bindings is rejected by record,
checker and invoke; after a fresh AI review, omit the listed fields to record
the new content. Binding validation is not proof of a live external read.

From the repository root, use the actual installed wrappers:

```bash
bash .trellis/guru-team/skills/packages/guru-clarify-requirements/scripts/record-requirements-clarification.sh --mode workflow --input - --json
bash .trellis/guru-team/skills/packages/guru-clarify-requirements/scripts/check-requirements-clarification.sh --input - --json
bash .trellis/guru-team/skills/packages/guru-clarify-requirements/scripts/invoke.sh --invocation - --json
```

Standalone recording uses `--mode standalone`; checker optionally accepts
`--expected-result-sha256` from record receipt `result`. Full result examples live at
`.trellis/guru-team/skills/packages/guru-clarify-requirements/examples/requirements-clarification.json`,
not under an Agent discovery projection. Scripts use the managed interpreter;
do not import an eval helper or run a package module with system Python.

The clear router validates `invocation_context.resume_target` without making a
new semantic decision: initial issue/draft uses `guru-review-change-request`, standalone uses `guru-standalone-caller`, current scope_ready follows [the scope contract](scope-continuation.md#delivery-scope-revision), and a non-current active
classification uses the exact declared interrupted Phase 1/2/3/Branch Review
target. Any kind/target mismatch fails closed.
