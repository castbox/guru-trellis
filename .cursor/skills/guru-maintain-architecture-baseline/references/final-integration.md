# Final-integration promotion 6.0 / Delivery 4.0

`promotion` selects `schema_version=6.0`; `delivery_promotion` selects
`delivery-4.0`. Both require `stage=final_integration` and
`sync_kind=promotion_required`.
Planning, bootstrap and repair retain their contracts. See pre-6.0 / `MIGRATION-794` notes in
[historical-migrations.md](historical-migrations.md).

The public promotion input keeps Task/Delivery, mode/continuation, baseline,
constitution, project contract, freshness and contribution sync target. Its
baseline is the applicable active authority read for this operation.
expected_current_identity and current_identity equal that before identity.
Ordinary promotion can retain the same identity. It does not require a
successor_baseline, a write to the root entry or a root-entry content token.
Bootstrap alone retains its distinct-successor rule. Root navigation changes
only when its own identity, scope, status, location, discovery contract or
necessary relationships actually change, under current-knowledge.md. Git
commit plus locator identifies the exact applicable historical content.
There is no committed_range: the commit and independent Review occur later.

The public baseline and expected/current identity fields describe the authority
before this operation's writes. The existing owner-result and output
`baseline_identity` describe the actual active authority after them. The owner
reads the complete after authority and judges its identity and applicability.
For leaf-only writes the after identity equals the before identity. An actual
identity migration may return a different after identity only when the reviewed
target list includes the baseline locator with non-null, different before and
after content. The normal target readback, full candidate reconstruction and
postwrite applicability checks still apply. The validator checks this objective
write boundary; it does not parse Markdown to determine identity. Thus the first
numbered-to-stable migration can write its real baseline delta without requiring
future ordinary promotions to write that entry or create a successor field.

The original maintenance owner integrates before TaskCommit after approved
Planning, full implementation and genuine engineering results are available.
It does not require candidate Check or an independent precommit Architecture
pass. Fix one actual target branch/commit and read every affected complete unit
and necessary relationship/navigation. Preserve unaffected units and still-valid
conditions from intervening promotions. Reconcile the whole combination before
writing. Requirement-premise changes return to scope/Planning; changed
implementation, interfaces or validation duties return to their original owners.

The maintenance owner reads the complete candidate and all proposed target
contents, then rereads expected-current and writes through ordinary file tools.
The invocation records and validates actual integration, not an independent
implementation judgment. Nonplanning structured contributions use
`architecture-contribution-6.0`. Before committed review their review remains
pending and promotion state is `integrated_pending_review`; Planning pending
contributions retain their purpose-specific meaning. A precommit result contains
no independent `review` claim. Only the new independent committed reviewer binds
its actual before/after judgment to the fixed range and may establish
`reviewed_promoted`, within the merged review. Pinned old contribution schemas
remain historical validation assets.

The call-local owner result includes promotion_targets, each with locator,
before_content and content (null denotes absence/deletion), plus post_candidate
and postwrite_applicability={status: applicable, reason}. The complete target
list is the exact composed delta integrated by this maintenance owner. Before the
first write, the owner checks every current target equals its before_content.
After writing, the owner reads all actual targets and verifies
that no semantics, dependencies or validation obligations changed. Exact writes require this original-owner applicability check. Independent
project-check judgments occur in committed review; maintenance consumes real
engineering results and does not prefill that review.

The validator reads the real candidate, checks every actual target equals its
reviewed content, reconstructs the reviewed candidate using the original target
contents, and binds the actual post_candidate. An additional implementation
change, missing target or changed proposed content cannot project current.
The wrapper does not infer architectural correctness from byte equality.

## Interrupted writes or lost output

After partial writes, the original owner reads the same intent and classifies
each actual target as completed, pending or conflict. When the original intent
is uniquely recoverable and all files are unconflicted, write only pending
contents and repeat postwrite applicability. On a conflict or missing/ambiguous
intent, stop writing and use the existing blocked route. Output loss after
complete writes may rematerialize the same result from still-current actual
files and original intent. No repeated completed write, conflict overwrite, second
state machine or persistent reviewer/authorization history is permitted.
The current invocation uses no checkpoint. If a separate recovery situation
needs a short-lived same-owner intent, retain only its non-reconstructible
target contents under existing ignored-runtime ownership and delete it when
its direct recovery consumer finishes. Never pass it downstream.

## Maintenance lifecycle

Promotion belongs to the original Architecture owner and binds expected-current.
When current advances, that owner judges the actual effect and uses the existing
sync/repair route without overwriting. Reconcile the complete combination before
writing. Changed requirement premises return to scope/Planning; implementation
or contract changes enter their original revision owners. The fixed B and full
committed candidate retain all implementation, integration and conflict changes.
Only matching task-impact results resume their corresponding stage. Bootstrap
and repair ordinarily rerun fresh task impact, while final-integration maintenance
returns to the original promotion continuation. An integration result enters
TaskCommit and committed Review, not another precommit Check.

## Bootstrap and repair

Bootstrap activates only a successor with the same baseline locator,
`status=active`, and an identity distinct from the missing, draft, or
superseded predecessor. Repair accepts only an already active baseline; it
cannot relabel a draft or superseded baseline as current.

Delivery stage recovery uses `delivery_promotion`, `delivery_repair`, or
`delivery_bootstrap_foundation` with the explicit original DeliveryKey and
planning_root. These profiles execute the same baseline owner algorithms and
return the original stage identity. Promotion specifically binds final_integration and the actual promoted
candidate. Whole-task/global bootstrap, promotion and
repair retain their existing profiles and never infer a Delivery from private state.

When final-integration promotion requests repair or Bootstrap, the current
router retains the original promotion profile/stage, Task/DeliveryKey and
planning_root in the call-local continuation. Its thin maintenance input
projection selects `stage=phase2` and the existing 2.0 / delivery-1.0 repair or
Bootstrap profile, including its existing Guru contract identity. Actual project
authority identities and Task/Delivery identity remain bound. This projection
does not change those maintenance profiles or their result semantics. Their
current output returns to the original 6.0 / delivery-4.0
`promotion|delivery_promotion(stage=final_integration)` invocation, with freshly
read authorities, targets and complete candidate. It never establishes
reviewed_promoted or enters final Check by itself. A missing continuation uses
fresh original-owner entry; do not persist another route record or infer the
promotion from a phase2 maintenance output.

Bootstrap `bootstrap_foundation` and `delivery_bootstrap_foundation` accept
`stage=planning|phase2`. The phase2 input is the existing maintenance projection
from a final-integration promotion. The caller retains that original promotion's
profile, stage, Task/DeliveryKey, planning_root and continuation_id during the
call. After actual Bootstrap maintenance, it rereads authority and candidate,
then re-enters the same promotion. A maintenance `baseline_current` does not
become integrated success or a committed review result. Missing original continuation
returns to fresh original-owner entry.

## Unit maintenance

Bootstrap identifies complete units and the real generic/project sources.
Task impact reads their applicable bodies and necessary consumers before
judging the candidate. Promotion integrates reviewed changes into complete
current definitions and updates affected unit relationships/navigation against
expected-current. Use the shared contract's bounded responsibility-directory
and stable-identity discovery. Ordinary independent subjects do not require
root, system, ownership, ADR-index or other shared per-unit registration. Repair handles missing sources, broken references,
conflicting definitions and incomplete migration through the original routes.
Name the affected selections/conclusions and preserve uncertainty until the
necessary source or review is available. Stage applicability and the
independent assessment [read order](contract.md#independent-assessment-entry) continue to apply.
