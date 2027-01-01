## Nonplanning impact and promotion

Nonplanning impact and promotion use matching 6.0 / delivery-4.0 schemas. Supply both objects:

- before_authority: git_revision, baseline_locator, constitution_locator and
  change_contract_locator, with optional absent_locators. The absence list is a
  unique subset of these three locator values. Omitted or empty means all three
  files exist at git_revision. The validator reads that fixed Git tree: listed
  paths must be absent and every unlisted path must be an existing readable
  authority file. These facts locate the immutable before state for comparison.
  When Planning/Bootstrap first establishes authority after that revision, the
  owner reviews the complete new current files and their full candidate delta.
  Declared absence never waives current authority, candidate or semantic gates. For committed Review, git_revision equals the fixed
  committed_range.base_head. New CURRENT is a reviewed change and cannot prove
  conformity to the original constraints.
- candidate: head and content_identity, where content_identity is `sha256:`
  followed by the guru-reviewed-content-1.0 digest. Capture it with
  `bash .trellis/guru-team/skills/packages/guru-review-branch/scripts/reviewed-content-identity.sh --root . --include-worktree` at the checkout root.
  This local consistency token proves neither semantic results nor authorization.
  Existing metadata exclusions remain unchanged. The reviewer still reads the
  complete tracked/untracked candidate and affected unchanged consumers.

No-impact keeps no_change and adds no contribution, ADR, target intent or
write. Later findings return to the earliest affected owner according to actual
responsibility, behavior, compatibility and validation changes. Changed baseline
or contribution statements require their matching correction and current
Architecture result. An unchanged completed promotion is not repeated merely
because HEAD changed. A changed candidate never borrows the old reviewed_promoted
result; the original owner judges the needed assessment and checks afresh.

## Downstream eligibility entry

`publication` and `acceptance_finish` retain fresh matching-stage invocations
by the Architecture owner. Consume the still-applicable independent conclusion,
reviewed contribution and live authority, candidate, committed-review and
promotion facts; judge this stage's eligibility and personally invoke the matching current
nonplanning 6.0 / Delivery 4.0 wrapper. A caller change alone does not repeat the same assessment or create
another reviewer. Do not relabel a Branch Review DTO as a downstream result,
use Phase 2 in place of committed review, or transfer promotion ownership.
Missing committed review or promotion follows its existing route. Changed
candidate or applicable Architecture facts needing a new conclusion return to
the corresponding fresh assessment stage; a shared authority update first uses
the existing owner's applicability judgment. Bootstrap, repair and promotion
are not automatically extra independent assessments; new assessment conclusions
still obey the [independent entry](contract.md#independent-assessment-entry). No new Skill, profile, exit or private state is added.
