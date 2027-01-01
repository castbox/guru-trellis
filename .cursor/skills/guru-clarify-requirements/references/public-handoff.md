# Public input, handoff and recovery

## Initial Issue input

For the normal initial Issue path, copy Discovery's actual invoke stdout:
`handoff_target_locator` becomes public `target_locator`, and `transition` and
`duplicate_snapshot` are retained unchanged. All three target locators must
equal the canonical issue URL originating in `live_change.identity`; do not
replace it with `#N`. Copy the complete snapshot, including its opaque digest,
rather than manually rebuilding it from an example. This also preserves the
target identity for the next Readiness consumer.

For `standard_intake`, load the envelope referenced by
`interface.json` at `public_contracts.invocation.call_local.envelope`.
The shared invocation-envelope schema is installed at
`.trellis/guru-team/skills/consumers/workflow/stage0/invocations/semantic-owner-3.0.schema.json`.
The standard intake input example (`.trellis/guru-team/skills/packages/guru-clarify-requirements/examples/public-standard-intake-input.json`)
describes only the profile's `public_input`. Place the current public input
in the outer envelope's `public_input` field.

## Interface 1.10 Public Handoff

For each nonactive full-chain profile using private owner 6.0, set `owner_context.change_request` to the actual captured
kind/repo/number or draft_id/title/body/updated_at snapshot. Record/check receive
that same owner_context with owner_result through the unchanged --input carrier.
The 6.0 recorder binds the distinct source_content_sha256 without storing raw
source bytes; invoke checks the same snapshot and actual original transition. Preserve the actual transition
and the checked owner result unchanged. Use the shared schema for the complete
envelope shape. This source binding also applies to reviewed_plan_intake and
standalone_review; private confirmation 5.0 and active-task 4.0 retain their
original contracts. The current complete source example is
`.trellis/guru-team/skills/packages/guru-clarify-requirements/examples/clarification-source.json`.

The original public profile families are `standard_intake`, `reviewed_plan_intake`,
`active_task_scope_change`, `standalone_review`,
`normal_scenario_scope_confirmation`, and `solution_mechanism_scope_confirmation`.
The confirmation inputs use [2.0 and private 5.0](qualification-confirmation.md#qualification-confirmation-context-811); current schema2 scope
and pinned-old active retain their separate boundaries. After the owner loop,
`.trellis/guru-team/skills/packages/guru-clarify-requirements/scripts/invoke.sh --invocation -`
validates the closed call-local public input,
`context_current` transition, and current owner result, reruns the existing
checker, validates mode/target/continuation freshness, derives the Agent-owned
typed route and minimal output from the checked result, and serializes only the
declared continuation; clarification evidence remains private and is never
imported by the next Skill. The envelope has no top-level `typed_output` input:
callers cannot provide or select the route. Locator arguments remain only for
explicitly documented compatibility consumers and are not the normal route.

## Missing or stale context

When load-bearing context is missing in any of the four context-capable
profiles, emit `needs_context` with `handoff_profile=context_request`. The
discriminated `return_identity` contains only profile, target and continuation,
plus selected source locators, active task identity/interrupted consumer, or
standalone consumer as required by that profile. Discovery returns that exact
profile and identity with new context. Freshly project its actual stdout into
the independently owned input; never reuse an old invocation object, owner
result or stale duplicate snapshot on a repeated return.

### First standalone review

The first `standalone_review` has a bounded missing-context entry. With
`source_exit=start`, `mode=standalone`, and an owner-reviewed
`context_evidence.status=missing`, invoke may consume the actual standalone
Sync `base_current` transition to emit `needs_context`. Record and check the
current semantic result first, then pass that result and the unchanged Sync
transition to invoke. This entry does not require an earlier Discovery result.
The output preserves that base transition and the original target,
continuation and `resume_target` in `return_identity`. Project the actual output
to Discovery `context_request`, author its current retrieval clues, and consume
its actual `context_ready` before resuming `standalone_review`. A base transition
does not supply current context for `clear` or other review outcomes; existing
`context_current` re-entry retains its contract.

## Public result and failure recovery

Only successful public invoke stdout is the final DTO. A record/check receipt
`result.typed_exit` is owner-private evidence, not a public exit. If invoke returns
an error, preserve and report that actual failure, correct ordinary authoring
omissions from already reviewed facts or follow the declared context re-entry,
then rerun the affected record/check/invoke sequence. Never hand-write a blocked
DTO, copy an example output, or present a planned semantic exit as successfully
emitted. An unresolved invocation error remains an execution failure, even when
the AI correctly judged that the product conflict should block.
