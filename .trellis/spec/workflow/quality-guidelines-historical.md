# Workflow Quality Guidelines — Historical Retired Validation Gates

This historical reference retains pre-cutover validation fixtures moved out of
`quality-guidelines.md` so routine runtime reading loads only active rules.
None of the retired gates, counts, or schemas below define current production
workflow acceptance or authorize legacy DTOs in the active Delivery graph.

### Retired #389 Task Workspace Fixture (historical only)

The #389 `guru-create-task-workspace` corpus belongs to the complete pinned-old
graph. It recorded old `readiness_current` -> workspace `created` routing,
runtime mapping, source-checkout preconditions, issue creation carryover,
mutation/recovery, and two independent task merge orders. Its old plan/result
schemas, three exits, `task.json.branch`-era fixtures and script entrypoints do
not define current Intake behavior or required checks on a #434 installation.
Historical regression may run only against a pinned complete old graph; the
current Issue, TaskId, branch binding, registered checkout and lifecycle routes
are verified with their active package interfaces and the current checkout
boundary in `quality-guidelines.md`. No old Workspace result is synthesized to
make the current graph pass.

### Historical Transactional Finalizer Finish Matrix (historical only)

The following transactional Finalizer finish matrix is historical-only; current
Finish tests cover Closure-result binding, unique archive projection, separate
bookkeeping commit/PR/merge, target-baseline verification, ledger seal and
same-transaction recovery without a business Delivery or Issue close effect.
Historical transactional finish tests injected failure at prepare, reviewed-content
push, verifier, draft create/reuse, final projection, archive move, archive
commit, archive push, remote/PR HEAD check, and draft-to-ready. Every case also
asserts that no separate pre-draft metadata commit/push occurs, plus active/archive
locator and public Task/Delivery identity, PR none/draft/ready state, local/remote/PR
HEAD, dirty and staged path sets, and the one legal next transition. Include
regressions for the 2026-07-03 post-archive identity failure, 2026-07-04
dry-run/archive drift, and issue #100 pending marketplace evidence. Recovery
tests must reject partial move subsets, wrong transaction/archive parents, stale
task-relative verifier digests, and final summary bytes outside the immutable
sentinel template.

### Retired Task Publication Review Quality (historical only)

The following pre-#434 Publication/Finalizer corpus, schema, count, and
transaction details are retained for historical or pinned-old validation only.
Their imperative wording does not define current production acceptance or
allow an old DTO to enter the active Delivery graph.

Phase 3 publication review uses active semantic `guru-review-task-publication`.
The AI reviews diff/outcome consistency, Issue scope closure, PR body quality,
validation claims, Branch Review summary, Docs SSOT reconciliation,
safety/deployment impact, finish-summary semantics, metadata-tail integrity,
and artifact-binding freshness. Global-route tests prove Branch Review `passed`
enters the active Publication owner directly without creating `pr-body.md` or
`finish-summary-index.json`, and Finalizer receives byte-identical title/body
through the ready 4.0 projection. Package/runtime/eval tests cover the three
historical profiles (`archived_publication_review` and two ordinary profiles),
strict-ancestor/equal-HEAD/provenance-tail/base-evolution/reprepare recovery
topologies, and finish-summary schema 2 derivation while historical schema 1
remains discoverable.

### Retired Task Finalization Quality (historical only)

The following Finalizer, Publication, legacy Merge and archive-before-merge
fixtures describe the pre-#434 graph. They are not mandatory current
Delivery/Completion/Finish gates; old "current" labels and inventory counts
(such as the historical #174 pinned-old replay with 32 active Skills, 142 exits,
102 commands and 22 invokes/98 exits) are historical snapshots, not live authority.

Archive identity regressions exercised the historical Finalizer archive and
committed recovery path, Merge error propagation through production wrappers,
`guru-finalize-task` five historical profiles and six outputs (gate 5.0 and
transaction 3.0), self-hosted and installed provenance-tail reprepare modes,
the closed manifest `installed -> unchanged` action table, and zero verifier
wrapper/command/artifact calls during Publication -> Finalizer -> Merge.

## Retired Closeout Original-Entry Validation (historical only)

The old four-stage Publication/Finalizer/PR Merge command budget is historical.
Current acceptance uses each #434 owner's public invocation and the Delivery
cycles plus post-Completion chain specified in `quality-guidelines.md`. The
historical benchmark compared Happy Path and compatibility argument branches
against sanitized fixtures with `terminal.post_exit_operation=0` and command/read
reduction targets across Commit, Publication, Finalizer, and Merge.

## Historical Targeted Issue Validation Notes (#250 / #577 / #636)

- **#250 targeted Intake validation**: Proved six Clarify profiles and four
  context returns through public wrappers, qualifier `scope_confirmation_required`
  projections, source-selection relay to Planning, and one representative clean
  and existing update/reapply target.
- **Manual archive resume (#577)**: Exercised matching public pair, preserved raw
  archive/source, original owner attribution and retirement/restore, active
  ambiguity rejection, and same-operation retry/output-loss/rollback on a
  representative old-installation topology.
- **Draft Migration Validation (#636 / #794)**: Exercised pre-review Commit
  producer, clean reentry, single Review/readiness chain, rejection of retired
  early publish/content-review inputs, and fixed old complete provider recovery
  for already-executed Commit/Draft actions without remote mutation.
